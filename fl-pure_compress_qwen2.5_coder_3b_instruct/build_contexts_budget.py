"""Build the compress-tool contexts for a budget level that has no contexts yet (extra-20k).

main-10k reuses $FL_WORK/contexts from the SWE-agent experiment. This script uses the
same tool calls and the same C1/C2 cut rule, only with a different budget.

Output: <contexts folder of the level>/<instance_id>/<cond>.json (same fields as the 10K contexts)

Usage:
    python build_contexts_budget.py --level extra-20k [--only ID ...] [--force]
"""

import argparse
import json
import sys
import time

from pure_config import BUDGETS, load_tasks

from build_contexts import (bm25_file_paths, bm25_file_signatures, bm25_method_graph,  # noqa: E402
                            bm25_method_signatures, cut_to_budget, extract_file_signatures,
                            list_file_paths, tiktoken_token_count)
from common import LOCAL, add_worktree, files_in_output, remove_worktree  # noqa: E402


def run_condition(cond: str, issue: str, repo, b: int) -> tuple:
    fn = {"C1": lambda: list_file_paths(repo, max_tokens=b),
          "C2": lambda: extract_file_signatures(repo, max_tokens=b),
          "C3": lambda: bm25_file_paths(issue, repo, max_tokens=b),
          "C4": lambda: bm25_file_signatures(issue, repo, max_tokens=b),
          "C5": lambda: bm25_method_signatures(issue, repo, max_tokens=b),
          "C6": lambda: bm25_method_graph(issue, repo, max_tokens=b)}[cond]
    r = fn()
    return r.text, list(r.warnings), bool(r.over_budget)


def build_task(task: dict, budget: int, out_root, force: bool) -> None:
    out_dir = out_root / task["instance_id"]
    conds = [f"C{i}" for i in range(7)]
    if not force and all((out_dir / f"{c}.json").exists() for c in conds):
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    gold = task["gold_files"]
    wt = LOCAL / "ctx_pure" / task["instance_id"]
    add_worktree(task["repo"], task["base_commit"], wt)
    try:
        for cond in conds:
            rec = {"instance_id": task["instance_id"], "cond": cond, "budget": budget,
                   "text": "", "warnings": [], "tool_over_budget": False, "cut_by_runner": False}
            t0 = time.perf_counter()
            if cond != "C0":
                text, warns, over = run_condition(cond, task["problem_statement"], wt, budget)
                if cond in ("C1", "C2") and tiktoken_token_count(text) > budget:
                    text = cut_to_budget(text, budget)
                    rec["cut_by_runner"] = True
                rec.update(text=text, warnings=warns[:50], tool_over_budget=over)
            rec["tool_s"] = round(time.perf_counter() - t0, 3)
            files = files_in_output(rec["text"])
            rec["token_count"] = tiktoken_token_count(rec["text"])
            rec["over_budget"] = rec["cut_by_runner"] or rec["token_count"] > budget
            rec["files_kept"] = len(files)
            rec["gold_in_context"] = any(g in files for g in gold) if cond != "C0" else None
            ranks = [files.index(g) + 1 for g in gold if g in files]
            rec["gold_rank_in_context"] = min(ranks) if ranks else None
            rec["top_files"] = files[:10]
            (out_dir / f"{cond}.json").write_text(json.dumps(rec, indent=1))
            print(f"{task['instance_id']} {cond} tok={rec['token_count']} files={len(files)} "
                  f"gold_in={rec['gold_in_context']} t={rec['tool_s']}s", flush=True)
    finally:
        remove_worktree(task["repo"], wt)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", required=True, choices=[k for k in BUDGETS if k != "main-10k"])
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    budget, out_root = BUDGETS[a.level]
    tasks = load_tasks()
    if a.only:
        tasks = [t for t in tasks if t["instance_id"] in set(a.only)]
    for t in tasks:
        build_task(t, budget, out_root, a.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
