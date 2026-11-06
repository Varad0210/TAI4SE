#!/bin/bash
set -e                                   # stop at the first error
ROOT=$(cd "$(dirname "$0")" && pwd)   # repo folder, wherever it's cloned
mkdir -p $ROOT/ext && cd $ROOT/ext     # external tools go in ext/ (not committed)

# SWE-agent at the exact commit you used, plus your patch
git clone https://github.com/SWE-agent/SWE-agent.git
cd SWE-agent && git checkout 3ea751c087f32b16e039a2233dd6eefecef325d5
git apply $ROOT/patches/swe-agent.patch
mkdir -p trajectories                    # SWE-agent crashes if this folder is missing
cd ..

# OpenHands benchmarks at your commit; the submodule pulls the matching SDK
git clone https://github.com/OpenHands/benchmarks.git
cd benchmarks && git checkout 93c33d0 && git submodule update --init --recursive
git apply $ROOT/patches/oh-benchmarks.patch
git -C vendor/software-agent-sdk apply $ROOT/patches/oh-sdk.patch
make build                               # installs OpenHands into its own .venv via uv
cd ..

# Conda envs for SWE-agent and vLLM
conda create -n swea python=3.11 -y
conda run -n swea pip install -e SWE-agent mcp
conda create -n vllm python=3.11 -y
conda run -n vllm pip install vllm==0.22.1
echo "Setup done."
