"""Settings for the pure-compress experiment: compress tool output + model, no agent harness.

The model gets one prompt (issue + tool output) and answers once with a ranked file list.
Tasks, repos, compress tools, worktree helpers, and scoring come from the SWE-agent
experiment folder, so both experiments use the same code for these parts.

    FL_WORK          work folder on BeeGFS (same as the SWE-agent experiment)
    PURE_RESULTS     results root (default: <repo>/results/pure_compress_qwen2.5_coder_3b_instruct)
    PURE_API_BASE    vLLM OpenAI-compatible URL (default: http://127.0.0.1:8080/v1)
"""

import os
import sys
from pathlib import Path

PURE_DIR = Path(__file__).resolve().parent
ROOT = PURE_DIR.parent                                      # TAI4SE
SWE_DIR = ROOT / "fl-swe_qwen2.5_coder_3b_instruct"
sys.path.insert(0, str(SWE_DIR))

from common import (CONDITIONS, CONTEXTS_DIR, KS, WORK, git, load_tasks, repo_dir)  # noqa: E402,F401

RUN_NAME = "pure_compress_qwen2.5_coder_3b_instruct"
RESULTS_ROOT = Path(os.environ.get("PURE_RESULTS", ROOT / "results" / RUN_NAME))

# Budget level -> (tool budget in tiktoken o200k_base tokens, contexts folder).
# main-10k reuses the contexts of the SWE-agent runs, so the tool output is identical.
BUDGETS = {
    "main-10k": (10_000, CONTEXTS_DIR),
    "extra-20k": (20_000, WORK / "contexts_20k"),
}

MODEL_NAME = "Qwen2.5-Coder-3B-Instruct"
SERVED_MODEL = "qwen2.5-coder-3b"
API_BASE = os.environ.get("PURE_API_BASE", "http://127.0.0.1:8080/v1")
API_KEY = "mykey"
MAX_MODEL_LEN = 32_768
MAX_OUTPUT_TOKENS = 4_096          # same as the SWE-agent runs; input limit = 28,672
TEMPERATURE = 0.0
TOP_P = 1.0
SEED = 0
MAX_SUBMIT = 10
