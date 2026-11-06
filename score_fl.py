#!/usr/bin/env python3
"""
Score every run and print the table you take to the meeting.

    python3 score_fl.py

Reads  work/results/*.json  (Records)
       work/swebench/gold.json, work/aifaultbench/gold.json  (labels)
Writes work/results/summary.json and work/results/summary.md

The headline is not a pass rate. At n=4 a pass rate is noise. The headline
is the DECOMPOSITION: of the runs that failed, how many never found the
right file, versus found it and reported something else, versus localised
correctly and still could not fix it. That is what tells the group whether
small models fail at finding or at fixing.
"""

from __future__ import annotations

import json
from pathlib import Path

from common import (
    Location,
    load_records,
    predictions_from_diff,
    predictions_from_report,
    score,
)

RESULTS = Path("work/results")
GOLD = {
    "swebench": Path("work/swebench/gold.json"),
    "aifaultbench": Path("work/aifaultbench/gold.json"),
}


def load_gold() -> dict[tuple[str, str], list[Location]]:
    out: dict[tuple[str, str], list[Location]] = {}
    for bench, path in GOLD.items():
        if not path.exists():
            continue
        for iid, g in json.loads(path.read_text()).items():
            out[(bench, iid)] = [
                Location(l["file"], l["start_line"], l["end_line"], l.get("function"))
                for l in g.get("gold_locations", [])
            ]
    return out


def classify(rec, expl: dict, impl: dict) -> str:
    """The decomposition that actually answers the research question."""
    found = expl.get("file_acc@5") or impl.get("file_acc@5")
    if rec.tests_pass:
        return "fixed"
    if found and rec.gold_file_ever_opened:
        return "localised, not fixed"
    if found:
        return "localised, not fixed"
    if rec.gold_file_ever_opened:
        return "visited gold file but did not identify it"
    if rec.terminated_reason in ("error", "interrupted") or rec.error:
        return "harness/agent error"
    return "never located"


def main():
    gold = load_gold()
    if not gold:
        raise SystemExit("no gold labels found; run the prep scripts first")

    records = load_records(RESULTS)
    records = [r for r in records if r.instance_id]
    if not records:
        raise SystemExit(f"no records in {RESULTS}")

    rows = []
    for rec in sorted(records, key=lambda r: (r.benchmark, r.instance_id)):
        key = (rec.benchmark, rec.instance_id)
        g = gold.get(key)
        if g is None:
            print(f"  ! no gold for {key}, skipping")
            continue

        # No repo-prefix guessing: score() matches paths by segment-suffix,
        # which handles repo-relative, workspace-absolute and nested layouts
        # without needing to know which one we are looking at.
        pred_expl, err = predictions_from_report(rec.report_raw)
        pred_impl = predictions_from_diff(rec.diff_raw)

        rec.report_parse_error = err
        rec.explicit = score(g, pred_expl)
        rec.implicit = score(g, pred_impl)
        rec.explicit["parse_error"] = err

        rows.append((rec, classify(rec, rec.explicit, rec.implicit)))
        (RESULTS / f"{rec.benchmark}_{rec.instance_id}.json").write_text(rec.to_json())

    # ------------------------------------------------------------ report
    lines: list[str] = []

    def out(s=""):
        print(s)
        lines.append(s)

    out("# Fault localization: smoke run\n")
    out(f"{len(rows)} instance(s). At this n these are observations, not rates.\n")

    out("## Per instance\n")
    hdr = ("| instance | bench | term | file@1 expl | file@1 impl | line@5 impl "
           "| gold file seen | turn | fixed |")
    out(hdr)
    out("|" + "---|" * 9)
    for rec, _ in rows:
        e, i = rec.explicit, rec.implicit
        out(f"| {rec.instance_id} | {rec.benchmark} | {rec.terminated_reason} "
            f"| {_b(e.get('file_acc@1'))} | {_b(i.get('file_acc@1'))} "
            f"| {_b(i.get('line_acc@5'))} | {_b(rec.gold_file_ever_opened)} "
            f"| {rec.turn_gold_file_first_opened if rec.turn_gold_file_first_opened is not None else '-'} "
            f"| {_b(rec.tests_pass)} |")

    out("\n## Explicit vs implicit\n")
    out("How often the agent could emit a valid report at all, versus how often")
    out("its edits landed in the right place regardless.\n")
    n_parse_fail = sum(1 for r, _ in rows if r.report_parse_error)
    out(f"- report unusable: {n_parse_fail}/{len(rows)}")
    for r, _ in rows:
        if r.report_parse_error:
            out(f"    - {r.instance_id}: {r.report_parse_error}")
    out(f"- explicit file_acc@1: {_frac(rows, lambda r: r.explicit.get('file_acc@1'))}")
    out(f"- implicit file_acc@1: {_frac(rows, lambda r: r.implicit.get('file_acc@1'))}")
    out(f"- implicit line_acc@5: {_frac(rows, lambda r: r.implicit.get('line_acc@5'))}")

    out("\n## Failure decomposition\n")
    buckets: dict[str, list[str]] = {}
    for rec, label in rows:
        buckets.setdefault(label, []).append(rec.instance_id)
    for label, ids in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
        out(f"- **{label}**: {len(ids)}  ({', '.join(ids)})")

    out("\n## Cost\n")
    for rec, _ in rows:
        out(f"- {rec.instance_id}: {rec.wall_clock_s/60:.1f} min, "
            f"{rec.n_turns} turns, {rec.n_tool_calls} tool calls, "
            f"{rec.tokens_in + rec.tokens_out} tokens")
    total_min = sum(r.wall_clock_s for r, _ in rows) / 60
    out(f"\nTotal {total_min:.0f} min. A 50-instance run at this rate would take "
        f"{total_min / max(len(rows), 1) * 50 / 60:.1f} hours single-threaded.")

    out("\n## Caveats to state out loud\n")
    out("- Ground truth is the gold patch location. A different valid fix site "
        "scores as a miss, so line-level numbers are a lower bound.")
    out("- n is too small for rates. These are traces, not statistics.")
    out("- Test-file edits are excluded from implicit predictions on both sides.")

    (RESULTS / "summary.md").write_text("\n".join(lines))
    (RESULTS / "summary.json").write_text(json.dumps(
        [{"instance_id": r.instance_id, "benchmark": r.benchmark, "label": lbl,
          "explicit": r.explicit, "implicit": r.implicit,
          "tests_pass": r.tests_pass, "wall_clock_s": r.wall_clock_s}
         for r, lbl in rows], indent=2))
    print(f"\nwrote {RESULTS/'summary.md'} and {RESULTS/'summary.json'}")


def _b(v):
    return {True: "yes", False: "no", None: "-"}.get(v, str(v))


def _frac(rows, fn):
    hits = sum(1 for r, _ in rows if fn(r))
    return f"{hits}/{len(rows)}"


if __name__ == "__main__":
    main()
