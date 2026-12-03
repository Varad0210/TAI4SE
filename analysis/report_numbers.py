"""Recompute the numbers of the final report from the committed result files.

Each block prints one table or paragraph of the report, with the report's value in [brackets] where it helps.
It needs only the Python standard library and the files in git: no model, no GPU, no network.
Sec. 12 (idea labels, Figures 5-11) is made by idea_labels.py.

Usage:  python analysis/report_numbers.py
"""
from statistics import mean, median

from common import (OH, PURE, RAW, SWE, TASKS, TYPES, VIEWS, gold_shown, hit, hits, issue_types, mcnemar,
                    read_csv, runs)


def header(title):
    print(f"\n{'=' * 100}\n{title}\n{'=' * 100}")


def fmt(x):
    """An integer as 16, a mean of 3 runs as 14.3."""
    return f"{x:.0f}" if float(x).is_integer() else f"{x:.1f}"


def rng(values, scale=1, unit=""):
    lo, hi = min(values) / scale, max(values) / scale
    return f"{lo:.0f}{unit}" if round(lo) == round(hi) else f"{lo:.0f}{unit}-{hi:.0f}{unit}"


# ------------------------------------------------------------------------------------------------ Table 1
def table1():
    header("Sec. 8, Table 1: correct answers (hit@1) of 50, gold file in view, view and prompt tokens")
    comp = {r["cond"]: [] for r in read_csv(PURE / "compression" / "main-10k" / "compression.csv")}
    for r in read_csv(PURE / "compression" / "main-10k" / "compression.csv"):
        comp[r["cond"]].append(int(r["output_tokens"]))          # view tokens after the cut, o200k_base
    print(f"{'View':38s} {'Correct':>8s} {'Gold in view':>13s} {'View tokens (median)':>21s} "
          f"{'Prompt tokens (mean)':>21s}")
    for cond, label in VIEWS.items():
        rs = runs(cond)
        correct = mean(sum(hit(r) for r in run.values()) for run in rs)
        shown = "-" if cond == "C0_none" else fmt(mean(sum(gold_shown(r) for r in run.values()) for run in rs))
        view = "-" if cond in ("C0_none", RAW) else f"{int(median(comp[cond.split('_')[0]]) + 0.5):,}"  # half up
        prompt = mean(r["cost"]["prompt_tokens"] for run in rs for r in run.values()) / 1000
        print(f"{label:38s} {fmt(correct):>8s} {shown:>13s} {view:>21s} {prompt:>20.1f}K")
    raw = runs(RAW)
    print(f"Raw source, per file order: {[sum(hit(r) for r in run.values()) for run in raw]}   [14, 12, 17]")


# ------------------------------------------------------------------------------------------------ Sec. 8
def rq1_text():
    header("Sec. 8, Results and RA1: repository size, raw-source window, paired McNemar tests")
    rows = read_csv(PURE / "compression" / "main-10k" / "compression.csv")
    src = median(int(r["source_tokens"]) for r in rows if r["cond"] == "C0")
    raw = runs(RAW)
    recs = [r for run in raw for r in run.values()]
    # As in raw-95pct/summary.md: the median over the 50 tasks for each file order, then the mean of the 3 orders.
    files_read = mean(median(len(r["context"]["files_read"]) for r in run.values()) for run in raw)
    share = mean(median(r["context"]["share_of_repo_read"] for r in run.values()) for run in raw)
    files_total = median(r["context"]["files_total"] for r in raw[0].values())
    print(f"Median repository: {src / 1e6:.1f}M source tokens [about 1.1M]")
    print(f"Raw source: the prompt holds {files_read:.1f} of the median {files_total:.1f} files ({share:.2%} of the "
          f"repository) [about 14 of 780, 2.7%]")
    print(f"Raw source: gold file in the prompt in {sum(gold_shown(r) for r in recs)} of {len(recs)} runs [5 of 150]")

    c0, c3 = hits(runs("C0_none")[0]), hits(runs("C3_bm25_paths")[0])
    for s, run in enumerate(raw):
        up, down, p = mcnemar(c0, hits(run))
        print(f"Raw source order {s} vs. issue only: +{up}/-{down}, p = {p:.3f}   [p >= 0.39]")
    for s, run in enumerate(raw):
        up, down, p = mcnemar(hits(run), c3)
        print(f"BM25 file paths vs. raw source order {s}: +{up}/-{down}, p = {p:.4f}   [p <= 0.007]")
    up, down, p = mcnemar(c0, c3)
    print(f"BM25 file paths vs. issue only: +{up}/-{down}, p = {p:.4f}   [p = 0.002]")
    win = mean(r["cost"]["prompt_tokens"] for r in runs("C3_bm25_paths")[0].values()) / 32768
    print(f"BM25 file paths use {win:.0%} of the window [5%]; raw source uses 95%")


# ------------------------------------------------------------------------------------------------ Sec. 9
def rq2():
    header("Sec. 9, Figure 3 and text: answers split by correct/wrong x gold file shown/not shown")
    print(f"{'View':38s} {'Correct+shown':>14s} {'Correct+not':>12s} {'Wrong+shown':>12s} {'Wrong+not':>10s}")
    for cond, label in VIEWS.items():
        rs = runs(cond)
        parts = [mean(sum(1 for r in run.values() if bool(hit(r)) == c and gold_shown(r) == s) for run in rs)
                 for c, s in ((True, True), (True, False), (False, True), (False, False))]
        print(f"{label:38s} " + " ".join(f"{fmt(x):>{w}s}" for x, w in zip(parts, (14, 12, 12, 10))))
    print("[raw: 13.0 of 14.3 correct without the gold file; 35.3 of 35.7 misses without it;"
          " all paths + signatures: 33 of 39 misses; BM25 paths: 20 of 22 misses with the gold file in the view;"
          " all paths: 31 wrong with the file shown, BM25 paths: 20]")

    rows = read_csv(PURE / "compression" / "main-10k" / "compression.csv")
    lost = [r["gold_lost_at"] for r in rows if r["cond"] == "C4" and r["gold_lost_at"]]
    print(f"BM25 + signatures misses the gold file in {len(lost)} tasks: {lost.count('ranking')} by the ranking, "
          f"{lost.count('budget')} by the budget   [9: 2 and 7]")
    c = {k: hits(runs(k)[0]) for k in ("C1_file_paths", "C2_file_signatures", "C3_bm25_paths", "C4_bm25_signatures")}
    for a, b, ref in (("C1_file_paths", "C3_bm25_paths", "p = 0.02"),
                      ("C2_file_signatures", "C4_bm25_signatures", "p < 0.001")):
        up, down, p = mcnemar(c[a], c[b])
        print(f"{VIEWS[b]} vs. {VIEWS[a]}: {sum(c[a].values())} -> {sum(c[b].values())}, +{up}/-{down}, "
              f"p = {p:.4f}   [{ref}]")


# ------------------------------------------------------------------------------------------------ Table 3
def table3():
    header("Sec. 10, Table 3: correct answers per issue type (types from issue_types.csv)")
    types = issue_types()
    conds = [(RAW, "No compression"), ("C0_none", "Issue only"), ("C1_file_paths", "All file paths"),
             ("C3_bm25_paths", "BM25 file paths")]
    data = {c: runs(c) for c, _ in conds}
    print(f"{'Type':28s} {'Tasks':>5s} " + " ".join(f"{n:>16s}" for _, n in conds))
    for t, label in list(TYPES.items()) + [(None, "All")]:
        ids = [i for i in TASKS if t is None or types[i] == t]
        vals = [mean(sum(hit(run[i]) for i in ids) for run in data[c]) for c, _ in conds]
        print(f"{label:28s} {len(ids):>5d} " + " ".join(f"{fmt(v):>16s}" for v in vals))


# ------------------------------------------------------------------------------------------------ Sec. 11
def agent_rows(summary_csv, tool):
    """Per history setting: (median total tokens, answered, hit@1) for one tool condition of an agent run."""
    rows = [r for r in read_csv(summary_csv) if r["tool"] == tool]
    out = []
    for h in ("none", "mask", "custom"):
        rs = [r for r in rows if r["history"] == h]
        assert len(rs) == 50, (summary_csv, tool, h, len(rs))
        out.append((median(int(r["total_tokens"]) for r in rs), sum(r["exit_status"] == "submitted" for r in rs),
                    sum(int(r["hit@1"]) for r in rs)))
    return out


def one_call(cond):
    run = runs(cond)[0]
    return (median(r["cost"]["prompt_tokens"] + r["cost"]["completion_tokens"] for r in run.values()),
            sum(r["exit_status"] == "submitted" for r in run.values()), sum(hit(r) for r in run.values()))


def table4():
    header("Sec. 11, Table 4: issue only (C0), 50 tasks; tokens = median per task; ranges over 3 history settings")
    tok, ans, h1 = one_call("C0_none")
    print(f"{'One call, no agent':38s} tokens {tok / 1000:.1f}K   answered {ans}/50   hit@1 {h1}   [0.6K, 50/50, 16]")
    for label, path, ref in (("SWE-agent, original find_file", SWE / "original" / "summary.csv",
                              "[37K-50K, 22-27/50, 3-4]"),
                             ("SWE-agent, path-aware find_file", SWE / "path_compatible" / "summary.csv",
                              "[20K-36K, 33-36/50, 11-12]"),
                             ("OpenHands, default (base model)", OH / "summary.csv", "[342K-383K, 5-9/50, 1-3]")):
        rows = agent_rows(path, "C0")
        print(f"{label:38s} tokens {rng([r[0] for r in rows], 1000, 'K')}   answered {rng([r[1] for r in rows])}/50   "
              f"hit@1 {rng([r[2] for r in rows])}   {ref}")

    header("Sec. 11, text: SWE-agent full grid and issue-only runs with no answer")
    for iface in ("original", "path_compatible"):
        rows = read_csv(SWE / iface / "summary.csv")
        print(f"{iface:16s} hit@1 over all {len(rows)} runs: {sum(int(r['hit@1']) for r in rows)}   [186 -> 427]")
    rows = [r for r in read_csv(SWE / "path_compatible" / "summary.csv") if r["tool"] == "C0"]
    status = {s: sum(r["exit_status"] == s for r in rows) for s in sorted({r["exit_status"] for r in rows})}
    print(f"path_compatible, issue only, {len(rows)} runs: {status}   [46 no answer: 39 step limit, 4 no submit, "
          f"3 overflow]")
    rows = read_csv(OH / "summary.csv")
    print(f"OpenHands: {sum(r['exit_status'] != 'submitted' for r in rows)} of {len(rows)} runs end without an "
          f"answer   [130 of 150]")


def table5():
    header("Sec. 11, Table 5: the same BM25 view with and without an agent (SWE-agent: path-aware find_file)")
    for cond, tool, label, ref in (("C3_bm25_paths", "C3", "BM25 file paths", "[28, 1.6K | 21-23, 38K-51K]"),
                                   ("C4_bm25_signatures", "C4", "BM25 file signatures", "[26, 10.2K | 24-27, 105K-147K]"),
                                   ("C5_bm25_methods", "C5", "BM25 methods", "[27, 3.0K | 26-28, 47K-51K]")):
        tok, _, h1 = one_call(cond)
        rows = agent_rows(SWE / "path_compatible" / "summary.csv", tool)
        print(f"{label:22s} one call: hit@1 {h1}, {tok / 1000:.1f}K   SWE-agent: hit@1 {rng([r[2] for r in rows])}, "
              f"{rng([r[0] for r in rows], 1000, 'K')}   {ref}")


if __name__ == "__main__":
    table1()
    rq1_text()
    rq2()
    table3()
    table4()
    table5()
