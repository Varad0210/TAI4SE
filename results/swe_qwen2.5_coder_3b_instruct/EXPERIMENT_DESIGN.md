# Experiment design and results: compress_tool × history processor × interface for agentic fault localization

Design: 2026-11-07. Runs: 2026-11-08 (`original`) and 2026-11-09 (`path_compatible`). Branch: `lunxiao-1107` in TAI4SE. Code: `TAI4SE/fl-swe_qwen2.5_coder_3b_instruct/` (run guide: `fl-swe_qwen2.5_coder_3b_instruct/README.md`).

## 1. Research question

Does a static compressed view of the repository, given to a small coding agent at the start, help the agent find the gold file? What does it cost? How do the harness choices (history processor, tool interface) change the answer?

We measure only **file-level fault localization**: can the agent name the file that the fix must change? Repair, patching, and tests are out of scope.

## 2. Fixed parts

| Item | Value |
|---|---|
| Benchmark | SWE-bench Lite (`princeton-nlp/SWE-bench_Lite`, split `test`) |
| Tasks | The 50 tasks in `TAI4SE/50-tasks.txt` (stratified over 12 repos) |
| Gold label | The file that the gold `patch` changes. Each Lite task changes exactly one `.py` file. |
| Harness | SWE-agent at commit `3ea751c` + `patches/swe-agent.patch` + `patches/swe-agent-lunxiao.patch` |
| Model | `Qwen/Qwen2.5-Coder-3B-Instruct`, bf16, served by vLLM, 32,768-token window |
| Decoding | temperature 0, top_p 1.0, 4,096 output tokens per call |
| Step limit | 30 model calls per task (`per_instance_call_limit`) |
| Action format | `tool_required_thought`: function calling with `tool_choice: required` (vLLM guided decoding), and a required `thought` argument in every tool. Chosen after a 5-task pilot: plain function calling and `thought_action` gave no valid submissions with this model. |
| Input limit | `max_input_tokens` = 28,672 (32,768 − 4,096) |
| Repeats | 1 |

## 3. Factors

Full factorial design: **7 compress_tool conditions × 3 history processors = 21 cells. 50 tasks per cell gives 1,050 trajectories per interface.** The full grid was run with 2 interfaces (section 3.3), so there are 2,100 trajectories in total.

### 3.1 compress_tool condition (how the tool output is given)

The tool runs before the agent starts. Its output goes into the first user message, after the issue text. The agent cannot call the tool.

| ID | Function | Content |
|---|---|---|
| C0 | none | Issue text only (baseline) |
| C1 | `file_path.list_file_paths` | All repo `.py` paths, sorted |
| C2 | `file_signature.extract_file_signatures` | All paths with class/function signatures |
| C3 | `bm25_prefilter.bm25_file_paths` | BM25 top-k file paths |
| C4 | `bm25_prefilter.bm25_file_signatures` | BM25 top-k files with signatures |
| C5 | `ast_search.bm25_method_signatures` | BM25 top-k method signatures |
| C6 | `graph_search.bm25_method_graph` | C5 + call/override links and bridges |

Rules for all conditions:
- Token budget: **10,000 tokens** (tiktoken `o200k_base`). This is the default `max_tokens` of the BM25 tools.
- k: the tool default, **k = 100** files (C3, C4) or methods (C5, C6). The budget is a maximum. For example, C3 on django uses only about 800 tokens.
- Test files are removed (`include_tests=False`). None of the 300 Lite gold files is a test file.
- C3–C6 remove low-ranked items until the text fits. C1 and C2 have no ranking. The tools do not cut them, so the runner cuts them at the budget in sorted path order.
- For each task, we record `over_budget`, `files_kept`, and `gold_in_context`.

### 3.2 History processor

| Name | What it does |
|---|---|
| `none` | Full history. Each tool output is capped at 3,000 characters. |
| `mask` | `last_n_observations`, n = 5. Older outputs become a short note. |
| `custom` | `truncate_old_obs`. Keep the last 3 outputs. Cut older outputs to 500 characters. |

The first observation holds the issue and the tool output. No processor may change it:
- `last_n_observations` never removes the first observation (`history_processors.py`, line 155).
- **Bug found:** the original `truncate_old_obs` also cut the first observation. `patches/swe-agent-lunxiao.patch` fixes it, so that it skips the first observation.


### 3.3 Interface (added on 2026-11-08)

The interface is the agent-computer interface: the tool set that the agent can call. It is a harness factor. It was added after the first full run. In that run, 432 of 1,050 runs called `find_file` with a path 10 times or more. `find_file` matches only file names, so a path never matches, and the model sent the same call again until the step limit.

| Name | What changes |
|---|---|
| `original` | SWE-agent's tools as they are. |
| `path_compatible` | Only `find_file` changes (`fl-swe_qwen2.5_coder_3b_instruct/tools/find_file_path_compatible`). If the argument contains `/`, the tool matches it as a path from the repo root (wildcards are allowed), not as a file name. If no file matches, the error message tells how to use the tool. The docstring says that a path is allowed. All other settings are the same as in `original`. |

The runner selects the interface with `FL_INTERFACE` (default `original`). The results of each interface go to a separate folder (`original/` and `path_compatible/`, next to this file). Each record has `condition.interface`.

## 4. Agent task

| Item | Value |
|---|---|
| Prompt | A localization prompt: find the file that must change, then submit. No repair steps. |
| Tools | Read-only: `find_file`, `search_dir`, `search_file`, `open`, `goto`, `scroll_up`, `scroll_down`, and bash. No edit or create commands. |
| End action | `submit_localization`. It takes a ranked list of **up to 10 file paths**. |
| Repo | A fresh git worktree at `base_commit` for each run. At the end, we record if the agent changed the repo (`repo_modified`). |

Note: the agent cannot import or run the repo code, because the container has only Python 3.11 and no repo dependencies. This is acceptable for read-only localization. It is a difference from normal SWE-agent use.

## 5. Metrics

### 5.1 Localization (per trajectory)

**Main metric: `hit@1`** (file level). It is 1 if the first submitted file is the gold file, else 0. We report it over all 50 tasks. We do one greedy run per task, so this is the share of tasks with a correct final answer. We do not call it pass@1, because in SWE-bench papers pass@1 means that the patch passes the tests.

Why hit@1 (decided on 2026-11-08): each Lite task has one gold file, and the agent reads and compares files before it submits. So the submission is a final decision, not a ranked search result. The data agree: 363 of 384 submissions in the `original` run name only 1 file. We keep `hit@k` (k = 3, 5, 10) and the full submitted list in the JSON, but we do not report them as results. The submit tool still accepts up to 10 files, so that all runs use the same tool.

| Metric | Definition |
|---|---|
| `hit@1` | Main metric (see above) |
| `hit@k` (k = 3, 5, 10) | 1 if the gold file is in the top k submitted files, else 0. Recorded only. |
| `rr` | 1 / rank of the gold file. 0 if it is not in the list. Mean over tasks = MRR. |
| `target` | Same as `hit@10` (nebius field). Recorded only. |
| `gold_opened` | 1 if an `open` or `search_file` action, or a bash read command (`cat`, `head`, `sed`, `grep`, ...), names the gold file |
| `overlap_tool_top10` | Part of the submitted files that are also in the tool's top 10 (C3–C6 only) |
| `exit_status` | `submitted`, `no_submit`, `format_error`, `context_overflow`, `step_limit`, or `error` |

A run with no valid submission counts as a miss. We also report the submission rate, because many runs end at the step limit.

### 5.2 Cost (per trajectory)

| Metric | Definition |
|---|---|
| `steps` | Agent turns (one action each) |
| `model_calls` | All LLM calls, format-error retries included |
| `tool_calls` | Actions run in the environment, counted per tool name |
| `format_errors` | `model_calls` − `steps` |
| `total_tokens` | Input + output tokens over all calls, retries included. Counted with the Qwen tokenizer (`custom_tokenizer`). Output tokens do not include tool-call arguments. |
| `env_setup_s` | Container start + worktree checkout |
| `tool_s` | compress_tool run time |
| `agent_s` | Wall time of the `sweagent run` process (main cost metric). It includes about 1–3 s of SWE-agent tool install, which is the same for all conditions. |
| `total_s` | All of the above |

## 6. Trajectory format

The format follows `nebius/SWE-agent-trajectories`. We keep its core fields and add our fields. One JSON file per run: `<interface>/<cond>_<name>__<history>/<instance_id>.json` (next to this file).

```json
{
  "instance_id": "django__django-10914",
  "model_name": "Qwen2.5-Coder-3B-Instruct",
  "target": true,
  "exit_status": "submitted",
  "trajectory": [
    {"role": "system", "system_prompt": "...", "text": null, "mask": false},
    {"role": "user", "text": "<issue + tool output>", "mask": false},
    {"role": "ai", "text": "<thought + action>", "mask": true,
     "thought": "The issue names FILE_UPLOAD_PERMISSIONS.",
     "action": "search_dir \"FILE_UPLOAD\"", "tool": "search_dir",
     "execution_time": 0.42},
    {"role": "user", "text": "<observation>", "mask": false}
  ],
  "submitted_files": ["django/conf/global_settings.py"],
  "gold_files": ["django/conf/global_settings.py"],
  "condition": {"tool": "C4", "history": "mask", "variant": "tool_required_thought", "interface": "path_compatible", "temperature": 0, "step_limit": 30,
                "max_output_tokens": 4096, "tool_budget": 10000,
                "swe_agent": "3ea751c", "tai4se": "<git sha>"},
  "context": {"over_budget": false, "files_kept": 35, "gold_in_context": true},
  "metrics": {"hit@1": 1, "hit@3": 1, "hit@5": 1, "hit@10": 1, "rr": 1.0,
              "gold_opened": true, "overlap_tool_top10": 0.4, "repo_modified": false},
  "cost": {"steps": 12, "model_calls": 13, "tool_calls": {"open": 5, "search_dir": 6},
           "format_errors": 1, "total_tokens": 184230,
           "env_setup_s": 4.1, "tool_s": 3.8, "agent_s": 96.5, "total_s": 104.4}
}
```

- `mask` keeps the nebius meaning: `true` marks the model's own turns. It is not the history processor.
- `generated_patch` and `eval_logs` are removed, because no patch is made.
- The raw SWE-agent `.traj` files are in `<interface>/trajectories/<cell>.tar.xz` (open with `tar -xJf`).
- `<interface>/summary.csv` holds one row per run with the metrics and cost fields. `<interface>/summary.md` holds one row per cell.

## 7. Deployment on ARC

| Item | Value |
|---|---|
| Nodes | `-p rtx4060ti16g` (36 nodes) or `-p rtx5060ti16g` (12 nodes). The GPU is not a GRES, so do not use `--gres`. |
| Job limit | 24 h. One Slurm job per history row (7 cells, 8 workers, exclusive node). A job skips finished tasks, so it can continue after a stop. |
| Docker | Not usable. The client is installed, but the daemon does not run. |
| Container | Singularity 3.7.1. One image from `docker://python:3.11` (the full image, because `-slim` has no git and SWE-agent needs git) + `swe-rex` in a bound venv at `/opt/swerex`. |
| Connection | In each container, `swerex-remote` runs on its own port. SWE-agent connects with its `remote` deployment. |
| Repos | 12 repos cloned once to BeeGFS. A `git worktree` for each run on `/mnt/local`, bound to `/testbed`. |
| Model files | Hugging Face is reachable from the nodes (HTTP 200). The cache is on BeeGFS. |
| Storage | Home has a 40 GB quota. Conda envs, HF cache, images, and results go on BeeGFS. Do not call `sbatch` from BeeGFS. |

In each job: start vLLM, wait until it is ready, run the tasks with several parallel workers, and then stop vLLM.

## 8. Threats to validity

- **Small model and tool calls:** a 3B model can give many format errors. We record `format_errors` and `exit_status` to show this effect.
- **Tokenizer difference:** the budget uses `o200k_base`, not the Qwen tokenizer. Thus the real input size in Qwen tokens can be a little different.
- **No code execution:** the agent cannot run the repo code.
- **Greedy decoding:** vLLM batching can change the output a little between runs.
- **Contamination:** the model can know famous repos from training. C0 shows this effect.
- **One repeat:** the results do not show the sampling variance.
- **Interface runs on different days:** both runs used the same code, model, contexts, and GPU type (`rtx4060ti16g`). Only `find_file` differs.

## 9. Results

### 9.1 hit@1

Out of 50 tasks per cell. Each entry is `original` → `path_compatible`.

| Tool | `none` | `mask` | `custom` | Mean |
|---|---|---|---|---|
| C0 baseline | 3 → 12 | 4 → 12 | 4 → 11 | 3.7 → 11.7 |
| C1 all paths | 9 → 16 | 11 → 16 | 7 → 15 | 9.0 → 15.7 |
| C2 all signatures | 7 → 15 | 8 → 16 | 7 → 16 | 7.3 → 15.7 |
| C3 BM25 paths | 12 → 23 | 15 → 21 | 12 → 22 | 13.0 → 22.0 |
| C4 BM25 signatures | 13 → 24 | 15 → 27 | 13 → 25 | 13.7 → 25.3 |
| C5 BM25 methods | 8 → 28 | 8 → 26 | 11 → 28 | 9.0 → 27.3 |
| C6 BM25 graph | 6 → 25 | 6 → 26 | 7 → 23 | 6.3 → 24.7 |
| **Sum over tools** | 58 → 143 | 67 → 144 | 61 → 140 | |

Total: **186 → 427** of 1,050.

### 9.2 Run outcome and cost

| All 1,050 runs | `original` | `path_compatible` |
|---|---|---|
| Submitted | 384 | 797 |
| Step limit (30) | 575 | 191 |
| Context overflow (`none` row only) | 34 | 45 |
| No submit / format error / error | 46 / 8 / 3 | 15 / 2 / 0 |
| Mean steps | 21.4 | 13.4 |
| Mean total tokens | 172,936 | 124,821 |
| Mean `agent_s` | 111 | 89 |

Per-cell tables (with tokens and time) are in `original/summary.md` and `path_compatible/summary.md`.

## 10. Conclusions

1. **The tool interface has the largest effect.** One change to one tool (`find_file` accepts a path) raises hit@1 from 186 to 427 of 1,050. It also makes the runs shorter and cheaper (8 fewer steps, 28 % fewer tokens, 20 % less wall time). For a small model, the harness interface matters more than the compression method or the history processor.
2. **The interface changes which compression method is best.** With `original`, C3/C4 (BM25 file lists) are best, and C5/C6 (BM25 method lists) are weak. With `path_compatible`, C5/C6 gain the most and reach C4 (about 25–27 of 50). A ranking of compression methods is valid only for the interface that it was measured with.
3. **Compression helps.** With `path_compatible`, the baseline C0 finds about 12 of 50, a full path list (C1) or signature list (C2) about 16, and the BM25-ranked views 22–27. A short ranked view helps much more than a complete list, although the complete path list contains the gold file in 49 of 50 tasks.
4. **The history processor has a small effect.** The sums per row differ by at most 9 (`original`) and 4 (`path_compatible`). Most runs end in fewer than 15 steps, so old observations rarely need to be removed. Only `none` has context overflows.
5. **Limits:** one 3B model, 50 tasks, and one greedy run per cell. 191 `path_compatible` runs still reach the step limit, often by repeating one action (for example an empty `submit_localization`).

