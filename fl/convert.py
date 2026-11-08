"""Convert one SWE-agent .traj file into the nebius-style record with our metrics.

The core fields follow nebius/SWE-agent-trajectories:
    instance_id, model_name, target, exit_status, trajectory[{role, text, system_prompt, mask}]
`generated_patch` and `eval_logs` are replaced by `submitted_files` and `gold_files`.
`mask` keeps the nebius meaning (true = a model turn). It is not the history processor.
"""

import re
from collections import Counter

from common import KS, MAX_SUBMIT

MODEL_NAME = "Qwen2.5-Coder-3B-Instruct"
KNOWN_TOOLS = {"find_file", "search_dir", "search_file", "open", "goto", "scroll_up",
               "scroll_down", "submit_localization"}
READ_CMDS = re.compile(r"^\s*(cat|head|tail|sed|less|more|nl|awk|grep)\b")
PATH_SPLIT = re.compile(r"[\s,;'\"\[\]]+")


def _text(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    return "\n".join(c.get("text", "") for c in content if isinstance(c, dict))


def tool_name(action: str) -> str:
    first = action.strip().split(maxsplit=1)[0] if action.strip() else ""
    return first if first in KNOWN_TOOLS else "bash"


def normalize_path(p: str) -> str:
    p = p.strip()
    for prefix in ("/testbed/", "testbed/", "./"):
        if p.startswith(prefix):
            p = p[len(prefix):]
    return p.lstrip("/")


def parse_submission(text: str) -> list:
    out = []
    for tok in PATH_SPLIT.split(text or ""):
        p = normalize_path(tok)
        if p and ("/" in p or "." in p) and p not in out:
            out.append(p)
    return out[:MAX_SUBMIT]


def map_exit(raw) -> str:
    raw = str(raw or "")
    if raw == "submitted":
        return "submitted"
    for key, name in (("exit_context", "context_overflow"), ("exit_cost", "step_limit"),
                      ("exit_format", "format_error")):
        if key in raw:
            return name
    if raw.startswith("submitted"):     # autosubmission with a git diff, not a file list
        return "no_submit"
    return "error" if raw else "no_submit"


def real_steps(traj: dict) -> list:
    """Trajectory steps that did something. This SWE-agent version can save an empty first step."""
    return [s for s in traj.get("trajectory", [])
            if (s.get("action") or "").strip() or (s.get("thought") or "").strip()]


def build_trajectory(traj: dict) -> list:
    """Map the SWE-agent history to nebius messages. Add action data to each ai turn."""
    steps = real_steps(traj)
    out, step_i = [], 0
    for m in traj.get("history", []):
        role, mtype = m.get("role"), m.get("message_type")
        if mtype == "demonstration" or m.get("is_demo"):
            continue
        if role == "system":
            out.append({"role": "system", "system_prompt": _text(m.get("content")), "text": None, "mask": False})
        elif role == "assistant":
            rec = {"role": "ai", "text": _text(m.get("content")), "mask": True}
            if mtype in ("action", None) and step_i < len(steps):
                s = steps[step_i]
                step_i += 1
                act = m.get("action") or s.get("action", "") or ""
                thought = (m.get("thought") or s.get("thought") or "").strip()
                rec.update(thought=thought, action=act, tool=tool_name(act),
                           execution_time=round(s.get("execution_time", 0.0), 3))
                if thought and thought not in rec["text"]:
                    rec["text"] = (thought + "\n\n" + rec["text"]).strip()
                if act and act not in rec["text"]:
                    rec["text"] = (rec["text"] + "\n\n" + act).strip()
            out.append(rec)
        else:   # user or tool -> observation / prompt
            out.append({"role": "user", "text": _text(m.get("content")), "mask": False})
    return out


def score(submitted: list, gold: list) -> dict:
    ranks = [submitted.index(g) + 1 for g in gold if g in submitted]
    best = min(ranks) if ranks else None
    m = {f"hit@{k}": int(best is not None and best <= k) for k in KS}
    m["rr"] = round(1.0 / best, 4) if best else 0.0
    return m


def gold_opened(actions: list, gold: list) -> bool:
    for a in actions:
        t = tool_name(a)
        if t in ("open", "search_file") or (t == "bash" and READ_CMDS.match(a)):
            if any(g in a for g in gold):
                return True
    return False


def convert(traj: dict, task: dict, ctx: dict, condition: dict, timing: dict, repo_modified) -> dict:
    info = traj.get("info", {})
    steps = real_steps(traj)
    actions = [s.get("action", "") or "" for s in steps]
    exit_status = map_exit(info.get("exit_status"))
    submitted = parse_submission(info.get("submission") or "") if exit_status == "submitted" else []
    gold = task["gold_files"]

    metrics = score(submitted, gold)
    metrics["gold_opened"] = gold_opened(actions, gold)
    top = ctx.get("top_files") or []
    metrics["overlap_tool_top10"] = (round(len(set(submitted) & set(top)) / len(submitted), 3)
                                     if submitted and condition["tool"] in ("C3", "C4", "C5", "C6") else None)
    metrics["repo_modified"] = repo_modified

    stats = info.get("model_stats", {})
    api_calls = int(stats.get("api_calls", 0))
    tool_calls = Counter(tool_name(a) for a in actions if a.strip())
    cost = {
        "steps": len(steps),
        "model_calls": api_calls,
        "tool_calls": dict(tool_calls),
        "format_errors": max(0, api_calls - len(steps)),
        "total_tokens": int(stats.get("tokens_sent", 0)) + int(stats.get("tokens_received", 0)),
        **timing,
    }
    return {
        "instance_id": task["instance_id"],
        "model_name": MODEL_NAME,
        "target": bool(metrics["hit@10"]),
        "exit_status": exit_status,
        "exit_status_raw": info.get("exit_status"),
        "trajectory": build_trajectory(traj),
        "submitted_files": submitted,
        "gold_files": gold,
        "condition": condition,
        "context": {k: ctx.get(k) for k in ("token_count", "over_budget", "cut_by_runner", "files_kept",
                                            "gold_in_context", "gold_rank_in_context")},
        "metrics": metrics,
        "cost": cost,
    }
