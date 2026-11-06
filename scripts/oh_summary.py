import json, glob, os, re
from datetime import datetime
D = "results"
ts = lambda l: datetime.strptime(l[:19], "%Y-%m-%d %H:%M:%S")
for c in ["oh_none", "oh_default", "oh_cap", "oh_lastn", "oh_trunc"]:
    p = f"{D}/{c}"
    if not os.path.isdir(p):
        print(f"== {c}: missing"); continue
    log = glob.glob(f"{p}/logs/instance_*[0-9].log")
    secs = "?"
    if log:
        L = [l for l in open(log[0]) if re.match(r"\d{4}-\d\d-\d\d ", l)]
        if L: secs = int((ts(L[-1]) - ts(L[0])).total_seconds())
    out = open(f"{p}/output.jsonl").readline() if os.path.exists(f"{p}/output.jsonl") and os.path.getsize(f"{p}/output.jsonl") else ""
    if not out:
        err = open(f"{p}/output_errors.jsonl").readline() if os.path.exists(f"{p}/output_errors.jsonl") else ""
        msg = json.loads(err)["error"][-150:] if err else "no output"
        print(f"== {c}: FAILED | time {secs}s | {msg}"); continue
    d = json.loads(out)
    h = d.get("history") or []
    acts = [e for e in h if e.get("kind") == "ActionEvent"]
    conds = sum("Condensation" in e.get("kind", "") for e in h)
    fin = any((e.get("action") or {}).get("kind") == "FinishAction" for e in acts)
    u = (d.get("metrics") or {}).get("accumulated_token_usage", {})
    patch = (d.get("test_result") or {}).get("git_patch", "")
    real = [l for l in patch.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    files = sorted({l.split(" b/")[-1] for l in patch.splitlines() if l.startswith("diff --git")
                    and any(True for _ in [0])}) if real else []
    print(f"== {c} | actions {len(acts)} | condensations {conds} | time {secs}s | "
          f"prompt {u.get('prompt_tokens')} | completion {u.get('completion_tokens')} | "
          f"finished {fin} | real patch {'yes' if real else 'no'}")
    for e in acts:
        a = e.get("action") or {}
        print("    >>", a.get("kind"), a.get("command", ""), str(a.get("path") or "")[:80])
