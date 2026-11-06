#!/usr/bin/env python3
"""
Run the OpenHands agent on AIFaultBench bugs for fault localization.

This deliberately does NOT write a full `benchmarks/aifaultbench/` module
(run_infer.py + eval_infer.py + config.py + prompts/ + console scripts +
tests). That shape only pays off at scale; for 2 bugs it is how you lose the
week. This drives the Agent SDK directly instead, and the loop is already
over a list of ids, so it scales later if the group wants it.

    python3 run_aifaultbench.py --bugs 012 047 --model openai/qwen-fl

Results land in work/results/*.json in the shared Record schema.

NOTE ON SDK VERSIONS: the OpenHands Agent SDK moves fast and the benchmarks
repo warns that not every benchmarks version works with every SDK version.
The SDK-touching helpers below (_make_conversation, _run_conversation,
_extract_trajectory) are written to introspect rather than assume. If one
fails, the error tells you the real signature -- fix it there, in one place.
Pin your SDK commit and record it in the results.
"""

from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import time
from dataclasses import asdict
from pathlib import Path

from common import REPORT_FILENAME, Record, build_prompt, norm_path

OUT = Path("work/results")
AIF = Path("work/aifaultbench")
CONTAINER_WORK = "/workspace"


# --------------------------------------------------------------------------
# SDK adapters -- the only version-fragile code in the project
# --------------------------------------------------------------------------

def _make_llm(model: str, base_url: str, api_key: str, native_tools: bool):
    from openhands.sdk import LLM
    kwargs = dict(model=model, base_url=base_url, api_key=api_key,
                  temperature=0.0)
    try:
        return LLM(native_tool_calling=native_tools, **kwargs)
    except TypeError:
        # older/newer SDKs name this differently; fall back to the core args
        print("  ! LLM(native_tool_calling=...) rejected; using defaults")
        return LLM(**kwargs)


def _make_agent(llm):
    from openhands.sdk import Agent, Tool
    from openhands.tools.terminal import TerminalTool
    from openhands.tools.file_editor import FileEditorTool
    tools = [Tool(name=TerminalTool.name), Tool(name=FileEditorTool.name)]
    return Agent(llm=llm, tools=tools)


def _make_conversation(agent, workspace, max_iterations: int):
    """Conversation() has gained and lost kwargs across SDK versions."""
    from openhands.sdk import Conversation
    for kwargs in (
        {"max_iterations": max_iterations},
        {"max_iteration_per_run": max_iterations},
        {},
    ):
        try:
            return Conversation(agent=agent, workspace=workspace, **kwargs), bool(kwargs)
        except TypeError:
            continue
    raise RuntimeError("could not construct Conversation with any known signature")


def _run_conversation(conversation, max_iterations: int, already_capped: bool):
    if already_capped:
        conversation.run()
        return
    try:
        conversation.run(max_iterations=max_iterations)
    except TypeError:
        print(f"  ! could not cap iterations at {max_iterations} -- "
              "watch the run and kill it if it wanders")
        conversation.run()


def _status(conversation) -> str:
    st = getattr(conversation, "state", None)
    for attr in ("execution_status", "agent_status", "status"):
        v = getattr(st, attr, None)
        if v is not None:
            return str(v)
    return "unknown"


def _extract_trajectory(conversation, gold_files: set[str]) -> dict:
    """Pull trajectory metrics out of the event stream.

    Written generically on purpose: event class names differ between SDK
    versions, so we match on the shape of each event rather than its type.
    Anything we cannot find stays at its default instead of crashing a run
    that already cost you 40 minutes.
    """
    out = {
        "n_turns": 0, "n_tool_calls": 0, "tool_calls_by_name": {},
        "tokens_in": 0, "tokens_out": 0,
        "gold_file_ever_opened": False, "turn_gold_file_first_opened": None,
        "n_distinct_files_touched": 0,
    }

    st = getattr(conversation, "state", None)
    events = getattr(st, "events", None) or []
    touched: set[str] = set()

    for i, ev in enumerate(events):
        out["n_turns"] += 1

        name = None
        for attr in ("tool_name", "name", "action"):
            v = getattr(ev, attr, None)
            if isinstance(v, str):
                name = v
                break
        if name:
            out["n_tool_calls"] += 1
            out["tool_calls_by_name"][name] = out["tool_calls_by_name"].get(name, 0) + 1

        # Any path-ish string anywhere in the event payload counts as "looked at".
        blob = ""
        for attr in ("arguments", "args", "command", "path", "file_path", "content"):
            v = getattr(ev, attr, None)
            if v is not None:
                blob += " " + (json.dumps(v) if not isinstance(v, str) else v)

        for gf in gold_files:
            if gf and gf in blob:
                touched.add(gf)
                if not out["gold_file_ever_opened"]:
                    out["gold_file_ever_opened"] = True
                    out["turn_gold_file_first_opened"] = i

        for token in blob.split():
            t = token.strip("\"',()[]{}")
            if t.endswith(".py") and "/" in t:
                touched.add(norm_path(t))

    out["n_distinct_files_touched"] = len(touched)

    # token accounting, if the SDK exposes it
    try:
        m = conversation.conversation_stats.get_combined_metrics()
        usage = getattr(m, "accumulated_token_usage", None)
        if usage is not None:
            out["tokens_in"] = getattr(usage, "prompt_tokens", 0) or 0
            out["tokens_out"] = getattr(usage, "completion_tokens", 0) or 0
    except Exception as e:  # noqa: BLE001 -- never lose a run over telemetry
        print(f"  ! token stats unavailable: {e}")

    return out


# --------------------------------------------------------------------------
# workspace helpers
# --------------------------------------------------------------------------

def _exec(workspace, cmd: str, timeout: int = 600) -> tuple[int, str]:
    r = workspace.execute_command(cmd, timeout=timeout)
    rc = getattr(r, "exit_code", None)
    text = (getattr(r, "stdout", "") or "") + (getattr(r, "stderr", "") or "")
    if rc is None:
        rc = 0 if text else 1
    return rc, text


def _download(workspace, remote: str, local: Path) -> str | None:
    """Prefer file_download over base64-over-stdout.

    The ProgramBench integration lost whole submissions to base64-over-stdout:
    the command-polling loop stops at the first event carrying an exit code,
    and trailing output chunks land in a page that never gets read, so large
    payloads arrive silently truncated. file_download streams over HTTP and
    keeps every byte.
    """
    local.parent.mkdir(parents=True, exist_ok=True)
    try:
        workspace.file_download(remote, str(local))
        return local.read_text(errors="replace")
    except Exception as e:  # noqa: BLE001
        print(f"  ! file_download({remote}) failed: {e}; falling back to cat")
        rc, text = _exec(workspace, f"cat {shlex.quote(remote)} 2>/dev/null", timeout=120)
        return text if rc == 0 and text.strip() else None


# --------------------------------------------------------------------------
# one bug
# --------------------------------------------------------------------------

def run_bug(bug_id: str, gold: dict, args) -> Record:
    from openhands.workspace import DockerWorkspace

    g = gold[bug_id]
    gold_files = {norm_path(l["file"]) for l in g.get("gold_locations", [])}
    src = Path(g["verify_dir"]) if g.get("verify_dir") else AIF / "verify" / bug_id
    if not src.exists():
        raise SystemExit(f"{src} missing -- run `prep_aifaultbench.py verify {bug_id}` first")

    rec = Record(instance_id=bug_id, benchmark="aifaultbench", model=args.model)
    t0 = time.time()

    print(f"\n{'='*66}\nbug {bug_id}  (gold files: {sorted(gold_files) or 'UNKNOWN'})\n{'='*66}")

    ws_kwargs = dict(base_image=args.base_image, host_port=args.host_port)
    try:  # newer SDKs expose a platform helper; older ones infer it
        from openhands.workspace import detect_platform
        ws_kwargs["platform"] = detect_platform()
    except ImportError:
        pass

    with DockerWorkspace(**ws_kwargs) as workspace:
        # 1. stage the bug into the container
        print("  staging bug files ...")
        _exec(workspace, f"mkdir -p {CONTAINER_WORK}/bug")
        for item in sorted(src.iterdir()):
            if item.name in ("logs",):
                continue
            try:
                workspace.file_upload(str(item), f"{CONTAINER_WORK}/bug/{item.name}")
            except Exception as e:  # noqa: BLE001
                print(f"  ! upload {item.name} failed: {e}")

        # 2. build the environment
        for script in ("setup_codebase.sh", "setup_env.sh"):
            if not (src / script).exists():
                continue
            print(f"  {script} ...")
            rc, out = _exec(workspace, f"cd {CONTAINER_WORK}/bug && bash {script}",
                            timeout=args.setup_timeout)
            if rc != 0:
                rec.terminated_reason = "error"
                rec.error = f"{script} failed rc={rc}: {out[-1500:]}"
                rec.wall_clock_s = time.time() - t0
                print(f"  {script} FAILED -- aborting this bug")
                return rec

        # 3. confirm it is red before the agent sees it
        print("  run_repro.sh (pre-agent) ...")
        rc_before, repro_out = _exec(workspace, f"cd {CONTAINER_WORK}/bug && bash run_repro.sh",
                                     timeout=args.repro_timeout)
        if rc_before == 0:
            rec.terminated_reason = "error"
            rec.error = "repro passed before the agent ran; bug does not reproduce here"
            rec.wall_clock_s = time.time() - t0
            print("  repro is GREEN before the agent -- unusable, pick another bug")
            return rec
        print(f"  repro fails as expected (rc={rc_before})")

        # 4. snapshot for a clean diff later
        repo_dir = f"{CONTAINER_WORK}/bug"
        _exec(workspace, f"cd {repo_dir} && git init -q 2>/dev/null; "
                         f"git add -A 2>/dev/null; "
                         f"git -c user.email=e@x -c user.name=n commit -qm base 2>/dev/null; true")

        # 5. run the agent
        prompt = build_prompt(
            repo_dir=repo_dir,
            bug_report=g.get("bug_report") or "(see the repository)",
            report_path=f"{CONTAINER_WORK}/{REPORT_FILENAME}",
            repro_cmd=f"cd {repo_dir} && bash run_repro.sh",
            repro_output=repro_out,
        )
        (OUT / "prompts").mkdir(parents=True, exist_ok=True)
        (OUT / "prompts" / f"aifaultbench_{bug_id}.txt").write_text(prompt)

        llm = _make_llm(args.model, args.base_url, args.api_key, not args.no_native_tools)
        agent = _make_agent(llm)
        conversation, capped = _make_conversation(agent, workspace, args.max_iterations)

        print(f"  running agent (max {args.max_iterations} iterations) ...")
        try:
            conversation.send_message(prompt)
            _run_conversation(conversation, args.max_iterations, capped)
            rec.terminated_reason = _status(conversation)
        except KeyboardInterrupt:
            rec.terminated_reason = "interrupted"
        except Exception as e:  # noqa: BLE001
            rec.terminated_reason = "error"
            rec.error = f"{type(e).__name__}: {e}"
            print(f"  agent error: {rec.error}")

        # 6. collect -- small artefacts only, which sidesteps the tarball
        #    failure modes that plague benchmark ports
        print("  collecting results ...")
        rec.report_raw = _download(workspace, f"{CONTAINER_WORK}/{REPORT_FILENAME}",
                                   OUT / "raw" / f"aifaultbench_{bug_id}_report.json")
        rc, diff = _exec(workspace, f"cd {repo_dir} && git add -A && git diff --cached", timeout=180)
        rec.diff_raw = diff if rc == 0 else None
        (OUT / "raw").mkdir(parents=True, exist_ok=True)
        (OUT / "raw" / f"aifaultbench_{bug_id}.diff").write_text(diff or "")

        # 7. did the fix work?
        rc_after, after_out = _exec(workspace, f"cd {repo_dir} && bash run_repro.sh",
                                    timeout=args.repro_timeout)
        rec.tests_pass = (rc_after == 0)
        print(f"  repro after agent: rc={rc_after} -> {'FIXED' if rec.tests_pass else 'still failing'}")

        traj = _extract_trajectory(conversation, gold_files)
        for k, v in traj.items():
            setattr(rec, k, v)

    rec.wall_clock_s = time.time() - t0
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bugs", nargs="+", required=True)
    ap.add_argument("--model", default="openai/qwen-fl")
    ap.add_argument("--base-url", default="http://host.docker.internal:11434/v1",
                    help="from INSIDE the container, localhost is the container; "
                         "host.docker.internal reaches Ollama on the Mac")
    ap.add_argument("--api-key", default="dummy")
    ap.add_argument("--no-native-tools", action="store_true",
                    help="use if preflight.py said tool calling is unreliable")
    ap.add_argument("--base-image", default="python:3.11-slim")
    ap.add_argument("--host-port", type=int, default=8010)
    ap.add_argument("--max-iterations", type=int, default=50)
    ap.add_argument("--setup-timeout", type=int, default=1800)
    ap.add_argument("--repro-timeout", type=int, default=600)
    args = ap.parse_args()

    gold_path = AIF / "gold.json"
    if not gold_path.exists():
        raise SystemExit(f"{gold_path} missing -- run prep_aifaultbench.py make-gold first")
    gold = json.loads(gold_path.read_text())

    OUT.mkdir(parents=True, exist_ok=True)
    for bug_id in args.bugs:
        bug_id = f"{int(bug_id):03d}"
        if bug_id not in gold:
            print(f"skipping {bug_id}: no gold label")
            continue
        try:
            rec = run_bug(bug_id, gold, args)
        except Exception as e:  # noqa: BLE001
            print(f"  FATAL on {bug_id}: {type(e).__name__}: {e}")
            rec = Record(instance_id=bug_id, benchmark="aifaultbench",
                         model=args.model, terminated_reason="error",
                         error=f"{type(e).__name__}: {e}")
        p = OUT / f"aifaultbench_{bug_id}.json"
        p.write_text(json.dumps(asdict(rec), indent=2, default=str))
        print(f"  wrote {p}  ({rec.wall_clock_s:.0f}s)")


if __name__ == "__main__":
    main()
