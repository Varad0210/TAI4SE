# Fault Localization with SLMs

Code, data and results for the CSC 791 (Trustworthy AI for Software Engineering) final project
*Fault Localization with SLMs*, NC State University, Fall 2026.

**Team:** Tural Mehtiyev, Xiang Lan, Lunxiao Li, Varad Patwardhan, Yong Cho. **Instructor:** Dr. Bowen Xu.

## What the project asks

A bug report describes a failure. File-level fault localization asks which source file a developer must
change to fix it. We give a small language model, **Qwen2.5-Coder-3B-Instruct**, a GitHub issue and a
*compressed view* of the repository (at most 10K tokens), and ask it to name the file in one call.
We use 50 tasks from SWE-bench Lite and ask three questions:

- **RQ1:** Is repository compression necessary for a small model?
- **RQ2:** What should the compressed view keep: coverage (many files) or detail (signatures)?
- **RQ3:** Which kinds of issues benefit most?

We also run the same tasks inside two agent scaffolds, SWE-agent and OpenHands, to compare one call
with a coding agent.

## Main results

Correct first answers (hit@1) out of 50, one greedy run per view:

| View | Correct |
|---|---|
| Issue only (no repository) | 16 |
| No compression: raw source files until the window is full (mean of 3 file orders) | 14.3 |
| All file paths (cut at 10K tokens) | 19 |
| All file paths + function signatures (cut at 10K tokens) | 11 |
| **BM25-ranked file paths** (median 899 tokens) | **28** |
| BM25-ranked file paths + function signatures | 26 |
| SWE-agent, issue only, path-aware `find_file` (3 history settings) | 11–12 |
| SWE-agent with the BM25 views (3 history settings) | 21–28 |

- **RQ1:** Compression is necessary. Raw source does no better than the issue alone. BM25 file paths raise
  the score from 16 to 28 (exact McNemar test, p = 0.002).
- **RQ2:** Coverage beats detail, and ranking helps both formats (paths 19 → 28, signatures 11 → 26).
- **RQ3:** Issues that only describe a symptom gain the most (5 → 16 of 29).
- **Agents:** For this 3B model, an agent uses 30 to 600 times more tokens than one call with the issue alone,
  and 10 to 30 times more with the same BM25 view, but finds no more files.

The report gives the full results and their limits: one 3B model, 50 tasks, one run per cell
(noise about ±2 tasks).

## Repository map

| Path | Contents |
|---|---|
| `50-tasks.txt` | The 50 SWE-bench Lite task IDs (the dataset of this study) |
| `select_tasks.py` | Rebuilds `50-tasks.txt` from SWE-bench Lite with a fixed rule (no hand-picking) |
| `compress_tool/` | The compressors: file paths, signatures, BM25 ranking, method graph, token pruning |
| `fl-pure_compress_qwen2.5_coder_3b_instruct/` | **Main experiment** (RQ1–RQ3): one model call with the issue and a compressed view; also the raw-source run |
| `fl-swe_qwen2.5_coder_3b_instruct/` | SWE-agent experiment: 7 views × 3 history settings × 2 `find_file` interfaces |
| `fl-oh_qwen2.5_coder_3b/` | OpenHands experiment (issue only, base model), with its results |
| `analysis/` | Scripts that recompute every table, figure and p-value of the report from `results/` |
| `results/` | All run records (one JSON per task and condition), summaries, design documents and packed trajectories |
| `bm25_prompts/` | Readable first prompts of the BM25-methods and BM25-graph views, and a BM25-rank analysis |
| `envs/` | Exact conda environments and the table of pinned versions (model revision, vLLM, SWE-agent commit) |
| `patches/` | Patches to SWE-agent and OpenHands |
| `configs/` | SWE-agent history settings (`none`, `mask`, `custom`) and prototype model configs |
| `scripts/` | Early prototype scripts (Qwen3-8B, one task) and the scripts of `bm25_prompts/` |
| `setup.sh`, `COMPRESSION.md` | Early prototype setup on a local Docker machine; not used for the report |

## Reproduce the numbers in the report (CPU, a few minutes)

All run records are in git, so you can check every number without a GPU:

```bash
conda create -n tai4se-analysis python=3.11 matplotlib pyarrow -y
conda activate tai4se-analysis
python analysis/report_numbers.py   # Tables 1, 3, 4, 5 and all p-values, next to the report values
python analysis/figures.py          # Figures 1-4 -> analysis/figures/
python analysis/issue_types.py      # Table 2 (needs the SWE-bench Lite issue texts; see analysis/README.md)
python select_tasks.py              # checks that the task rule gives 50-tasks.txt (same data needed)
```

`analysis/README.md` maps each table and figure to its script and its data.

## Run the experiments again (GPU)

The runs used the NCSU ARC cluster (Slurm, Singularity, one 16 GB NVIDIA GPU per job). Follow these
guides in order:

1. `fl-swe_qwen2.5_coder_3b_instruct/README.md`, steps 1–2: conda envs, SWE-agent, container image,
   the 50 tasks and the 12 repositories, the compressed views.
2. `fl-pure_compress_qwen2.5_coder_3b_instruct/README.md`: the one-call runs (RQ1–RQ3) and the raw-source run.
3. `fl-swe_qwen2.5_coder_3b_instruct/README.md`, steps 3–4: the SWE-agent runs.
4. `fl-oh_qwen2.5_coder_3b/README.md`: the OpenHands runs (local Linux machine with Docker).

Decoding is greedy (temperature 0), but vLLM on a GPU is not bit-exact, so a new run can differ by a few
tasks. `envs/README.md` lists the exact versions.

## Data

| Data | Where |
|---|---|
| Tasks | `50-tasks.txt`: 50 of the 300 SWE-bench Lite test tasks, 12 repositories; rule in `select_tasks.py` |
| Gold file | The one source file that the reference patch changes (`gold_files` in each record) |
| Issue types (RQ3) | `analysis/issue_types.csv`: 4 types by a fixed rule (`analysis/issue_types.py`) |
| Answer labels (Sec. 12) | `analysis/idea_labels.py`: one label and a one-line reason per wrong answer |
| One-call records | `results/pure_compress_qwen2.5_coder_3b_instruct/{main-10k,extra-20k,raw-95pct}/<view>/<task>.json` |
| Compressed views | `results/pure_compress_qwen2.5_coder_3b_instruct/compression/<level>/` (`compression.csv`, full text in `.tar.xz`) |
| SWE-agent records | `results/swe_qwen2.5_coder_3b_instruct/{original,path_compatible}/<view>__<history>/<task>.json`, trajectories in `trajectories/*.tar.xz` |
| OpenHands records | `fl-oh_qwen2.5_coder_3b/results/` |

Each record holds the model's answer, the gold file, hit@1/3/5/10, whether the gold file was in the view,
and the token cost. The design documents `results/*/EXPERIMENT_DESIGN.md` describe the fields.
SWE-bench Lite and the 12 repositories are public; the scripts download them.
