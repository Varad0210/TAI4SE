#!/bin/bash
#SBATCH -J fl-row
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --exclusive          # the GPU is not a GRES: do not share the node with another job
#SBATCH --time=24:00:00
#SBATCH --mail-type=END,FAIL    # to your account; add --mail-user=<email> to sbatch for another address
#SBATCH -o fl-row-%x-%j.out
# Run one history row (C0..C6) on one node: start vLLM once, then the 7 cells one after another.
# Submit from the TAI4SE folder (not from BeeGFS):
#   sbatch -J row-mask fl-swe_qwen2.5_coder_3b_instruct/slurm/run_row.sbatch mask [extra run_cell.py args, e.g. --only ID ...]
# Interface: FL_INTERFACE=path_compatible sbatch ... (default original; results go to a separate folder)
set -eo pipefail
HISTORY=$1; shift; WORKERS=${WORKERS:-8}; CONDS=${CONDS:-"C0 C1 C2 C3 C4 C5 C6"}
source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh
export VLLM_PORT=$((20000 + SLURM_JOB_ID % 10000))
LOGDIR=$FL_RESULTS/logs; mkdir -p "$LOGDIR" "$FL_LOCAL"

(fl_activate "$FL_VLLM_ENV" && exec bash fl-swe_qwen2.5_coder_3b_instruct/serve_vllm_qwen25.sh) > "$LOGDIR/vllm-$SLURM_JOB_ID.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null; rm -rf "$FL_LOCAL/runs"' EXIT
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "http://127.0.0.1:$VLLM_PORT/v1/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died; see $LOGDIR/vllm-$SLURM_JOB_ID.log"; exit 1; }
  sleep 5
done
echo "vLLM ready on port $VLLM_PORT; node $(hostname); results in $FL_RESULTS"

fl_activate "$FL_SWEA_ENV"
cd fl-swe_qwen2.5_coder_3b_instruct
for C in $CONDS; do
  FL_API_BASE="http://127.0.0.1:$VLLM_PORT/v1" python run_cell.py --cond "$C" --history "$HISTORY" --workers "$WORKERS" "$@"
done
python summarize.py | tail -3
