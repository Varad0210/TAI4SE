# File-level fault localization without an agent harness: compress_tool + model

Qwen2.5-Coder-3B-Instruct on the same 50 SWE-bench Lite tasks as the SWE-agent experiment
(`../fl-swe_qwen2.5_coder_3b_instruct`). The model gets one prompt (issue + compress tool output)
and answers once with a ranked file list. There is no agent, no tools to call, and no trajectory.
7 tool conditions (C0–C6) × 2 budget levels (`main-10k`, `extra-20k`) = 14 cells, 700 model calls.
The design and the results are in `results/pure_compress_qwen2.5_coder_3b_instruct/EXPERIMENT_DESIGN.md`.

## Files

| File | What it does |
|---|---|
| `pure_config.py` | Budget levels, model settings, paths. Imports the shared helpers from `../fl-swe_qwen2.5_coder_3b_instruct` |
| `build_contexts_budget.py` | Builds the contexts for `extra-20k` (`main-10k` reuses the contexts of the SWE-agent runs) |
| `run_pure.py` | One model call per (task, condition), parse, score, write one JSON per run |
| `summarize_pure.py` | Writes `summary.csv` and `summary.md` for each level |
| `serve_vllm.sh` | vLLM server with the same model settings as the SWE-agent runs, no tool-call parser |
| `slurm/run_pure.sbatch` | One job: vLLM + context build + both levels + summary, email at END and FAIL |

Shared with the SWE-agent experiment (imported, not copied): `common.py` (tasks, repos, worktrees),
`build_contexts.py` (tool calls, C1/C2 cut rule), `convert.py` (`score`, path normalization), `arc_env.sh`.

## Run on ARC

The setup, the tasks, the repos, and the 10K contexts of the SWE-agent experiment must exist
(`fl-swe_qwen2.5_coder_3b_instruct/README.md`, steps 1–2). Then, from the TAI4SE folder on a compute node:

```bash
export FL_WORK=/mnt/beegfs/$USER/tai4se-fl
sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch                 # both levels
sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch main-10k -- --only ID ...   # a test
```

A finished run is skipped, so a stopped job can continue. Add `-- --retry-errors` to run failed calls again.

## Output

`results/pure_compress_qwen2.5_coder_3b_instruct/<level>/<cond>_<name>/<instance_id>.json`, and
`<level>/summary.csv`, `<level>/summary.md`. Each record has the raw model response (no trajectory).
