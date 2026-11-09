"""Shared constants and helpers for the fault-localization experiment.

See results/swe_qwen2.5_coder_3b_instruct/EXPERIMENT_DESIGN.md for the design and results.
All paths come from environment variables, so the same code runs on a laptop and on ARC.

    FL_WORK   work folder (default: <repo>/fl-swe_qwen2.5_coder_3b_instruct/work). On ARC, put it on BeeGFS.
    FL_LOCAL  fast node-local folder for worktrees (default: $FL_WORK/local). On ARC: /mnt/local/$USER.
"""

import json
import os
import subprocess
import threading
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # TAI4SE
FL_DIR = Path(__file__).resolve().parent               # this folder
WORK = Path(os.environ.get("FL_WORK", FL_DIR / "work"))
LOCAL = Path(os.environ.get("FL_LOCAL", WORK / "local"))
TASKS_FILE = WORK / "tasks.json"
REPOS_DIR = WORK / "repos"
CONTEXTS_DIR = WORK / "contexts"
RUN_NAME = "swe_qwen2.5_coder_3b_instruct"   # harness + model
# Agent-computer interface (tool set). "original": SWE-agent's tools as they are.
# "path_compatible": find_file also accepts a path (fl-swe_qwen2.5_coder_3b_instruct/tools/find_file_path_compatible).
INTERFACES = ("original", "path_compatible")
INTERFACE = os.environ.get("FL_INTERFACE", "original")
if INTERFACE not in INTERFACES:
    raise SystemExit(f"FL_INTERFACE must be one of {INTERFACES}, not {INTERFACE!r}")
RESULTS_DIR = Path(os.environ.get("FL_RESULTS", ROOT / "results" / RUN_NAME / INTERFACE))

TOOL_BUDGET = 10_000            # tiktoken o200k_base tokens for every condition
MAX_SUBMIT = 10                 # submit_localization takes at most this many files
KS = (1, 3, 5, 10)

# Condition id -> (short name, description). C0 has no tool output.
CONDITIONS = {
    "C0": ("none", "issue text only"),
    "C1": ("file_paths", "file_path.list_file_paths"),
    "C2": ("file_signatures", "file_signature.extract_file_signatures"),
    "C3": ("bm25_paths", "bm25_prefilter.bm25_file_paths"),
    "C4": ("bm25_signatures", "bm25_prefilter.bm25_file_signatures"),
    "C5": ("bm25_methods", "ast_search.bm25_method_signatures"),
    "C6": ("bm25_graph", "graph_search.bm25_method_graph"),
}
HISTORIES = ("mask", "none", "custom")   # run order


def cell_name(cond: str, history: str) -> str:
    return f"{cond}_{CONDITIONS[cond][0]}__{history}"


def load_tasks() -> list:
    return json.loads(TASKS_FILE.read_text())


def task_ids_from_txt(path: Path = ROOT / "50-tasks.txt") -> list:
    return [l.strip() for l in path.read_text().splitlines() if l.strip() and not l.startswith("#")]


def repo_dir(repo: str) -> Path:
    """Clone folder for 'owner/name'."""
    return REPOS_DIR / repo.replace("/", "__")


def git(*args, cwd=None, check=True) -> str:
    out = subprocess.run(["git", *args], cwd=cwd, check=check, capture_output=True, text=True)
    return out.stdout.strip()


_repo_locks = defaultdict(threading.Lock)   # git worktree commands on one repo must not overlap


def add_worktree(repo: str, commit: str, dest: Path) -> Path:
    """Make a detached worktree of repo at commit in dest."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        remove_worktree(repo, dest)
    with _repo_locks[repo]:
        git("-c", "advice.detachedHead=false", "worktree", "add", "--quiet", "--detach", "--force",
            str(dest), commit, cwd=repo_dir(repo))
    return dest


def remove_worktree(repo: str, dest: Path) -> None:
    with _repo_locks[repo]:
        git("worktree", "remove", "--force", str(dest), cwd=repo_dir(repo), check=False)
        if dest.exists():
            subprocess.run(["rm", "-rf", str(dest)], check=False)
        git("worktree", "prune", cwd=repo_dir(repo), check=False)


def files_in_output(text: str) -> list:
    """Return the file paths in a tool output, in their order of first appearance.

    All tools put a file path on an unindented line. Signature, method and link
    rows are indented. Bridge rows are indented, so they do not add files.
    """
    seen, files = set(), []
    for line in text.splitlines():
        if not line or line[0].isspace():
            continue
        path = line.strip()
        if path.endswith(".py") and path not in seen:
            seen.add(path)
            files.append(path)
    return files
