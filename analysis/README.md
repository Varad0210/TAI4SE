# Analysis: from the result files to the numbers in the report

These scripts recompute the tables, figures and statistical tests of the final report,
*Fault Localization with SLMs*. They read only the result files that are committed in this repository.
They need no GPU, no model server and no cluster.

## Setup

Python 3.10 or later. Make a small conda env:

```bash
conda create -n tai4se-analysis python=3.11 matplotlib pyarrow -y
conda activate tai4se-analysis
```

`report_numbers.py` uses only the Python standard library. `figures.py` needs matplotlib.
`issue_types.py` needs the SWE-bench Lite issue texts: it reads them from the local Hugging Face cache
or downloads them with `datasets` (`pip install datasets`).

## Run

Run from the repository root:

```bash
python analysis/report_numbers.py     # prints Tables 1, 3, 4, 5 and the p-values, with the report value in [brackets]
python analysis/figures.py            # writes Figures 1-4 to analysis/figures/
python analysis/issue_types.py        # writes issue_types.csv again (Table 2); the committed copy is the same
python analysis/idea_labels.py        # Sec. 12: answer labels and Figures 5-11
```

## Report-to-code map

| Report item | Script | Data |
|---|---|---|
| Figure 1: tasks by repository | `figures.py` | `50-tasks.txt` |
| Table 1, Sec. 8 text and p-values | `report_numbers.py` | `results/pure_compress_qwen2.5_coder_3b_instruct/main-10k/`, `raw-95pct/`, `compression/main-10k/compression.csv` |
| Figure 2: correct answers per view | `figures.py` | same as Table 1 |
| Figure 3 and Sec. 9 text and p-values | `report_numbers.py`, `figures.py` | same as Table 1 |
| Table 2: issue types | `issue_types.py` | SWE-bench Lite issue texts, gold files from the records → `issue_types.csv` |
| Table 3, Figure 4: correct answers per issue type | `report_numbers.py`, `figures.py` | `issue_types.csv` and the records of Table 1 |
| Table 4 and Sec. 11 text: agents, issue only | `report_numbers.py` | `results/swe_qwen2.5_coder_3b_instruct/{original,path_compatible}/summary.csv`, `fl-oh_qwen2.5_coder_3b/results/summary.csv` |
| Table 5: BM25 views with and without an agent | `report_numbers.py` | `main-10k/C3–C5`, `results/swe_qwen2.5_coder_3b_instruct/path_compatible/summary.csv` |
| Sec. 12: answer labels, Figures 5–11 | `idea_labels.py` | `main-10k/C0_none`, `main-10k/C3_bm25_paths` |

## Names in the report and in the result folders

| Report | Result folder (`main-10k/`) | Note |
|---|---|---|
| Issue only (no repository) | `C0_none` | |
| No compression (raw source) | `raw-95pct/C10_raw_source/seed{0,1,2}` | 3 random file orders; the report gives the mean |
| All file paths | `C1_file_paths` | cut at the 10K-token budget |
| All file paths + func signatures | `C2_file_signatures` | cut at the 10K-token budget |
| BM25: file paths | `C3_bm25_paths` | |
| BM25: file paths + func signatures | `C4_bm25_signatures` | |
| BM25 methods (Table 5) | `C5_bm25_methods` | |
| SWE-agent, original `find_file` | `results/swe_qwen2.5_coder_3b_instruct/original` | |
| SWE-agent, path-aware `find_file` | `results/swe_qwen2.5_coder_3b_instruct/path_compatible` | |

The folders also hold runs that the report does not use: C6–C9 and the `extra-20k` budget level.
`results/pure_compress_qwen2.5_coder_3b_instruct/EXPERIMENT_DESIGN.md` describes them.

## Definitions

- **hit@1:** the first file the model names is the gold file (the one source file that the reference fix changes).
- **Gold file shown:** for the compressed views, the gold path is in the view (`context.gold_in_context`).
  For raw source, the gold file is in the prompt, complete or in part (`context.gold_in_prompt` is not `no`).
- **p-values:** exact two-sided McNemar test, paired by task (`common.mcnemar`).
- **Tokens:** view tokens are counted with `o200k_base` (tiktoken). Prompt tokens are counted by the served
  Qwen tokenizer and include the issue.

## Known rounding

The report rounds some values. `report_numbers.py` prints the exact value:

| Report | Exact |
|---|---|
| raw source vs. issue only, p ≥ 0.39 | smallest p = 0.388 (file order 1) |
| BM25 file paths vs. raw source, p ≤ 0.007 | largest p = 0.0074 (file order 2) |
| about 14 of 780 files, 2.7% of the repository | 14.3 of 781.5 files, 2.65% |
