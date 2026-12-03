"""Put each of the 50 issues in one of 4 types (report Sec. 10, Table 2). Output: issue_types.csv

The type comes from the issue text and the gold file only. Model answers do not affect it.
The questions are checked in this order, and the first match wins:
  1. traceback_reaches_fix  a location of a Python error or warning is in the gold file
  2. traceback_elsewhere    the issue has such a location, but none is in the gold file
  3. names_the_file         no location, but the text has the path or the dotted module of the gold file
  4. symptom_only           none of these

Location = a Python traceback frame (File "x.py", line n), an IPython frame (x.py in f(), or File x.py:n, in f),
a pytest frame (x.py:n: in f), or x.py:n: SomeError / SomeWarning. A linter line (x.py:1:1: W0511) is not a location.
A package name does not name its __init__.py.

The issue texts come from the SWE-bench Lite test split on Hugging Face (princeton-nlp/SWE-bench_Lite).
The script uses the local Hugging Face cache if it has the dataset, and else downloads it with `datasets`.

Usage:  python analysis/issue_types.py [--parquet PATH_TO_test-*.parquet]
"""
import argparse
import csv
import glob
import os
import re

from common import ISSUE_TYPES_CSV, ROOT, TASKS, TYPES, hit, runs

LOCATION = [re.compile(r'File "([^"]+\.py)", line \d+'),
            re.compile(r'(?m)^\s*([~/\w.\\-]+\.py) in \S+\('),
            re.compile(r'(?m)^\s*File (\S+\.py)(?::\d+)?, in \S'),
            re.compile(r'(?m)^\s*(\S+\.py):\d+: in \S'),
            re.compile(r'(?m)^\s*(\S+\.py):\d+: \w*(?:Error|Exception|Warning)\b')]


def load_issues(parquet=None):
    """{instance_id: problem_statement} for SWE-bench Lite (test split)."""
    if parquet is None:
        cache = os.path.expanduser("~/.cache/huggingface/hub/datasets--princeton-nlp--SWE-bench_Lite/"
                                   "snapshots/*/data/test-*.parquet")
        found = glob.glob(cache)
        parquet = found[0] if found else None
    if parquet:
        import pyarrow.parquet as pq
        rows = pq.read_table(parquet).to_pylist()
    else:
        from datasets import load_dataset
        rows = load_dataset("princeton-nlp/SWE-bench_Lite", split="test")
    return {r["instance_id"]: r["problem_statement"] for r in rows}


def in_gold(loc, gold):
    """The location ends with the gold path (without a leading src/ or lib/)."""
    loc, gold = loc.replace("\\", "/"), re.sub(r"^(src|lib)/", "", gold)
    return loc == gold or loc.endswith("/" + gold)


def names_file(text, gold):
    """The text has the gold path, or its dotted module name (a package name does not name its __init__.py)."""
    path = re.sub(r"^(src|lib)/", "", gold)
    if path in text:
        return True
    if path.endswith("/__init__.py"):
        return False
    mod = path[:-3].replace("/", ".")
    first = f"[{mod[0].lower()}{mod[0].upper()}]"      # "Django.db.x" names the module; "flask.Config" is a class
    return re.search(r"(?<![\w.])" + first + re.escape(mod[1:]) + r"(?!\w)", text) is not None


def classify(text, gold):
    locs = [m for rx in LOCATION for m in rx.findall(text)]
    if any(in_gold(x, gold) for x in locs):
        return "traceback_reaches_fix"
    if locs or "Traceback (most recent call last)" in text:
        return "traceback_elsewhere"
    return "names_the_file" if names_file(text, gold) else "symptom_only"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--parquet", help="path to the SWE-bench Lite test parquet file (optional)")
    args = ap.parse_args()

    issues = load_issues(args.parquet)
    c0, c3 = runs("C0_none")[0], runs("C3_bm25_paths")[0]
    rows = []
    for i in TASKS:
        gold = c0[i]["gold_files"][0]          # every Lite fix changes one file
        rows.append({"instance_id": i, "type": classify(issues[i], gold), "gold": gold,
                     "c0_hit1": hit(c0[i]), "c3_hit1": hit(c3[i])})
    with open(ISSUE_TYPES_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {ISSUE_TYPES_CSV.relative_to(ROOT)}")

    for t, label in TYPES.items():
        ids = [r["instance_id"] for r in rows if r["type"] == t]
        a = {i: c0[i]["metrics"]["hit@1"] for i in ids}
        b = {i: c3[i]["metrics"]["hit@1"] for i in ids}
        up = sum(b[i] and not a[i] for i in ids)
        down = sum(a[i] and not b[i] for i in ids)
        print(f"{label:26s} n={len(ids):2d}  issue only={sum(a.values()):2d}  BM25 paths={sum(b.values()):2d}  "
              f"(+{up}/-{down})")


if __name__ == "__main__":
    main()
