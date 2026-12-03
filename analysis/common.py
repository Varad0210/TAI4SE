"""Shared paths, loaders and tests for the report analysis.

Every path is relative to the repository root, so the scripts work from any clone.
All numbers come from the result files that are committed in git; no model or GPU is needed.
"""
import csv
import json
from math import comb
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PURE = ROOT / "results" / "pure_compress_qwen2.5_coder_3b_instruct"   # one model call, no agent (Sec. 8-10, 11)
SWE = ROOT / "results" / "swe_qwen2.5_coder_3b_instruct"              # SWE-agent (Sec. 11)
OH = ROOT / "fl-oh_qwen2.5_coder_3b" / "results"                      # OpenHands (Sec. 11)
FIGURES = HERE / "figures"
ISSUE_TYPES_CSV = HERE / "issue_types.csv"                                 # made by issue_types.py

TASKS = [line.strip() for line in open(ROOT / "50-tasks.txt") if line.strip() and not line.startswith("#")]

# The views of RQ1-RQ3, in the order of Table 1. "raw" is the raw-source run (C10, 3 random file orders).
RAW = "raw"
VIEWS = {
    "C0_none": "Issue only (no repository)",
    RAW: "No compression (raw source)",
    "C1_file_paths": "All file paths",
    "C2_file_signatures": "All file paths + func signatures",
    "C3_bm25_paths": "BM25: file paths",
    "C4_bm25_signatures": "BM25: file paths + func signatures",
}
RAW_SEEDS = (0, 1, 2)

# Issue types of Table 2, in the order of the report.
TYPES = {
    "symptom_only": "Symptom only",
    "traceback_reaches_fix": "Traceback reaches the fix",
    "names_the_file": "Names the file",
    "traceback_elsewhere": "Traceback elsewhere",
}


def _cell(folder):
    """All records of one cell folder, as {instance_id: record}. Checks that all 50 tasks are present."""
    recs = {}
    for f in sorted(Path(folder).glob("*.json")):
        r = json.load(open(f))
        recs[r["instance_id"]] = r
    assert sorted(recs) == sorted(TASKS), f"{folder}: {len(recs)} records, expected the 50 tasks"
    return recs


def runs(cond, level="main-10k"):
    """The runs of one view, as a list of {instance_id: record}.

    The raw-source view has 3 runs (one per random file order); every other view has 1 greedy run.
    """
    if cond == RAW:
        return [_cell(PURE / "raw-95pct" / "C10_raw_source" / f"seed{s}") for s in RAW_SEEDS]
    return [_cell(PURE / level / cond)]


def hit(rec):
    return rec["metrics"]["hit@1"]


def gold_shown(rec):
    """True if the gold file is in the view.

    Raw source: the file is read completely or in part ("gold_in_prompt" is not "no").
    Compressed views: the gold path is in the tool output ("gold_in_context").
    """
    ctx = rec["context"]
    if "gold_in_prompt" in ctx:
        return ctx["gold_in_prompt"] != "no"
    return bool(ctx.get("gold_in_context"))


def mcnemar(a, b):
    """Exact two-sided McNemar test, paired by task. a, b: {instance_id: hit@1}. Returns (b wins, a wins, p)."""
    up = sum(1 for i in TASKS if b[i] and not a[i])
    down = sum(1 for i in TASKS if a[i] and not b[i])
    n = up + down
    p = 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, k) for k in range(min(up, down) + 1)) / 2 ** n)
    return up, down, p


def hits(run):
    """{instance_id: hit@1} for one run."""
    return {i: hit(r) for i, r in run.items()}


def issue_types():
    """{instance_id: type} from issue_types.csv (made by issue_types.py)."""
    return {r["instance_id"]: r["type"] for r in csv.DictReader(open(ISSUE_TYPES_CSV))}


def read_csv(path):
    return list(csv.DictReader(open(path)))


__all__ = ["HERE", "ROOT", "PURE", "SWE", "OH", "FIGURES", "TASKS", "RAW", "VIEWS", "RAW_SEEDS", "TYPES",
           "runs", "hit", "hits", "gold_shown", "mcnemar", "issue_types", "read_csv", "mean", "median"]
