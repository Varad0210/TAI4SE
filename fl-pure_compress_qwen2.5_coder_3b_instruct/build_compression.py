"""Build one compression record for each (task, condition, level, seed), and export them.

A record keeps the input, the inside and the output of the compression step:

    task         repo, base_commit, gold_files, issue_tokens
    input        the repository at the commit: files, test files left out, source tokens
    params       tool, budget, k, seed, pruning settings
    ranking      the order before the budget cut: kind, candidates, gold rank, top entries + scores
    text ...     the output (the same top-level fields as the old contexts, so run_pure.py reads both)
    compression  view tokens before the cut, output tokens, ratios, where the gold file was lost
    tool_stats   counts from the tool result (dropped for budget, bridges, links, ...)
    pruning      C8/C9 only: the input view text, the LLMLingua-2 rate, attempts and ratio

Where the gold file was lost (compression.gold_lost_at, null if it is in the output):
    ranking       not in the candidates (BM25 top k)
    input_budget  C8/C9: in the candidates, but not in the PRUNE_FACTOR x budget input view
    budget        in the candidates, but the budget cut removed it
    pruning       C8/C9: in the input view, but not in the pruned output

Stages (default: all, in this order):
    views   C0-C7 records and the C8/C9 input views (CPU, --jobs processes)
    prune   C8/C9 output with LLMLingua-2 (GPU, one process; run it before vLLM starts)
    check   the C1-C6 text must be the same as in the old contexts (OLD_CONTEXTS)
    export  <results>/compression/<level>/compression.csv (no text) and <cell>.tar.xz (full records)

Records: $FL_WORK/pure_contexts/<level>/<instance_id>/<cond>[_seed<n>].json

Usage:
    python build_compression.py [--levels main-10k extra-20k] [--stages views prune check export]
                                [--only ID ...] [--jobs 6] [--force]
"""

import argparse
import csv
import fcntl
import io
import json
import sys
import tarfile
import time
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager
from pathlib import Path

from pure_config import (BUDGETS, C7_SEEDS, COMPRESSION_ROOT, CONDITIONS, CONTEXTS_ROOT,
                         OLD_CONTEXTS, PRUNE_FACTOR, PRUNE_K, PRUNE_MODEL, RANKING, context_file,
                         load_tasks)

from _common import select_files, tiktoken_token_count as tk  # noqa: E402  (compress_tool)
from ast_search import _rank, _render as render_methods, bm25_method_signatures  # noqa: E402
from bm25_prefilter import (DEFAULT_K, bm25_file_paths, bm25_file_signatures, rank_files,  # noqa: E402
                            tokenize_text)
from file_path import list_file_paths  # noqa: E402
from file_signature import _render_file, extract_file_signatures  # noqa: E402
from graph_random import index_repository, random_method_graph  # noqa: E402
from graph_search import (DEFAULT_MAX_BRIDGES, DEFAULT_MAX_LINKS_PER_ROW,  # noqa: E402
                          _render_view, _select_bridges, bm25_method_graph)

from build_contexts import cut_to_budget  # noqa: E402  (SWE-agent folder: same C1/C2 cut rule)
from common import LOCAL, add_worktree, files_in_output, remove_worktree  # noqa: E402

CONDS = [f"C{i}" for i in range(10)]
TOP_FILES = 100          # ranked files kept in a record (k of C3/C4)
CSV_FIELDS = ["level", "cond", "seed", "instance_id", "ranking", "budget", "issue_tokens",
              "python_files", "source_tokens", "n_candidates", "gold_rank_before_cut",
              "gold_in_candidates", "gold_in_input", "view_tokens", "output_tokens", "ratio_view", "ratio_repo",
              "files_kept", "gold_in_context", "gold_rank_in_context", "gold_lost_at",
              "dropped_for_budget", "prune_input_tokens", "prune_rate", "prune_ratio",
              "prune_attempts", "c7_rows", "c7_gold_rows", "tool_s"]


@contextmanager
def repo_lock(repo: str):
    """git worktree add/remove on one repo must not overlap, also across processes."""
    path = LOCAL / "locks" / f"{repo.replace('/', '__')}.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def write(path: Path, rec: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, indent=1))
    tmp.replace(path)


# ---------- ranking information (before the budget cut) ----------

def path_order_info(paths: list, gold: list) -> dict:
    ranks = [i + 1 for i, p in enumerate(paths) if p in gold]
    return {"kind": "path_order", "n_candidates": len(paths), "k": None,
            "gold_rank": min(ranks) if ranks else None, "gold_in_candidates": bool(ranks)}


def file_rank_info(ranked: list, gold: list, k: int) -> dict:
    ranks = [i + 1 for i, r in enumerate(ranked) if r.path in gold]
    best = min(ranks) if ranks else None
    return {"kind": "bm25_file", "n_candidates": len(ranked), "k": k, "gold_rank": best,
            "gold_in_candidates": best is not None and best <= k,
            "top": [[r.path, round(r.score, 4)] for r in ranked[:TOP_FILES]]}


def method_rank_info(ranked: list, n_indexed: int, gold: list, k: int) -> dict:
    files = list(dict.fromkeys(h.path for h in ranked))
    m_ranks = [i + 1 for i, h in enumerate(ranked) if h.path in gold]
    f_ranks = [i + 1 for i, p in enumerate(files) if p in gold]
    best = min(m_ranks) if m_ranks else None
    return {"kind": "bm25_method", "n_indexed": n_indexed, "n_candidates": len(ranked), "k": k,
            "gold_rank": min(f_ranks) if f_ranks else None,   # file rank, by the best method of each file
            "gold_method_rank": best, "gold_in_candidates": best is not None and best <= k,
            "top": [[h.path, h.qualified_name, h.line, round(h.score, 4)] for h in ranked[:k]]}


# ---------- one record ----------

def new_record(task: dict, level: str, cond: str, seed, repo_info: dict, params: dict) -> dict:
    return {"instance_id": task["instance_id"], "level": level, "cond": cond, "seed": seed,
            "tool_name": CONDITIONS[cond][0], "tool_fn": CONDITIONS[cond][1], "ranking_kind": RANKING[cond],
            "budget": BUDGETS[level],
            "task": {"repo": task["repo"], "base_commit": task["base_commit"],
                     "gold_files": task["gold_files"], "issue_tokens": repo_info["issue_tokens"]},
            "input": {k: v for k, v in repo_info.items() if k != "issue_tokens"},
            "params": params, "ranking": {"kind": "none"},
            "text": "", "warnings": [], "tool_over_budget": False, "cut_by_runner": False,
            "tool_s": 0.0, "tool_stats": {}}


def set_output(rec: dict, text: str, gold: list) -> None:
    """The top-level output fields, computed as in the old contexts."""
    files = files_in_output(text)
    rec["text"] = text
    rec["token_count"] = tk(text)
    rec["over_budget"] = rec["cut_by_runner"] or rec["token_count"] > rec["budget"]
    rec["files_kept"] = len(files)
    rec["gold_in_context"] = any(g in files for g in gold) if rec["cond"] != "C0" else None
    ranks = [files.index(g) + 1 for g in gold if g in files]
    rec["gold_rank_in_context"] = min(ranks) if ranks else None
    rec["top_files"] = files[:10]


def set_compression(rec: dict, view_tokens, source_tokens: int, gold_in_input=None) -> None:
    out = rec["token_count"]
    lost = None
    if rec["gold_in_context"] is False:
        if not rec["ranking"].get("gold_in_candidates"):
            lost = "ranking"
        elif gold_in_input is False:
            lost = "input_budget"
        elif gold_in_input is True:
            lost = "pruning"
        else:
            lost = "budget"
    rec["compression"] = {
        "view_tokens": view_tokens, "output_tokens": out,
        "ratio_view": round(view_tokens / out, 3) if out and view_tokens else None,
        "ratio_repo": round(source_tokens / out, 1) if out else None,
        "gold_in_candidates": rec["ranking"].get("gold_in_candidates"),
        "gold_in_input": gold_in_input, "gold_lost_at": lost}


# ---------- stage: views ----------

def views_done(iid: str, levels: list) -> bool:
    return all((CONTEXTS_ROOT / lv / iid / "views.done").exists() for lv in levels)


def build_views_safe(task: dict, levels: list, force: bool) -> str:
    try:
        return build_views(task, levels, force)
    except Exception as error:  # report and continue with the other tasks
        return f"{task['instance_id']} FAILED {error!r}"


def build_views(task: dict, levels: list, force: bool) -> str:
    iid, gold, issue = task["instance_id"], task["gold_files"], task["problem_statement"]
    if not force and views_done(iid, levels):
        return f"{iid} skip"
    t_start = time.perf_counter()
    wt = LOCAL / "ctx_compress" / iid
    with repo_lock(task["repo"]):
        add_worktree(task["repo"], task["base_commit"], wt)
    try:
        # Input side, the same for every level.
        root, paths, excluded = select_files(wt)
        py = [p for p in paths if p.endswith(".py")]
        source_tokens = sum(tk((root / p).read_bytes().decode("utf-8", errors="replace")) for p in py)
        t = time.perf_counter()
        full_paths = list_file_paths(wt)
        s_paths = time.perf_counter() - t
        t = time.perf_counter()
        full_sigs = extract_file_signatures(wt)
        s_sigs = time.perf_counter() - t
        _, ranked_files, _, _ = rank_files(issue, wt)
        t = time.perf_counter()
        repo_idx = index_repository(wt)
        s_index = time.perf_counter() - t      # part of the C7 tool time, as indexing is part of C6
        ranked_methods = _rank(list(tokenize_text(issue)), repo_idx.index.methods, repo_idx.index.corpus)
        repo_info = {"selected_files": len(paths), "python_files": len(py), "excluded_test_files": excluded,
                     "indexed_methods": len(repo_idx.index.methods), "source_tokens": source_tokens,
                     "issue_tokens": tk(issue)}
        sig_cache = {}

        def sig_block(p: str) -> list:
            if p not in sig_cache:
                sig_cache[p] = [p] + (_render_file(root / p, p, []) if p.endswith(".py") else [])
            return sig_cache[p]

        top_k_files = [r.path for r in ranked_files[:DEFAULT_K]]
        top_k_methods = ranked_methods[:DEFAULT_K]
        graph = repo_idx.graph
        bridges_all = _select_bridges(graph, top_k_methods, DEFAULT_MAX_BRIDGES)
        view = {  # tokens of each view before the budget cut (top k, no budget)
            "C1": full_paths.token_count, "C2": full_sigs.token_count,
            "C3": tk("\n".join(top_k_files)),
            "C4": tk("\n".join(line for p in top_k_files for line in sig_block(p))),
            "C5": tk("\n".join(render_methods(top_k_methods))),
            "C6": tk("\n".join(_render_view(graph, top_k_methods, bridges_all, len(top_k_methods),
                                            DEFAULT_MAX_LINKS_PER_ROW)[0])),
        }
        info = {"C1": path_order_info(paths, gold), "C2": path_order_info(paths, gold),
                "C3": file_rank_info(ranked_files, gold, DEFAULT_K),
                "C4": file_rank_info(ranked_files, gold, DEFAULT_K),
                "C5": method_rank_info(ranked_methods, len(repo_idx.index.methods), gold, DEFAULT_K),
                "C6": method_rank_info(ranked_methods, len(repo_idx.index.methods), gold, DEFAULT_K),
                "C8": path_order_info(paths, gold),
                "C9": file_rank_info(ranked_files, gold, PRUNE_K)}

        for level in levels:
            b = BUDGETS[level]
            out = CONTEXTS_ROOT / level / iid
            for cond in CONDS:
                if cond == "C7":
                    continue          # needs the C6 result of this level, see below
                params = {"budget": b}
                rec = new_record(task, level, cond, None, repo_info, params)
                if cond in info:
                    rec["ranking"] = info[cond]
                t = time.perf_counter()
                if cond == "C0":
                    set_output(rec, "", gold)
                    set_compression(rec, 0, source_tokens)
                elif cond in ("C1", "C2"):
                    full = full_paths if cond == "C1" else full_sigs
                    text = full.text
                    if tk(text) > b:
                        text = cut_to_budget(text, b)
                        rec["cut_by_runner"] = True
                    rec["tool_over_budget"] = full.token_count > b
                    rec["warnings"] = list(full.warnings)[:50]
                    rec["tool_stats"] = {"file_count": full.file_count}
                    set_output(rec, text, gold)
                    set_compression(rec, view[cond], source_tokens)
                    rec["tool_s"] = round((s_paths if cond == "C1" else s_sigs) + time.perf_counter() - t, 3)
                elif cond in ("C3", "C4", "C5", "C6"):
                    params["k"] = DEFAULT_K
                    if cond == "C3":
                        r = bm25_file_paths(issue, wt, max_tokens=b)
                    elif cond == "C4":
                        r = bm25_file_signatures(issue, wt, max_tokens=b)
                    elif cond == "C5":
                        r = bm25_method_signatures(issue, wt, max_tokens=b)
                    else:
                        params.update(max_bridges=DEFAULT_MAX_BRIDGES, max_links_per_row=DEFAULT_MAX_LINKS_PER_ROW)
                        r = bm25_method_graph(issue, wt, max_tokens=b)
                    rec["tool_s"] = round(time.perf_counter() - t, 3)
                    rec["tool_over_budget"] = bool(r.over_budget)
                    rec["warnings"] = list(r.warnings)[:50]
                    rec["tool_stats"] = {"dropped_for_budget": r.dropped_for_budget}
                    if cond in ("C3", "C4"):
                        rec["tool_stats"].update(files_selected=len(r.selected_paths))
                    else:
                        rec["tool_stats"].update(methods_selected=len(r.selected_methods))
                    if cond == "C6":
                        c6_gold = sum(h.path in gold for h in r.selected_methods + r.bridge_methods)
                        rec["tool_stats"].update(bridges=len(r.bridge_methods), links=r.link_count,
                                           dropped_bridges=r.dropped_bridges,
                                           rows_with_links_removed=r.rows_with_links_removed,
                                           gold_rows=c6_gold)
                        c6 = (len(r.selected_methods), len(r.bridge_methods), c6_gold)
                    set_output(rec, r.text, gold)
                    set_compression(rec, view[cond], source_tokens)
                else:  # C8, C9: build the input view; the prune stage writes the output
                    nb = PRUNE_FACTOR * b
                    if cond == "C8":
                        text = full_sigs.text if full_sigs.token_count <= nb else cut_to_budget(full_sigs.text, nb)
                        params.update(input_budget=nb, input="file_signature in path order, complete file blocks")
                    else:
                        text = bm25_file_signatures(issue, wt, k=PRUNE_K, max_tokens=nb).text
                        params.update(input_budget=nb, k=PRUNE_K, input="bm25_file_signatures")
                    params.update(prune_factor=PRUNE_FACTOR, prune_model=PRUNE_MODEL)
                    in_files = files_in_output(text)
                    rec["pruning"] = {"status": "pending", "input_text": text, "input_tokens": tk(text),
                                      "input_files": len(in_files),
                                      "gold_in_input": any(g in in_files for g in gold),
                                      "input_s": round(time.perf_counter() - t, 3)}
                    rec["tool_s"] = rec["pruning"]["input_s"]
                    set_output(rec, "", gold)
                write(out / f"{cond}.json", rec)

            # C7: only where C6 shows the gold file at this level. Same row count and gold-row count.
            c6_rows, c6_bridges, c6_gold = c6
            for seed in C7_SEEDS:
                f = out / f"C7_seed{seed}.json"
                if c6_gold == 0:
                    f.unlink(missing_ok=True)
                    continue
                n_rows = max(c6_rows, c6_gold)
                params = {"budget": b, "seed": f"{iid}:{seed}", "n_rows": n_rows, "n_gold_rows": c6_gold,
                          "max_bridges": DEFAULT_MAX_BRIDGES, "max_links_per_row": DEFAULT_MAX_LINKS_PER_ROW}
                rec = new_record(task, level, "C7", seed, repo_info, params)
                t = time.perf_counter()
                r = random_method_graph(repo_idx, gold, n_rows=n_rows, n_gold=c6_gold, seed=f"{iid}:{seed}",
                                        max_tokens=b)
                rec["tool_s"] = round(s_index + time.perf_counter() - t, 3)
                rec["ranking"] = {"kind": "random_gold", "seed": seed, "n_candidates": len(repo_idx.index.methods),
                                  "gold_pool": r.gold_pool_size, "c6_rows": c6_rows, "c6_bridges": c6_bridges,
                                  "c6_gold_rows": c6_gold, "gold_rank": None, "gold_in_candidates": True,
                                  "rows": [[h.path, h.qualified_name, h.line] for h in r.selected_methods]}
                rec["tool_over_budget"] = bool(r.over_budget)
                rec["tool_stats"] = {"methods_selected": len(r.selected_methods), "gold_rows": r.gold_rows,
                               "bridges": len(r.bridge_methods), "links": r.link_count,
                               "dropped_for_budget": r.dropped_for_budget, "dropped_bridges": r.dropped_bridges,
                               "rows_with_links_removed": r.rows_with_links_removed}
                set_output(rec, r.text, gold)
                set_compression(rec, r.token_count, source_tokens)
                write(f, rec)
            (out / "views.done").write_text(time.strftime("%Y-%m-%d %H:%M:%S"))
    finally:
        with repo_lock(task["repo"]):
            remove_worktree(task["repo"], wt)
    return f"{iid} views done in {time.perf_counter() - t_start:.0f}s"


# ---------- stage: prune ----------

def prune_all(tasks: list, levels: list, force: bool) -> None:
    from token_prune import load_compressor, prune_view
    compressor = None
    for level in levels:
        for task in tasks:
            for cond in ("C8", "C9"):
                f = context_file(level, task["instance_id"], cond)
                rec = json.loads(f.read_text())
                p = rec["pruning"]
                if p["status"] == "done" and not force:
                    continue
                if compressor is None:
                    compressor = load_compressor(PRUNE_MODEL)
                t = time.perf_counter()
                r = prune_view(p["input_text"], rec["budget"], compressor)
                s = round(time.perf_counter() - t, 3)
                p.update(status="done", path_tokens=r.path_tokens, pruned=r.pruned, rate=r.rate,
                         ratio=r.ratio, attempts=r.attempts, dropped_files=r.dropped_files,
                         rows_removed_all=r.rows_removed_all, prune_s=s)
                rec["tool_s"] = round(p["input_s"] + s, 3)
                rec["tool_stats"] = {"files_selected": r.file_count}
                set_output(rec, r.text, task["gold_files"])
                set_compression(rec, p["input_tokens"], rec["input"]["source_tokens"], p["gold_in_input"])
                write(f, rec)
                print(f"{level} {cond} {task['instance_id']} in={p['input_tokens']} out={rec['token_count']} "
                      f"rate={r.rate} ratio={r.ratio} attempts={r.attempts} gold_in={rec['gold_in_context']} "
                      f"t={s}s", flush=True)


# ---------- stage: check ----------

def check(tasks: list, levels: list) -> int:
    bad = 0
    for level in levels:
        same = 0
        for task in tasks:
            for cond in CONDS[1:7]:
                new = json.loads(context_file(level, task["instance_id"], cond).read_text())["text"]
                old = json.loads((OLD_CONTEXTS[level] / task["instance_id"] / f"{cond}.json").read_text())["text"]
                if new == old:
                    same += 1
                else:
                    bad += 1
                    print(f"DIFFERENT {level} {cond} {task['instance_id']}", flush=True)
        print(f"check {level}: {same} of {len(tasks) * 6} C1-C6 texts are the same as the old contexts", flush=True)
    return bad


# ---------- stage: export ----------

def csv_row(rec: dict) -> dict:
    c, rk, p, tl = rec["compression"], rec["ranking"], rec.get("pruning") or {}, rec["tool_stats"]
    return {"level": rec["level"], "cond": rec["cond"], "seed": rec["seed"], "instance_id": rec["instance_id"],
            "ranking": rec["ranking_kind"], "budget": rec["budget"], "issue_tokens": rec["task"]["issue_tokens"],
            "python_files": rec["input"]["python_files"], "source_tokens": rec["input"]["source_tokens"],
            "n_candidates": rk.get("n_candidates"), "gold_rank_before_cut": rk.get("gold_rank"),
            "gold_in_candidates": rk.get("gold_in_candidates"), "gold_in_input": c["gold_in_input"],
            "view_tokens": c["view_tokens"],
            "output_tokens": c["output_tokens"], "ratio_view": c["ratio_view"], "ratio_repo": c["ratio_repo"],
            "files_kept": rec["files_kept"], "gold_in_context": rec["gold_in_context"],
            "gold_rank_in_context": rec["gold_rank_in_context"], "gold_lost_at": c["gold_lost_at"],
            "dropped_for_budget": tl.get("dropped_for_budget"), "prune_input_tokens": p.get("input_tokens"),
            "prune_rate": p.get("rate"), "prune_ratio": p.get("ratio"), "prune_attempts": p.get("attempts"),
            "c7_rows": tl.get("methods_selected") if rec["cond"] == "C7" else None,
            "c7_gold_rows": tl.get("gold_rows") if rec["cond"] == "C7" else None, "tool_s": rec.get("tool_s")}


def pack(args) -> str:
    level, cond, files = args
    dest = COMPRESSION_ROOT / level / f"{cond}_{CONDITIONS[cond][0]}.tar.xz"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(dest, "w:xz", preset=9) as tar:
        for f in files:
            name = f.parent.name + ".json" if cond != "C7" else f"seed{f.stem.rsplit('seed', 1)[1]}/{f.parent.name}.json"
            data = f.read_bytes()
            info = tarfile.TarInfo(name)
            info.size, info.mtime = len(data), int(f.stat().st_mtime)
            tar.addfile(info, io.BytesIO(data))
    return f"{dest} {len(files)} records {dest.stat().st_size / 1e6:.1f} MB"


def export(tasks: list, levels: list, jobs: int) -> None:
    jobs_list = []
    for level in levels:
        rows = []
        for cond in CONDS:
            files = []
            for task in tasks:
                d = CONTEXTS_ROOT / level / task["instance_id"]
                files += sorted(d.glob(f"{cond}_seed*.json")) if cond == "C7" else [d / f"{cond}.json"]
            for f in files:
                rows.append(csv_row(json.loads(f.read_text())))
            jobs_list.append((level, cond, files))
        dest = COMPRESSION_ROOT / level / "compression.csv"
        dest.parent.mkdir(parents=True, exist_ok=True)
        with open(dest, "w", newline="") as handle:
            w = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
            w.writeheader()
            w.writerows(rows)
        print(f"{dest}: {len(rows)} rows", flush=True)
    with ProcessPoolExecutor(jobs) as pool:
        for line in pool.map(pack, jobs_list):
            print(line, flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", nargs="*", default=list(BUDGETS))
    ap.add_argument("--stages", nargs="*", default=["views", "prune", "check", "export"])
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    tasks = load_tasks()
    if a.only:
        tasks = [t for t in tasks if t["instance_id"] in set(a.only)]
    if "views" in a.stages:
        with ProcessPoolExecutor(a.jobs) as pool:
            lines = pool.map(build_views_safe, tasks, [a.levels] * len(tasks), [a.force] * len(tasks))
            failed = 0
            for line in lines:
                print(time.strftime("%H:%M:%S"), line, flush=True)
                failed += "FAILED" in line
        if failed:
            print(f"views failed for {failed} tasks", flush=True)
            return 1
    if "prune" in a.stages:
        prune_all(tasks, a.levels, a.force)
    if "check" in a.stages and check(tasks, a.levels):
        print("check failed: C1-C6 text differs from the old contexts", flush=True)
        return 1
    if "export" in a.stages:
        export(tasks, a.levels, a.jobs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
