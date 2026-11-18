"""Write summary.csv (one row per run) and summary.md for each budget level.

summary.md has three tables:
    1. Model runs: one row per condition. C7 has one row per seed, the mean of the seeds,
       and C6 on the same tasks (C7 runs only where C6 shows the gold file).
    2. Compression step: input and output of each tool (from compression/<level>/compression.csv).
    3. Pruning (C8, C9): input tokens, output tokens, nominal and actual ratio, LLMLingua-2 rate.

Usage:
    python summarize_pure.py [--levels main-10k extra-20k]
"""

import argparse
import csv
import json
import statistics
from collections import Counter

from pure_config import (BUDGETS, C7_SEEDS, COMPRESSION_ROOT, CONDITIONS, KS, PRUNE_FACTOR, RANKING,
                         RESULTS_ROOT, cell_dir, variants)

FIELDS = (["level", "tool", "seed", "instance_id", "exit_status"] + [f"hit@{k}" for k in KS]
          + ["rr", "n_submitted", "valid_path_rate", "top1_valid", "top1_in_context", "format_ok",
             "gold_in_context", "gold_rank_in_context", "context_tokens", "over_budget",
             "prompt_tokens", "completion_tokens", "total_tokens", "tool_s", "latency_s", "total_s"])
HITS = [f"hit@{k}" for k in KS]


def flat(r: dict) -> dict:
    m, c, x = r["metrics"], r["cost"], r["context"]
    row = {"level": r["condition"]["level"], "tool": r["condition"]["tool"],
           "seed": r["condition"].get("seed"), "instance_id": r["instance_id"],
           "exit_status": r["exit_status"], "context_tokens": x["token_count"], "over_budget": x["over_budget"],
           "gold_in_context": x["gold_in_context"], "gold_rank_in_context": x["gold_rank_in_context"]}
    row.update({k: m[k] for k in HITS + ["rr", "n_submitted", "valid_path_rate", "top1_valid",
                                         "top1_in_context", "format_ok"]})
    row.update({k: c[k] for k in ("prompt_tokens", "completion_tokens", "total_tokens", "tool_s",
                                  "latency_s", "total_s")})
    return row


def load(d) -> list:
    return [json.loads(f.read_text()) for f in sorted(d.glob("*.json"))] if d.is_dir() else []


def run_row(name: str, rs: list) -> str:
    ex = Counter(r["exit_status"] for r in rs)
    gin = [r["context"]["gold_in_context"] for r in rs if r["context"]["gold_in_context"] is not None]
    vp = [r["metrics"]["valid_path_rate"] for r in rs if r["metrics"]["valid_path_rate"] is not None]
    return (f"| {name} | {len(rs)} | {sum(r['metrics']['hit@1'] for r in rs)} | "
            + " | ".join(f"{statistics.mean(r['metrics'][h] for r in rs):.2f}" for h in HITS)
            + f" | {ex['submitted']} | {ex['format_error']} | {ex['context_overflow']} | "
            + (f"{sum(gin)}" if gin else "–") + " | "
            + (f"{statistics.mean(vp):.2f}" if vp else "–") + " | "
            + f"{statistics.median(r['cost']['prompt_tokens'] for r in rs):.0f} | "
            + f"{statistics.median(r['cost']['completion_tokens'] for r in rs):.0f} | "
            + f"{statistics.median(r['cost']['latency_s'] for r in rs):.1f} |")


def mean_row(name: str, per_seed: list) -> str:
    """Mean over seeds of each seed's value. Each seed has the same tasks."""
    n = len(per_seed[0])
    hit1 = statistics.mean(sum(r["metrics"]["hit@1"] for r in rs) for rs in per_seed)
    sd = statistics.stdev([sum(r["metrics"]["hit@1"] for r in rs) for rs in per_seed]) if len(per_seed) > 1 else 0
    hk = [statistics.mean(statistics.mean(r["metrics"][h] for r in rs) for rs in per_seed) for h in HITS]
    sub = statistics.mean(sum(r["exit_status"] == "submitted" for r in rs) for rs in per_seed)
    gin = statistics.mean(sum(bool(r["context"]["gold_in_context"]) for r in rs) for rs in per_seed)
    vp = statistics.mean(statistics.mean(r["metrics"]["valid_path_rate"] for r in rs
                                         if r["metrics"]["valid_path_rate"] is not None) for rs in per_seed)
    return (f"| **{name}** | {n} | **{hit1:.1f}** (sd {sd:.1f}) | " + " | ".join(f"{v:.2f}" for v in hk)
            + f" | {sub:.1f} | – | – | {gin:.1f} | {vp:.2f} | – | – | – |")


def med(values, fmt="{:.0f}"):
    v = [x for x in values if x not in (None, "")]
    return fmt.format(statistics.median(v)) if v else "–"


def span(values, fmt="{:.2f}"):
    v = [x for x in values if x not in (None, "")]
    return f"{fmt.format(min(v))}–{fmt.format(max(v))}" if v else "–"


def read_compression(level: str) -> list:
    f = COMPRESSION_ROOT / level / "compression.csv"
    if not f.exists():
        return []
    rows = list(csv.DictReader(open(f)))
    for r in rows:
        for k, v in r.items():
            if v in ("True", "False"):
                r[k] = v == "True"
            elif v == "":
                r[k] = None
            else:
                try:
                    r[k] = float(v) if "." in v else int(v)
                except ValueError:
                    pass
    return rows


def compression_tables(level: str) -> str:
    rows = read_compression(level)
    if not rows:
        return "\n(No compression.csv for this level. Run build_compression.py --stages export.)\n"
    out = ["## Compression step (input and output of the tool)", "",
           "View tokens = the view before the budget cut (top k with no budget; all files for C1/C2; "
           f"the {PRUNE_FACTOR}× input view for C8/C9). Ratio = view tokens / output tokens. "
           "Medians, except the counts. C7 counts are summed over its seeds.", "",
           "| cond | ranking | n | view tokens | output tokens | ratio | files kept | gold in candidates "
           "| gold in output | lost: ranking | lost: input budget | lost: budget | lost: pruning | tool s |",
           "|" + "---|" * 14]
    for cond in CONDITIONS:
        rs = [r for r in rows if r["cond"] == cond]
        if not rs:
            continue
        lost = Counter(r["gold_lost_at"] for r in rs)
        gc = [r["gold_in_candidates"] for r in rs if r["gold_in_candidates"] is not None]
        gi = [r["gold_in_context"] for r in rs if r["gold_in_context"] is not None]
        out.append(f"| {cond}_{CONDITIONS[cond][0]} | {RANKING[cond]} | {len(rs)} | "
                   f"{med(r['view_tokens'] for r in rs)} | {med(r['output_tokens'] for r in rs)} | "
                   f"{med((r['ratio_view'] for r in rs), '{:.1f}')} | {med(r['files_kept'] for r in rs)} | "
                   f"{sum(gc) if gc else '–'} | {sum(gi) if gi else '–'} | {lost['ranking']} | "
                   f"{lost['input_budget']} | {lost['budget']} | {lost['pruning']} | "
                   f"{med((r['tool_s'] for r in rs), '{:.1f}')} |")
    budget = BUDGETS[level]
    out += ["", f"## Pruning (C8, C9): LLMLingua-2 prunes a {PRUNE_FACTOR}× view to the budget", "",
            f"Nominal ratio {PRUNE_FACTOR}× = {PRUNE_FACTOR * budget:,} input tokens → {budget:,} output tokens. "
            "The actual ratio is lower when the repository view is smaller than the input budget. "
            "An input that fits the budget is not pruned (ratio 1).", "",
            "| cond | n | pruned | input tokens (median) | input tokens (range) | output tokens (median) "
            "| actual ratio (median) | actual ratio (range) | LLMLingua-2 rate (median) | attempts (median) "
            "| gold in input | gold in output |", "|" + "---|" * 12]
    for cond in ("C8", "C9"):
        rs = [r for r in rows if r["cond"] == cond]
        if not rs:
            continue
        pruned = [r for r in rs if (r["prune_input_tokens"] or 0) > budget]
        out.append(f"| {cond}_{CONDITIONS[cond][0]} | {len(rs)} | {len(pruned)} | "
                   f"{med(r['prune_input_tokens'] for r in rs)} | {span((r['prune_input_tokens'] for r in rs), '{:.0f}')} | "
                   f"{med(r['output_tokens'] for r in rs)} | {med((r['prune_ratio'] for r in rs), '{:.2f}')} | "
                   f"{span(r['prune_ratio'] for r in rs)} | {med((r['prune_rate'] for r in pruned), '{:.3f}')} | "
                   f"{med(r['prune_attempts'] for r in pruned)} | "
                   f"{sum(bool(r['gold_in_input']) for r in rs)} | "
                   f"{sum(bool(r['gold_in_context']) for r in rs)} |")
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", nargs="*", default=list(BUDGETS))
    a = ap.parse_args()
    for level in a.levels:
        d = RESULTS_ROOT / level
        rows, lines = [], []
        for cond in CONDITIONS:
            name = f"{cond}_{CONDITIONS[cond][0]}"
            if cond != "C7":
                rs = load(cell_dir(level, cond))
                if rs:
                    rows += [flat(r) for r in rs]
                    lines.append(run_row(name, rs))
                continue
            per_seed = [load(cell_dir(level, cond, s)) for s in variants(cond)]
            if not any(per_seed):
                continue
            for s, rs in zip(C7_SEEDS, per_seed):
                rows += [flat(r) for r in rs]
                lines.append(run_row(f"{name} seed{s}", rs))
            if all(per_seed):
                ids = {r["instance_id"] for r in per_seed[0]}
                lines.append(mean_row(f"{name} mean of {len(per_seed)} seeds", per_seed))
                c6 = [r for r in load(cell_dir(level, "C6")) if r["instance_id"] in ids]
                if c6:
                    lines.append(run_row(f"C6_{CONDITIONS['C6'][0]} on the same {len(ids)} tasks", c6))
        if not rows:
            continue
        with open(d / "summary.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
        head = ("| cell | n | hit@1 (count) | " + " | ".join(HITS)
                + " | submitted | format_error | context_overflow | gold in context | valid path rate "
                  "| prompt tokens | output tokens | latency s |")
        note = ("C7 (random rows + gold-file rows, the C6 counts of each task) runs only on the tasks where "
                "C6 shows the gold file at this level, with one run per seed. Its mean row is the mean over the "
                "seeds; compare it with the C6 row on the same tasks, not with the C6 row on all 50 tasks.")
        (d / "summary.md").write_text(
            f"# {level}\n\n## Model runs\n\nMedians for tokens and latency. {note}\n\n{head}\n"
            + "|" + "---|" * (head.count("|") - 1) + "\n" + "\n".join(lines) + "\n\n" + compression_tables(level))
        print(f"{level}: {len(rows)} runs -> {d}/summary.csv, summary.md")
        print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
