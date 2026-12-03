# Environments and pinned versions

These files record the exact software that made the results in the report.
`fl-swe_qwen2.5_coder_3b_instruct/setup_arc.sh` creates the same envs from scratch with pinned top-level
versions. Use the files below when you want the exact versions of every package.

| File | What it is |
|---|---|
| `fl-swea.yml` | Conda env for SWE-agent, the compress tools, the one-call runs and the summaries (`conda env export --no-builds`) |
| `fl-vllm.yml` | Conda env for the vLLM model server |
| `fl-prune-extra.txt` | Packages added to a clone of `fl-vllm` for LLMLingua-2 pruning (C8, C9; not used in the report) |

Make an env from a file (put envs on a large disk; the vLLM env is about 9 GB):

```bash
conda env create -p /path/to/envs/fl-vllm -f envs/fl-vllm.yml
conda env create -p /path/to/envs/fl-swea -f envs/fl-swea.yml
pip install -e ext/SWE-agent     # in fl-swea, after setup_arc.sh step 1 has cloned and patched SWE-agent
```

## Pinned versions

| Part | Version |
|---|---|
| Model (one call and SWE-agent) | `Qwen/Qwen2.5-Coder-3B-Instruct`, Hugging Face revision `488639f1ff808d1d3d0ba301aef8c11461451ec5`, bf16 |
| Model (OpenHands) | `Qwen/Qwen2.5-Coder-3B` (base); the revision was not recorded |
| Model server | vLLM 0.22.1, torch 2.11.0 (CUDA 13), transformers 4.57.6 |
| Python | 3.11.18 |
| SWE-agent | commit `3ea751c087f32b16e039a2233dd6eefecef325d5` (package 1.1.0), with `patches/swe-agent.patch` and `patches/swe-agent-lunxiao.patch` |
| SWE-ReX | 1.4.0 on the host and in the container |
| Container | `docker://python:3.11`, run with Singularity 3.7.1 |
| OpenHands benchmarks | commit `60b3548c`, with `patches/oh-benchmarks.patch` and `patches/oh-sdk.patch` (see `fl-oh_qwen2.5_coder_3b/setup_oh.sh`) |
| Compress tools | tiktoken 0.14.0 (`o200k_base` for the 10K-token budget), rank-bm25 0.2.2, numpy 2.4.6 |
| Pruning (not in the report) | llmlingua 0.2.2, model `microsoft/llmlingua-2-xlm-roberta-large-meetingbank`, revision `ebaba9b0e874dadd3003ffcff828e4397e568089` |
| Benchmark | `princeton-nlp/SWE-bench_Lite`, split `test` (300 tasks); 50 tasks in `../50-tasks.txt` |

Hardware: NCSU ARC cluster, nodes with one 16 GB NVIDIA GPU (Slurm jobs: partition `rtx4060ti16g`).
The OpenHands runs used a local RTX 5070 under WSL2.
