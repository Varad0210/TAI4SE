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

One job on one `rtx4060ti16g` node (the same GPU type as the SWE-agent runs). The job starts vLLM, builds the 20K contexts on the CPU at the same time, runs both levels with 16 parallel requests, and writes the summaries. Email at END and FAIL.

## 8. Threats to validity

- **Prompt format:** a 3B model can ignore the answer format. We record `format_ok` and the raw response.
- **Tokenizer difference:** the budget uses `o200k_base`, not the Qwen tokenizer.
- **Contamination:** the model can know famous repos from training. C0 shows this effect.
- **One repeat, greedy decoding:** the results do not show the sampling variance.
- **Comparison with SWE-agent:** the prompts are different (one answer vs. many steps), and the SWE-agent prompt also lists tools. The tool output and the model settings are the same.

## 9. Results

Run on 2026-11-10: one node (`rtx4060ti16g`), both levels in about 1 h. 700 runs: all have a valid `FILES:` answer. There are no errors and no context overflows.

### 9.1 hit@1 and run outcome

Out of 50 tasks per cell.

| Tool | hit@1 `main-10k` | hit@1 `extra-20k` | Gold in context (10k / 20k) | Valid path rate (10k) | Median prompt tokens (10k / 20k) |
|---|---|---|---|---|---|
| C0 baseline | 16 | 16 | – | 0.51 | 468 / 468 |
| C1 all paths | 19 | 20 | 49 / 50 | 0.76 | 8,421 / 8,421 |
| C2 all signatures | 11 | 14 | 10 / 12 | 0.70 | 10,191 / 20,152 |
| C3 BM25 paths | 28 | 27 | 48 / 48 | 0.94 | 1,400 / 1,400 |
| C4 BM25 signatures | 26 | 32 | 41 / 46 | 0.89 | 10,064 / 20,046 |
| C5 BM25 methods | 27 | 26 | 45 / 45 | 0.93 | 2,854 / 2,854 |
| C6 BM25 graph | 27 | 28 | 45 / 45 | 0.96 | 4,360 / 4,360 |
| **Sum** | **154** | **163** | | | |

- The 20K budget changed the context only for C2 (47 tasks), C4 (47), and C1 (1). For C3, C5, and C6, the output with k = 100 already fits under 10K, so the two levels have the same context.
- **Run-to-run noise:** 255 runs had exactly the same prompt at both levels. In 15 of them the first file changed, and in 8 the hit@1 changed (vLLM batching). Thus a difference of about ±2 per cell is noise.
- 51 (`main-10k`) and 54 (`extra-20k`) answers reached the 4,096 output-token limit, because the model repeated its file list. The list before the repetition is still scored.

Per-cell tables with all metrics are in `main-10k/summary.md` and `extra-20k/summary.md`.

### 9.2 Comparison with SWE-agent

Same tasks, model, decoding, and 10K tool output. hit@1 out of 50. SWE-agent values are the mean over its 3 history processors.

| Tool | SWE-agent `original` | SWE-agent `path_compatible` | No harness `main-10k` |
|---|---|---|---|
| C0 | 3.7 | 11.7 | 16 |
| C1 | 9.0 | 15.7 | 19 |
| C2 | 7.3 | 15.7 | 11 |
| C3 | 13.0 | 22.0 | 28 |
| C4 | 13.7 | 25.3 | 26 |
| C5 | 9.0 | 27.3 | 27 |
| C6 | 6.3 | 24.7 | 27 |
| Sum | 62 | 142 | 154 |

## 10. Conclusions

1. **The 3B model does not need the agent harness for this task.** One call with the issue and a ranked view (C3–C6) finds the gold file in 26–28 of 50 tasks. This is as good as or better than the same model in SWE-agent with the fixed interface (22–27), and much better than SWE-agent with its original interface (6–14). It is also much cheaper: one call of about 1.4K–10K prompt tokens and 5–13 s, compared with about 13 steps and 125K tokens per SWE-agent run.
2. **The harness helps only when the view is incomplete.** C2 (all signatures, cut at the budget) is the only tool where SWE-agent is clearly better (15.7 vs 11). Its view holds the gold file in only 10 of 50 tasks, so the agent must search. Without a harness, C2 is even worse than no view (C0).
3. **A short ranked view is the best context.** The BM25 tools (C3–C6) beat the complete path list (C1, 19), although C1 contains the gold file in 49 of 50 tasks. When the gold file is in the view, the model picks it as first file in about 55–65 % of the tasks for C3–C6, but in only 37 % for C1.
4. **A larger budget helps only where it adds the gold file.** 20K raises the sum from 154 to 163. The clear gain is C4 (26 → 32; gold in context 41 → 46). C2 gains 3 tasks, which is near the noise. The cost doubles the prompt for C2 and C4 (and C2 latency grows from 15 s to 94 s).
5. **The model answers from memory.** With the issue only (C0), it finds 16 of 50 gold files, and half of its paths do not exist. Part of every score can come from training data on these well-known repositories.
6. **Limits:** one 3B model, 50 tasks, one greedy run per cell, and about ±2 tasks of run-to-run noise per cell.
