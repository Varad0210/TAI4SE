# main-10k

## Model runs

Medians for tokens and latency. C7 (random rows + gold-file rows, the C6 counts of each task) runs only on the tasks where C6 shows the gold file at this level, with one run per seed. Its mean row is the mean over the seeds; compare it with the C6 row on the same tasks, not with the C6 row on all 50 tasks.

| cell | n | hit@1 (count) | hit@1 | hit@3 | hit@5 | hit@10 | submitted | format_error | context_overflow | gold in context | valid path rate | prompt tokens | output tokens | latency s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0_none | 50 | 16 | 0.32 | 0.32 | 0.38 | 0.38 | 50 | 0 | 0 | – | 0.51 | 468 | 84 | 4.4 |
| C1_file_paths | 50 | 19 | 0.38 | 0.42 | 0.42 | 0.42 | 50 | 0 | 0 | 49 | 0.76 | 8421 | 86 | 13.1 |
| C2_file_signatures | 50 | 11 | 0.22 | 0.28 | 0.32 | 0.32 | 50 | 0 | 0 | 10 | 0.70 | 10191 | 80 | 15.2 |
| C3_bm25_paths | 50 | 28 | 0.56 | 0.68 | 0.72 | 0.72 | 50 | 0 | 0 | 48 | 0.94 | 1400 | 92 | 5.0 |
| C4_bm25_signatures | 50 | 26 | 0.52 | 0.60 | 0.60 | 0.60 | 50 | 0 | 0 | 41 | 0.89 | 10064 | 82 | 12.8 |
| C5_bm25_methods | 50 | 27 | 0.54 | 0.58 | 0.58 | 0.60 | 50 | 0 | 0 | 45 | 0.93 | 2854 | 86 | 5.4 |
| C6_bm25_graph | 50 | 27 | 0.54 | 0.72 | 0.74 | 0.74 | 50 | 0 | 0 | 45 | 0.96 | 4360 | 90 | 6.2 |
| C7_random_graph seed0 | 45 | 26 | 0.58 | 0.64 | 0.64 | 0.64 | 45 | 0 | 0 | 45 | 0.86 | 3749 | 91 | 12.7 |
| C7_random_graph seed1 | 45 | 33 | 0.73 | 0.76 | 0.76 | 0.76 | 45 | 0 | 0 | 45 | 0.94 | 3777 | 86 | 5.7 |
| C7_random_graph seed2 | 45 | 28 | 0.62 | 0.67 | 0.67 | 0.67 | 45 | 0 | 0 | 45 | 0.89 | 3776 | 86 | 6.6 |
| **C7_random_graph mean of 3 seeds** | 45 | **29.0** (sd 3.6) | 0.64 | 0.69 | 0.69 | 0.69 | 45.0 | – | – | 45.0 | 0.90 | – | – | – |
| C6_bm25_graph on the same 45 tasks | 45 | 26 | 0.58 | 0.78 | 0.80 | 0.80 | 45 | 0 | 0 | 45 | 0.96 | 4368 | 91 | 6.2 |
| C8_pruned_signatures | 50 | 17 | 0.34 | 0.38 | 0.38 | 0.38 | 50 | 0 | 0 | 17 | 0.71 | 10160 | 86 | 13.4 |
| C9_pruned_bm25_signatures | 50 | 26 | 0.52 | 0.64 | 0.64 | 0.64 | 50 | 0 | 0 | 49 | 0.92 | 10239 | 82 | 18.6 |

## Compression step (input and output of the tool)

View tokens = the view before the budget cut (top k with no budget; all files for C1/C2; the 4× input view for C8/C9). Ratio = view tokens / output tokens. Medians, except the counts. C7 counts are summed over its seeds.

| cond | ranking | n | view tokens | output tokens | ratio | files kept | gold in candidates | gold in output | lost: ranking | lost: input budget | lost: budget | lost: pruning | tool s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0_none | none | 50 | 0 | 0 | – | 0 | – | – | 0 | 0 | 0 | 0 | 0.0 |
| C1_file_paths | path_order | 50 | 7898 | 7898 | 1.0 | 782 | 50 | 49 | 0 | 0 | 1 | 0 | 0.0 |
| C2_file_signatures | path_order | 50 | 101074 | 9766 | 10.4 | 125 | 50 | 10 | 0 | 0 | 40 | 0 | 0.5 |
| C3_bm25_paths | bm25_file | 50 | 898 | 898 | 1.0 | 100 | 48 | 48 | 2 | 0 | 0 | 0 | 0.4 |
| C4_bm25_signatures | bm25_file | 50 | 41382 | 9391 | 4.4 | 16 | 48 | 41 | 2 | 0 | 7 | 0 | 0.6 |
| C5_bm25_methods | bm25_method | 50 | 2097 | 2097 | 1.0 | 36 | 45 | 45 | 5 | 0 | 0 | 0 | 1.5 |
| C6_bm25_graph | bm25_method | 50 | 3571 | 3571 | 1.0 | 41 | 45 | 45 | 5 | 0 | 0 | 0 | 2.1 |
| C7_random_graph | random_gold | 135 | 2882 | 2882 | 1.0 | 69 | 135 | 135 | 0 | 0 | 0 | 0 | 1.3 |
| C8_pruned_signatures | path_order | 50 | 39509 | 9754 | 4.0 | 310 | 50 | 17 | 0 | 33 | 0 | 0 | 30.9 |
| C9_pruned_bm25_signatures | bm25_file | 50 | 39808 | 9738 | 4.1 | 92 | 50 | 49 | 0 | 1 | 0 | 0 | 21.5 |

## Pruning (C8, C9): LLMLingua-2 prunes a 4× view to the budget

Nominal ratio 4× = 40,000 input tokens → 10,000 output tokens. The actual ratio is lower when the repository view is smaller than the input budget. An input that fits the budget is not pruned (ratio 1).

| cond | n | pruned | input tokens (median) | input tokens (range) | output tokens (median) | actual ratio (median) | actual ratio (range) | LLMLingua-2 rate (median) | attempts (median) | gold in input | gold in output |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C8_pruned_signatures | 50 | 47 | 39509 | 6472–39925 | 9754 | 4.00 | 1.00–4.43 | 0.126 | 3 | 17 | 17 |
| C9_pruned_bm25_signatures | 50 | 47 | 39808 | 6472–40000 | 9738 | 4.08 | 1.00–4.29 | 0.173 | 3 | 49 | 49 |
