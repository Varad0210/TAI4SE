"""Settings for the pure-compress experiment: compress tool output + model, no agent harness.

The model gets one prompt (issue + tool output) and answers once with a ranked file list.
Tasks, repos, worktree helpers, and scoring come from the SWE-agent experiment folder,
so both experiments use the same code for these parts.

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
sys.path.insert(0, str(ROOT / "compress_tool"))

from common import CONDITIONS as SWE_CONDITIONS  # noqa: E402
from common import CONTEXTS_DIR, KS, WORK, git, load_tasks, repo_dir  # noqa: E402,F401

RUN_NAME = "pure_compress_qwen2.5_coder_3b_instruct"
RESULTS_ROOT = Path(os.environ.get("PURE_RESULTS", ROOT / "results" / RUN_NAME))
COMPRESSION_ROOT = RESULTS_ROOT / "compression"      # <level>/compression.csv, <level>/<cell>.tar.xz

# Budget level -> tool budget in tiktoken o200k_base tokens.
BUDGETS = {"main-10k": 10_000, "extra-20k": 20_000}

# Condition id -> (short name, tool). C0-C6 are the same as in the SWE-agent experiment.
CONDITIONS = {
    **SWE_CONDITIONS,
    "C7": ("random_graph", "graph_random.random_method_graph"),
    "C8": ("pruned_signatures", "token_prune.prune_view(file_signature, path order)"),
    "C9": ("pruned_bm25_signatures", "token_prune.prune_view(bm25_file_signatures)"),
}
# Factor 1 of the design: how the tool orders the repository before the budget cut.
RANKING = {"C0": "none", "C1": "path_order", "C2": "path_order", "C3": "bm25_file",
           "C4": "bm25_file", "C5": "bm25_method", "C6": "bm25_method", "C7": "random_gold",
           "C8": "path_order", "C9": "bm25_file"}

# C7: random rows + random gold-file rows, with the C6 counts of the same task and level.
# Only tasks where C6 shows the gold file. One run per seed.
C7_SEEDS = (0, 1, 2)

# C8/C9: the input view is PRUNE_FACTOR x budget, LLMLingua-2 prunes it to the budget.
PRUNE_FACTOR = 4
PRUNE_K = 1000          # BM25 files for the C9 input, so that the input can fill PRUNE_FACTOR x budget
PRUNE_MODEL = "microsoft/llmlingua-2-xlm-roberta-large-meetingbank"

# Compression records (one JSON per task, condition, level, seed). C0-C6 must give the same
# text as the contexts that the first runs used (OLD_CONTEXTS); build_compression.py checks it.
CONTEXTS_ROOT = WORK / "pure_contexts"
OLD_CONTEXTS = {"main-10k": CONTEXTS_DIR, "extra-20k": WORK / "contexts_20k"}


def variants(cond: str) -> list:
    """Seeds of a condition. None means one run (no seed)."""
    return list(C7_SEEDS) if cond == "C7" else [None]


def record_name(cond: str, seed=None) -> str:
    return f"{cond}.json" if seed is None else f"{cond}_seed{seed}.json"


def context_file(level: str, instance_id: str, cond: str, seed=None) -> Path:
    return CONTEXTS_ROOT / level / instance_id / record_name(cond, seed)


def cell_dir(level: str, cond: str, seed=None) -> Path:
    d = RESULTS_ROOT / level / f"{cond}_{CONDITIONS[cond][0]}"
    return d if seed is None else d / f"seed{seed}"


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
