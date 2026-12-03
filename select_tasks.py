"""Rebuild the list of 50 SWE-bench Lite tasks (50-tasks.txt) from the benchmark.

The rule (report Sec. 6) has no hand-picked step:
  1. Candidates: Lite test tasks whose reference patch changes exactly one .py file (all 300 do).
  2. Quota per repository: 1 slot for each of the 12 repositories, then the other 38 slots in proportion
     to each repository's share of the candidates (largest-remainder rounding).
  3. Within a repository, sort the tasks by instance ID and take the tasks at evenly spaced positions
     (with 1 slot: the middle task).

The issue data come from the Hugging Face dataset princeton-nlp/SWE-bench_Lite, split "test".
The script uses the local Hugging Face cache if it has the dataset, and else downloads it with `datasets`.

Usage:
  python select_tasks.py            # print the per-repository table and compare with 50-tasks.txt
  python select_tasks.py --write    # also write the list to 50-tasks.selected.txt
"""
import argparse
import collections
import glob
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
N_TASKS = 50


def load_lite():
    """The SWE-bench Lite test split as a list of dicts."""
    cache = os.path.expanduser("~/.cache/huggingface/hub/datasets--princeton-nlp--SWE-bench_Lite/"
                               "snapshots/*/data/test-*.parquet")
    found = glob.glob(cache)
    if found:
        import pyarrow.parquet as pq
        return pq.read_table(found[0]).to_pylist()
    from datasets import load_dataset
    return list(load_dataset("princeton-nlp/SWE-bench_Lite", split="test"))


def patched_files(patch):
    return sorted(set(re.findall(r"^diff --git a/(\S+) b/\S+", patch, flags=re.M)))


def select(rows, n=N_TASKS):
    # 1. Candidates: one changed .py file
    cands = []
    for r in rows:
        files = patched_files(r["patch"])
        if len(files) == 1 and files[0].endswith(".py"):
            cands.append({"instance_id": r["instance_id"], "repo": r["repo"]})
    by = collections.defaultdict(list)
    for c in cands:
        by[c["repo"]].append(c)
    for v in by.values():
        v.sort(key=lambda c: c["instance_id"])

    # 2. Quota: one slot per repository, the rest in proportion (largest remainder)
    repos = sorted(by, key=lambda r: -len(by[r]))
    quota = {r: 1 for r in repos}
    left = n - len(repos)
    rest = sum(len(by[r]) - 1 for r in repos)
    frac = {r: (len(by[r]) - 1) / rest * left for r in repos}
    for r in repos:
        quota[r] += int(frac[r])
    short = n - sum(quota.values())
    for r in sorted(repos, key=lambda r: -(frac[r] - int(frac[r])))[:short]:
        quota[r] += 1

    # 3. Evenly spaced positions in the ID-sorted list of each repository
    picked = []
    for r in repos:
        pool, k = by[r], min(quota[r], len(by[r]))
        idx = [round(i * (len(pool) - 1) / max(k - 1, 1)) for i in range(k)] if k > 1 else [len(pool) // 2]
        picked.extend(pool[i] for i in sorted(set(idx)))
    return cands, by, picked


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", action="store_true", help="write the list to 50-tasks.selected.txt")
    args = ap.parse_args()

    rows = load_lite()
    cands, by, picked = select(rows)
    print(f"Lite test tasks: {len(rows)}; candidates with one changed .py file: {len(cands)}")
    print(f"{'repository':<28}{'in Lite':>9}{'picked':>8}")
    for r in sorted(by, key=lambda r: -len(by[r])):
        print(f"{r:<28}{len(by[r]):>9}{sum(p['repo'] == r for p in picked):>8}")

    ids = sorted(p["instance_id"] for p in picked)
    if args.write:
        (ROOT / "50-tasks.selected.txt").write_text("\n".join(ids) + "\n")
        print("wrote 50-tasks.selected.txt")
    committed = sorted(line.strip() for line in open(ROOT / "50-tasks.txt") if line.strip() and not line.startswith("#"))
    if ids == committed:
        print(f"OK: the {len(ids)} selected tasks are the same as 50-tasks.txt")
    else:
        print("DIFFERENT from 50-tasks.txt:", sorted(set(ids) ^ set(committed)))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
