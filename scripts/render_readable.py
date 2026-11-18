#!/usr/bin/env python3
"""Render bm25_prompts/<cond>/<instance_id>.json as human-readable Markdown.

Writes <cond>/<instance_id>.md next to each JSON (the JSON is not changed) and <cond>/INDEX.md.
In the repository view, each file path line gets its file rank [#n] (order of first appearance,
the rank that `gold_rank_in_context` refers to), and the gold file block is marked with ◀ GOLD.

Usage: python3 scripts/render_readable.py [--dir bm25_prompts] [--conditions ...]
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORIES = ("none", "mask", "custom")
GOLD = "  ◀ GOLD"


def ok(hit) -> str:
    return "✅" if hit else "❌"


def fence(text: str, lang: str = "") -> str:
    """Code block whose fence is longer than any backtick run inside the text."""
    n, run = 3, 0
    for ch in text:
        run = run + 1 if ch == "`" else 0
        n = max(n, run + 1)
    f = "`" * n
    return f"{f}{lang}\n{text}\n{f}"


def between(text: str, start: str, end: str) -> str:
    i = text.index(start) + len(start)
    return text[i:text.rindex(end)]


def annotate_view(view: str, gold: set) -> tuple:
    """Return (annotated view, gold rank in view or None)."""
    out, rank, gold_rank, in_gold = [], 0, None, False
    for line in view.split("\n"):
        if line and not line.startswith(" "):          # file path line
            rank += 1
            in_gold = line.strip() in gold
            if in_gold and gold_rank is None:
                gold_rank = rank
            line = f"[#{rank}] {line}"
        out.append(line + (GOLD if in_gold and line.strip() else ""))
    return "\n".join(out), gold_rank


def files(lst, n=3) -> str:
    if not lst:
        return "—"
    s = ", ".join(f"`{f}`" for f in lst[:n])
    return s + (f" (+{len(lst) - n})" if len(lst) > n else "")


def render(d: dict) -> tuple:
    gold = set(d["gold_files"])
    ctx = d["context"]
    swe, pure = d["swe_agent"], d["pure_10k"]
    view, rank = annotate_view(d["repository_view"], gold)

    if ctx["gold_in_context"] and rank != ctx["gold_rank_in_context"]:
        sys.exit(f"{d['condition']} {d['instance_id']}: [#n]={rank} but "
                 f"gold_rank_in_context={ctx['gold_rank_in_context']}")

    prompt = swe["first_user_prompt"]
    issue = between(prompt, "<issue>\n", "\n</issue>")
    rank_txt = f"#{rank} of {ctx['files_kept']} files" if rank else "**not in view**"

    rows = [("Pure 10k (no harness)", pure, "—")]
    rows += [(f"SWE-agent `{h}`", swe["runs"][h], swe["runs"][h]["cost"]["steps"]) for h in HISTORIES]

    md = [
        f"# {d['instance_id']} — {d['condition']}",
        "",
        "| Field | Value |",
        "|---|---|",
        f"| Gold file | {files(d['gold_files'], 10)} |",
        f"| Gold in BM25 view | {ok(ctx['gold_in_context'])} {rank_txt} |",
        f"| View tokens | {ctx['token_count']} |",
        f"| SWE-agent hit@1 (`{swe['interface']}`) | {swe['hit1_count']}/3 |",
        f"| Pure 10k hit@1 | {ok(pure['metrics']['hit@1'])} |",
        "",
        "## Outcomes",
        "",
        "| Run | hit@1 | Exit | Steps | Submitted (top 3) |",
        "|---|---|---|---|---|",
    ]
    for name, r, steps in rows:
        md.append(f"| {name} | {ok(r['metrics']['hit@1'])} | {r['exit_status']} | {steps} "
                  f"| {files(r['submitted_files'])} |")
    md += [
        "",
        "## Issue",
        "",
        fence(issue.replace("\r\n", "\n"), "text"),
        "",
        f"## BM25 repository view ({d['condition']})",
        "",
        "`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.",
        "",
        fence(view, "text"),
        "",
        "## Pure 10k model response",
        "",
        fence(pure.get("response") or "", "text"),
        "",
        "<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>",
        "",
        fence(prompt.replace("\r\n", "\n"), "text"),
        "",
        "</details>",
        "",
    ]
    index_row = (f"| [{d['instance_id']}]({d['instance_id']}.md) | {rank or '—'} "
                 f"| {ctx['files_kept']} | {swe['hit1_count']}/3 | {ok(pure['metrics']['hit@1'])} |")
    return "\n".join(md), index_row, rank


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", type=Path, default=ROOT / "bm25_prompts")
    ap.add_argument("--conditions", nargs="+", default=["C5_bm25_methods", "C6_bm25_graph"])
    args = ap.parse_args()

    for cond in args.conditions:
        cdir = args.dir / cond
        paths = sorted(cdir.glob("*.json"))
        if not paths:
            sys.exit(f"no JSON in {cdir}")
        index = [f"# {cond}: tasks", "",
                 "| Task | Gold rank in view | Files in view | SWE hit@1 | Pure hit@1 |",
                 "|---|---|---|---|---|"]
        for p in paths:
            with open(p) as f:
                md, row, _ = render(json.load(f))
            p.with_suffix(".md").write_text(md)
            index.append(row)
        (cdir / "INDEX.md").write_text("\n".join(index) + "\n")
        print(f"{cond}: {len(paths)} pages + INDEX.md -> {cdir}")


if __name__ == "__main__":
    main()
