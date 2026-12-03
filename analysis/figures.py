"""Make Figures 1-4 of the final report from the committed result files. Output: analysis/figures/*.png

  fig1_tasks_by_repo.png   Figure 1  the 50 tasks by repository
  fig2_views.png           Figure 2  correct answers (hit@1) of 50 per view
  fig3_gold_shown.png      Figure 3  all 50 answers per view, split by correct/wrong x gold file shown or not
  fig4_issue_types.png     Figure 4  correct answers per issue type (needs issue_types.csv)

Figures 5-11 (Sec. 12) are made by idea_labels.py.
Needs matplotlib.  Usage:  python analysis/figures.py
"""
import math
from collections import Counter
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt                       # noqa: E402
from matplotlib.patches import Patch                 # noqa: E402

from common import FIGURES, RAW, TASKS, TYPES, gold_shown, hit, issue_types, runs   # noqa: E402

INK, MUTED = "#1A2233", "#6B7280"
DARK, GRAY, AMBER, BLUE = "#4B5563", "#9CA3AF", "#E0913A", "#4075D0"
WINDOW = 32768                                       # tokens of the model's context window
plt.rcParams["font.family"] = ["Arial", "Helvetica", "DejaVu Sans"]


def counts(cond, ids=None):
    """Correct answers per run of one view, on the tasks in ids (default: all 50)."""
    return [sum(hit(run[i]) for i in (ids or TASKS)) for run in runs(cond)]


def save(fig, name):
    FIGURES.mkdir(exist_ok=True)
    fig.savefig(FIGURES / name)
    plt.close(fig)
    print("wrote", (FIGURES / name).relative_to(FIGURES.parent.parent))


def fig1_tasks_by_repo():
    """Pie chart of the 50 tasks by repository (the part of the instance ID before "__")."""
    names = {"django": "Django", "sympy": "Sympy", "matplotlib": "Matplotlib", "scikit-learn": "scikit-learn",
             "pytest-dev": "pytest", "sphinx-doc": "Sphinx", "astropy": "Astropy", "psf": "Requests",
             "pylint-dev": "Pylint", "mwaskom": "seaborn", "pallets": "Flask", "pydata": "xarray"}
    n = Counter(names[i.split("__")[0]] for i in TASKS).most_common()
    fig, ax = plt.subplots(figsize=(6.4, 4.4), dpi=200)
    wedges, _ = ax.pie([c for _, c in n], startangle=90, counterclock=False,
                       wedgeprops={"edgecolor": "white", "linewidth": 1})
    for w, (_, c) in zip(wedges, n):                 # the count inside the larger wedges
        if c >= 3:
            a = (w.theta1 + w.theta2) / 2
            ax.text(0.7 * math.cos(math.radians(a)), 0.7 * math.sin(math.radians(a)), str(c),
                    ha="center", va="center", color="white", fontsize=9, fontweight="bold")
    ax.legend(wedges, [f"{k} {c}" for k, c in n], title="Repo  tasks", loc="center left",
              bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=8, title_fontsize=8)
    ax.set_title("50 tasks by repository", loc="left", fontsize=10)
    ax.set_aspect("equal")
    fig.subplots_adjust(left=0.02, right=0.72, top=0.9, bottom=0.03)
    save(fig, "fig1_tasks_by_repo.png")


def fig2_views():
    """Horizontal bars of correct answers per view; the dashed line is the issue alone."""
    bars = [("*No compression (raw source)", RAW, DARK), ("Issue only (no repository)", "C0_none", GRAY),
            ("*All file paths", "C1_file_paths", AMBER),
            ("*All file paths + func signatures", "C2_file_signatures", AMBER),
            ("BM25: file paths", "C3_bm25_paths", BLUE), ("BM25: file paths + func signatures", "C4_bm25_signatures", BLUE)]
    fig, ax = plt.subplots(figsize=(13.2, 4.6), dpi=200)
    for y, (label, cond, color) in enumerate(bars):
        c = counts(cond)
        v = mean(c)
        ax.barh(y, v, height=0.7, color=color)
        ax.text(v + 0.35, y, f"{v:.1f}" if len(c) > 1 else f"{v:.0f}", va="center", ha="left", fontsize=15,
                color=INK, fontweight="bold")
        if len(c) > 1:
            ax.text(v + 2.35, y, f"(mean of 3 random file orders: {', '.join(map(str, c))})", va="center",
                    ha="left", fontsize=12, color=MUTED)
        ax.text(-0.25, y, label, va="center", ha="right", fontsize=15, color=INK)
    issue_only = mean(counts("C0_none"))
    ax.plot([issue_only, issue_only], [0.52, len(bars) - 0.4], color=MUTED, lw=1.2, ls=(0, (4, 3)), zorder=3)
    ax.text(0, -0.75, "correct answers out of 50", fontsize=13, color=MUTED, ha="left", va="center")
    ax.text(0, len(bars) - 0.1, "* Hard truncation is applied to fill into the model context window length.",
            fontsize=12, color=INK, ha="left", va="center")
    ax.set_xlim(0, 33)
    ax.set_ylim(len(bars) + 0.2, -1.1)
    ax.axis("off")
    fig.subplots_adjust(left=0.31, right=0.99, top=0.99, bottom=0.01)
    save(fig, "fig2_views.png")


def fig3_gold_shown():
    """Stacked bars: correct/wrong x gold file shown in the view or not, with the mean context used."""
    parts = [("Correct, file shown", BLUE, "white", True, True),
             ("Correct, file NOT shown (guess or issue clue)", "#F0B94A", INK, True, False),
             ("Wrong, file shown", "#C8433A", "white", False, True),
             ("Wrong, file not shown", GRAY, "white", False, False)]
    rows = [("No compression (raw source)", RAW), ("Issue only (no repository)", "C0_none"),
            ("All file paths", "C1_file_paths"), ("All file signatures", "C2_file_signatures"),
            ("BM25: file paths", "C3_bm25_paths"), ("BM25: file signatures", "C4_bm25_signatures")]
    fig, ax = plt.subplots(figsize=(14.6, 5.4), dpi=200)
    for y, (label, cond) in enumerate(rows):
        rs = runs(cond)
        tokens = [r["cost"]["prompt_tokens"] for run in rs for r in run.values()]
        used = mean(tokens)
        x = 0
        for _, color, ink, correct, shown in parts:
            k = mean(sum(1 for r in run.values() if bool(hit(r)) == correct and gold_shown(r) == shown) for run in rs)
            ax.barh(y, k, left=x, height=0.66, color=color, edgecolor="white", linewidth=1.5)
            if k >= 1:
                ax.text(x + k / 2, y, f"{k:.1f}" if len(rs) > 1 else f"{k:.0f}", ha="center", va="center",
                        color=ink, fontsize=9.5 if len(rs) > 1 and k < 2 else 15, fontweight="bold")
            x += k
        ax.text(51.3, y, f"{used / 1000:.1f}K", va="center", ha="left", fontsize=15, color=INK, fontweight="bold")
        ax.text(55.2, y, f"({used / WINDOW:.0%})", va="center", ha="left", fontsize=13.5, color=MUTED)
        ax.text(-0.5, y, label, va="center", ha="right", fontsize=15, color=INK)
    ax.text(0, -0.78, "all 50 tasks (no compression: mean of 3 random file orders)", fontsize=12.5, color=MUTED,
            ha="left", va="center")
    ax.text(51.3, -0.78, "avg context used", fontsize=12.5, color=MUTED, ha="left", va="center")
    ax.set_xlim(0, 60)
    ax.set_ylim(len(rows) + 0.75, -1.1)
    ax.axis("off")
    ax.legend(handles=[Patch(color=c, label=n) for n, c, *_ in parts], loc="lower center",
              bbox_to_anchor=(0.34, -0.01), ncol=2, frameon=False, fontsize=13.5, labelcolor=INK, columnspacing=2)
    fig.subplots_adjust(left=0.285, right=0.99, top=0.99, bottom=0.01)
    save(fig, "fig3_gold_shown.png")


def fig4_issue_types():
    """Grouped bars of correct answers per issue type, for 4 views. Bar length = correct tasks (one scale)."""
    types = issue_types()
    bars = [(RAW, "No compression (raw source, mean of 3)", DARK, "normal"), ("C0_none", "Issue only", GRAY, "normal"),
            ("C1_file_paths", "File paths", AMBER, "normal"), ("C3_bm25_paths", "BM25 + file paths", BLUE, "bold")]
    step = 4.9
    fig, ax = plt.subplots(figsize=(12.5, 7.6), dpi=200)
    for k, (key, label) in enumerate(TYPES.items()):
        ids = [i for i in TASKS if types[i] == key]
        y = k * step
        for dy, (cond, _, color, weight) in enumerate(bars):
            c = counts(cond, ids)
            v = mean(c)
            ax.barh(y + dy, v, height=0.92, color=color)
            txt = f"{v:.1f}" if len(c) > 1 and v else f"{v:.0f}"
            ax.text(v + 0.2, y + dy, f"{txt} of {len(ids)}", va="center", ha="left", fontsize=15, color=INK,
                    fontweight=weight)
        ax.text(-0.2, y + 1.5, f"{label} ({len(ids)})", va="center", ha="right", fontsize=16, color=INK)
    ax.set_xlim(-0.05, 20)
    ax.set_ylim(len(TYPES) * step - 1.1, -1.2)
    ax.axis("off")
    ax.legend(handles=[Patch(color=c, label=lab) for _, lab, c, _ in bars], loc="lower right", frameon=False,
              fontsize=15, handlelength=2.0, labelcolor=INK)
    fig.subplots_adjust(left=0.275, right=0.99, top=0.97, bottom=0.03)
    save(fig, "fig4_issue_types.png")


if __name__ == "__main__":
    fig1_tasks_by_repo()
    fig2_views()
    fig3_gold_shown()
    fig4_issue_types()
