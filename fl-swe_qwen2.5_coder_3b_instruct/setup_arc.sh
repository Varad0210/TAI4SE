#!/bin/bash
# One-time setup on ARC. Run it on a compute node, not on the login node:
#   srun -p rtx4060ti16g --time=04:00:00 --pty bash
#   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl     # your BeeGFS folder
#   cd <TAI4SE clone> && bash fl-swe_qwen2.5_coder_3b_instruct/setup_arc.sh
set -eo pipefail   # no -u: conda activate scripts use unset variables
ROOT=$(cd "$(dirname "$0")/.." && pwd)
source "$ROOT/fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh"
mkdir -p "$FL_WORK"/tools "$HF_HOME" "$FL_RESULTS"

# 1. SWE-agent at the pinned commit + our patch
if [ ! -d "$ROOT/ext/SWE-agent" ]; then
  mkdir -p "$ROOT/ext" && cd "$ROOT/ext"
  git clone https://github.com/SWE-agent/SWE-agent.git
  cd SWE-agent && git checkout 3ea751c087f32b16e039a2233dd6eefecef325d5
  git apply "$ROOT/patches/swe-agent.patch"            # team patch (history processors)
  git apply "$ROOT/patches/swe-agent-lunxiao.patch"    # FL fixes + thought parser, on top
  mkdir -p trajectories                    # SWE-agent crashes if this folder is missing
fi

# 2. Named conda envs
conda env list | grep -q "^$FL_SWEA_ENV " || conda create -y -n "$FL_SWEA_ENV" python=3.11
fl_activate "$FL_SWEA_ENV"
pip install -e "$ROOT/ext/SWE-agent" mcp datasets -r "$ROOT/compress_tool/requirements.txt"
SWEREX_VER=$(python -c "import importlib.metadata as m; print(m.version('swe-rex'))")
conda env list | grep -q "^$FL_VLLM_ENV " || conda create -y -n "$FL_VLLM_ENV" python=3.11
fl_activate "$FL_VLLM_ENV"
pip install vllm==0.22.1

# 3. Container image (python 3.11 + git) and swe-rex inside it at /opt/swerex
[ -f "$FL_SIF" ] || singularity pull "$FL_SIF" docker://python:3.11
mkdir -p "$FL_SWEREX_VENV"
singularity exec --bind "$FL_SWEREX_VENV:/opt/swerex" "$FL_SIF" bash -c \
  "[ -x /opt/swerex/bin/python ] || python -m venv /opt/swerex; /opt/swerex/bin/pip install -q swe-rex==$SWEREX_VER"

# 4. Read-only copy of the windowed tools (no create command)
rm -rf "$FL_WORK/tools/windowed_ro"
cp -r "$ROOT/ext/SWE-agent/tools/windowed" "$FL_WORK/tools/windowed_ro"
rm -f "$FL_WORK/tools/windowed_ro/bin/create"
cp "$ROOT/fl-swe_qwen2.5_coder_3b_instruct/tools/windowed_ro.config.yaml" "$FL_WORK/tools/windowed_ro/config.yaml"
# 4b. Interface "path_compatible": tools/search with a find_file that also accepts a path
rm -rf "$FL_WORK/tools/search_path_compatible"
cp -r "$ROOT/ext/SWE-agent/tools/search" "$FL_WORK/tools/search_path_compatible"
cp "$ROOT/fl-swe_qwen2.5_coder_3b_instruct/tools/find_file_path_compatible/bin/find_file" "$FL_WORK/tools/search_path_compatible/bin/find_file"
cp "$ROOT/fl-swe_qwen2.5_coder_3b_instruct/tools/find_file_path_compatible/config.yaml" "$FL_WORK/tools/search_path_compatible/config.yaml"

# 5. Tasks, repos, and model weights
cd "$ROOT/fl-swe_qwen2.5_coder_3b_instruct"
fl_activate "$FL_SWEA_ENV"
python prepare_tasks.py
python prepare_repos.py
python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen2.5-Coder-3B-Instruct')"
echo "Setup done. swe-rex $SWEREX_VER in host env and container."
