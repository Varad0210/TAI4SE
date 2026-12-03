# extra-20k

## Model runs

Medians for tokens and latency. C7 (random rows + gold-file rows, the C6 counts of each task) runs only on the tasks where C6 shows the gold file at this level, with one run per seed. Its mean row is the mean over the seeds; compare it with the C6 row on the same tasks, not with the C6 row on all 50 tasks.

| cell | n | hit@1 (count) | hit@1 | hit@3 | hit@5 | hit@10 | submitted | format_error | context_overflow | gold in context | valid path rate | prompt tokens | output tokens | latency s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0_none | 50 | 16 | 0.32 | 0.32 | 0.38 | 0.40 | 50 | 0 | 0 | – | 0.51 | 468 | 84 | 3.4 |
| C1_file_paths | 50 | 20 | 0.40 | 0.44 | 0.44 | 0.44 | 50 | 0 | 0 | 50 | 0.79 | 8421 | 86 | 15.3 |
| C2_file_signatures | 50 | 14 | 0.28 | 0.32 | 0.32 | 0.32 | 50 | 0 | 0 | 12 | 0.71 | 20152 | 86 | 94.3 |
| C3_bm25_paths | 50 | 27 | 0.54 | 0.66 | 0.70 | 0.70 | 50 | 0 | 0 | 48 | 0.95 | 1400 | 92 | 6.5 |
| C4_bm25_signatures | 50 | 32 | 0.64 | 0.68 | 0.68 | 0.68 | 50 | 0 | 0 | 46 | 0.91 | 20046 | 82 | 33.4 |
| C5_bm25_methods | 50 | 26 | 0.52 | 0.58 | 0.58 | 0.60 | 50 | 0 | 0 | 45 | 0.94 | 2854 | 86 | 8.8 |
| C6_bm25_graph | 50 | 28 | 0.56 | 0.70 | 0.72 | 0.72 | 50 | 0 | 0 | 45 | 0.94 | 4360 | 88 | 7.2 |
| C7_random_graph seed0 | 45 | 25 | 0.56 | 0.62 | 0.62 | 0.62 | 45 | 0 | 0 | 45 | 0.85 | 3749 | 82 | 12.3 |
| C7_random_graph seed1 | 45 | 32 | 0.71 | 0.73 | 0.73 | 0.73 | 45 | 0 | 0 | 45 | 0.94 | 3777 | 86 | 5.7 |
| C7_random_graph seed2 | 45 | 27 | 0.60 | 0.64 | 0.64 | 0.64 | 45 | 0 | 0 | 45 | 0.88 | 3776 | 89 | 7.9 |
| **C7_random_graph mean of 3 seeds** | 45 | **28.0** (sd 3.6) | 0.62 | 0.67 | 0.67 | 0.67 | 45.0 | – | – | 45.0 | 0.89 | – | – | – |
| C6_bm25_graph on the same 45 tasks | 45 | 27 | 0.60 | 0.76 | 0.78 | 0.78 | 45 | 0 | 0 | 45 | 0.94 | 4368 | 88 | 7.3 |
| C8_pruned_signatures | 50 | 14 | 0.28 | 0.30 | 0.30 | 0.30 | 50 | 0 | 0 | 38 | 0.71 | 19875 | 86 | 70.4 |
| C9_pruned_bm25_signatures | 50 | 28 | 0.56 | 0.56 | 0.60 | 0.60 | 50 | 0 | 0 | 49 | 0.84 | 19692 | 80 | 70.4 |

## Compression step (input and output of the tool)

View tokens = the view before the budget cut (top k with no budget; all files for C1/C2; the 4× input view for C8/C9). Ratio = view tokens / output tokens. Medians, except the counts. C7 counts are summed over its seeds.

| cond | ranking | n | view tokens | output tokens | ratio | files kept | gold in candidates | gold in output | lost: ranking | lost: input budget | lost: budget | lost: pruning | tool s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0_none | none | 50 | 0 | 0 | – | 0 | – | – | 0 | 0 | 0 | 0 | 0.0 |
| C1_file_paths | path_order | 50 | 7898 | 7898 | 1.0 | 782 | 50 | 50 | 0 | 0 | 0 | 0 | 0.0 |
| C2_file_signatures | path_order | 50 | 101074 | 19664 | 5.1 | 232 | 50 | 12 | 0 | 0 | 38 | 0 | 0.5 |
| C3_bm25_paths | bm25_file | 50 | 898 | 898 | 1.0 | 100 | 48 | 48 | 2 | 0 | 0 | 0 | 0.5 |
| C4_bm25_signatures | bm25_file | 50 | 41382 | 19573 | 2.1 | 38 | 48 | 46 | 2 | 0 | 2 | 0 | 0.7 |
| C5_bm25_methods | bm25_method | 50 | 2097 | 2097 | 1.0 | 36 | 45 | 45 | 5 | 0 | 0 | 0 | 1.5 |
| C6_bm25_graph | bm25_method | 50 | 3571 | 3571 | 1.0 | 41 | 45 | 45 | 5 | 0 | 0 | 0 | 2.1 |
| C7_random_graph | random_gold | 135 | 2882 | 2882 | 1.0 | 69 | 135 | 135 | 0 | 0 | 0 | 0 | 1.3 |
| C8_pruned_signatures | path_order | 50 | 78606 | 19465 | 4.0 | 450 | 50 | 38 | 0 | 12 | 0 | 0 | 57.3 |
| C9_pruned_bm25_signatures | bm25_file | 50 | 79690 | 19190 | 4.1 | 265 | 50 | 49 | 0 | 1 | 0 | 0 | 63.5 |

## Pruning (C8, C9): LLMLingua-2 prunes a 4× view to the budget

Nominal ratio 4× = 80,000 input tokens → 20,000 output tokens. The actual ratio is lower when the repository view is smaller than the input budget. An input that fits the budget is not pruned (ratio 1).

| cond | n | pruned | input tokens (median) | input tokens (range) | output tokens (median) | actual ratio (median) | actual ratio (range) | LLMLingua-2 rate (median) | attempts (median) | gold in input | gold in output |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C8_pruned_signatures | 50 | 46 | 78606 | 6472–79757 | 19465 | 4.00 | 1.00–4.62 | 0.155 | 3 | 38 | 38 |
| C9_pruned_bm25_signatures | 50 | 46 | 79690 | 6472–80000 | 19190 | 4.10 | 1.00–4.55 | 0.168 | 6 | 49 | 49 |
