"""Run the compress tools for each task and save the injected context.

The tool output does not depend on the history processor, so we build it once per
(task, condition) and the 3 history rows use the same file.

Output: $FL_WORK/contexts/<instance_id>/<cond>.json with
    text, token_count, over_budget, cut_by_runner, files_kept, gold_in_context,
    gold_rank_in_context, top_files (first 10 files), tool_s, warnings

C1 and C2 have no ranking and the tools never cut text. The runner cuts them
at the budget in sorted path order, with complete file blocks only.

Usage:
    python fl-swe_qwen2.5_coder_3b_instruct/build_contexts.py [--only ID ...] [--force]
"""

import argparse
import json
import sys
import time

from common import (CONTEXTS_DIR, LOCAL, ROOT, TOOL_BUDGET, add_worktree, files_in_output,
                    load_tasks, remove_worktree)

sys.path.insert(0, str(ROOT / "compress_tool"))
from _common import tiktoken_token_count  # noqa: E402
from ast_search import bm25_method_signatures  # noqa: E402
from bm25_prefilter import bm25_file_paths, bm25_file_signatures  # noqa: E402
from file_path import list_file_paths  # noqa: E402
from file_signature import extract_file_signatures  # noqa: E402
from graph_search import bm25_method_graph  # noqa: E402


def split_file_blocks(text: str) -> list:
    """Split a tool output into blocks. A block starts at an unindented line."""
    blocks, cur = [], []
    for line in text.splitlines():
        if line and not line[0].isspace() and cur:
            blocks.append("\n".join(cur))
            cur = []
        cur.append(line)
    if cur:
        blocks.append("\n".join(cur))
    return blocks


def cut_to_budget(text: str, budget: int) -> str:
    """Keep complete file blocks in their order until the budget is full."""
    kept, total = [], 0
    for block in split_file_blocks(text):
        n = tiktoken_token_count(block) + 1
        if total + n > budget:
            break
        kept.append(block)
        total += n
    out = "\n".join(kept)
    while kept and tiktoken_token_count(out) > budget:
        kept.pop()
        out = "\n".join(kept)
    return out


def run_condition(cond: str, issue: str, repo) -> tuple:
    """Return (text, tool_warnings, tool_over_budget) for one condition."""
    b = TOOL_BUDGET
    if cond == "C1":
        r = list_file_paths(repo, max_tokens=b)
    elif cond == "C2":
        r = extract_file_signatures(repo, max_tokens=b)
    elif cond == "C3":
        r = bm25_file_paths(issue, repo, max_tokens=b)
    elif cond == "C4":
        r = bm25_file_signatures(issue, repo, max_tokens=b)
    elif cond == "C5":
        r = bm25_method_signatures(issue, repo, max_tokens=b)
    elif cond == "C6":
        r = bm25_method_graph(issue, repo, max_tokens=b)
    else:
        raise ValueError(cond)
    return r.text, list(r.warnings), bool(r.over_budget)


def build_task(task: dict, force: bool) -> None:
    out_dir = CONTEXTS_DIR / task["instance_id"]
    conds = [f"C{i}" for i in range(7)]
    if not force and all((out_dir / f"{c}.json").exists() for c in conds):
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    gold = task["gold_files"]
    wt = LOCAL / "ctx" / task["instance_id"]
    add_worktree(task["repo"], task["base_commit"], wt)
    try:
        for cond in conds:
            rec = {"instance_id": task["instance_id"], "cond": cond, "budget": TOOL_BUDGET,
                   "text": "", "warnings": [], "tool_over_budget": False, "cut_by_runner": False}
            t0 = time.perf_counter()
            if cond != "C0":
                text, warns, over = run_condition(cond, task["problem_statement"], wt)
                if cond in ("C1", "C2") and tiktoken_token_count(text) > TOOL_BUDGET:
                    text = cut_to_budget(text, TOOL_BUDGET)
                    rec["cut_by_runner"] = True
                rec.update(text=text, warnings=warns[:50], tool_over_budget=over)
            rec["tool_s"] = round(time.perf_counter() - t0, 3)
            files = files_in_output(rec["text"])
            rec["token_count"] = tiktoken_token_count(rec["text"])
            rec["over_budget"] = rec["cut_by_runner"] or rec["token_count"] > TOOL_BUDGET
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
    ap.add_argument("--only", nargs="*", help="instance ids to build")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    tasks = load_tasks()
    if args.only:
        tasks = [t for t in tasks if t["instance_id"] in set(args.only)]
    for t in tasks:
        build_task(t, args.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
