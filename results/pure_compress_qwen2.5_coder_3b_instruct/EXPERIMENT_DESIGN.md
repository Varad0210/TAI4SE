# Experiment design and results: compress_tool + model, no agent harness

Design: 2026-11-10 (round 1: C0–C6). Round 2 (C7–C9 and the compression records): 2026-11-17.
Branch: `lunxiao-dev-pure-compress` in TAI4SE.
Code: `TAI4SE/fl-pure_compress_qwen2.5_coder_3b_instruct/` (run guide: its `README.md`).
Related experiment: `results/swe_qwen2.5_coder_3b_instruct/` (the same tasks, model, and tools inside SWE-agent).

**Use in the final report.** The report uses C0–C5 at `main-10k` and the C10 raw-source run (`raw-95pct/`,
code `run_raw.py`). C6–C9 and the `extra-20k` level are extra runs that the report does not use.
`analysis/README.md` maps each table and figure of the report to its data.

## 1. Research question

Can a small model find the gold file from the issue and a compressed view of the repository alone, with no agent harness? How does this compare with the same model inside SWE-agent? Does a larger tool budget help when the model cannot search?

Round 2 puts the focus on the compression step itself:

- BM25 is a **ranking**, not a compression: without any model, it already puts the gold file near the top. So we treat the ranking and the compression format as two separate factors (§3.1).
- Does the C6 graph help because of the BM25 selection or because of the graph layout? C7 keeps the layout and makes the selection random (§3.3).
- Does pruning tokens *inside* the view beat cutting files at the budget? C8 and C9 prune a 4× view with LLMLingua-2 (§3.4).
- We record the input, the inside and the output of every compression step (§6.2).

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

**10 compress_tool conditions × 2 budget levels.** Round 1: C0–C6, 700 runs. Round 2: C7 (45 tasks × 3 seeds per level) and C8, C9 (50 tasks per level), 470 runs.

### 3.1 compress_tool condition: ranking × format

| Ranking \ Format | Paths | File signatures | Method signatures | Method graph | Pruned file signatures |
|---|---|---|---|---|---|
| None (issue only) | C0 | | | | |
| Path order (no ranking) | C1 | C2 | – | – | **C8** |
| BM25 | C3 | C4 | C5 | C6 | **C9** |
| Random + gold (oracle) | – | – | – | **C7** | – |

C0–C6 are the same 7 conditions as the SWE-agent experiment. Same rules: k = 100 (tool default), test files removed, C1 and C2 cut by the runner at the budget in sorted path order (complete file blocks), C3–C6 cut by the tools. The two empty cells of the path-order row are not useful: without a ranking, method signatures are close to C2.

### 3.2 Budget level

| Level | Tool budget (tiktoken `o200k_base`) | Contexts |
|---|---|---|
| `main-10k` | 10,000 | C0–C6: the contexts of the SWE-agent experiment, without change. So the tool output is identical, and the two experiments can be compared directly. |
| `extra-20k` | 20,000 | Built again with the same tool calls and cut rule. |

Why 20K: without an agent, the context holds only the system prompt, the issue, and the tool output, so there is free space. The model's window is fixed at 32K, so it cannot grow. 20K leaves a margin for long issues and for the difference between the `o200k_base` and Qwen tokenizers. A budget near 28K would overflow on some tasks.

Expected effect: C1 and C2 change most (more repo coverage). C3 and C4 change little, because with k = 100 most tasks use much less than 10K. C5 and C6 change on large repos.

### 3.3 C7: random method graph (control for C6)

`compress_tool/graph_random.py`. Only the selection of the rows changes. The links, bridges, budget rule and layout are the same as C6.

- **Rows:** for each task and level, C7 has the same number of rows as C6, and the same number of gold-file methods as C6 shows (rows + bridges; median 9, range 1–50). The gold-file methods are a random sample of the methods of the gold file. The other rows are a random sample of all other methods (test files removed). The issue is not used.
- **Order:** the rows are shuffled, so the position of the gold file is random.
- **Bridges and links:** the C6 rule (at most 10 bridges, at most 3 links per row). Random rows seldom call each other, so C7 has fewer links than C6. This is part of the effect of a random selection.
- **Tasks:** C7 includes the gold file, so it is an oracle condition. It runs **only on the tasks where C6 shows the gold file** at that level (45 of 50). Compare it with C6 on the same tasks, not with C6 on all 50.
- **Seeds:** 3 seeds (0, 1, 2) per task, one model call each. The summary gives the mean over the seeds. Each seed has its own record.

### 3.4 C8, C9: token pruning (LLMLingua-2)

`compress_tool/token_prune.py`, model `microsoft/llmlingua-2-xlm-roberta-large-meetingbank` (token classification, trained on meeting transcripts).

- **Input view:** 4× the budget (40K for `main-10k`, 80K for `extra-20k`). C8: all file signatures in path order, cut at complete file blocks (C2 order). C9: BM25 file signatures with k = 1,000, so that the input can fill 4× the budget (C4 order).
- **Pruning:** every path line stays as it is, so no file is removed. LLMLingua-2 prunes the signature rows of each file to fit the budget (context-level filter off, newline forced). The rows are indented again by two spaces, because the pruner removes leading spaces.
- **Ratio:** nominal 4×. The rate is corrected until the tiktoken count fits the budget (within 3 %). The actual ratio is lower when the repository view is smaller than 4× the budget, and a view that fits the budget is not pruned (ratio 1). The summary shows the actual ratio for each condition.
- **Comparisons:** C8 vs C2 (no ranking) and C9 vs C4 (BM25), at the same budget.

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

### 6.1 Model runs

One JSON file per run: `<level>/<cond>_<name>/<instance_id>.json` (C7: `<level>/C7_random_graph/seed<n>/<instance_id>.json`). There is no trajectory. Each record has `instance_id`, `model_name`, `target` (= hit@1), `exit_status`, `response` (the raw model answer), `finish_reason`, `error`, `submitted_files`, `gold_files`, `condition` (tool, level, budget, decoding, `harness: none`, code version), `context` (token count, cut, files kept, gold in context and its rank), `metrics`, and `cost`. `<level>/summary.csv` has one row per run, and `<level>/summary.md` has one row per cell, a compression-step table, and a pruning table.

### 6.2 Compression records

One JSON record per (task, condition, level, seed), made by `build_compression.py`. The full records are in `compression/<level>/<cond>_<name>.tar.xz`, and `compression/<level>/compression.csv` has one row per record without the text.

| Part | Content |
|---|---|
| Task | repo, base commit, gold files, issue tokens |
| Input | the repository at the commit: files, Python files, test files removed, indexed methods, source tokens |
| Parameters | tool, budget, k, seed, bridges, links, pruning settings |
| Ranking (before the cut) | kind, number of candidates, gold rank, the top 100 files or methods with their BM25 scores (C7: the selected rows) |
| Output | the text, token count, files kept, gold in output and its rank, top files |
| Compression | view tokens before the cut, output tokens, ratio to the view, ratio to the source, where the gold file was lost: `ranking`, `input_budget`, `budget` or `pruning` |
| Tool counts | dropped for budget, bridges, links, gold rows (C6, C7) |
| Pruning (C8, C9) | the input view text, input tokens, path tokens, LLMLingua-2 rate, attempts, actual ratio |

The C1–C6 text of the round-2 records was checked to be identical to the contexts of round 1. So the round-1 runs stay valid and were not run again.

## 7. Deployment on ARC

One job on one `rtx4060ti16g` node (the same GPU type as the SWE-agent runs). The job first builds the compression records (CPU, then LLMLingua-2 on the GPU, then the check against round 1, then the export). Then it starts vLLM, runs both levels with 16 parallel requests, and writes the summaries. Email at END and FAIL.

## 8. Threats to validity

- **Prompt format:** a 3B model can ignore the answer format. We record `format_ok` and the raw response.
- **Tokenizer difference:** the budget uses `o200k_base`, not the Qwen tokenizer.
- **Contamination:** the model can know famous repos from training. C0 shows this effect.
- **One repeat, greedy decoding:** the results do not show the sampling variance.
- **C7 is an oracle:** it always includes the gold file. It answers a question about selection, not a method that can be used. It runs on 45 tasks only.
- **Pruning model domain:** LLMLingua-2 was trained on meeting transcripts, not on code. It removes keywords and punctuation from signatures.
- **Comparison with SWE-agent:** the prompts are different (one answer vs. many steps), and the SWE-agent prompt also lists tools. The tool output and the model settings are the same.

## 9. Results (round 1: C0–C6)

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

## 10. Conclusions (round 1: C0–C6)

1. **The 3B model does not need the agent harness for this task.** One call with the issue and a ranked view (C3–C6) finds the gold file in 26–28 of 50 tasks. This is as good as or better than the same model in SWE-agent with the fixed interface (22–27), and much better than SWE-agent with its original interface (6–14). It is also much cheaper: one call of about 1.4K–10K prompt tokens and 5–13 s, compared with about 13 steps and 125K tokens per SWE-agent run.
2. **The harness helps only when the view is incomplete.** C2 (all signatures, cut at the budget) is the only tool where SWE-agent is clearly better (15.7 vs 11). Its view holds the gold file in only 10 of 50 tasks, so the agent must search. Without a harness, C2 is even worse than no view (C0).
3. **A short ranked view is the best context.** The BM25 tools (C3–C6) beat the complete path list (C1, 19), although C1 contains the gold file in 49 of 50 tasks. When the gold file is in the view, the model picks it as first file in about 55–65 % of the tasks for C3–C6, but in only 37 % for C1.
4. **A larger budget helps only where it adds the gold file.** 20K raises the sum from 154 to 163. The clear gain is C4 (26 → 32; gold in context 41 → 46). C2 gains 3 tasks, which is near the noise. The cost doubles the prompt for C2 and C4 (and C2 latency grows from 15 s to 94 s).
5. **The model answers from memory.** With the issue only (C0), it finds 16 of 50 gold files, and half of its paths do not exist. Part of every score can come from training data on these well-known repositories.
6. **Limits:** one 3B model, 50 tasks, one greedy run per cell, and about ±2 tasks of run-to-run noise per cell.

## 11. Results (round 2: C7–C9)

Run on 2026-11-17: one job on one `rtx4060ti16g` node, 3 h 7 min (compression records about 2.5 h, mostly LLMLingua-2 at 80K tokens; 470 model calls about 30 min). All 470 runs have a valid `FILES:` answer, with no errors and no context overflows. The check passed: the C1–C6 text of all 600 round-2 records is the same as in round 1, so the round-1 runs were not run again.

### 11.1 C7: random graph vs. C6 BM25 graph, on the 45 tasks where C6 shows the gold file

hit@1 out of 45. Paired by task, exact McNemar test.

| Level | C6 BM25 graph | C7 seed 0 | C7 seed 1 | C7 seed 2 | **C7 mean (sd)** | C7 vs C6 per seed (wins/losses, p) |
|---|---|---|---|---|---|---|
| `main-10k` | 26 | 26 | 33 | 28 | **29.0 (3.6)** | +7/−7 p=1.00; +11/−4 p=0.12; +8/−6 p=0.79 |
| `extra-20k` | 27 | 25 | 32 | 27 | **28.0 (3.6)** | +6/−8 p=0.79; +10/−5 p=0.30; +6/−6 p=1.00 |

- No seed is significantly different from C6. The spread between the seeds (25–33) is larger than the C6–C7 difference.
- In C6 the gold file is often near the top (median rank 2, rank 1 in 22 tasks). In C7 it is at a random place (median rank 7, rank 1 in 4 tasks), and the view has more files (median 66 vs 41). The model still finds it as often, so it does not depend on the position.
- hit@3–10 are lower for C7 (0.67–0.69 vs 0.76–0.80): random rows give no useful second guesses.

### 11.2 C8, C9: token pruning vs. the cut at the budget

hit@1 out of 50. "Gold in view" is the number of tasks where the gold file is in the tool output. "Hit when gold in view" is hit@1 on these tasks.

| Level | Pair | hit@1 | wins/losses (p) | Gold in view | Hit when gold in view |
|---|---|---|---|---|---|
| `main-10k` | C2 → **C8** (path order) | 11 → 17 | +7/−1 (p=0.07) | 10 → 17 | 4/10 → 8/17 |
| `main-10k` | C4 → **C9** (BM25) | 26 → 26 | +5/−5 (p=1.00) | 41 → 49 | 26/41 → 26/49 |
| `extra-20k` | C2 → **C8** (path order) | 14 → 14 | +2/−2 (p=1.00) | 12 → 38 | 6/12 → 12/38 |
| `extra-20k` | C4 → **C9** (BM25) | 32 → 28 | +0/−4 (p=0.13) | 46 → 49 | 32/46 → 28/49 |

Compression step (medians; from `compression/<level>/compression.csv` and the tables in `<level>/summary.md`):

| Level | Cond | Input tokens | Output tokens | Actual ratio (range) | Files in view (vs. cut view) | Pruned tasks | Tool time |
|---|---|---|---|---|---|---|---|
| `main-10k` | C8 | 39,509 | 9,754 | 4.00 (1.00–4.43) | 310 (C2: 125) | 47 | 31 s |
| `main-10k` | C9 | 39,808 | 9,738 | 4.08 (1.00–4.29) | 92 (C4: 16) | 47 | 22 s |
| `extra-20k` | C8 | 78,606 | 19,465 | 4.00 (1.00–4.62) | 450 (C2: 232) | 46 | 57 s |
| `extra-20k` | C9 | 79,690 | 19,190 | 4.10 (1.00–4.55) | 265 (C4: 38) | 46 | 64 s |

- 3 (`main-10k`) and 4 (`extra-20k`) small repositories fit the budget without pruning (ratio 1).
- Pruning never removed a gold file. Every loss is before the pruner: C8 loses the gold file at the 4× input budget (33 tasks at 10K, 12 at 20K), and C9 loses it in 1 task.
- For comparison, the cut at the budget removes the gold file in 40 (C2) and 7 (C4) tasks at 10K.

## 12. Conclusions (round 2: C7–C9)

1. **BM25 helps by recall, not by the choice of the other rows.** If the gold file is in the view, a random set of other methods (C7) is as good as the BM25 set (C6): 29.0 and 28.0 vs 26 and 27 of 45, with no significant difference. So the value of the BM25 graph is that it puts the gold file in the view (45 of 50). Its links and nearby methods do not help the model choose.
2. **The model identifies the gold file by its content, not by its position.** In C7 the gold file is seldom first (4 of 45), but the model picks it as often as in C6, where it is often first.
3. **Token pruning raises coverage but not accuracy.** At the same budget, the pruned views show 2–7× more files and contain the gold file more often (C8: 17 and 38 vs 10 and 12; C9: 49 vs 41 and 46). But the model turns less of this coverage into hits. hit@1 does not improve significantly in any pair (C8 vs C2: +6 at 10K, p=0.07, and 0 at 20K; C9 vs C4: 0 at 10K, and −4 at 20K, p=0.13).
4. **Pruning loses the detail that the model uses.** When both views contain the gold file, the cut view is as good or better (C4 vs C9 at 20K: 32 vs 28 on 46 tasks). LLMLingua-2 was trained on meeting text. It removes keywords and parts of names, so the rows of the gold file are harder to recognize.
5. **Pruning is costly for the compression step.** It takes 22–64 s per task on the GPU, compared with less than 3 s for every other tool.
6. **The order of the factors:** whether the gold file is in the view (ranking, budget) matters much more than how the view is formatted or compressed. The short BM25 views (C3, C5, C6) give 26–28 of 50 with 1.4K–4.4K prompt tokens. Only C4 at 20K is higher (32), with about 20K tokens.
7. **Limits:**
   - one 3B model and 50 tasks;
   - C7 is an oracle on 45 tasks, and its seed spread is about ±3.6;
   - about ±2 tasks of vLLM noise per cell;
   - one pruning model, with no code-specific variant.
