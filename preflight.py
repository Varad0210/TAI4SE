#!/usr/bin/env python3
"""
Preflight check for the FL experiment on an Apple Silicon Mac.

Run this FIRST and fix everything it complains about. Every check here
corresponds to something that will otherwise waste hours.

    python3 preflight.py
"""

from __future__ import annotations

import json
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

OLLAMA = "http://localhost:11434"
OK, WARN, BAD = "\033[32mOK  \033[0m", "\033[33mWARN\033[0m", "\033[31mFAIL\033[0m"

issues: list[str] = []


def say(status: str, msg: str, fix: str | None = None) -> None:
    print(f"  [{status}] {msg}")
    if fix:
        print(f"         -> {fix}")
    if status == BAD and fix:
        issues.append(fix)


def sh(cmd: list[str], timeout: int = 20) -> tuple[int, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr).strip()
    except FileNotFoundError:
        return 127, "not found"
    except subprocess.TimeoutExpired:
        return 124, "timed out"


# ---------------------------------------------------------------- hardware
print("\nHardware")
arch = platform.machine()
say(OK if arch else BAD, f"architecture: {arch}")
is_arm_mac = sys.platform == "darwin" and arch == "arm64"

ram_gb = 0
if sys.platform == "darwin":
    rc, out = sh(["sysctl", "-n", "hw.memsize"])
    if rc == 0 and out.isdigit():
        ram_gb = int(out) / (1024 ** 3)
        if ram_gb >= 24:
            say(OK, f"unified memory: {ram_gb:.0f} GB -- 14B comfortable, 32B marginal")
        elif ram_gb >= 16:
            say(OK, f"unified memory: {ram_gb:.0f} GB -- use a 14B Q4 model, not 32B")
        else:
            say(WARN, f"unified memory: {ram_gb:.0f} GB -- only a 7B Q4 model will fit",
                "consider qwen2.5-coder:7b, and expect weaker tool calling")

    rc, out = sh(["df", "-g", "/"])
    if rc == 0:
        try:
            free = int(out.splitlines()[1].split()[3])
            say(OK if free > 60 else WARN, f"free disk: {free} GB",
                None if free > 60 else "SWE-bench images are large; 60+ GB recommended")
        except (IndexError, ValueError):
            pass

# ------------------------------------------------------------------ ollama
print("\nOllama")
if not shutil.which("ollama"):
    say(BAD, "ollama not installed", "brew install ollama && ollama serve")
else:
    say(OK, "ollama binary present")
    try:
        with urllib.request.urlopen(f"{OLLAMA}/api/tags", timeout=5) as r:
            tags = json.load(r)
        names = [m["name"] for m in tags.get("models", [])]
        say(OK, f"server reachable, {len(names)} model(s) installed")

        coder = [n for n in names if "coder" in n or "qwen" in n or "deepseek" in n]
        if coder:
            say(OK, f"candidate models: {', '.join(coder)}")
        else:
            say(BAD, "no Qwen/DeepSeek coder model installed",
                "ollama pull qwen2.5-coder:14b-instruct-q4_K_M")
    except (urllib.error.URLError, OSError):
        say(BAD, "ollama server not reachable on :11434", "run: ollama serve")


def probe_model(model: str) -> None:
    """The two checks that actually decide whether the experiment is viable."""
    print(f"\nModel probe: {model}")

    # --- context window. Ollama defaults to 4096, which is fatal for agents.
    rc, out = sh(["ollama", "show", model], timeout=30)
    if rc == 0:
        ctx = None
        for line in out.splitlines():
            if "context length" in line.lower():
                digits = "".join(c for c in line if c.isdigit())
                ctx = int(digits) if digits else None
        if ctx and ctx >= 32768:
            say(OK, f"model context length: {ctx}")
        elif ctx:
            say(WARN, f"model context length: {ctx}")
        say(WARN,
            "Ollama SERVES at num_ctx=4096 by default regardless of the above",
            "create a large-context variant -- see make_modelfile() output below")

    # --- tool calling. If this fails, nothing else matters.
    payload = {
        "model": model,
        "messages": [{"role": "user",
                      "content": "List the files in /tmp. Use the tool."}],
        "tools": [{
            "type": "function",
            "function": {
                "name": "run_bash",
                "description": "Run a bash command and return its output.",
                "parameters": {
                    "type": "object",
                    "properties": {"command": {"type": "string"}},
                    "required": ["command"],
                },
            },
        }],
        "stream": False,
    }
    req = urllib.request.Request(
        f"{OLLAMA}/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer dummy"},
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            body = json.load(r)
        msg = body["choices"][0]["message"]
        calls = msg.get("tool_calls") or []
        if calls:
            fn = calls[0].get("function", {})
            args = fn.get("arguments")
            try:
                json.loads(args) if isinstance(args, str) else args
                say(OK, f"native tool calling works (called {fn.get('name')})")
            except (json.JSONDecodeError, TypeError):
                say(WARN, "tool call returned but arguments are not valid JSON",
                    "set native_tool_calling=false in the LLM config")
        else:
            say(BAD, "model did not emit a tool call",
                "set native_tool_calling=false in llm_config/qwen.json")
    except urllib.error.HTTPError as e:
        say(BAD, f"OpenAI-compatible endpoint error {e.code}: {e.read()[:200]!r}")
    except (urllib.error.URLError, OSError, KeyError) as e:
        say(BAD, f"tool-calling probe failed: {e}")


# ------------------------------------------------------------------ docker
print("\nDocker (needed for AIFaultBench sandboxing and SWE-bench)")
rc, out = sh(["docker", "info", "--format", "{{.Architecture}} {{.MemTotal}}"])
if rc != 0:
    say(WARN, "docker not available", "install Docker Desktop and start it")
else:
    parts = out.split()
    say(OK, f"docker running ({parts[0] if parts else '?'})")
    if len(parts) > 1 and parts[1].isdigit():
        dmem = int(parts[1]) / (1024 ** 3)
        say(OK if dmem >= 8 else WARN, f"docker memory limit: {dmem:.1f} GB",
            None if dmem >= 8 else "raise to 8 GB+ in Docker Desktop > Settings > Resources")

    if is_arm_mac:
        say(WARN,
            "arm64 host: SWE-bench eval images are linux/amd64 only",
            "they will run under qemu emulation (slow, some test suites break). "
            "Run AIFaultBench locally; run SWE-bench on a cloud x86 box if you can.")
        rc, _ = sh(["docker", "run", "--rm", "--platform", "linux/amd64",
                    "alpine", "true"], timeout=180)
        say(OK if rc == 0 else BAD,
            "amd64 emulation " + ("works" if rc == 0 else "not working"),
            None if rc == 0 else "enable Rosetta in Docker Desktop > Settings > General")

# ------------------------------------------------------------------ python
print("\nPython")
say(OK if sys.version_info >= (3, 11) else BAD,
    f"python {sys.version_info.major}.{sys.version_info.minor}",
    None if sys.version_info >= (3, 11) else "the OpenHands SDK wants 3.12; use uv or pyenv")
for mod in ("datasets", "huggingface_hub"):
    try:
        __import__(mod)
        say(OK, f"{mod} importable")
    except ImportError:
        say(WARN, f"{mod} missing", f"pip install {mod}")
try:
    import openhands.sdk  # noqa: F401
    say(OK, "openhands.sdk importable")
except ImportError:
    say(WARN, "openhands.sdk missing",
        "pip install openhands-sdk openhands-tools openhands-workspace")


MODELFILE = """\
# Ollama serves at num_ctx=4096 by default. An agent trajectory blows past
# that in about three tool calls, and the failure is SILENT -- the model just
# starts forgetting the task. Build a large-context variant instead:
#
#   cat > Modelfile <<'EOF'
#   FROM qwen2.5-coder:14b-instruct-q4_K_M
#   PARAMETER num_ctx 32768
#   PARAMETER temperature 0.0
#   EOF
#   ollama create qwen-fl -f Modelfile
#
# Then point llm_config/qwen.json at model "openai/qwen-fl".
#
# On 16 GB, num_ctx 32768 plus a 14B Q4 model is tight but workable. If you
# see swapping (beachballs, kernel_task pegged), drop to 16384.
"""

if __name__ == "__main__":
    model = sys.argv[1] if len(sys.argv) > 1 else None
    if model:
        probe_model(model)
    else:
        print("\n(pass a model name to probe it, e.g. "
              "`python3 preflight.py qwen2.5-coder:14b-instruct-q4_K_M`)")

    print("\n" + MODELFILE)
    if issues:
        print(f"{len(issues)} blocking issue(s):")
        for i in issues:
            print(f"  - {i}")
        sys.exit(1)
    print("No blocking issues.")
