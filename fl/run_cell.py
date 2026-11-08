"""Run one cell (tool condition x history processor) over the 50 tasks.

For each task:
  1. Make a git worktree at base_commit on node-local disk.
  2. Start a Singularity container with the worktree at /testbed and run swerex-remote in it.
  3. Run `sweagent run` with the remote deployment and the injected context.
  4. Stop the container, convert the .traj file, and remove the worktree.

A finished task (its JSON exists) is skipped, so a stopped job can continue.
The vLLM server must already run (see slurm/run_cell.sbatch).

Usage:
    python fl/run_cell.py --cond C4 --history mask [--workers 4] [--only ID ...] [--retry-errors]

Environment:
    FL_SIF          Singularity image with python 3.11 + git (docker://python:3.11)
    FL_SWEREX_VENV  venv with swe-rex, made inside the image at /opt/swerex (see setup_arc.sh)
    FL_WORK, FL_LOCAL, FL_RESULTS  see common.py
    SWEAGENT        sweagent executable (default: sweagent on PATH)
"""

import argparse
import json
import os
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.request

import yaml
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from common import (CONDITIONS, CONTEXTS_DIR, FL_DIR, LOCAL, REPOS_DIR, RESULTS_DIR, ROOT, TOOL_BUDGET,
                    WORK, add_worktree, cell_name, git, load_tasks, remove_worktree)
from convert import convert

SWE_AGENT_DIR = ROOT / "ext" / "SWE-agent"
SIF = os.environ.get("FL_SIF", str(WORK / "python311.sif"))
SWEREX_VENV = os.environ.get("FL_SWEREX_VENV", str(WORK / "swerex-venv"))
SWEAGENT = os.environ.get("SWEAGENT", "sweagent")
TASK_TIMEOUT_S = 45 * 60
HISTORY_CONFIG = {"none": ROOT / "configs" / "none.yaml",
                  "mask": ROOT / "configs" / "mask.yaml",
                  "custom": ROOT / "configs" / "custom.yaml"}
_print_lock = threading.Lock()


def log(msg: str) -> None:
    with _print_lock:
        print(time.strftime("%H:%M:%S"), msg, flush=True)


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def wait_alive(port: int, token: str, proc: subprocess.Popen, timeout: float = 120) -> None:
    url = f"http://127.0.0.1:{port}/is_alive"
    end = time.time() + timeout
    while time.time() < end:
        if proc.poll() is not None:
            raise RuntimeError(f"swerex-remote exited with code {proc.returncode}")
        try:
            req = urllib.request.Request(url, headers={"X-API-Key": token})
            with urllib.request.urlopen(req, timeout=2) as r:
                if r.status == 200:
                    return
        except Exception:
            pass
        time.sleep(0.5)
    raise TimeoutError("swerex-remote did not start")


def start_container(wt: Path, root_dir: Path, port: int, token: str, log_file) -> subprocess.Popen:
    cmd = ["singularity", "exec", "--containall", "--no-home", "--pwd", "/testbed",
           "--bind", f"{wt}:/testbed",
           "--bind", f"{root_dir}:/root",
           "--bind", f"{SWEREX_VENV}:/opt/swerex:ro",
           "--bind", f"{REPOS_DIR}:{REPOS_DIR}",      # the worktree's .git file points here
           SIF, "/opt/swerex/bin/swerex-remote", "--port", str(port), "--auth-token", token]
    return subprocess.Popen(cmd, stdout=log_file, stderr=subprocess.STDOUT)


def bundles() -> list:
    return [{"path": str(SWE_AGENT_DIR / "tools" / "registry")},
            {"path": str(SWE_AGENT_DIR / "tools" / "search")},
            {"path": str(WORK / "tools" / "windowed_ro")},
            {"path": str(FL_DIR / "tools" / "submit_localization")}]


def run_config(task: dict, ctx: dict, port: int, token: str, out_dir: Path) -> dict:
    agent = {"tools": {"bundles": bundles()}}
    if os.environ.get("FL_API_BASE"):         # the job picks a free vLLM port
        agent["model"] = {"api_base": os.environ["FL_API_BASE"]}
    return {
        "env": {
            "deployment": {"type": "remote", "host": "http://127.0.0.1", "port": port,
                           "auth_token": token, "timeout": 60},
            # The worktree is new and already at base_commit. reset=False skips SWE-agent's
            # reset, which runs `git fetch` from GitHub and can fail at random.
            "repo": {"type": "preexisting", "repo_name": "testbed", "base_commit": task["base_commit"],
                     "reset": False},
        },
        "problem_statement": {"type": "text", "id": task["instance_id"], "text": task["problem_statement"],
                              "extra_fields": {"repo_context": ctx.get("text", "")}},
        "agent": agent,
        "output_dir": str(out_dir),
    }


def tai4se_sha() -> str:
    try:
        return git("rev-parse", "--short", "HEAD", cwd=ROOT)
    except Exception:
        return "unknown"


def run_task(task: dict, cond: str, history: str, cell_dir: Path, variant: str = "") -> str:
    iid = task["instance_id"]
    ctx = json.loads((CONTEXTS_DIR / iid / f"{cond}.json").read_text())
    run_dir = LOCAL / "runs" / cell_dir.name / iid
    if run_dir.exists():
        shutil.rmtree(run_dir, ignore_errors=True)
    wt, root_dir, out_dir = run_dir / "testbed", run_dir / "root", run_dir / "out"
    root_dir.mkdir(parents=True)
    (root_dir / ".bashrc").write_text("")
    out_dir.mkdir(parents=True)
    port, token = free_port(), secrets.token_hex(16)
    model_over = {}
    if variant:
        model_over = (yaml.safe_load((FL_DIR / "configs" / f"variant_{variant}.yaml").read_text())
                      .get("agent", {}).get("model", {}))
    condition = {"tool": cond, "tool_name": CONDITIONS[cond][0], "history": history,
                 "temperature": model_over.get("temperature", 0.0), "top_p": model_over.get("top_p", 1.0),
                 "seed": model_over.get("completion_kwargs", {}).get("seed"), "step_limit": 30, "max_output_tokens": 4096, "max_input_tokens": 28672,
                 "tool_budget": TOOL_BUDGET, "swe_agent": "3ea751c", "tai4se": tai4se_sha(),
                 "variant": variant or "tool_required_thought"}
    proc, exit_note = None, None
    t0 = time.perf_counter()
    with open(cell_dir / f"{iid}.container.log", "w") as clog, open(cell_dir / f"{iid}.sweagent.log", "w") as slog:
        try:
            add_worktree(task["repo"], task["base_commit"], wt)
            proc = start_container(wt, root_dir, port, token, clog)
            wait_alive(port, token, proc)
            t1 = time.perf_counter()
            cfg = run_dir / "run_config.yaml"
            cfg.write_text(json.dumps(run_config(task, ctx, port, token, out_dir), indent=1))
            cmd = [SWEAGENT, "run",
                   "--config", str(FL_DIR / "configs" / "fl_base.yaml"),
                   "--config", str(FL_DIR / "configs" / "qwen25coder3b.yaml"),
                   "--config", str(HISTORY_CONFIG[history])]
            if variant:
                cmd += ["--config", str(FL_DIR / "configs" / f"variant_{variant}.yaml")]
            cmd += ["--config", str(cfg)]
            try:
                subprocess.run(cmd, cwd=SWE_AGENT_DIR, stdout=slog, stderr=subprocess.STDOUT,
                               timeout=TASK_TIMEOUT_S, check=False)
            except subprocess.TimeoutExpired:
                exit_note = "timeout"
            t2 = time.perf_counter()
            status = git("status", "--porcelain", cwd=wt, check=False)
            repo_modified = bool(status.strip())
        except Exception as e:  # setup failure
            exit_note = f"setup_error: {e}"
            t1 = t2 = time.perf_counter()
            repo_modified = None
        finally:
            if proc is not None:
                proc.terminate()
                try:
                    proc.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    proc.kill()

    timing = {"env_setup_s": round(t1 - t0, 2), "tool_s": ctx.get("tool_s", 0.0),
              "agent_s": round(t2 - t1, 2)}
    timing["total_s"] = round(timing["env_setup_s"] + timing["tool_s"] + timing["agent_s"], 2)

    trajs = list(out_dir.rglob("*.traj"))
    if trajs:
        traj = json.loads(trajs[0].read_text())
        shutil.copy(trajs[0], cell_dir / f"{iid}.traj")
    else:
        traj = {"info": {"exit_status": "error"}, "trajectory": [], "history": []}
    rec = convert(traj, task, ctx, condition, timing, repo_modified)
    if exit_note:
        rec["exit_status"], rec["exit_note"] = "error", exit_note
    (cell_dir / f"{iid}.json").write_text(json.dumps(rec, indent=1))

    remove_worktree(task["repo"], wt)
    shutil.rmtree(run_dir, ignore_errors=True)
    m = rec["metrics"]
    return (f"{iid} exit={rec['exit_status']} hit@1={m['hit@1']} hit@10={m['hit@10']} "
            f"steps={rec['cost']['steps']} tok={rec['cost']['total_tokens']} t={timing['total_s']}s")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=sorted(CONDITIONS))
    ap.add_argument("--history", required=True, choices=sorted(HISTORY_CONFIG))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--retry-errors", action="store_true")
    ap.add_argument("--variant", default="", help="adds configs/variant_<name>.yaml; results go to <cell>__<name>")
    args = ap.parse_args()

    if args.variant and not (FL_DIR / "configs" / f"variant_{args.variant}.yaml").exists():
        ap.error(f"no configs/variant_{args.variant}.yaml")
    cell_dir = RESULTS_DIR / (cell_name(args.cond, args.history) + (f"__{args.variant}" if args.variant else ""))
    cell_dir.mkdir(parents=True, exist_ok=True)
    tasks = load_tasks()
    if args.only:
        tasks = [t for t in tasks if t["instance_id"] in set(args.only)]

    todo = []
    for t in tasks:
        f = cell_dir / f"{t['instance_id']}.json"
        if f.exists():
            if not args.retry_errors or json.loads(f.read_text())["exit_status"] != "error":
                continue
        todo.append(t)
    log(f"cell {cell_dir.name}: {len(todo)} to run, {len(tasks) - len(todo)} done")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(run_task, t, args.cond, args.history, cell_dir, args.variant): t for t in todo}
        for f in as_completed(futs):
            try:
                log(f.result())
            except Exception as e:
                log(f"{futs[f]['instance_id']} FAILED: {e!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
