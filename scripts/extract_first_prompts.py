#!/usr/bin/env python3
"""Extract the first user prompt (issue + BM25 repository view) for each task, with results.

For each condition (default C5_bm25_methods, C6_bm25_graph) and each of the 50 tasks, write
<out>/<cond>/<instance_id>.json with:
  - the first user prompt of the SWE-agent `path_compatible` runs (identical for the 3 histories)
  - the repository view text and the context info (gold in context, gold rank, ...)
  - the SWE-agent results for histories none / mask / custom
  - the pure-compress main-10k result (no harness), with its user prompt rebuilt from the
    template in fl-pure_compress_qwen2.5_coder_3b_instruct/run_pure.py (the records do not store it)
and <out>/<cond>/summary.csv with one row per task.

A run passes when metrics["hit@1"] == 1.

Usage:
  python3 scripts/extract_first_prompts.py [--swe DIR] [--pure DIR] [--out DIR] [--conditions ...]
"""
import argparse
import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INTERFACE = "path_compatible"
HISTORIES = ("none", "mask", "custom")
CONTEXT_KEYS = ("token_count", "over_budget", "cut_by_runner", "files_kept",
                "gold_in_context", "gold_rank_in_context")
RUN_KEYS = ("exit_status", "submitted_files", "condition", "metrics", "cost")


def load_pure_templates(run_pure: Path) -> dict:
    """Read the SYSTEM / USER / VIEW string constants from run_pure.py without importing it
    (importing needs pure_config and the SWE-agent helpers)."""
    tree = ast.parse(run_pure.read_text())
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ("SYSTEM", "USER", "VIEW"):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    missing = {"SYSTEM", "USER", "VIEW"} - out.keys()
    if missing:
        sys.exit(f"missing templates in {run_pure}: {missing}")
    return out


def between(text: str, start: str, end: str) -> str:
    """Text between the first `start` and the last `end` after it."""
    i = text.index(start) + len(start)
    j = text.rindex(end)
    if j < i:
        raise ValueError(f"{end!r} before {start!r}")
    return text[i:j]


def repo_from_instance(instance_id: str) -> str:
    """astropy__astropy-12907 -> astropy/astropy (the `repo` field of SWE-bench)."""
    owner, rest = instance_id.split("__", 1)
    return f"{owner}/{rest.rsplit('-', 1)[0]}"


def first_user_text(record: dict) -> str:
    for turn in record["trajectory"]:
        if turn["role"] == "user":
            return turn["text"]
    raise ValueError(f"no user turn in {record['instance_id']}")


def load_json(path: Path) -> dict:
    with open(path) as f:
        return json.load(f)


def extract_condition(cond: str, swe: Path, pure: Path, out: Path, tpl: dict) -> None:
    # SWE-agent: {instance_id: {history: record}}
    swe_runs: dict = {}
    for hist in HISTORIES:
        cell = swe / INTERFACE / f"{cond}__{hist}"
        files = sorted(cell.glob("*.json"))
        if not files:
            sys.exit(f"no records in {cell}")
        for f in files:
            rec = load_json(f)
            swe_runs.setdefault(rec["instance_id"], {})[hist] = rec

    out_dir = out / cond
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for iid in sorted(swe_runs):
        runs = swe_runs[iid]
        if set(runs) != set(HISTORIES):
            sys.exit(f"{cond} {iid}: histories found {sorted(runs)}")

        prompts = {h: first_user_text(r) for h, r in runs.items()}
        if len(set(prompts.values())) != 1:
            sys.exit(f"{cond} {iid}: first user prompt differs between histories")
        prompt = prompts["none"]
        ref = runs["none"]
        context = {k: ref["context"].get(k) for k in CONTEXT_KEYS}

        issue = between(prompt, "<issue>\n", "\n</issue>")
        view = between(prompt, "<repository_view>\n", "\n</repository_view>")

        # Pure compress main-10k (no harness)
        pure_file = pure / cond / f"{iid}.json"
        if not pure_file.exists():
            sys.exit(f"missing pure record {pure_file}")
        prec = load_json(pure_file)
        pure_ctx = {k: prec["context"].get(k) for k in CONTEXT_KEYS}
        if pure_ctx != context:
            sys.exit(f"{cond} {iid}: context differs between SWE-agent and pure\n"
                     f"  swe:  {context}\n  pure: {pure_ctx}")
        pure_user = tpl["USER"].format(repo=repo_from_instance(iid), issue=issue,
                                       view=tpl["VIEW"].format(text=view),
                                       and_view=" and the repository view")

        swe_hit = {h: int(runs[h]["metrics"]["hit@1"]) for h in HISTORIES}
        pure_hit = int(prec["metrics"]["hit@1"])

        doc = {
            "instance_id": iid,
            "condition": cond,
            "gold_files": ref["gold_files"],
            "context": context,
            "repository_view": view,
            "swe_agent": {
                "interface": INTERFACE,
                "first_user_prompt": prompt,
                "hit1_count": sum(swe_hit.values()),
                "runs": {h: {k: runs[h].get(k) for k in RUN_KEYS} for h in HISTORIES},
            },
            "pure_10k": {
                "system_prompt": tpl["SYSTEM"],
                "user_prompt_reconstructed": pure_user,
                "response": prec.get("response"),
                **{k: prec.get(k) for k in RUN_KEYS},
            },
        }
        with open(out_dir / f"{iid}.json", "w") as f:
            json.dump(doc, f, indent=1, ensure_ascii=False)
            f.write("\n")

        rows.append({
            "instance_id": iid,
            "gold_file": ";".join(ref["gold_files"]),
            "gold_in_context": context["gold_in_context"],
            "gold_rank_in_context": context["gold_rank_in_context"],
            "token_count": context["token_count"],
            **{f"swe_{h}_hit1": swe_hit[h] for h in HISTORIES},
            "swe_hit1_count": sum(swe_hit.values()),
            "pure10k_hit1": pure_hit,
        })

    with open(out_dir / "summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    totals = {c: sum(r[c] for r in rows)
              for c in [f"swe_{h}_hit1" for h in HISTORIES] + ["pure10k_hit1"]}
    print(f"{cond}: {len(rows)} tasks -> {out_dir}")
    print("  hit@1 totals: " + ", ".join(f"{k}={v}" for k, v in totals.items()))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--swe", type=Path, default=ROOT / "results/swe_qwen2.5_coder_3b_instruct")
    ap.add_argument("--pure", type=Path,
                    default=ROOT / "results/pure_compress_qwen2.5_coder_3b_instruct/main-10k")
    ap.add_argument("--run-pure", type=Path,
                    default=ROOT / "fl-pure_compress_qwen2.5_coder_3b_instruct/run_pure.py")
    ap.add_argument("--out", type=Path, default=ROOT / "bm25_prompts")
    ap.add_argument("--conditions", nargs="+", default=["C5_bm25_methods", "C6_bm25_graph"])
    args = ap.parse_args()

    tpl = load_pure_templates(args.run_pure)
    for cond in args.conditions:
        extract_condition(cond, args.swe, args.pure, args.out, tpl)


if __name__ == "__main__":
    main()
