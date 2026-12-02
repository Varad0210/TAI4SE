#!/usr/bin/env python3
"""BM25 rank vs LLM recovery analysis for the extracted prompts (C5 methods, C6 graph).

Inputs: bm25_prompts/<cond>/<id>.json (from extract_first_prompts.py) and, only for the gold
function names, data/tasks.jsonl. Outputs in bm25_prompts/analysis/:
  tasks_C5.csv, tasks_C6.csv   one row per task (BM25 ranks, issue traits, run outcomes)
  compare_C5_C6.csv            one row per task, C5 vs C6 side by side
  REPORT.md                    tables (the Findings section is written by hand after a run)

Usage: python3 scripts/analyze_bm25_recovery.py [--dir bm25_prompts] [--tasks data/tasks.jsonl]
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_readable import annotate_view, between  # noqa: E402

CONDS = {"C5": "C5_bm25_methods", "C6": "C6_bm25_graph"}
HISTORIES = ("none", "mask", "custom")
RUNS = ("pure",) + tuple(f"swe_{h}" for h in HISTORIES)
BUCKETS = ("1", "2-3", "4-10", "11+", "not_in_view")
METHOD_ROW = re.compile(r"^  (?:\[bridge\] )?L\d+ ([\w.]+)\(")


# ---------- parsing the view ----------

def parse_view(view: str) -> dict:
    """File order and method rows (in order) of a repository view."""
    files, rows, cur = [], [], None
    for line in view.split("\n"):
        if line and not line.startswith(" "):
            cur = line.strip()
            files.append(cur)
        else:
            m = METHOD_ROW.match(line)
            if m and cur:
                rows.append((cur, m.group(1)))
    return {"files": files, "rows": rows}


def bucket(rank) -> str:
    if rank is None:
        return "not_in_view"
    return "1" if rank == 1 else "2-3" if rank <= 3 else "4-10" if rank <= 10 else "11+"


def word_in(word: str, text: str) -> bool:
    return bool(word) and re.search(rf"(?<![\w]){re.escape(word)}(?![\w])", text) is not None


# ---------- per task ----------

def task_row(d: dict, gold_funcs: list) -> dict:
    gold = d["gold_files"][0]
    gold_set = set(d["gold_files"])
    pv = parse_view(d["repository_view"])
    _, rank = annotate_view(d["repository_view"], gold_set)
    file_rank = {f: i + 1 for i, f in enumerate(pv["files"])}

    gold_rows = [i + 1 for i, (f, _) in enumerate(pv["rows"]) if f in gold_set]
    view_names = {(f, n) for f, n in pv["rows"]}
    gf_names = [g.split("::", 1)[1] for g in gold_funcs if "::" in g]
    gf_in_view = any((gold, n) in view_names for n in gf_names)

    issue = between(d["swe_agent"]["first_user_prompt"], "<issue>\n", "\n</issue>")
    stem = Path(gold).stem
    module = gold[:-3].replace("/", ".")
    top1 = pv["files"][0] if pv["files"] else ""
    # gold function / class names: last part and class part of each qualified name
    parts = set()
    for n in gf_names:
        bits = n.split(".")
        parts.add(bits[-1])
        if len(bits) > 1:
            parts.add(bits[0])

    row = {
        "instance_id": d["instance_id"],
        "repo": d["instance_id"].split("__")[0],
        "gold_file": gold,
        "gold_functions": ";".join(gf_names),
        "bm25_file_rank": rank,
        "bucket": bucket(rank),
        "files_in_view": len(pv["files"]),
        "method_rows_in_view": len(pv["rows"]),
        "gold_method_rank": gold_rows[0] if gold_rows else None,
        "gold_method_rows": len(gold_rows),
        "gold_function_in_view": gf_in_view,
        "view_tokens": d["context"]["token_count"],
        "bm25_top1_file": top1,
        "top1_stem_in_issue": word_in(Path(top1).stem, issue) if top1 else False,
        "issue_has_gold_path": gold in issue,
        "issue_has_gold_module": module in issue,
        "issue_has_gold_stem": word_in(stem, issue),
        "issue_has_gold_func": any(word_in(p, issue) for p in parts),
        "issue_chars": len(issue),
        "issue_lines": issue.count("\n") + 1,
        "issue_has_traceback": "Traceback (most recent call last)" in issue,
        "issue_has_code_block": "```" in issue,
    }

    runs = {"pure": d["pure_10k"]}
    runs.update({f"swe_{h}": d["swe_agent"]["runs"][h] for h in HISTORIES})
    for name, r in runs.items():
        sub = r.get("submitted_files") or []
        top = sub[0] if sub else None
        row[f"{name}_hit1"] = int(r["metrics"]["hit@1"])
        row[f"{name}_exit"] = r["exit_status"]
        row[f"{name}_top1"] = top or ""
        row[f"{name}_top1_rank"] = ("none" if top is None
                                    else file_rank.get(top, "out"))
        if name.startswith("swe_"):
            row[f"{name}_gold_opened"] = r["metrics"].get("gold_opened")
    row["swe_hit1_count"] = sum(row[f"swe_{h}_hit1"] for h in HISTORIES)
    return row


# ---------- report helpers ----------

def table(header: list, rows: list) -> str:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def link(cond: str, iid: str) -> str:
    return f"[{iid}](../{CONDS[cond]}/{iid}.md)"


def rank_table(rows: list) -> str:
    out = []
    for b in BUCKETS + ("all",):
        rs = rows if b == "all" else [r for r in rows if r["bucket"] == b]
        if not rs:
            continue
        n = len(rs)
        out.append([f"**{b}**" if b == "all" else b, n,
                    sum(r["pure_hit1"] for r in rs),
                    *[sum(r[f"swe_{h}_hit1"] for r in rs) for h in HISTORIES],
                    sum(r["swe_hit1_count"] >= 1 for r in rs),
                    sum(r["swe_hit1_count"] >= 2 for r in rs)])
    return table(["BM25 gold file rank", "Tasks", "Pure hit@1", "SWE none", "SWE mask",
                  "SWE custom", "SWE ≥1 of 3", "SWE ≥2 of 3"], out)


def follow_table(rows: list) -> str:
    out = []
    for run in RUNS:
        sub = [r for r in rows if r[f"{run}_top1_rank"] != "none"]
        took1 = [r for r in sub if r[f"{run}_top1_rank"] == 1]
        wrong1 = [r for r in rows if r["bucket"] != "1"]
        took_wrong1 = [r for r in wrong1 if r[f"{run}_top1_rank"] == 1]
        out_view = [r for r in sub if r[f"{run}_top1_rank"] == "out"]
        out.append([run, len(sub), len(took1), f"{len(took_wrong1)}/{len(wrong1)}",
                    len(out_view), sum(r[f"{run}_hit1"] for r in out_view)])
    return table(["Run", "Submitted", "Picked BM25 #1", "Picked BM25 #1 when it is wrong",
                  "Picked a file not in view", "…and it was gold"], out)


def trait_table(rows: list) -> str:
    traits = ["issue_has_gold_path", "issue_has_gold_module", "issue_has_gold_stem",
              "issue_has_gold_func", "top1_stem_in_issue", "issue_has_traceback",
              "issue_has_code_block", "gold_function_in_view"]
    r1 = [r for r in rows if r["bucket"] == "1"]
    rn = [r for r in rows if r["bucket"] != "1"]
    out = [[t, f"{sum(bool(r[t]) for r in r1)}/{len(r1)}",
            f"{sum(bool(r[t]) for r in rn)}/{len(rn)}"] for t in traits]

    def med(rs, k):
        v = sorted(r[k] for r in rs if r[k] is not None)
        return v[len(v) // 2] if v else "—"
    for k in ("issue_chars", "files_in_view", "view_tokens"):
        out.append([f"median {k}", med(r1, k), med(rn, k)])
    return table(["Trait", "BM25 rank 1", "BM25 rank > 1 or not in view"], out)


def flags(r: dict) -> str:
    f = [k.replace("issue_has_", "") for k in
         ("issue_has_gold_path", "issue_has_gold_module", "issue_has_gold_stem", "issue_has_gold_func")
         if r[k]]
    return ", ".join(f) or "none"


def run_marks(r: dict) -> str:
    return " ".join(f"{n.replace('swe_', '')}{'✅' if r[f'{n}_hit1'] else '❌'}" for n in RUNS)


def report(all_rows: dict) -> str:
    md = ["# BM25 rank vs LLM recovery: C5 (methods) and C6 (graph)", "",
          "Generated by `scripts/analyze_bm25_recovery.py` from `bm25_prompts/`. "
          "SWE-agent = `path_compatible` interface; pure = pure-compress 10k (one call, no tools). "
          "hit@1 = the first submitted file is the gold file. 50 tasks, one greedy run per cell. "
          "**BM25 rank** = the gold file's position among the files of the view "
          "(the `[#n]` on the per-task pages). C5 and C6 share the same BM25 ranking.", ""]

    md += ["## 1. BM25 rank × LLM hit@1", ""]
    for c, rows in all_rows.items():
        md += [f"### {c} ({CONDS[c]})", "", rank_table(rows), ""]

    md += ["## 2. BM25 missed (rank > 1), LLM recovered", "",
           "Runs: pure, none, mask, custom. `→ #n` = BM25 rank of what a failing run picked.", ""]
    for c, rows in all_rows.items():
        rec = [r for r in rows if r["bucket"] != "1" and (r["pure_hit1"] or r["swe_hit1_count"])]
        out = []
        for r in sorted(rec, key=lambda r: (r["bm25_file_rank"] or 10**6)):
            picks = ", ".join(f"{n.replace('swe_', '')}→#{r[f'{n}_top1_rank']}"
                              for n in RUNS if not r[f"{n}_hit1"])
            out.append([link(c, r["instance_id"]), r["bm25_file_rank"] or "—", run_marks(r),
                        picks or "—", flags(r)])
        md += [f"### {c}: {len(rec)} tasks", "",
               table(["Task", "BM25 rank", "Runs", "Failing runs picked", "Issue names gold"], out), ""]

    md += ["## 3. BM25 missed, every run failed", ""]
    for c, rows in all_rows.items():
        fail = [r for r in rows if r["bucket"] != "1" and not r["pure_hit1"] and not r["swe_hit1_count"]]
        out = [[link(c, r["instance_id"]), r["bm25_file_rank"] or "—", f"`{r['gold_file']}`",
                f"`{r['bm25_top1_file']}`", f"`{r['pure_top1'] or '—'}`", flags(r)]
               for r in sorted(fail, key=lambda r: (r["bm25_file_rank"] or 10**6))]
        md += [f"### {c}: {len(fail)} tasks", "",
               table(["Task", "BM25 rank", "Gold", "BM25 #1", "Pure picked", "Issue names gold"], out), ""]

    md += ["## 4. Does the LLM follow BM25's #1 file?", ""]
    for c, rows in all_rows.items():
        md += [f"### {c}", "", follow_table(rows), ""]

    md += ["## 5. Why BM25 misses: issue traits", "",
           "Counts of tasks with each trait, split by BM25 rank. "
           "`gold_func` = the issue names a changed function or its class (from `gold_functions`).", "",
           trait_table(all_rows["C5"]), ""]

    md += ["## 6. C5 vs C6 (same ranking, C6 adds call links and bridges)", ""]
    c5 = {r["instance_id"]: r for r in all_rows["C5"]}
    c6 = {r["instance_id"]: r for r in all_rows["C6"]}
    diff = []
    for iid in sorted(c5):
        a, b = c5[iid], c6[iid]
        if (a["pure_hit1"], a["swe_hit1_count"]) != (b["pure_hit1"], b["swe_hit1_count"]):
            diff.append([iid, a["bm25_file_rank"] or "—", a["view_tokens"], b["view_tokens"],
                         f"{a['pure_hit1']}→{b['pure_hit1']}",
                         f"{a['swe_hit1_count']}→{b['swe_hit1_count']}"])
    tot = lambda rows, k: sum(r[k] for r in rows)  # noqa: E731
    md += [f"Totals: pure {tot(all_rows['C5'], 'pure_hit1')} → {tot(all_rows['C6'], 'pure_hit1')}, "
           f"SWE (3 runs) {tot(all_rows['C5'], 'swe_hit1_count')} → {tot(all_rows['C6'], 'swe_hit1_count')}. "
           f"Tasks that differ: {len(diff)}.", "",
           table(["Task", "BM25 rank", "C5 view tokens", "C6 view tokens", "Pure C5→C6",
                  "SWE C5→C6 (of 3)"], diff), ""]

    md += ["## 7. Findings", "",
           "See [FINDINGS.md](FINDINGS.md) (written by hand from these tables; not overwritten by the script).", ""]
    return "\n".join(md)


def write_csv(path: Path, rows: list) -> None:
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", type=Path, default=ROOT / "bm25_prompts")
    ap.add_argument("--tasks", type=Path, default=ROOT / "data/tasks.jsonl")
    args = ap.parse_args()

    gold_funcs = {}
    with open(args.tasks) as f:
        for line in f:
            t = json.loads(line)
            gold_funcs[t["instance_id"]] = t.get("gold_functions") or []

    all_rows = {}
    for c, cond in CONDS.items():
        rows = []
        for p in sorted((args.dir / cond).glob("*.json")):
            with open(p) as f:
                d = json.load(f)
            rows.append(task_row(d, gold_funcs.get(d["instance_id"], [])))
        if len(rows) != 50:
            sys.exit(f"{cond}: expected 50 tasks, found {len(rows)}")
        all_rows[c] = rows

    r5 = {r["instance_id"]: r["bm25_file_rank"] for r in all_rows["C5"]}
    r6 = {r["instance_id"]: r["bm25_file_rank"] for r in all_rows["C6"]}
    if r5 != r6:
        print("note: C5 and C6 gold file ranks differ on",
              [i for i in r5 if r5[i] != r6[i]])

    out = args.dir / "analysis"
    out.mkdir(exist_ok=True)
    for c, rows in all_rows.items():
        write_csv(out / f"tasks_{c}.csv", rows)
    keys = ["bm25_file_rank", "view_tokens", "pure_hit1", "swe_hit1_count",
            "pure_top1_rank", "swe_none_top1_rank", "swe_mask_top1_rank", "swe_custom_top1_rank"]
    comp = []
    for a, b in zip(all_rows["C5"], all_rows["C6"]):
        comp.append({"instance_id": a["instance_id"], "bucket": a["bucket"],
                     **{f"C5_{k}": a[k] for k in keys}, **{f"C6_{k}": b[k] for k in keys}})
    write_csv(out / "compare_C5_C6.csv", comp)
    (out / "REPORT.md").write_text(report(all_rows))

    for c, rows in all_rows.items():
        print(c, "pure", sum(r["pure_hit1"] for r in rows),
              "swe", [sum(r[f"swe_{h}_hit1"] for r in rows) for h in HISTORIES],
              "buckets", {b: sum(r["bucket"] == b for r in rows) for b in BUCKETS})
    print("->", out)


if __name__ == "__main__":
    main()
