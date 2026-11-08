#!/bin/bash
#SBATCH -J fl-cell
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --exclusive          # the GPU is not a GRES: do not share the node with another job
#SBATCH --time=24:00:00
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=lli66@ncsu.edu
#SBATCH -o fl-cell-%x-%j.out
# Run one cell on one GPU node: start vLLM, run the 50 tasks, stop vLLM.
# Submit from the TAI4SE folder (not from BeeGFS):
#   sbatch -J C4-mask fl/slurm/run_cell.sbatch C4 mask [extra run_cell.py args, e.g. --only ID ...]
# Use -p rtx5060ti16g to run on the other partition.
set -eo pipefail
COND=$1; HISTORY=$2; shift 2; WORKERS=${WORKERS:-4}
source fl/arc_env.sh
export VLLM_PORT=$((20000 + SLURM_JOB_ID % 10000))
LOGDIR=$FL_RESULTS/logs; mkdir -p "$LOGDIR" "$FL_LOCAL"

(fl_activate "$FL_VLLM_ENV" && exec bash fl/serve_vllm_qwen25.sh) > "$LOGDIR/vllm-$SLURM_JOB_ID.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null; rm -rf "$FL_LOCAL/runs"' EXIT
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "http://127.0.0.1:$VLLM_PORT/v1/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died; see $LOGDIR/vllm-$SLURM_JOB_ID.log"; exit 1; }
  sleep 5
done
echo "vLLM ready on port $VLLM_PORT"

fl_activate "$FL_SWEA_ENV"
cd fl
FL_API_BASE="http://127.0.0.1:$VLLM_PORT/v1" python run_cell.py --cond "$COND" --history "$HISTORY" --workers "$WORKERS" "$@"
