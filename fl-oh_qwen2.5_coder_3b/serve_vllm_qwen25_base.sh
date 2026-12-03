#!/bin/bash
# Serve the BASE model Qwen2.5-Coder-3B (not -Instruct), bf16, on port ${VLLM_PORT:-8080}.
# Same server flags as ../fl-swe_qwen2.5_coder_3b_instruct/serve_vllm_qwen25.sh, except:
#   - the model (base, not instruct) and the served name (qwen2.5-coder-3b-base)
#   - --host 0.0.0.0: the OpenHands agent runs inside a Docker container and calls 172.17.0.1
# The base model's generation_config ends only on <|endoftext|>. The LLM config adds
# <|im_end|> (151645) as a stop token, so a turn ends at the end of the chat message.
# Run it with the vllm conda env active (vllm==0.22.1, same as the team).
export VLLM_USE_FLASHINFER_SAMPLER=0
exec vllm serve Qwen/Qwen2.5-Coder-3B --host 0.0.0.0 --port "${VLLM_PORT:-8080}" \
  --api-key mykey --served-model-name qwen2.5-coder-3b-base --dtype bfloat16 \
  --max-model-len 32768 --gpu-memory-utilization "${GPU_UTIL:-0.85}" --seed 0 \
  --enable-auto-tool-choice --tool-call-parser hermes
