"""Run the pure-compress experiment for one budget level: one model call per (task, condition).

No agent harness: the model gets the issue and the tool output in one prompt and answers once.
A finished run (its JSON exists) is skipped, so a stopped job can continue.

Input: the compression records of build_compression.py ($FL_WORK/pure_contexts/<level>/...).
C7 has one run per seed, and only for the tasks that have a C7 record (C6 shows the gold file).

Output: $PURE_RESULTS/<level>/<cond>_<name>/<instance_id>.json (C7: .../seed<n>/<instance_id>.json)

Usage:
    python run_pure.py --level main-10k [--conds C0 C4] [--only ID ...] [--workers 16] [--retry-errors]
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

from pure_config import (API_BASE, API_KEY, BUDGETS, CONDITIONS, MAX_MODEL_LEN, MAX_OUTPUT_TOKENS,
                         MAX_SUBMIT, MODEL_NAME, RANKING, RESULTS_ROOT, ROOT, SEED, SERVED_MODEL,
                         TEMPERATURE, TOP_P, cell_dir, context_file, git, load_tasks, repo_dir, variants)

from common import files_in_output  # noqa: E402  (SWE-agent folder)
from convert import normalize_path, score  # noqa: E402  (SWE-agent folder: same scoring)

SYSTEM = ("You are a careful software engineer. You read a reported issue for a Python repository "
          "and name the file that must be changed to fix it. You cannot run commands or open files.")

USER = """The repository is {repo}. Read the following issue:

<issue>
{issue}
</issue>
{view}
Your task: find the source file (not a test file) that must be changed to fix this issue.
Use only the issue{and_view}. You cannot see other files.

Answer in exactly this format:
REASONING: <a short explanation>
FILES:
<one file path per line, relative to the repository root, most likely first, at most 10 lines>
"""

VIEW = """
To help you, here is a compressed view of the repository. It was made automatically, and it can be incomplete:

<repository_view>
{text}
</repository_view>
"""

FILES_MARK = re.compile(r"^\s*\**\s*FILES\s*\**\s*:\s*(.*)$", re.IGNORECASE | re.MULTILINE)
PATH_TOKEN = re.compile(r"[\w./-]+\.py\b")


def build_prompt(task: dict, ctx: dict) -> list:
    text = ctx.get("text", "")
    user = USER.format(repo=task["repo"], issue=task["problem_statement"],
                       view=VIEW.format(text=text) if text else "",
                       and_view=" and the repository view" if text else "")
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def parse_answer(response: str) -> tuple:
    """Return (files, format_ok). Only the text after the last FILES: mark counts."""
    marks = list(FILES_MARK.finditer(response or ""))
    if not marks:
        return [], False
    tail = marks[-1].group(1) + "\n" + response[marks[-1].end():]
    files = []
    for tok in PATH_TOKEN.findall(tail):
        p = normalize_path(tok.strip("`'\"*-. "))
        if p.endswith(".py") and p not in files:
            files.append(p)
    return files[:MAX_SUBMIT], True


_repo_files = {}


def repo_files(task: dict) -> set:
    key = (task["repo"], task["base_commit"])
    if key not in _repo_files:
        out = git("ls-tree", "-r", "--name-only", task["base_commit"], cwd=repo_dir(task["repo"]))
        _repo_files[key] = set(out.splitlines())
    return _repo_files[key]


def call_model(messages: list) -> tuple:
    """Return (response_text, usage, finish_reason, error)."""
    body = {"model": SERVED_MODEL, "messages": messages, "temperature": TEMPERATURE, "top_p": TOP_P,
            "max_tokens": MAX_OUTPUT_TOKENS, "seed": SEED}
    req = urllib.request.Request(f"{API_BASE}/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "Authorization": f"Bearer {API_KEY}"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            out = json.loads(r.read())
        ch = out["choices"][0]
        return ch["message"].get("content") or "", out.get("usage", {}), ch.get("finish_reason"), None
    except urllib.error.HTTPError as e:
        return "", {}, None, f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}"
    except Exception as e:  # network or server error
        return "", {}, None, repr(e)[:500]


def tai4se_sha() -> str:
    try:
        return git("rev-parse", "--short", "HEAD", cwd=ROOT)
    except Exception:
        return "unknown"


def context_summary(ctx: dict) -> dict:
    """The output fields of the compression record, and its compression and pruning numbers."""
    out = {k: ctx.get(k) for k in ("token_count", "over_budget", "cut_by_runner", "files_kept",
                                   "gold_in_context", "gold_rank_in_context")}
    c = ctx.get("compression") or {}
    out.update({k: c.get(k) for k in ("view_tokens", "ratio_view", "gold_in_candidates", "gold_lost_at")})
    p = ctx.get("pruning")
    if p:
        out.update(prune_input_tokens=p.get("input_tokens"), prune_rate=p.get("rate"), prune_ratio=p.get("ratio"))
    return out


def run_one(task: dict, cond: str, seed, level: str, out_dir, sha: str) -> str:
    budget = BUDGETS[level]
    ctx = json.loads(context_file(level, task["instance_id"], cond, seed).read_text())
    messages = build_prompt(task, ctx)
    t0 = time.perf_counter()
    response, usage, finish, error = call_model(messages)
    latency = round(time.perf_counter() - t0, 2)

    files, format_ok = parse_answer(response) if not error else ([], False)
    if error and ("maximum context length" in error or "too long" in error.lower()):
        exit_status = "context_overflow"
    elif error:
        exit_status = "error"
    elif not format_ok:
        exit_status = "format_error"          # no FILES: mark
    else:
        exit_status = "submitted" if files else "no_files"
    known = repo_files(task)
    in_view = set(files_in_output(ctx.get("text", "")))
    gold = task["gold_files"]
    metrics = score(files, gold)
    metrics.update({
        "n_submitted": len(files),
        "valid_path_rate": round(sum(f in known for f in files) / len(files), 3) if files else None,
        "top1_valid": bool(files) and files[0] in known,
        "top1_in_context": (bool(files) and files[0] in in_view) if cond != "C0" else None,
        "format_ok": format_ok,
    })
    rec = {
        "instance_id": task["instance_id"],
        "model_name": MODEL_NAME,
        "target": bool(metrics["hit@1"]),
        "exit_status": exit_status,
        "response": response,
        "finish_reason": finish,
        "error": error,
        "submitted_files": files,
        "gold_files": gold,
        "condition": {"tool": cond, "tool_name": CONDITIONS[cond][0], "ranking": RANKING[cond], "seed": seed,
                      "level": level, "tool_budget": budget, "harness": "none", "temperature": TEMPERATURE, "top_p": TOP_P, "seed": SEED,
                      "max_output_tokens": MAX_OUTPUT_TOKENS, "max_model_len": MAX_MODEL_LEN, "tai4se": sha},
        "context": context_summary(ctx),
        "metrics": metrics,
        "cost": {"prompt_tokens": usage.get("prompt_tokens", 0),
                 "completion_tokens": usage.get("completion_tokens", 0),
                 "total_tokens": usage.get("total_tokens", 0),
                 "tool_s": ctx.get("tool_s", 0.0), "latency_s": latency,
                 "total_s": round(latency + ctx.get("tool_s", 0.0), 2)},
    }
    (out_dir / f"{task['instance_id']}.json").write_text(json.dumps(rec, indent=1))
    name = cond if seed is None else f"{cond}/seed{seed}"
    return (f"{level} {name} {task['instance_id']} exit={exit_status} hit@1={metrics['hit@1']} "
            f"n={len(files)} valid={metrics['valid_path_rate']} in={rec['cost']['prompt_tokens']} "
            f"out={rec['cost']['completion_tokens']} t={latency}s")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", required=True, choices=list(BUDGETS))
    ap.add_argument("--conds", nargs="*", default=list(CONDITIONS))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--retry-errors", action="store_true")
    a = ap.parse_args()

    tasks = load_tasks()
    if a.only:
        tasks = [t for t in tasks if t["instance_id"] in set(a.only)]
    sha = tai4se_sha()
    todo = []
    missing = []
    for cond in a.conds:
        for seed in variants(cond):
            out_dir = cell_dir(a.level, cond, seed)
            for t in tasks:
                if not context_file(a.level, t["instance_id"], cond, seed).exists():
                    if cond != "C7":          # C7 has records only where C6 shows the gold file
                        missing.append((cond, t["instance_id"]))
                    continue
                f = out_dir / f"{t['instance_id']}.json"
                if f.exists() and not (a.retry_errors and json.loads(f.read_text())["exit_status"] == "error"):
                    continue
                out_dir.mkdir(parents=True, exist_ok=True)
                todo.append((t, cond, seed, out_dir))
    if missing:
        print(f"no compression record for {len(missing)} runs, for example {missing[:3]}; "
              "run build_compression.py first", flush=True)
        return 1
    for t, *_ in todo:            # fill the repo file cache before the threads start
        repo_files(t)
    print(f"{a.level}: {len(todo)} runs to do -> {RESULTS_ROOT / a.level}", flush=True)
    with ThreadPoolExecutor(a.workers) as pool:
        futs = {pool.submit(run_one, t, c, s, a.level, d, sha): (t["instance_id"], c, s) for t, c, s, d in todo}
        for f in as_completed(futs):
            try:
                print(time.strftime("%H:%M:%S"), f.result(), flush=True)
            except Exception as e:
                print(time.strftime("%H:%M:%S"), futs[f], "FAILED", repr(e), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
