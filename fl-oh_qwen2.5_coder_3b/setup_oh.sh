#!/bin/bash
# One-time setup for the OpenHands FL runs on a local Linux machine (NVIDIA GPU, Docker, conda, uv).
#   bash fl-oh_qwen2.5_coder_3b/setup_oh.sh
# It reuses ext/benchmarks if ../setup.sh already made it. Otherwise it clones it.
set -eo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
B=$ROOT/ext/benchmarks
# ../setup.sh pins 93c33d0, but that commit is not on github.com/OpenHands/benchmarks.
# The team patches (oh-benchmarks.patch, oh-sdk.patch) apply cleanly on this commit (2026-11-09).
OH_COMMIT=${OH_COMMIT:-60b3548c}

if [ ! -d "$B" ]; then
  mkdir -p "$ROOT/ext"
  git clone https://github.com/OpenHands/benchmarks.git "$B"
  git -C "$B" checkout "$OH_COMMIT"
  git -C "$B" submodule update --init --recursive
  git -C "$B" apply "$ROOT/patches/oh-benchmarks.patch"
  git -C "$B/vendor/software-agent-sdk" apply "$ROOT/patches/oh-sdk.patch"
fi
[ -f "$B/vendor/software-agent-sdk/openhands-sdk/openhands/sdk/context/condenser/custom_condensers.py" ] || {
  echo "oh-sdk.patch is not applied in $B/vendor/software-agent-sdk (no ObservationTrimCondenser)"; exit 1; }

# FL patch on top of the team patch: keep step-limit / stuck / overflow runs as results.
if git -C "$B" apply --reverse --check "$ROOT/fl-oh_qwen2.5_coder_3b/patches/oh-benchmarks-fl.patch" 2>/dev/null; then
  echo "oh-benchmarks-fl.patch already applied"
else
  git -C "$B" apply "$ROOT/fl-oh_qwen2.5_coder_3b/patches/oh-benchmarks-fl.patch"
fi
(cd "$B" && make build)              # installs OpenHands into ext/benchmarks/.venv via uv

# Tasks and repo clones, with the team scripts: $FL_WORK/tasks.json and $FL_WORK/repos (12 repos, ~3 GB)
export FL_WORK=${FL_WORK:-$ROOT/fl-oh_qwen2.5_coder_3b/work}
(cd "$ROOT/fl-swe_qwen2.5_coder_3b_instruct" && "$B/.venv/bin/python" prepare_tasks.py && "$B/.venv/bin/python" prepare_repos.py)

# The one agent-server image for all tasks (python:3.11 base, ~2-3 GB)
(cd "$B" && uv run python "$ROOT/fl-oh_qwen2.5_coder_3b/build_fl_image.py")

# vLLM env (same version as the team)
conda env list | grep -q "^vllm " || { conda create -n vllm python=3.11 -y && conda run -n vllm pip install vllm==0.22.1; }
conda run -n vllm python -c "from huggingface_hub import snapshot_download; snapshot_download('Qwen/Qwen2.5-Coder-3B')"
echo "Setup done."
