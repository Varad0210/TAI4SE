# Experiment design and results: compress_tool + model, no agent harness

Design: 2026-11-10. Branch: `lunxiao-dev-pure-compress` in TAI4SE.
Code: `TAI4SE/fl-pure_compress_qwen2.5_coder_3b_instruct/` (run guide: its `README.md`).
Related experiment: `results/swe_qwen2.5_coder_3b_instruct/` (the same tasks, model, and tools inside SWE-agent).

## 1. Research question

Can a small model find the gold file from the issue and a compressed view of the repository alone, with no agent harness? How does this compare with the same model inside SWE-agent? Does a larger tool budget help when the model cannot search?

We measure only **file-level fault localization**. Repair, patching, and tests are out of scope.

## 2. Fixed parts

Most parts are the same as in the SWE-agent experiment.

| Item | Value |
|---|---|
| Benchmark | SWE-bench Lite (`princeton-nlp/SWE-bench_Lite`, split `test`) |
| Tasks | The 50 tasks in `TAI4SE/50-tasks.txt` (the same as the SWE-agent experiment) |
| Gold label | The file that the gold `patch` changes. Each Lite task changes exactly one `.py` file. |
| Harness | **None.** One chat-completion call per run. The model cannot call tools, open files, or run commands. |
| Model | `Qwen/Qwen2.5-Coder-3B-Instruct`, bf16, served by vLLM, 32,768-token window (the model's native window) |
| Decoding | temperature 0, top_p 1.0, seed 0, 4,096 output tokens |
| Input limit | 28,672 tokens (32,768 − 4,096), the same as the SWE-agent runs |
| Repeats | 1 |

## 3. Factors

**7 compress_tool conditions × 2 budget levels = 14 cells. 50 tasks per cell gives 700 runs.**

### 3.1 compress_tool condition

The same 7 conditions as the SWE-agent experiment (C0 issue only; C1 all paths; C2 all signatures; C3 BM25 paths; C4 BM25 signatures; C5 BM25 methods; C6 BM25 graph). Same rules: k = 100 (tool default), test files removed, C1 and C2 cut by the runner at the budget in sorted path order, C3–C6 cut by the tools.

### 3.2 Budget level

| Level | Tool budget (tiktoken `o200k_base`) | Contexts |
|---|---|---|
| `main-10k` | 10,000 | The contexts of the SWE-agent experiment, without change. So the tool output is identical, and the two experiments can be compared directly. |
| `extra-20k` | 20,000 | Built again with the same tool calls and cut rule (`build_contexts_budget.py`). |

Why 20K: without an agent, the context holds only the system prompt, the issue, and the tool output, so there is free space. The model's window is fixed at 32K, so it cannot grow. 20K leaves a margin for long issues and for the difference between the `o200k_base` and Qwen tokenizers. A budget near 28K would overflow on some tasks.

Expected effect: C1 and C2 change most (more repo coverage). C3 and C4 change little, because with k = 100 most tasks use much less than 10K. C5 and C6 change on large repos.

## 4. Task prompt

- System: the model reads an issue and names the file that must change. It cannot run commands or open files.
- User: the repository name, the issue, the tool output in `<repository_view>` (not for C0), and the task.
- Answer format: `REASONING:` (short), then `FILES:` with one path per line, most likely first, at most 10.
- Only the text after the last `FILES:` mark counts. Paths are normalized in the same way as in the SWE-agent experiment.

## 5. Metrics

### 5.1 Localization (per run)

| Metric | Definition |
|---|---|
| **`hit@1`** | Main metric: 1 if the first file is the gold file, else 0. Reported over all 50 tasks. |
| `hit@k` (k = 3, 5, 10), `rr` | Recorded only |
| `n_submitted` | Number of files in the answer |
| `valid_path_rate` | Part of the submitted files that exist in the repo at `base_commit`. The model cannot check paths, so it can name files that do not exist. |
| `top1_valid`, `top1_in_context` | The first file exists in the repo / is in the tool output |
| `format_ok` | The answer has a `FILES:` mark |
| `exit_status` | `submitted`, `no_files` (mark but no path), `format_error` (no mark), `context_overflow`, or `error` |
| `gold_in_context` | The gold file is in the tool output. Without an agent, this is an upper bound for hit@1, except for answers from memory (C0 shows this effect). |

### 5.2 Cost (per run)

`prompt_tokens`, `completion_tokens`, `total_tokens` (from vLLM, Qwen tokenizer), `tool_s` (compress tool time), `latency_s` (model call), `total_s`.

## 6. Record format

One JSON file per run: `<level>/<cond>_<name>/<instance_id>.json`. There is no trajectory. Each record has `instance_id`, `model_name`, `target` (= hit@1), `exit_status`, `response` (the raw model answer), `finish_reason`, `error`, `submitted_files`, `gold_files`, `condition` (tool, level, budget, decoding, `harness: none`, code version), `context` (token count, cut, files kept, gold in context and its rank), `metrics`, and `cost`. `<level>/summary.csv` has one row per run, and `<level>/summary.md` has one row per cell.

## 7. Deployment on ARC

One Slurm job on one exclusive `rtx4060ti16g` node (the same GPU type as the SWE-agent runs). The job starts vLLM, builds the 20K contexts on the CPU at the same time, runs both levels with 16 parallel requests, and writes the summaries. Email at END and FAIL.

## 8. Threats to validity

- **Prompt format:** a 3B model can ignore the answer format. We record `format_ok` and the raw response.
- **Tokenizer difference:** the budget uses `o200k_base`, not the Qwen tokenizer.
- **Contamination:** the model can know famous repos from training. C0 shows this effect.
- **One repeat, greedy decoding:** the results do not show the sampling variance.
- **Comparison with SWE-agent:** the prompts are different (one answer vs. many steps), and the SWE-agent prompt also lists tools. The tool output and the model settings are the same.

## 9. Results

To be added.
