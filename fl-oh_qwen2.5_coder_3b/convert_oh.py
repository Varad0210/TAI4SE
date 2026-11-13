"""Convert one OpenHands FL row into per-task records in the team's schema.

The schema, metrics and file names are the same as in
../fl-swe_qwen2.5_coder_3b_instruct/convert.py, so the team's summarize.py works on these records:

    FL_RESULTS=results/oh_qwen2.5_coder_3b python fl-swe_qwen2.5_coder_3b_instruct/summarize.py

Input: the OpenHands run folder (it holds output.critic_attempt_1.jsonl).
Output: results/oh_qwen2.5_coder_3b/C0_none__<history>/<instance_id>.json, and the raw
OpenHands records as results/oh_qwen2.5_coder_3b/trajectories/C0_none__<history>.jsonl.xz.

Usage (the benchmarks venv has `datasets`):
    ext/benchmarks/.venv/bin/python fl-oh_qwen2.5_coder_3b/convert_oh.py <oh_run_dir> <history> <llm_config.json>
"""

import json
import lzma
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

FL_DIR = Path(__file__).resolve().parent
ROOT = FL_DIR.parent
sys.path.insert(0, str(ROOT / "fl-swe_qwen2.5_coder_3b_instruct"))
from common import MAX_SUBMIT, cell_name, task_ids_from_txt  # noqa: E402
from convert import READ_CMDS, score  # noqa: E402  same hit@k / rr as the team
from prepare_tasks import gold_files  # noqa: E402  same gold label as the team

MODEL_NAME = "Qwen2.5-Coder-3B"
RESULTS_DIR = Path(os.environ.get("FL_OH_RESULTS", ROOT / "results" / "oh_qwen2.5_coder_3b"))
OH_CONDENSER = {"none": "cap", "mask": "lastn", "custom": "trunc"}
PY_PATH = re.compile(r"[\w./-]+\.py\b")


def git_sha(path: Path) -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=path, capture_output=True,
                              text=True, check=True).stdout.strip()
    except Exception:
        return "unknown"


def text_of(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        return content.get("text", "")
    return "\n".join(c.get("text", "") for c in content if isinstance(c, dict))


def normalize_path(p: str, repo_path: str) -> str:
    p = p.strip()
    for prefix in (repo_path, repo_path.rstrip("/"), "/testbed/", "./"):
        if prefix and p.startswith(prefix):
            p = p[len(prefix):]
    return p.lstrip("/")


def parse_submission(message: str, repo_path: str) -> list:
    """The finish message can hold prose, so take the .py paths in their order."""
    out = []
    for m in PY_PATH.findall(message or ""):
        p = normalize_path(m, repo_path)
        if p and p not in out:
            out.append(p)
    return out[:MAX_SUBMIT]


def action_text(ev: dict) -> str:
    a = ev.get("action") or {}
    kind = a.get("kind", "")
    if kind == "TerminalAction":
        return a.get("command", "")
    if kind == "FileEditorAction":
        rng = a.get("view_range")
        return f"file_editor {a.get('command', '')} {a.get('path', '')}" + (f" {rng}" if rng else "")
    if kind == "FinishAction":
        return "finish " + a.get("message", "")
    return f"{ev.get('tool_name', '')} " + json.dumps({k: v for k, v in a.items() if k != "kind"})


def opened(ev: dict, gold: list) -> bool:
    a = ev.get("action") or {}
    if a.get("kind") == "FileEditorAction" and a.get("command") == "view":
        return any(str(a.get("path", "")).endswith(g) for g in gold)
    if a.get("kind") == "TerminalAction":
        cmd = a.get("command", "")
        return bool(READ_CMDS.match(cmd)) and any(g in cmd for g in gold)
    return False


def ts(ev: dict):
    try:
        return datetime.fromisoformat(ev["timestamp"])
    except Exception:
        return None


OBS_CAP = 3000   # like the team records (SWE-agent max_observation_length). Full outputs: trajectories/*.jsonl.xz


def cap_obs(text: str) -> str:
    return text if len(text) <= OBS_CAP else text[:OBS_CAP] + f"\n[... {len(text) - OBS_CAP} more chars in trajectories/]"


def build_trajectory(history: list) -> list:
    out = []
    for ev in history:
        kind = ev.get("kind")
        if kind == "SystemPromptEvent":
            out.append({"role": "system", "system_prompt": text_of(ev.get("system_prompt")), "text": None,
                        "mask": False})
        elif kind == "MessageEvent":
            msg = ev.get("llm_message") or {}
            role = "ai" if ev.get("source") == "agent" else "user"
            out.append({"role": role, "text": text_of(msg.get("content")), "mask": role == "ai"})
        elif kind == "ActionEvent":
            thought = "\n".join(text_of(t) for t in ev.get("thought") or []).strip()
            summary = (ev.get("summary") or "").strip()
            act = action_text(ev)
            out.append({"role": "ai", "text": "\n\n".join(x for x in (thought, summary, act) if x), "mask": True,
                        "thought": thought or summary, "action": act, "tool": ev.get("tool_name")})
        elif kind == "ObservationEvent":
            obs = ev.get("observation") or {}
            out.append({"role": "user", "text": cap_obs(text_of(obs.get("content"))), "mask": False})
        elif kind == "AgentErrorEvent":
            out.append({"role": "user", "text": ev.get("error", ""), "mask": False})
    return out


def exit_status(rec: dict, history: list, submitted: list) -> str:
    if rec.get("error"):
        return "error"                      # infra error after all retries
    if any((e.get("action") or {}).get("kind") == "FinishAction" for e in history if e.get("kind") == "ActionEvent"):
        return "submitted" if submitted else "no_submit"
    fl_end = (rec.get("test_result") or {}).get("fl_end") or {}
    if fl_end.get("status") == "stuck":
        return "stuck"                      # OpenHands' stuck detector (SWE-agent has none)
    codes = [e.get("code", "") for e in history if e.get("kind") == "ConversationErrorEvent"]
    detail = fl_end.get("detail", "") + " ".join(e.get("detail", "") for e in history
                                                 if e.get("kind") == "ConversationErrorEvent")
    if "MaxIterationsReached" in codes or "maximum iterations" in detail:
        return "step_limit"
    if any("ContextWindow" in c for c in codes) or "context" in detail.lower() and "window" in detail.lower():
        return "context_overflow"
    return "error" if (codes or fl_end) else "no_submit"


def convert(rec: dict, task: dict, history_name: str, llm: dict, shas: dict) -> dict:
    history = rec.get("history") or []
    repo_path = f"/workspace/{task['repo'].split('/')[-1]}/"
    gold = task["gold_files"]
    actions = [e for e in history if e.get("kind") == "ActionEvent"]
    finish = [e for e in actions if (e.get("action") or {}).get("kind") == "FinishAction"]
    submitted = parse_submission((finish[-1]["action"].get("message", "") if finish else ""), repo_path)
    status = exit_status(rec, history, submitted)
    if status != "submitted":
        submitted = []

    metrics = score(submitted, gold)
    metrics["gold_opened"] = any(opened(e, gold) for e in actions)
    metrics["overlap_tool_top10"] = None
    patch = (rec.get("test_result") or {}).get("git_patch")
    metrics["repo_modified"] = bool(patch.strip()) if isinstance(patch, str) else None

    m = rec.get("metrics") or {}
    usage = m.get("accumulated_token_usage") or {}
    times = [t for t in (ts(e) for e in history) if t is not None]
    agent_s = round((max(times) - min(times)).total_seconds(), 2) if times else 0.0
    cost = {
        "steps": len(actions),
        "model_calls": len(m.get("response_latencies") or []),
        "tool_calls": dict(Counter(e.get("tool_name", "") for e in actions)),
        "format_errors": sum(e.get("kind") == "AgentErrorEvent" for e in history),
        "total_tokens": int(usage.get("prompt_tokens", 0)) + int(usage.get("completion_tokens", 0)),
        "env_setup_s": None, "tool_s": 0.0, "agent_s": agent_s, "total_s": agent_s,
    }
    extra = llm.get("litellm_extra_body", {})
    condition = {"tool": "C0", "tool_name": "none", "history": history_name,
                 "oh_condenser": OH_CONDENSER[history_name], "scaffold": "openhands",
                 "model": "Qwen/Qwen2.5-Coder-3B", "temperature": llm.get("temperature"),
                 "top_p": llm.get("top_p"), "repetition_penalty": extra.get("repetition_penalty"),
                 "step_limit": 30, "max_output_tokens": llm.get("max_output_tokens"),
                 "max_input_tokens": llm.get("max_input_tokens"), "tool_budget": None,
                 "variant": f"tool_choice_{extra.get('tool_choice', 'auto')}", "interface": "openhands_default",
                 **shas}
    out = {
        "instance_id": task["instance_id"],
        "model_name": MODEL_NAME,
        "target": bool(metrics["hit@10"]),
        "exit_status": status,
        "exit_status_raw": ((rec.get("test_result") or {}).get("fl_end") or {}).get("status")
                           or ("error: " + rec["error"][-300:] if rec.get("error") else ("finished" if finish else None)),
        "trajectory": build_trajectory(history),
        "submitted_files": submitted,
        "gold_files": gold,
        "condition": condition,
        "context": {"token_count": 0, "over_budget": False, "cut_by_runner": False, "files_kept": 0,
                    "gold_in_context": None, "gold_rank_in_context": None},
        "metrics": metrics,
        "cost": cost,
    }
    if rec.get("error"):
        out["exit_note"] = rec["error"][-1000:]
    return out


def load_tasks(ids: list) -> dict:
    from datasets import load_dataset
    ds = {r["instance_id"]: r for r in load_dataset("princeton-nlp/SWE-bench_Lite", split="test")}
    return {i: {"instance_id": i, "repo": ds[i]["repo"], "gold_files": gold_files(ds[i]["patch"])} for i in ids}


def main() -> int:
    run_dir, history_name, llm_path = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    src = run_dir / "output.critic_attempt_1.jsonl"
    llm = json.loads(llm_path.read_text())
    bench = ROOT / "ext" / "benchmarks"
    shas = {"tai4se": git_sha(ROOT), "oh_benchmarks": git_sha(bench),
            "oh_sdk": git_sha(bench / "vendor" / "software-agent-sdk")}
    recs = {}
    for line in src.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            recs[r["instance_id"]] = r          # the last record of a task wins
    tasks = load_tasks(task_ids_from_txt())
    cell = cell_name("C0", history_name)
    cell_dir = RESULTS_DIR / cell
    cell_dir.mkdir(parents=True, exist_ok=True)
    counts = Counter()
    for iid, r in recs.items():
        if iid not in tasks:
            continue
        out = convert(r, tasks[iid], history_name, llm, shas)
        (cell_dir / f"{iid}.json").write_text(json.dumps(out, indent=1))
        counts[out["exit_status"]] += 1
        counts["hit@1"] += out["metrics"]["hit@1"]
    traj_dir = RESULTS_DIR / "trajectories"
    traj_dir.mkdir(exist_ok=True)
    with lzma.open(traj_dir / f"{cell}.jsonl.xz", "wt") as f:
        f.write(src.read_text())
    print(f"{cell}: {len(recs)} records -> {cell_dir}; {dict(counts)}")
    missing = [i for i in tasks if i not in recs]
    if missing:
        print(f"missing {len(missing)} tasks: {' '.join(missing)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
