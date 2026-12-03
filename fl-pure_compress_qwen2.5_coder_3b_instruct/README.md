# File-level fault localization without an agent harness: compress_tool + model

Qwen2.5-Coder-3B-Instruct on the same 50 SWE-bench Lite tasks as the SWE-agent experiment
(`../fl-swe_qwen2.5_coder_3b_instruct`). The model gets one prompt (issue + compress tool output)
and answers once with a ranked file list. There is no agent, no tools to call, and no trajectory.
The design and the results are in `results/pure_compress_qwen2.5_coder_3b_instruct/EXPERIMENT_DESIGN.md`.

Conditions × 2 budget levels (`main-10k`, `extra-20k`):

| Cond | Ranking | Tool output |
|---|---|---|
| C0 | – | none (issue only) |
| C1, C2 | path order | file paths; file signatures |
| C3, C4 | BM25 files | file paths; file signatures |
| C5, C6 | BM25 methods | method signatures; method graph |
| C7 | random + gold | method graph of random methods + random gold-file methods, with the C6 counts of the task; only where C6 shows the gold file; seeds 0, 1, 2 |
| C8 | path order | file signatures (4× budget) pruned to the budget by LLMLingua-2, path lines kept |
| C9 | BM25 files | BM25 file signatures (4× budget, k=1000) pruned to the budget by LLMLingua-2, path lines kept |

## Files

| File | What it does |
|---|---|
| `pure_config.py` | Conditions, budget levels, C7 seeds, pruning settings, model settings, paths |
| `build_compression.py` | One compression record per (task, condition, level, seed): input, ranking before the cut, output, ratios, where the gold file was lost. Stages `views`, `prune` (GPU), `check` (C1–C6 text = old contexts), `export` |
| `run_pure.py` | One model call per record, parse, score, write one JSON per run |
| `summarize_pure.py` | `summary.csv` and `summary.md` per level: model runs (C7 seed mean, C6 on the same tasks), compression step, pruning |
| `serve_vllm.sh` | vLLM server with the same model settings as the SWE-agent runs, no tool-call parser |
| `slurm/run_pure.sbatch` | One job: compression records, then vLLM, the model runs and the summaries. Email at END and FAIL |
| `run_raw.py` | C10 raw source (no compression, the report's "No compression"): source files in random order until the prompt is 95% of the window, 3 seeds, one call each |
| `run_raw_node.sh` | Runs `run_raw.py` on one compute node: starts vLLM, runs the 3 seeds, writes `raw-95pct/summary.md` |

New tools in `../compress_tool`: `graph_random.py` (C7), `token_prune.py` (C8, C9).
Shared with the SWE-agent experiment (imported, not copied): `common.py` (tasks, repos, worktrees),
`build_contexts.py` (C1/C2 cut rule), `convert.py` (`score`, path normalization), `arc_env.sh`.

## Run on ARC

The setup, the tasks and the repos of the SWE-agent experiment must exist
(`fl-swe_qwen2.5_coder_3b_instruct/README.md`, steps 1–2). Make the pruning env once, on a compute node,
from the TAI4SE folder. It is a clone of `fl-vllm` with four more packages (about 9 GB, so put it on BeeGFS):

```bash
export FL_WORK=/mnt/beegfs/$USER/tai4se-fl PIP_CACHE_DIR=/mnt/beegfs/$USER/tai4se-fl/pip-cache
conda create -y -p $FL_WORK/envs/fl-prune --clone fl-vllm
conda run -p $FL_WORK/envs/fl-prune pip install -r envs/fl-prune-extra.txt
```

`run_pure.sbatch` uses `$FL_WORK/envs/fl-prune/bin/python` for the compression records.
Set `PRUNE_PY` to use another Python. The pruning env is needed only for C8 and C9, which the report does not use.

Then, from the TAI4SE folder:

```bash
sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch                 # both levels
sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch main-10k -- --only ID ...   # a test
```

A finished record or run is skipped, so a stopped job can continue. Add `-- --retry-errors` to run failed calls again.

C10 raw source runs without Slurm, on a compute node that you have reserved.
It needs the setup and the repos above, but no compression records:

```bash
bash fl-pure_compress_qwen2.5_coder_3b_instruct/run_raw_node.sh                 # 3 seeds, then the summary
bash fl-pure_compress_qwen2.5_coder_3b_instruct/run_raw_node.sh --only ID ...   # a test
```

## Output

- Model runs: `results/pure_compress_qwen2.5_coder_3b_instruct/<level>/<cond>_<name>/<instance_id>.json`
  (C7: `.../seed<n>/<instance_id>.json`), and `<level>/summary.csv`, `<level>/summary.md`.
- C10 raw source: `results/pure_compress_qwen2.5_coder_3b_instruct/raw-95pct/C10_raw_source/seed<n>/<instance_id>.json`
  and `raw-95pct/summary.md`.
- Compression records: `results/pure_compress_qwen2.5_coder_3b_instruct/compression/<level>/compression.csv`
  (one row per record, no text) and `<cond>_<name>.tar.xz` (the full JSON records, with the text).
