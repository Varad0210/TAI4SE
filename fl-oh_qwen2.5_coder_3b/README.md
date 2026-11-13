# File-level fault localization: OpenHands + Qwen2.5-Coder-3B (base), C0 only

The OpenHands version of the team's C0 runs (`../fl-swe_qwen2.5_coder_3b_instruct`, SWE-agent + Qwen2.5-Coder-3B-**Instruct**).
No compress tool (C0). 3 history rows × 50 SWE-bench Lite tasks (`../50-tasks.txt`) = 150 runs.
Model: **`Qwen/Qwen2.5-Coder-3B` (base, not instruct)**.

## Run (local Linux, NVIDIA GPU, Docker, conda, uv)

    bash fl-oh_qwen2.5_coder_3b/setup_oh.sh                                     # once
    conda activate vllm && GPU_UTIL=0.80 fl-oh_qwen2.5_coder_3b/serve_vllm_qwen25_base.sh   # terminal 1
    TASKS="django__django-10914 sympy__sympy-20154" fl-oh_qwen2.5_coder_3b/run_row.sh none  # terminal 2: pilot
    for h in none mask custom; do fl-oh_qwen2.5_coder_3b/run_row.sh $h; done                # full grid
    FL_RESULTS=fl-oh_qwen2.5_coder_3b/results python3 fl-swe_qwen2.5_coder_3b_instruct/summarize.py

`run_row.sh` resumes (finished tasks are skipped). `RETRY_ERRORS=1` runs tasks again that hit an infra error.
Fedora: open port 8080 for the docker zone (see `../COMPRESSION.md`).

## Results (2026-11-13, local RTX 5070 under WSL2, 4 workers, ~30 min per row)

Records, `summary.csv`, `summary.md`, and raw OpenHands output (`trajectories/*.jsonl.xz`) are in
`results/` (in this folder). In the records, each observation is cut to 3,000 chars like the team records;
the raw output has the full text. hit@1 out of 50 tasks, C0:

| | none | mask | custom | submitted | median tokens |
|---|---|---|---|---|---|
| OpenHands + Coder-3B (base) | 1 | 3 | 2 | 5–9 | 340k–380k |
| SWE-agent + Coder-3B-Instruct, `original` | 3 | 4 | 4 | 22–27 | 37k–50k |
| SWE-agent + Coder-3B-Instruct, `path_compatible` | 12 | 12 | 11 | 33–36 | 20k–36k |

- The base model rarely calls `finish`: most runs repeat one action until the 30-step limit (22–43 per row).
- `none` row: 23 of 50 runs end in context overflow (team: 1–3). The OpenHands system prompt + tools take
  ~7k tokens per call, and with full history the long runs fill the 28,672-token input limit.
- Model and scaffold both differ from the team runs, so the gap is not due to one of them alone.
  For a clean scaffold comparison, run the same rows with Qwen2.5-Coder-3B-Instruct on OpenHands.
- `steps` can exceed 30: one model turn can hold several tool calls (`model_calls` is capped at 30).
- 0 infra errors. 1 of 150 runs changed a repo file (`repo_modified`).

## Same as the team runs
Tasks, gold labels (`prepare_tasks.gold_files`), hit@k / rr (`convert.score`), record schema and `summarize.py`,
the localization prompt (`prompts/fl.j2`), 30 steps, temperature 0, top_p 1, 4,096 output tokens,
28,672 input tokens, 32,768 window, forced tool calls (`tool_choice: required`), vLLM 0.22.1 with seed 0.

| Team (SWE-agent) | Here (OpenHands condenser, `OH_CONDENSER`) |
|---|---|
| `none`: full history, 3,000-char cap | `cap` |
| `mask`: `last_n_observations` n=5 | `lastn` (keep 5, older → note, 3,000-char cap) |
| `custom`: `truncate_old_obs` keep 3, 500 chars | `trunc` (keep 3, older → 500 chars, 3,000-char cap) |

## Differences (scaffold and model)
- **Model**: base Qwen2.5-Coder-3B. Its generation config stops only on `<|endoftext|>`, so the LLM config adds
  `<|im_end|>` (`stop_token_ids: [151645]`). The instruct generation config sets `repetition_penalty: 1.05`, which
  vLLM applied by default in the team runs. The base config has none, so the LLM config sets 1.05 to match.
- **Tools**: OpenHands defaults (`terminal`, `file_editor`, `task_tracker`, `finish`), OpenHands' own system prompt.
  The agent can edit files. `repo_modified` records whether it did.
- **Submission**: the `.py` paths in the `finish` message, in order, at most 10 (there is no `submit_localization`).
- **Stuck detector**: off by default (`FL_NO_STUCK_DETECTION=1`), so runs stop only at the 30-step limit, as in
  SWE-agent. In the pilot, the base model repeated one action and the detector ended both runs after ~40 s.
  With `FL_NO_STUCK_DETECTION=` (empty) the detector stays on, and such runs get exit status `stuck`.
  `patches/oh-benchmarks-fl.patch` in this folder (only with `FL_KEEP_AGENT_ERRORS=1`) keeps step-limit, stuck, and overflow runs
  as results, instead of retrying them as crashes and losing their history.
- `format_errors` = OpenHands `AgentErrorEvent`s (invalid tool calls). `agent_s` = first to last event. `env_setup_s` is not recorded.
- Environment: the same as the team. One image (OpenHands agent server on `python:3.11`, no repo dependencies), not
  the 50 per-task SWE-bench images. Each task checks out `base_commit` from the clones in `$FL_WORK/repos`
  (mounted read-only at `/repos`, `git clone --shared`) into `/workspace/<repo>/`. Disk: about 3 GB clones + 2–3 GB image.
  `FL_IMAGE` and `FL_REPOS` turn this on (`oh-benchmarks-fl.patch`). `FORCE_BUILD=1` rebuilds the image.

## Files
| File | What it does |
|---|---|
| `setup_oh.sh` | Clone/patch OpenHands benchmarks (commit `60b3548c`; `setup.sh`'s `93c33d0` is not upstream), vLLM env, model, tasks + repo clones (team scripts), the image |
| `build_fl_image.py` | Builds the one agent-server image on `python:3.11` (`tai4se-fl-agent-server:<sdk sha>`) |
| `serve_vllm_qwen25_base.sh` | vLLM server for the base model on 0.0.0.0:8080 |
| `configs/qwen25coder3b_base.json` | OpenHands LLM config |
| `prompts/fl.j2` | Localization prompt |
| `run_row.sh` | One history row: `swebench-infer` (critic `pass`, 1 critic run) → `convert_oh.py` |
| `patches/oh-benchmarks-fl.patch` | FL mode for OpenHands `run_infer.py`, on top of `../patches/oh-benchmarks.patch` |
| `results/` | 150 records (`C0_none__<history>/`), `summary.csv`, `summary.md`, raw output (`trajectories/`) |
| `convert_oh.py` | OpenHands output → `results/C0_none__<history>/<id>.json` + raw `.jsonl.xz` |
