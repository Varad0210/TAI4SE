"""Collect all run records into all.jsonl, summary.csv, and a per-cell table.

Usage:
    python fl/summarize.py
"""

import csv
import json
import statistics
import sys
from collections import defaultdict

from common import KS, RESULTS_DIR

FIELDS = (["cell", "tool", "history", "instance_id", "exit_status", "target"]
          + [f"hit@{k}" for k in KS] + ["rr", "gold_opened", "overlap_tool_top10", "repo_modified",
                                        "gold_in_context", "over_budget", "context_tokens",
                                        "steps", "model_calls", "n_tool_calls", "format_errors", "total_tokens",
                                        "env_setup_s", "tool_s", "agent_s", "total_s"])


def flat(cell: str, r: dict) -> dict:
    m, c, x = r["metrics"], r["cost"], r["context"]
    row = {"cell": cell, "tool": r["condition"]["tool"], "history": r["condition"]["history"],
           "instance_id": r["instance_id"], "exit_status": r["exit_status"], "target": int(r["target"]),
           "rr": m["rr"], "gold_opened": int(m["gold_opened"]), "overlap_tool_top10": m["overlap_tool_top10"],
           "repo_modified": m["repo_modified"], "gold_in_context": x["gold_in_context"],
           "over_budget": x["over_budget"], "context_tokens": x["token_count"],
           "steps": c["steps"], "model_calls": c["model_calls"], "n_tool_calls": sum(c["tool_calls"].values()),
           "format_errors": c["format_errors"], "total_tokens": c["total_tokens"],
           "env_setup_s": c["env_setup_s"], "tool_s": c["tool_s"], "agent_s": c["agent_s"], "total_s": c["total_s"]}
    row.update({f"hit@{k}": m[f"hit@{k}"] for k in KS})
    return row


def main() -> int:
    rows, n_jsonl = [], 0
    with open(RESULTS_DIR / "all.jsonl", "w") as out:
        for cell_dir in sorted(p for p in RESULTS_DIR.iterdir() if p.is_dir() and p.name not in ("logs", "pilot")):
            for f in sorted(cell_dir.glob("*.json")):
                r = json.loads(f.read_text())
                out.write(json.dumps(r) + "\n")
                n_jsonl += 1
                rows.append(flat(cell_dir.name, r))
    with open(RESULTS_DIR / "summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    by_cell = defaultdict(list)
    for r in rows:
        by_cell[r["cell"]].append(r)
    head = ["cell", "n"] + [f"hit@{k}" for k in KS] + ["MRR", "submitted", "steps", "tokens", "agent_s"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for cell, rs in sorted(by_cell.items()):
        med = lambda key: statistics.median(r[key] for r in rs)  # noqa: E731
        vals = [cell, len(rs)] + [f"{statistics.mean(r[f'hit@{k}'] for r in rs):.2f}" for k in KS]
        vals += [f"{statistics.mean(r['rr'] for r in rs):.3f}",
                 f"{sum(r['exit_status'] == 'submitted' for r in rs)}/{len(rs)}",
                 f"{med('steps'):.0f}", f"{med('total_tokens'):.0f}", f"{med('agent_s'):.0f}"]
        lines.append("| " + " | ".join(map(str, vals)) + " |")
    table = "\n".join(lines)
    (RESULTS_DIR / "summary.md").write_text("Medians for steps, tokens, agent_s.\n\n" + table + "\n")
    print(table)
    print(f"\n{n_jsonl} records -> {RESULTS_DIR}/all.jsonl, summary.csv, summary.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
