#!/bin/bash
#SBATCH -J pure
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --exclusive          # the GPU is not a GRES: do not share the node with another job
#SBATCH --time=08:00:00
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=lli66@ncsu.edu
#SBATCH -o pure-%x-%j.out
# Pure-compress experiment on one node: build the 20K contexts (CPU) while vLLM starts,
# then run the budget levels one after another, then summarize.
# Submit from the TAI4SE folder (not from BeeGFS), with FL_WORK set:
#   sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch [main-10k extra-20k] [-- extra run_pure.py args]
set -eo pipefail
LEVELS=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do LEVELS+=("$1"); shift; done; [ "$1" = "--" ] && shift
[ ${#LEVELS[@]} -eq 0 ] && LEVELS=(main-10k extra-20k)
source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh
PURE=fl-pure_compress_qwen2.5_coder_3b_instruct
export PURE_RESULTS=${PURE_RESULTS:-$FL_ROOT/results/pure_compress_qwen2.5_coder_3b_instruct}
export VLLM_PORT=$((20000 + SLURM_JOB_ID % 10000))
export PURE_API_BASE="http://127.0.0.1:$VLLM_PORT/v1"
LOGDIR=$PURE_RESULTS/logs; mkdir -p "$LOGDIR" "$FL_LOCAL"

(fl_activate "$FL_VLLM_ENV" && exec bash $PURE/serve_vllm.sh) > "$LOGDIR/vllm-$SLURM_JOB_ID.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null' EXIT

fl_activate "$FL_SWEA_ENV"
cd $PURE
BUILD_PIDS=()                      # contexts for levels other than main-10k (main-10k reuses the SWE-agent contexts)
for L in "${LEVELS[@]}"; do
  [ "$L" = main-10k ] && continue
  python build_contexts_budget.py --level "$L" > "$LOGDIR/contexts-$L-$SLURM_JOB_ID.log" 2>&1 &
  BUILD_PIDS+=($!)
done
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "http://127.0.0.1:$VLLM_PORT/v1/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died; see $LOGDIR/vllm-$SLURM_JOB_ID.log"; exit 1; }
  sleep 5
done
echo "vLLM ready on port $VLLM_PORT; node $(hostname); results in $PURE_RESULTS"
for p in "${BUILD_PIDS[@]}"; do wait "$p" || { echo "context build failed; see $LOGDIR/contexts-*-$SLURM_JOB_ID.log"; exit 1; }; done
for L in "${LEVELS[@]}"; do
  python run_pure.py --level "$L" "$@"
done
python summarize_pure.py --levels "${LEVELS[@]}"
