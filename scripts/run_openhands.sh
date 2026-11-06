#!/bin/bash
# Usage: scripts/run_openhands.sh default|none|cap|lastn|trunc
MODE=$1
TASK=${TASK:-django__django-10914}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd $ROOT/ext/benchmarks
D=eval_outputs/princeton-nlp__SWE-bench_Lite-test/openai
echo $TASK > instances.txt                  # the task list OpenHands reads

# Choose the compression method
case $MODE in
  default) FLAGS="--enable-condenser --condenser-max-tokens 12000" ;;   # LLM summarizer
  none)    FLAGS="--disable-condenser" ;;                               # no compression
  *)       export OH_CONDENSER=$MODE; FLAGS="--disable-condenser" ;;    # custom condenser
esac

run() { uv run swebench-infer $ROOT/configs/qwen3-8b.json --dataset princeton-nlp/SWE-bench_Lite \
  --split test --select instances.txt --workspace docker --max-iterations 30 --num-workers 1 $FLAGS; }
run

# First run on a new task fails on a known image-tag bug (OpenHands/benchmarks #733).
# If there's no output, add the tag OpenHands expects and run again.
if grep -qs "Built image tags" $D/qwen3-8b_sdk_*_maxiter_30/output_errors.jsonl; then
  SDK=$(git -C vendor/software-agent-sdk rev-parse --short=7 HEAD)
  B=$(git rev-parse --short=7 HEAD)
  for t in $(docker images --format '{{.Repository}}:{{.Tag}}' | grep "eval-agent-server:${SDK}-sweb"); do
    docker tag $t ${t/${SDK}-sweb/${SDK}-${B}-sweb}
  done
  rm -rf $D/qwen3-8b_sdk_*_maxiter_30
  run
fi

# Move the result into results/, named by method
mkdir -p $ROOT/results && mv $D/qwen3-8b_sdk_*_maxiter_30 $ROOT/results/oh_$MODE
