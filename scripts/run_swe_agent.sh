#!/bin/bash
# Usage: scripts/run_swe_agent.sh none|mask|custom
MODE=$1
TASK=${TASK:-django__django-10914}          # default task; override with TASK=...
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd $ROOT/ext/SWE-agent
# Stack configs: SWE-agent defaults, then model settings, then the compression choice
sweagent run-batch --config config/default.yaml --config $ROOT/configs/common_think.yaml \
  --config $ROOT/configs/$MODE.yaml \
  --instances.type swe_bench --instances.subset lite --instances.split test \
  --instances.filter "^${TASK}$" --num_workers 1 --output_dir $ROOT/results/swea_$MODE
