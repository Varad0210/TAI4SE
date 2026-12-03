#!/bin/bash
# Run one history row (C0, no compress tool) over the 50 tasks with OpenHands, then convert.
#   fl-oh_qwen2.5_coder_3b/run_row.sh none|mask|custom
# The vLLM server must already run (serve_vllm_qwen25_base.sh).
# Environment:
#   WORKERS=4            parallel tasks (Docker containers)
#   TASKS="id1 id2"      run only these tasks (pilot); default: all of ../50-tasks.txt
#   RETRY_ERRORS=1       run tasks again that ended with an infra error
#   LLM_CONFIG=path      other LLM config (default configs/qwen25coder3b_base.json)
#   FL_WORK=path         work folder with repos/ (default fl-oh_qwen2.5_coder_3b/work, made by setup_oh.sh)
set -eo pipefail
HISTORY=$1
# Each OpenHands condenser matches one SWE-agent history processor of the team runs.
case $HISTORY in
  none)   export OH_CONDENSER=cap ;;    # full history; each output capped at 3000 chars (= SWE-agent none)
  mask)   export OH_CONDENSER=lastn ;;  # keep last 5 outputs, older ones -> a note (= last_n_observations, n=5)
  custom) export OH_CONDENSER=trunc ;;  # keep last 3 outputs, older ones cut to 500 chars (= truncate_old_obs)
  *) echo "usage: $0 none|mask|custom"; exit 1 ;;
esac
ROOT=$(cd "$(dirname "$0")/.." && pwd)
FL=$ROOT/fl-oh_qwen2.5_coder_3b
B=$ROOT/ext/benchmarks
WORKERS=${WORKERS:-4}
LLM_CONFIG=${LLM_CONFIG:-$FL/configs/qwen25coder3b_base.json}
WORK=${FL_WORK:-$FL/work}; mkdir -p "$WORK"
OUT=$WORK/eval_outputs
# oh-benchmarks-fl.patch: one shared image, and each task checks out base_commit from $FL_REPOS
export FL_REPOS=$WORK/repos
[ -d "$FL_REPOS" ] || { echo "no repo clones in $FL_REPOS; run setup_oh.sh"; exit 1; }
FL_IMAGE=$(cd "$B" && uv run python "$FL/build_fl_image.py" | tail -1)
docker image inspect "$FL_IMAGE" >/dev/null || { echo "agent-server image missing: $FL_IMAGE"; exit 1; }
export FL_IMAGE
NOTE=fl_C0_$HISTORY
SEL=$WORK/instances_$HISTORY.txt
if [ -n "$TASKS" ]; then printf '%s\n' $TASKS > "$SEL"; else grep -v '^#' "$ROOT/50-tasks.txt" | sed '/^\s*$/d' > "$SEL"; fi

export FL_KEEP_AGENT_ERRORS=1      # oh-benchmarks-fl.patch: keep the history of step-limit/stuck runs
export FL_NO_STUCK_DETECTION=${FL_NO_STUCK_DETECTION-1}   # stop only at 30 steps, like SWE-agent (set to "" to keep the detector)

curl -sf -H "Authorization: Bearer mykey" http://127.0.0.1:${VLLM_PORT:-8080}/v1/models >/dev/null \
  || { echo "vLLM is not running on port ${VLLM_PORT:-8080}"; exit 1; }

run_dir() { ls -d "$OUT"/princeton-nlp__SWE-bench_Lite-test/*/*_maxiter_30_N_$NOTE 2>/dev/null | head -1; }

# Remove records with an infra error from the resume file, so that they run again.
drop_errors() {
  local f; f=$(run_dir)/output.critic_attempt_1.jsonl
  [ -f "$f" ] || return 0
  python3 - "$f" "$1" <<'EOF'
import json, sys
path, pattern = sys.argv[1], sys.argv[2]
keep, drop = [], 0
for line in open(path):
    if not line.strip():
        continue
    err = json.loads(line).get("error")
    if err and pattern in err:
        drop += 1
    else:
        keep.append(line)
open(path, "w").writelines(keep)
print(f"{path}: removed {drop} error records")
EOF
}

run() {
  (cd "$B" && uv run swebench-infer "$LLM_CONFIG" --dataset princeton-nlp/SWE-bench_Lite --split test \
    --select "$SEL" --workspace docker --max-iterations 30 --num-workers "$WORKERS" \
    --disable-condenser --critic pass --n-critic-runs 1 --max-retries 2 \
    --prompt-path "$FL/prompts/fl.j2" --output-dir "$OUT" --note "$NOTE")
}

if [ -n "$RETRY_ERRORS" ]; then drop_errors ""; fi
run

# Records in the team's schema -> fl-oh_qwen2.5_coder_3b/results/C0_none__<history>/<instance_id>.json
"$B/.venv/bin/python" "$FL/convert_oh.py" "$(run_dir)" "$HISTORY" "$LLM_CONFIG"   # this venv has `datasets`
