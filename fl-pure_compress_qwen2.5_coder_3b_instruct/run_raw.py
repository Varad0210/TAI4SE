"""C10 raw source: no compression, no ranking. The model reads full source files in random order until
the whole prompt is 95 % of its context window, then it answers once with a ranked file list.

Files: the same Python files as C1-C9 (test files removed), shuffled with the seed "<instance_id>:<seed>".
The last file is cut at the limit. Tokens are counted with the served model's own tokenizer (vLLM /tokenize).

Output: <results>/raw-95pct/C10_raw_source/seed<n>/<instance_id>.json, and raw-95pct/summary.md

Usage:
    python run_raw.py [--seeds 0 1 2] [--only ID ...] [--workers 4] [--retry-errors]
    python run_raw.py --summarize
"""

import argparse
import json
import random
import statistics
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

from pure_config import (API_BASE, API_KEY, MAX_MODEL_LEN, MODEL_NAME, RESULTS_ROOT, SEED, SERVED_MODEL,
                         TEMPERATURE, TOP_P, load_tasks)

from _common import select_files  # noqa: E402  (compress_tool)
from common import LOCAL, add_worktree, remove_worktree  # noqa: E402  (SWE-agent folder)
from convert import score  # noqa: E402
from run_pure import SYSTEM, USER, parse_answer, repo_files, tai4se_sha  # noqa: E402

LEVEL = "raw-95pct"
LIMIT = int(MAX_MODEL_LEN * 0.95)        # 31,129 tokens: the whole prompt with the chat template
MAX_OUTPUT = 1_600                       # 32,768 - 31,129 = 1,639 tokens are left
SEEDS = (0, 1, 2)
OUT = RESULTS_ROOT / LEVEL
CELL = OUT / "C10_raw_source"
VIEW = """
To help you, here is a part of the source code of the repository. The files are in random order, and many files are missing:

<repository_source>
{text}
</repository_source>
"""


def post(url: str, body: dict, timeout: int = 900) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


ROOT_URL = API_BASE[:-len("/v1")]


def count_chat(messages: list) -> int:
    return post(f"{ROOT_URL}/tokenize", {"model": SERVED_MODEL, "messages": messages,
                                         "add_generation_prompt": True})["count"]


def tokenize(text: str) -> list:
    return post(f"{ROOT_URL}/tokenize", {"model": SERVED_MODEL, "prompt": text,
                                         "add_special_tokens": False})["tokens"]


def detokenize(ids: list) -> str:
    return post(f"{ROOT_URL}/detokenize", {"model": SERVED_MODEL, "tokens": ids})["prompt"]


def build_messages(task: dict, text: str) -> list:
    user = USER.format(repo=task["repo"], issue=task["problem_statement"], view=VIEW.format(text=text),
                       and_view=" and the source code")
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]


def read_sources(task: dict) -> dict:
    wt = LOCAL / "raw" / task["instance_id"]
    add_worktree(task["repo"], task["base_commit"], wt)
    try:
        root, paths, _ = select_files(wt)
        return {p: (root / p).read_bytes().decode("utf-8", errors="replace") for p in paths if p.endswith(".py")}
    finally:
        remove_worktree(task["repo"], wt)


def fill_window(task: dict, sources: dict, seed: int) -> tuple:
    """Return (messages, info). Add files until the whole prompt has LIMIT tokens."""
    order = sorted(sources)
    random.Random(f"{task['instance_id']}:{seed}").shuffle(order)
    room = LIMIT - count_chat(build_messages(task, ""))
    blocks, ends, size = [], [], 0
    for p in order:                              # 12 characters per token is far above code (about 3.5)
        block = f"### {p}\n{sources[p].rstrip()}\n\n"
        blocks.append(block)
        size += len(block)
        ends.append((p, size))
        if size > 12 * room:
            break
    full = "".join(blocks)
    ids = tokenize(full)
    text, reached = full, False
    keep = min(room, len(ids))
    while True:
        if keep < len(ids):
            text, reached = detokenize(ids[:keep]).rstrip("�"), True
        messages = build_messages(task, text)
        n = count_chat(messages)
        if n <= LIMIT:
            break
        keep -= n - LIMIT                        # the template and the text can merge tokens at the border
    cut = len(text)
    complete = [p for p, e in ends if e <= cut]
    start, partial = 0, None
    for p, e in ends:
        if start + len(f"### {p}\n") < cut < e:
            partial = p
        start = e
    gold = task["gold_files"][0]
    rank = {p: i + 1 for i, p in enumerate(order)}
    total = sum(len(s) for s in sources.values())
    read = sum(len(sources[p]) for p in complete) + (max(0, cut - dict(
        zip([q for q, _ in ends], [0] + [e for _, e in ends][:-1]))[partial]) if partial else 0)
    info = {"order": "random", "seed": seed, "prompt_limit": LIMIT, "prompt_tokens_counted": n,
            "reached_limit": reached, "files_total": len(order), "files_complete": len(complete),
            "partial_file": partial, "repo_chars": total, "share_of_repo_read": round(min(1.0, read / total), 5),
            "gold_position_in_order": rank.get(gold),
            "gold_in_prompt": ("complete" if gold in complete else "partial" if gold == partial else "no"),
            "files_read": complete + ([partial] if partial else [])}
    return messages, info


def run_one(task: dict, sources: dict, seed: int, sha: str) -> str:
    t0 = time.perf_counter()
    response, usage, finish, error, info = "", {}, None, None, {}
    try:
        messages, info = fill_window(task, sources, seed)
        out = post(f"{API_BASE}/chat/completions", {
            "model": SERVED_MODEL, "messages": messages, "temperature": TEMPERATURE, "top_p": TOP_P, "seed": SEED,
            "max_tokens": min(MAX_OUTPUT, MAX_MODEL_LEN - info["prompt_tokens_counted"])})
        ch = out["choices"][0]
        response, usage, finish = ch["message"].get("content") or "", out.get("usage", {}), ch.get("finish_reason")
    except urllib.error.HTTPError as e:
        error = f"HTTP {e.code}: {e.read().decode(errors='replace')[:500]}"
    except Exception as e:
        error = repr(e)[:500]
    files, ok = parse_answer(response) if not error else ([], False)
    status = ("error" if error else "format_error" if not ok else "submitted" if files else "no_files")
    known, gold = repo_files(task), task["gold_files"]
    m = score(files, gold)
    m.update(n_submitted=len(files), format_ok=ok, top1_valid=bool(files) and files[0] in known,
             valid_path_rate=round(sum(f in known for f in files) / len(files), 3) if files else None,
             top1_read=bool(files) and files[0] in info.get("files_read", []))
    rec = {"instance_id": task["instance_id"], "model_name": MODEL_NAME, "target": bool(m["hit@1"]),
           "exit_status": status, "response": response, "finish_reason": finish, "error": error,
           "submitted_files": files, "gold_files": gold,
           "condition": {"tool": "C10", "tool_name": "raw_source", "ranking": "random", "seed": seed, "level": LEVEL,
                         "harness": "none", "temperature": TEMPERATURE, "top_p": TOP_P, "decoding_seed": SEED,
                         "max_output_tokens": MAX_OUTPUT, "max_model_len": MAX_MODEL_LEN, "tai4se": sha},
           "context": info, "metrics": m,
           "cost": {"prompt_tokens": usage.get("prompt_tokens", 0),
                    "completion_tokens": usage.get("completion_tokens", 0),
                    "total_s": round(time.perf_counter() - t0, 2)}}
    d = CELL / f"seed{seed}"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{task['instance_id']}.json").write_text(json.dumps(rec, indent=1))
    return (f"seed{seed} {task['instance_id']} exit={status} hit@1={m['hit@1']} gold={info.get('gold_in_prompt')} "
            f"read={info.get('share_of_repo_read')} in={rec['cost']['prompt_tokens']} "
            f"out={rec['cost']['completion_tokens']} {error or ''}")


def summarize() -> None:
    lines = ["# raw-95pct: no compression, files in random order until 95 % of the window", "",
             "| seed | n | hit@1 | submitted | errors | gold file read (complete / partial) | hit@1 when gold read "
             "| hit@1 when not read | median share of repo read | median files read | median prompt tokens |",
             "|" + "---|" * 11]
    hits = []
    for s in SEEDS:
        rs = [json.loads(f.read_text()) for f in sorted((CELL / f"seed{s}").glob("*.json"))]
        if not rs:
            continue
        done = [r for r in rs if r["exit_status"] != "error"]
        g = [r for r in done if r["context"]["gold_in_prompt"] != "no"]
        ng = [r for r in done if r["context"]["gold_in_prompt"] == "no"]
        h = sum(r["metrics"]["hit@1"] for r in rs)
        hits.append(h)
        med = lambda f: statistics.median(f(r) for r in done)  # noqa: E731
        lines.append(f"| {s} | {len(rs)} | {h} | {sum(r['exit_status'] == 'submitted' for r in rs)} | {len(rs) - len(done)} "
                     f"| {sum(r['context']['gold_in_prompt'] == 'complete' for r in g)} / "
                     f"{sum(r['context']['gold_in_prompt'] == 'partial' for r in g)} "
                     f"| {sum(r['metrics']['hit@1'] for r in g)}/{len(g)} | {sum(r['metrics']['hit@1'] for r in ng)}/{len(ng)} "
                     f"| {med(lambda r: r['context']['share_of_repo_read']):.2%} "
                     f"| {med(lambda r: len(r['context']['files_read'])):.0f} | {med(lambda r: r['cost']['prompt_tokens']):.0f} |")
    if hits:
        sd = statistics.stdev(hits) if len(hits) > 1 else 0
        lines += ["", f"hit@1 mean over {len(hits)} seeds: {statistics.mean(hits):.1f} (sd {sd:.1f})"]
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", nargs="*", type=int, default=list(SEEDS))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--workers", type=int, default=4)      # about 5 prompts of 31K tokens fit the KV cache
    ap.add_argument("--retry-errors", action="store_true")
    ap.add_argument("--summarize", action="store_true")
    a = ap.parse_args()
    if not a.summarize:
        sha = tai4se_sha()
        with ThreadPoolExecutor(a.workers) as pool:
            futs = []
            for t in load_tasks():
                if a.only and t["instance_id"] not in a.only:
                    continue
                todo = []
                for s in a.seeds:
                    f = CELL / f"seed{s}" / f"{t['instance_id']}.json"
                    if not f.exists() or (a.retry_errors and json.loads(f.read_text())["exit_status"] == "error"):
                        todo.append(s)
                if todo:
                    repo_files(t)
                    src = read_sources(t)
                    futs += [pool.submit(run_one, t, src, s, sha) for s in todo]
            for f in as_completed(futs):
                print(time.strftime("%H:%M:%S"), f.result(), flush=True)
    summarize()
    return 0


if __name__ == "__main__":
    sys.exit(main())
