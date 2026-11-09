#!/bin/bash
# Serve Qwen2.5-Coder-3B-Instruct (bf16) on port ${VLLM_PORT:-8080} with tool calls.
# Run it with the fl-vllm env active. 32768 = native window. No thinking mode and no reasoning parser for this model.
export VLLM_USE_FLASHINFER_SAMPLER=0
exec vllm serve Qwen/Qwen2.5-Coder-3B-Instruct --host 127.0.0.1 --port "${VLLM_PORT:-8080}" \
  --api-key mykey --served-model-name qwen2.5-coder-3b --dtype bfloat16 \
  --max-model-len 32768 --gpu-memory-utilization 0.85 --seed 0 \
  --enable-auto-tool-choice --tool-call-parser hermes
