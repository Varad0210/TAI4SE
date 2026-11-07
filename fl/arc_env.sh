# Source this file in every ARC shell and job:  source fl/arc_env.sh
# Set FL_WORK to your BeeGFS folder before you source it (home has a 40 GB quota).
: "${FL_WORK:?set FL_WORK to a BeeGFS folder, for example export FL_WORK=/mnt/beegfs/$USER/tai4se-fl}"
export FL_WORK
export FL_LOCAL=${FL_LOCAL:-/mnt/local/$USER/fl}          # node-local disk for worktrees
export FL_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)   # TAI4SE
export FL_RESULTS=${FL_RESULTS:-$FL_ROOT/results/swe_qwen2.5_coder_3b_instruct}
export FL_SIF=${FL_SIF:-$FL_WORK/python311.sif}
export FL_SWEREX_VENV=${FL_SWEREX_VENV:-$FL_WORK/swerex-venv}
export HF_HOME=${HF_HOME:-$FL_WORK/hf}
export PIP_CACHE_DIR=$FL_WORK/pip-cache
export SWEAGENT=$FL_WORK/envs/swea/bin/sweagent
export FL_PY=$FL_WORK/envs/swea/bin/python
export FL_VLLM=$FL_WORK/envs/vllm/bin/vllm
module load singularity 2>/dev/null || true
