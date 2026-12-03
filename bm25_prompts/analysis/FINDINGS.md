# Findings: BM25 rank vs LLM recovery (C5, C6)

The source tables are in [REPORT.md](REPORT.md), and the per-task numbers are in `tasks_C5.csv` and `tasks_C6.csv`.

**Setup.** 50 SWE-bench Lite tasks, with Qwen2.5-Coder-3B as the model. Each task has 4 runs per condition:
- **pure**: pure-compress 10k, one model call with no tools.
- **SWE**: three SWE-agent runs with the `path_compatible` interface, one per history setting (none, mask, custom).

**Definitions.**
- **hit@1**: the first file the model submits is the gold file (the file the real fix changed).
- **BM25 rank**: the position of the gold file among the files of the repository view the model sees.
- **"BM25 missed"**: the gold file is not ranked #1.

Each cell is one greedy run, so a difference of about ±2 tasks is noise.

## 1. The BM25 rank mostly decides the outcome

| BM25 rank of gold | Tasks | Pure hit@1 (C5) | SWE ≥1 of 3 hit (C5) |
|---|---|---|---|
| 1 | 22 | 18 | 21 |
| 2–3 | 7 | 4 | 4 |
| 4–10 | 8 | 3 | 3 |
| 11+ | 8 | 1 | 2 |
| not in view | 5 | 1 | 1 |

- When BM25 ranks the gold file #1 (22 of 50 tasks), the LLM gets it in about 18–21 of 22.
- When the gold file is ranked 2–10, the LLM recovers in about half of those tasks.
- When it is ranked 11 or lower, or is missing from the view, the LLM almost never finds it.

C6 shows the same pattern, but it is weaker for SWE in the 4–10 bucket (1 of 8).

## 2. The LLM does recover, mostly for shallow misses

In C5, 12 of the 28 tasks where BM25 missed were recovered by at least one run (C6: 11). Most of these were shallow misses at rank 2–4.

Only three deep recoveries happened:
- **sympy-11400** (rank 20): only SWE recovered, 3 of 3. The issue names `ccode`, the gold file's stem, and the agent can search for it. The pure run cannot.
- **sympy-24909** (rank 38): the issue names the gold class.
- **matplotlib-26020** (not in view): every run recovered. The issue names the module stem (`axes_grid1`) and the function.

The harness and the pure run recover *different* tasks:
- **SWE only:** psf-863, django-12113 and sympy-11400. Search tools let the agent go past the view.
- **Pure only:** django-13964 and sphinx-8435. In these, the SWE runs mostly ended with no submission (step limit or context overflow).

## 3. When BM25 is wrong, the LLM usually leaves BM25's #1 but picks another wrong file

- Runs submit BM25's #1 file about half the time.
- When the #1 file is wrong (28 tasks), runs still pick it in only 6–10 of them, so the model does not blindly follow the ranking.
- But it picks the gold file in only about 6–8 of those 28. The other choices are usually neighbouring files in the same package.
- The pure run sometimes names files that do not exist, for example `matplotlib/cm.py` without the `lib/` prefix, or `testing/python/_pytest/assertion/util.py`. The model cannot check paths.

## 4. Why BM25 misses

**a. The issue describes the symptom, not where the fix goes.** In the 16 C5 tasks where every run failed, 11 issues name neither the gold path, module, stem nor a gold function. Examples:
- django-10914: the issue talks about `FILE_UPLOAD_PERMISSIONS` and uploads, so BM25 ranks `core/files/uploadedfile.py` #1. The fix is a default in `conf/global_settings.py`, at rank 504, which is not in the view.
- django-12470 and django-16408: the issue shows QuerySet behaviour, and BM25 and the LLM both go to `query.py`. The fix is in `sql/compiler.py`.

**b. Words from the reproduction code pull BM25 toward the caller.** Issues with a code block are more common among misses (16/28) than among rank-1 tasks (11/22). The example code names the user-facing API, not the internal file that must change.

**c. Neighbour files act as distractors.** BM25's #1 file is often in the same package as the gold file:

| Task | BM25 #1 (wrong) | Gold |
|---|---|---|
| django-14580 | `migrations/writer.py` | `migrations/serializer.py` |
| django-12113 | `sqlite3/base.py` | `sqlite3/creation.py` |
| sympy-17139 | `simplify/trigsimp.py` | `simplify/fu.py` |
| sympy-13031 | (dense picked by the LLM) | `matrices/sparse.py` |

The traceback in sympy-17139 even names `fu.py`, yet BM25 ranks it #2 and every run fails.

**d. Naming the gold function helps, but is not enough.** The issue names a gold function or class in 16 of 22 rank-1 tasks and in 12 of 28 missed tasks. The gold path appears in 6 of 22 versus 3 of 28.

**e. A tool bug: test and doc files leak into the view.** `compress_tool/_common.py` removes only folders named `tests/` and the name patterns `test_*.py`, `*_test.py` and `conftest.py`. pytest's `testing/` folder and sphinx's `doc/` are kept. In 3 tasks such a file is BM25's #1:
- pytest-9359: `testing/python/fixtures.py`
- pytest-11143: `testing/python/metafunc.py`
- sphinx-8801: `doc/usage/extensions/example_google.py`

All runs fail these 3 tasks in C5. Adding `testing` to `TEST_DIRS`, and leaving out `doc/` and `examples/`, is a cheap fix to try.

## 5. C5 vs C6: the graph does not help, and it hurts the agent

- The BM25 ranking is the same in both. C6's view is about 1.5–2× more tokens because of the `calls:`, `called by:` and `[bridge]` lines.
- **Pure:** 27 → 27. It swaps 3 tasks each way, which is within noise.
- **SWE:** 82 → 74 hits (3 runs × 50 tasks).
  - The larger C6 view leads to more context overflows with history `none` (3 → 7 runs) and more step-limit runs with `mask` (6 → 10).
  - The largest losses (3 → 0) are django-13658, django-15320 and sympy-11400. In django-15320, all 3 C6 runs submitted BM25's wrong #1 file. In C5, the same runs found the gold file at rank 4.

## 6. Caveats and next ideas

- 50 tasks, one 3B model and one greedy run per cell, so treat differences of about ±2 tasks as noise. The issue traits use simple string matching.
- Ideas to test:
  1. Fix the test and doc filter and re-run C5.
  2. Show more files at the method level when BM25 scores are close: most misses are at rank 2–10, where the LLM can still recover.
  3. Add the path and module names from tracebacks to the BM25 query.
  4. For the "symptom vs. location" misses (4a), a second-hop retrieval from the BM25 top file's imports may reach the gold file.
