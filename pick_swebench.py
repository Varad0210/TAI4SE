#!/usr/bin/env python3
"""
Choose 2 SWE-bench Verified instances deliberately, and write their gold
fault-localization labels.

Do not take the first two instances in the dataset. Take one EASY case
(single file, single hunk -- unambiguous ground truth, so a miss is a real
miss) and one HARD case (multiple files -- where file-level Acc@1 is
genuinely difficult and you learn whether the model knows to look broadly).
Two instances chosen this way tell you more than ten chosen at random.

    pip install datasets
    python3 pick_swebench.py --list
    python3 pick_swebench.py --easy <id> --hard <id>

Outputs:
    work/swebench/instances.txt   -> feed to `swebench-infer --select`
    work/swebench/gold.json       -> ground truth for score_fl.py
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from common import parse_patch_locations

OUT = Path("work/swebench")
DATASET = "princeton-nlp/SWE-bench_Verified"


def patch_stats(patch: str) -> dict:
    locs = parse_patch_locations(patch)
    files = sorted({l.file for l in locs})
    return {
        "n_files": len(files),
        "n_hunks": patch.count("@@ -"),
        "n_added": sum(1 for l in patch.splitlines()
                       if l.startswith("+") and not l.startswith("+++")),
        "n_removed": sum(1 for l in patch.splitlines()
                         if l.startswith("-") and not l.startswith("---")),
        "files": files,
    }


def load():
    from datasets import load_dataset
    return load_dataset(DATASET, split="test")


def cmd_list(args):
    ds = load()
    easy, hard = [], []

    for row in ds:
        st = patch_stats(row["patch"])
        rec = {
            "instance_id": row["instance_id"],
            "repo": row["repo"],
            "issue_chars": len(row["problem_statement"]),
            **st,
        }
        # EASY: one file, one hunk, a handful of changed lines, short issue.
        if (st["n_files"] == 1 and st["n_hunks"] == 1
                and st["n_removed"] + st["n_added"] <= 12
                and rec["issue_chars"] < 4000):
            easy.append(rec)
        # HARD: several files, still a readable issue.
        elif st["n_files"] >= 3 and rec["issue_chars"] < 8000:
            hard.append(rec)

    easy.sort(key=lambda r: r["issue_chars"])
    hard.sort(key=lambda r: r["n_files"], reverse=True)

    def show(title, rows):
        print(f"\n=== {title} ({len(rows)} candidates, showing {min(args.n, len(rows))}) ===")
        for r in rows[:args.n]:
            print(f"  {r['instance_id']:<45} files={r['n_files']} hunks={r['n_hunks']} "
                  f"changed={r['n_added'] + r['n_removed']:<3} issue={r['issue_chars']}c")
            for f in r["files"][:4]:
                print(f"      {f}")

    show("EASY: single file, single hunk", easy)
    show("HARD: multi-file patch", hard)

    print("\nPick one from each, then:")
    print("  python3 pick_swebench.py --easy <id> --hard <id>")
    print("\nPrefer repos with light dependency trees (sympy, requests, pylint) over "
          "heavy ones (django, matplotlib, scikit-learn) for a first smoke test --\n"
          "the image builds are smaller and the test suites start faster, which "
          "matters a lot under amd64 emulation on an M-series Mac.")


def cmd_select(args):
    ds = load()
    wanted = {args.easy: "easy", args.hard: "hard"}
    gold: dict[str, dict] = {}

    for row in ds:
        iid = row["instance_id"]
        if iid not in wanted:
            continue
        locs = parse_patch_locations(row["patch"])
        gold[iid] = {
            "instance_id": iid,
            "tier": wanted[iid],
            "repo": row["repo"],
            "base_commit": row["base_commit"],
            "problem_statement": row["problem_statement"],
            "gold_patch": row["patch"],
            "gold_locations": [asdict(l) for l in locs],
            "stats": patch_stats(row["patch"]),
        }

    missing = set(wanted) - set(gold)
    if missing:
        raise SystemExit(f"instance_id(s) not found in {DATASET}: {sorted(missing)}")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "instances.txt").write_text("\n".join(gold) + "\n")
    (OUT / "gold.json").write_text(json.dumps(gold, indent=2))

    print(f"wrote {OUT/'instances.txt'} and {OUT/'gold.json'}\n")
    for iid, g in gold.items():
        print(f"{g['tier'].upper():<5} {iid}")
        print(f"      repo {g['repo']}  @ {g['base_commit'][:10]}")
        for loc in g["gold_locations"]:
            print(f"      gold: {loc['file']}:{loc['start_line']}-{loc['end_line']}")
    print("\nNext:")
    print("  cd <your clone of OpenHands/benchmarks>")
    print(f"  uv run swebench-infer .llm_config/qwen.json \\")
    print(f"      --dataset {DATASET} --split test \\")
    print(f"      --select {OUT.resolve()/'instances.txt'} \\")
    print( "      --workspace docker --num-workers 1 \\")
    print( "      --max-iterations 50 --n-critic-runs 1")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true", help="show candidate instances")
    ap.add_argument("-n", type=int, default=12, help="how many candidates to show")
    ap.add_argument("--easy", help="instance_id of the single-file case")
    ap.add_argument("--hard", help="instance_id of the multi-file case")
    a = ap.parse_args()

    if a.easy and a.hard:
        cmd_select(a)
    else:
        cmd_list(a)
