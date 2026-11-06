#!/usr/bin/env python3
"""
Convert `swebench-infer` output into the shared Record schema so SWE-bench
and AIFaultBench land in one table.

    python3 collect_swebench.py --eval-dir <path to swebench eval_outputs> \\
                                --model openai/qwen-fl

The OpenHands benchmarks repo has been reshaping its output layout during
the V0 -> V1 migration, so this scans for records rather than assuming a
fixed path. If it finds nothing, run it with --debug to see what it looked at.

Two things to know:

1. The agent writes fault_report.json into the container workspace, which
   means it lands in the agent's patch as a new file. We pull the report
   OUT of the patch and score it separately, then exclude it from the
   implicit predictions. That is why you get both modes from one run.

2. This does not run the official SWE-bench test harness. Do that separately
   (`swebench-eval` or the upstream harness) and pass the resulting
   report JSON with --swebench-report to fill in tests_pass.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict
from pathlib import Path

from common import REPORT_FILENAME, Record

OUT = Path("work/results")


def iter_json_objects(eval_dir: Path, debug: bool = False):
    """Yield every dict that looks like a per-instance result."""
    seen = 0
    for path in sorted(eval_dir.rglob("*")):
        if path.suffix not in (".json", ".jsonl") or not path.is_file():
            continue
        seen += 1
        try:
            if path.suffix == ".jsonl":
                for line in path.read_text().splitlines():
                    line = line.strip()
                    if line:
                        yield path, json.loads(line)
            else:
                data = json.loads(path.read_text())
                if isinstance(data, list):
                    for d in data:
                        yield path, d
                else:
                    yield path, data
        except (json.JSONDecodeError, UnicodeDecodeError):
            if debug:
                print(f"  (unparsable: {path})")
    if debug:
        print(f"  scanned {seen} json/jsonl files under {eval_dir}")


def pick(d: dict, *names, default=None):
    """Field names have churned across versions; try several."""
    for n in names:
        if n in d and d[n] not in (None, ""):
            return d[n]
    return default


def split_report_from_patch(patch: str) -> tuple[str, str | None]:
    """Extract fault_report.json content out of the agent's diff.

    The report is a new file in the patch, so its content appears as '+'
    lines in a hunk whose target path ends in fault_report.json.
    """
    if not patch or REPORT_FILENAME not in patch:
        return patch, None

    kept: list[str] = []
    report: list[str] = []
    in_report = False

    for line in patch.splitlines():
        if line.startswith("diff --git ") or line.startswith("--- "):
            in_report = REPORT_FILENAME in line
        if line.startswith("+++ "):
            in_report = REPORT_FILENAME in line
        if in_report:
            if line.startswith("+") and not line.startswith("+++"):
                report.append(line[1:])
        else:
            kept.append(line)

    return "\n".join(kept), ("\n".join(report) if report else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval-dir", required=True,
                    help="output directory produced by swebench-infer")
    ap.add_argument("--model", required=True)
    ap.add_argument("--swebench-report",
                    help="official swebench eval report json, to fill tests_pass")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()

    eval_dir = Path(args.eval_dir)
    if not eval_dir.exists():
        raise SystemExit(f"{eval_dir} does not exist")

    resolved: set[str] = set()
    if args.swebench_report:
        rep = json.loads(Path(args.swebench_report).read_text())
        for key in ("resolved_ids", "resolved", "completed_ids"):
            if isinstance(rep.get(key), list):
                resolved |= set(rep[key])

    OUT.mkdir(parents=True, exist_ok=True)
    n = 0

    for src, d in iter_json_objects(eval_dir, args.debug):
        if not isinstance(d, dict):
            continue
        iid = pick(d, "instance_id", "instance", "id")
        if not iid:
            continue
        patch = pick(d, "model_patch", "patch", "git_patch", "prediction", default="")
        if not isinstance(patch, str):
            continue

        clean_patch, report = split_report_from_patch(patch)

        rec = Record(
            instance_id=iid,
            benchmark="swebench",
            model=args.model,
            diff_raw=clean_patch,
            report_raw=report,
            tests_pass=(iid in resolved) if args.swebench_report else None,
        )

        # trajectory fields, wherever this version of the harness put them
        meta = pick(d, "metadata", "metrics", "stats", default={}) or {}
        merged = {**d, **(meta if isinstance(meta, dict) else {})}
        rec.n_turns = int(pick(merged, "n_turns", "iterations", "num_iterations", default=0) or 0)
        rec.n_tool_calls = int(pick(merged, "tool_calls", "n_tool_calls", default=0) or 0)
        rec.wall_clock_s = float(pick(merged, "duration", "wall_clock_s", "elapsed", default=0) or 0)
        rec.terminated_reason = str(pick(merged, "execution_status", "agent_status",
                                         "finish_reason", "end", default="unknown"))

        usage = pick(merged, "token_usage", "accumulated_token_usage", default={}) or {}
        if isinstance(usage, dict):
            rec.tokens_in = int(usage.get("prompt_tokens", 0) or 0)
            rec.tokens_out = int(usage.get("completion_tokens", 0) or 0)

        p = OUT / f"swebench_{iid}.json"
        p.write_text(json.dumps(asdict(rec), indent=2, default=str))
        print(f"  {iid}: patch {len(clean_patch)}c, report "
              f"{'found' if report else 'MISSING'}  <- {src.name}")
        n += 1

    print(f"\nwrote {n} record(s) to {OUT}")
    if n == 0:
        print("Nothing found. Re-run with --debug, and check that swebench-infer "
              "actually produced output (it writes per-instance logs under logs/ "
              "even when inference fails).")


if __name__ == "__main__":
    main()
