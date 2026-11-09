# Source this file in every ARC shell and job:  source fl/arc_env.sh
# Set FL_WORK to your BeeGFS folder before you source it (home has a 40 GB quota).
: "${FL_WORK:?set FL_WORK to a BeeGFS folder, for example export FL_WORK=/mnt/beegfs/$USER/tai4se-fl}"
export FL_WORK
# Node-local disk for worktrees. /mnt/local is root-owned on some nodes, so fall back to /tmp.
if [ -z "$FL_LOCAL" ]; then
  if mkdir -p "/mnt/local/$USER/fl" 2>/dev/null; then FL_LOCAL=/mnt/local/$USER/fl; else FL_LOCAL=/tmp/$USER-fl; fi
fi
export FL_LOCAL
export FL_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)   # TAI4SE
export FL_INTERFACE=${FL_INTERFACE:-original}     # original | path_compatible (see common.py)
if [ "$FL_INTERFACE" = original ]; then _fl_run=swe_qwen2.5_coder_3b_instruct
else _fl_run=swe_qwen2.5_coder_3b_instruct_$FL_INTERFACE; fi
export FL_RESULTS=${FL_RESULTS:-$FL_ROOT/results/$_fl_run}
export FL_SIF=${FL_SIF:-$FL_WORK/python311.sif}
export FL_SWEREX_VENV=${FL_SWEREX_VENV:-$FL_WORK/swerex-venv}
export HF_HOME=${HF_HOME:-$FL_WORK/hf}
export PIP_CACHE_DIR=$FL_WORK/pip-cache
# Named conda envs (stored in envs_dirs from ~/.condarc, on BeeGFS)
export FL_SWEA_ENV=${FL_SWEA_ENV:-fl-swea}      # SWE-agent + compress tools
export FL_VLLM_ENV=${FL_VLLM_ENV:-fl-vllm}      # vLLM server
eval "$(conda shell.bash hook)"
# On ARC, conda base is /usr. Activating an env from base removes /usr/bin from PATH
# (git, awk, cp, ...). fl_activate adds the system paths again.
fl_activate() {
  conda activate "$1" || return 1
  case ":$PATH:" in *:/usr/bin:*) ;; *) export PATH="$PATH:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin" ;; esac
}
module load singularity 2>/dev/null || true
