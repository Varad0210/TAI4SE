#!/bin/bash
# C10 raw source on one compute node (no Slurm job needed): start vLLM, run 3 seeds, summarize.
# Usage on the node: bash run_raw_node.sh [extra run_raw.py args]
set -eo pipefail
export FL_WORK=${FL_WORK:-/mnt/beegfs/$USER/tai4se-fl}
cd "$(dirname "${BASH_SOURCE[0]}")/.."
source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh
PURE=$FL_ROOT/fl-pure_compress_qwen2.5_coder_3b_instruct
export PURE_RESULTS=${PURE_RESULTS:-$FL_ROOT/results/pure_compress_qwen2.5_coder_3b_instruct}
export VLLM_PORT=${VLLM_PORT:-24510}
export PURE_API_BASE="http://127.0.0.1:$VLLM_PORT/v1"
mkdir -p "$PURE_RESULTS/logs" "$FL_LOCAL"
cd "$PURE"
(fl_activate "$FL_VLLM_ENV" && exec bash "$PURE/serve_vllm.sh") > "$PURE_RESULTS/logs/vllm-raw.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null' EXIT
fl_activate "$FL_SWEA_ENV"
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "$PURE_API_BASE/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died; see $PURE_RESULTS/logs/vllm-raw.log"; exit 1; }
  sleep 5
done
echo "vLLM ready on $(hostname)"
python run_raw.py "$@"
echo RAW_DONE
