#!/bin/bash
# Serves Qwen3-8B (4-bit) on port 8080 with tool calls and thinking enabled.
# 20480 = 16k input (OpenHands' minimum) + 4k output.
export VLLM_USE_FLASHINFER_SAMPLER=0   # skip FlashInfer sampling kernel (fails on GCC > 15)
vllm serve Qwen/Qwen3-8B-AWQ --host 0.0.0.0 --port 8080 --api-key mykey \
  --served-model-name qwen3-8b --max-model-len 20480 --gpu-memory-utilization 0.85 \
  --enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3
