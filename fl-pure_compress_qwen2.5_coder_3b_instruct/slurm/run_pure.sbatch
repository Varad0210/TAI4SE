#!/bin/bash
#SBATCH -J pure
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --exclusive          # the GPU is not a GRES: do not share the node with another job
#SBATCH --time=10:00:00
#SBATCH --mail-type=END,FAIL    # to your account; add --mail-user=<email> to sbatch for another address
#SBATCH -o pure-%x-%j.out
# Pure-compress experiment on one node:
#   1. compression records for all conditions (build_compression.py: views, LLMLingua-2 pruning on the
#      GPU, check against the old contexts, export). vLLM is not running yet, so the GPU is free.
#   2. vLLM, then the model runs for each level, then the summaries.
# A finished record or run is skipped, so a stopped job can continue.
# Submit from the TAI4SE folder (not from BeeGFS), with FL_WORK set:
#   sbatch fl-pure_compress_qwen2.5_coder_3b_instruct/slurm/run_pure.sbatch [main-10k extra-20k] [-- extra run_pure.py args]
set -eo pipefail
LEVELS=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do LEVELS+=("$1"); shift; done; [ "$1" = "--" ] && shift
[ ${#LEVELS[@]} -eq 0 ] && LEVELS=(main-10k extra-20k)
source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh
PURE=$FL_ROOT/fl-pure_compress_qwen2.5_coder_3b_instruct
PRUNE_PY=${PRUNE_PY:-$FL_WORK/envs/fl-prune/bin/python}  # conda env: clone of fl-vllm + envs/fl-prune-extra.txt (see README)
export PURE_RESULTS=${PURE_RESULTS:-$FL_ROOT/results/pure_compress_qwen2.5_coder_3b_instruct}
export VLLM_PORT=$((20000 + SLURM_JOB_ID % 10000))
export PURE_API_BASE="http://127.0.0.1:$VLLM_PORT/v1"
LOGDIR=$PURE_RESULTS/logs; mkdir -p "$LOGDIR" "$FL_LOCAL"
cd "$PURE"

echo "building compression records on $(hostname); log $LOGDIR/compression-$SLURM_JOB_ID.log"
"$PRUNE_PY" build_compression.py --levels "${LEVELS[@]}" > "$LOGDIR/compression-$SLURM_JOB_ID.log" 2>&1 \
  || { echo "build_compression failed; see $LOGDIR/compression-$SLURM_JOB_ID.log"; exit 1; }

(fl_activate "$FL_VLLM_ENV" && exec bash "$PURE/serve_vllm.sh") > "$LOGDIR/vllm-$SLURM_JOB_ID.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null' EXIT
fl_activate "$FL_SWEA_ENV"
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "http://127.0.0.1:$VLLM_PORT/v1/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died; see $LOGDIR/vllm-$SLURM_JOB_ID.log"; exit 1; }
  sleep 5
done
echo "vLLM ready on port $VLLM_PORT; results in $PURE_RESULTS"
for L in "${LEVELS[@]}"; do
  python run_pure.py --level "$L" "$@"
done
python summarize_pure.py --levels "${LEVELS[@]}"
