#!/bin/bash
#SBATCH -J fa-test
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --exclusive
#SBATCH --time=01:00:00
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=lli66@ncsu.edu
#SBATCH -o fl-fa-test-%j.out
# TEST ONLY: forced final answer.  sbatch fl/slurm/forced_answer_test.sbatch CELL_DIR OUT_DIR ID ...
set -eo pipefail
source fl/arc_env.sh
export VLLM_PORT=$((20000 + SLURM_JOB_ID % 10000))
mkdir -p "$2"
(fl_activate "$FL_VLLM_ENV" && exec bash fl/serve_vllm_qwen25.sh) > "$2/vllm-$SLURM_JOB_ID.log" 2>&1 &
VLLM_PID=$!
trap 'kill $VLLM_PID 2>/dev/null' EXIT
for i in $(seq 1 180); do
  curl -sf -H "Authorization: Bearer mykey" "http://127.0.0.1:$VLLM_PORT/v1/models" >/dev/null && break
  kill -0 $VLLM_PID 2>/dev/null || { echo "vLLM died"; exit 1; }
  sleep 5
done
fl_activate "$FL_SWEA_ENV"
cd fl && FL_API_BASE="http://127.0.0.1:$VLLM_PORT/v1" python forced_answer_test.py "$@"
