"""Write summary.csv (one row per run) and summary.md (one row per condition) for each budget level.

Usage:
    python summarize_pure.py [--levels main-10k extra-20k]
"""

import argparse
import csv
import json
import statistics
from collections import Counter

from pure_config import BUDGETS, KS, RESULTS_ROOT

FIELDS = (["level", "tool", "instance_id", "exit_status"] + [f"hit@{k}" for k in KS]
          + ["rr", "n_submitted", "valid_path_rate", "top1_valid", "top1_in_context", "format_ok",
             "gold_in_context", "gold_rank_in_context", "context_tokens", "over_budget",
             "prompt_tokens", "completion_tokens", "total_tokens", "tool_s", "latency_s", "total_s"])


def flat(r: dict) -> dict:
    m, c, x = r["metrics"], r["cost"], r["context"]
    row = {"level": r["condition"]["level"], "tool": r["condition"]["tool"], "instance_id": r["instance_id"],
           "exit_status": r["exit_status"], "context_tokens": x["token_count"], "over_budget": x["over_budget"],
           "gold_in_context": x["gold_in_context"], "gold_rank_in_context": x["gold_rank_in_context"]}
    row.update({k: m[k] for k in [f"hit@{k}" for k in KS] + ["rr", "n_submitted", "valid_path_rate",
                                                             "top1_valid", "top1_in_context", "format_ok"]})
    row.update({k: c[k] for k in ("prompt_tokens", "completion_tokens", "total_tokens", "tool_s",
                                  "latency_s", "total_s")})
    return row


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", nargs="*", default=list(BUDGETS))
    a = ap.parse_args()
    for level in a.levels:
        d = RESULTS_ROOT / level
        cells = sorted(p for p in d.glob("C*_*") if p.is_dir())
        if not cells:
            continue
        rows, lines = [], []
        for cell in cells:
            rs = [json.loads(f.read_text()) for f in sorted(cell.glob("*.json"))]
            rows += [flat(r) for r in rs]
            ex = Counter(r["exit_status"] for r in rs)
            gin = [r["context"]["gold_in_context"] for r in rs if r["context"]["gold_in_context"] is not None]
            vp = [r["metrics"]["valid_path_rate"] for r in rs if r["metrics"]["valid_path_rate"] is not None]
            lines.append(f"| {cell.name} | {len(rs)} | {sum(r['metrics']['hit@1'] for r in rs)} | "
                         + " | ".join(f"{statistics.mean(r['metrics'][f'hit@{k}'] for r in rs):.2f}" for k in KS)
                         + f" | {ex['submitted']} | {ex['format_error']} | {ex['context_overflow']} | "
                         + (f"{sum(gin)}" if gin else "–") + " | "
                         + (f"{statistics.mean(vp):.2f}" if vp else "–") + " | "
                         + f"{statistics.median(r['cost']['prompt_tokens'] for r in rs):.0f} | "
                         + f"{statistics.median(r['cost']['completion_tokens'] for r in rs):.0f} | "
                         + f"{statistics.median(r['cost']['latency_s'] for r in rs):.1f} |")
        with open(d / "summary.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
        head = ("| cell | n | hit@1 (count) | " + " | ".join(f"hit@{k}" for k in KS)
                + " | submitted | format_error | context_overflow | gold in context | valid path rate "
                  "| prompt tokens | output tokens | latency s |")
        (d / "summary.md").write_text(f"# {level}\n\nMedians for tokens and latency.\n\n{head}\n"
                                      + "|" + "---|" * (head.count("|") - 1) + "\n" + "\n".join(lines) + "\n")
        print(f"{level}: {len(rows)} runs -> {d}/summary.csv, summary.md")
        print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
