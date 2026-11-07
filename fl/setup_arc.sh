#!/bin/bash
# One-time setup on ARC. Run it on a compute node, not on the login node:
#   srun -p rtx4060ti16g --time=04:00:00 --pty bash
#   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl     # your BeeGFS folder
#   cd <TAI4SE clone> && bash fl/setup_arc.sh
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
source "$ROOT/fl/arc_env.sh"
mkdir -p "$FL_WORK"/{envs,tools} "$HF_HOME" "$FL_RESULTS"

# 1. SWE-agent at the pinned commit + our patch
if [ ! -d "$ROOT/ext/SWE-agent" ]; then
  mkdir -p "$ROOT/ext" && cd "$ROOT/ext"
  git clone https://github.com/SWE-agent/SWE-agent.git
  cd SWE-agent && git checkout 3ea751c087f32b16e039a2233dd6eefecef325d5
  git apply "$ROOT/patches/swe-agent.patch"
  mkdir -p trajectories                    # SWE-agent crashes if this folder is missing
fi

# 2. Conda envs on BeeGFS (prefix envs, not in ~/.conda)
[ -d "$FL_WORK/envs/swea" ] || conda create -y -p "$FL_WORK/envs/swea" python=3.11
"$FL_WORK/envs/swea/bin/pip" install -e "$ROOT/ext/SWE-agent" datasets -r "$ROOT/compress_tool/requirements.txt"
[ -d "$FL_WORK/envs/vllm" ] || conda create -y -p "$FL_WORK/envs/vllm" python=3.11
"$FL_WORK/envs/vllm/bin/pip" install vllm==0.22.1

# 3. Container image (python 3.11 + git) and swe-rex inside it at /opt/swerex
[ -f "$FL_SIF" ] || singularity pull "$FL_SIF" docker://python:3.11
SWEREX_VER=$("$FL_WORK/envs/swea/bin/pip" show swe-rex | awk '/^Version:/{print $2}')
mkdir -p "$FL_SWEREX_VENV"
singularity exec --bind "$FL_SWEREX_VENV:/opt/swerex" "$FL_SIF" bash -c \
  "[ -x /opt/swerex/bin/python ] || python -m venv /opt/swerex; /opt/swerex/bin/pip install -q swe-rex==$SWEREX_VER"

# 4. Read-only copy of the windowed tools (no create command)
rm -rf "$FL_WORK/tools/windowed_ro"
cp -r "$ROOT/ext/SWE-agent/tools/windowed" "$FL_WORK/tools/windowed_ro"
rm -f "$FL_WORK/tools/windowed_ro/bin/create"
cp "$ROOT/fl/tools/windowed_ro.config.yaml" "$FL_WORK/tools/windowed_ro/config.yaml"

# 5. Tasks, repos, and model weights
cd "$ROOT/fl"
"$FL_PY" prepare_tasks.py
"$FL_PY" prepare_repos.py
"$FL_WORK/envs/swea/bin/python" -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen2.5-Coder-3B-Instruct')"
echo "Setup done. swe-rex $SWEREX_VER in host env and container."
