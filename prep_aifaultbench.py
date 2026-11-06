#!/usr/bin/env python3
"""
Prepare 2 AIFaultBench bugs: download, inspect, verify the repro actually
fails, and find the gold fix.

AIFaultBench needs no Docker and no API keys -- `setup_codebase.sh` plus
`run_repro.sh` and Git/Python/a POSIX shell are enough. That is why it runs
natively on an M2 Air while SWE-bench does not.

Three commands, run in order:

    python3 prep_aifaultbench.py fetch
    python3 prep_aifaultbench.py inspect          # what metadata exists?
    python3 prep_aifaultbench.py verify 012 047   # does the repro actually fail?

The `inspect` step matters more than it looks. AIFaultBench advertises
fault-localization as a use case, but it is NOT documented as shipping a
reference fix. If there is no gold patch you have no FL ground truth, only
"did the repro stop failing" -- and you need to discover that on day one,
not after the runs. `inspect` prints every metadata key it finds and pulls
out any GitHub issue/PR/commit URLs so you can recover the fix by hand for
two bugs, which is entirely tractable at n=2.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ID = "mehilshah/AIFaultBench"
DATA = Path("work/aifaultbench/data")
OUT = Path("work/aifaultbench")

# Domains ordered by how likely a bug is to build cleanly on arm64 macOS.
# Agentic AI and AI Tooling are mostly pure-Python with light dependency
# trees. Deep Learning bugs often want CUDA-era torch builds that either do
# not exist for arm64 or take 20 minutes to resolve.
DOMAIN_PREFERENCE = ["AI Tooling", "Agentic", "Agentic AI", "Reinforcement Learning",
                     "Machine Learning", "LLM Infrastructure", "Deep Learning"]

URL_RE = re.compile(r"https?://(?:www\.)?github\.com/[\w.\-]+/[\w.\-]+/(?:issues|pull|commit)/[\w]+")


# ------------------------------------------------------------------ fetch
def cmd_fetch(args):
    from huggingface_hub import snapshot_download
    DATA.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {REPO_ID} (~31 MB) ...")
    path = snapshot_download(repo_id=REPO_ID, repo_type="dataset",
                             local_dir=str(DATA))
    print(f"-> {path}")
    idx = _load_index()
    print(f"index: {len(idx)} bugs, "
          f"{sum(1 for b in idx if _is_reproducible(b))} marked reproducible")


def _load_index() -> list[dict]:
    for name in ("index.json", "index.csv"):
        p = DATA / name
        if not p.exists():
            continue
        if name.endswith(".json"):
            return json.loads(p.read_text())
        import csv
        with p.open() as f:
            return list(csv.DictReader(f))
    raise SystemExit(f"no index found under {DATA}; run `fetch` first")


def _is_reproducible(b: dict) -> bool:
    v = b.get("reproducible")
    if isinstance(v, bool):
        return v
    return str(v).strip().lower() in ("true", "1", "yes")


def _bug_dir(bug_id) -> Path:
    """bug_id is a zero-padded 3-digit string; the CSV loader turns it into an int."""
    return DATA / "bugs" / f"{int(bug_id):03d}"


# ---------------------------------------------------------------- inspect
def cmd_inspect(args):
    idx = _load_index()
    print(f"\nindex fields: {sorted(idx[0].keys())}\n")

    by_domain: dict[str, list] = {}
    for b in idx:
        if _is_reproducible(b):
            by_domain.setdefault(str(b.get("domain", "?")), []).append(b)
    print("reproducible bugs by domain:")
    for d, rows in sorted(by_domain.items(), key=lambda kv: -len(kv[1])):
        print(f"  {d:<26} {len(rows)}")

    # Suggest candidates from the most portable domains.
    print("\nsuggested candidates (lightest domains first):")
    shown = 0
    for dom in DOMAIN_PREFERENCE:
        for b in by_domain.get(dom, []):
            bid = b.get("bug_id")
            d = _bug_dir(bid)
            if not d.exists():
                continue
            print(f"  {int(bid):03d}  {dom:<24} {b.get('repository', b.get('repo', '?'))}")
            shown += 1
            if shown >= args.n:
                break
        if shown >= args.n:
            break

    # Now the important part: does a gold fix exist anywhere?
    print("\n--- gold-label availability ---")
    probe = args.bug_ids or [str(b.get("bug_id")) for b in idx[:3]]
    for bid in probe:
        d = _bug_dir(bid)
        if not d.exists():
            print(f"\n{bid}: directory missing at {d}")
            continue
        print(f"\nbug {int(bid):03d}  ({d})")
        print(f"  files: {sorted(p.name for p in d.iterdir())}")

        repro = d / "reproduction.json"
        if repro.exists():
            meta = json.loads(repro.read_text())
            print(f"  reproduction.json keys: {sorted(meta.keys())}")
            fix_keys = [k for k in meta
                        if any(t in k.lower() for t in ("fix", "patch", "commit", "pr", "diff"))]
            if fix_keys:
                print(f"  >>> POSSIBLE GOLD LABELS: {fix_keys}")
                for k in fix_keys:
                    print(f"        {k} = {str(meta[k])[:160]}")
            else:
                print("  >>> no fix/patch/commit key -- you must recover the fix manually")

        urls: set[str] = set()
        for fname in ("bug_report.txt", "reproduction.json", "reproduction_trajectory.md"):
            fp = d / fname
            if fp.exists():
                urls |= set(URL_RE.findall(fp.read_text(errors="ignore")))
        if urls:
            print("  GitHub links found (follow these to the fixing commit):")
            for u in sorted(urls)[:6]:
                print(f"        {u}")

    print("""
If no gold patch exists, recover it by hand for your two bugs:
  1. open the linked issue, find the PR that closed it
  2. `git show <merge_commit> -- <source paths>` in the upstream repo
  3. save the diff to work/aifaultbench/gold/<bug_id>.patch
Then `make-gold` turns those patches into the same label format SWE-bench uses.
""")


# ----------------------------------------------------------------- verify
def cmd_verify(args):
    """Run setup + repro for each bug and confirm the failure is real.

    A bug whose repro does not fail in YOUR environment makes the FL result
    meaningless. 15% of this dataset is documented as non-reproducible, and
    arm64 macOS will add a few more.
    """
    results = {}
    for bid in args.bug_ids:
        d = _bug_dir(bid)
        if not d.exists():
            print(f"[{bid}] missing directory {d}")
            continue

        work = OUT / "verify" / f"{int(bid):03d}"
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True)
        for item in d.iterdir():
            (shutil.copytree if item.is_dir() else shutil.copy2)(item, work / item.name)

        print(f"\n=== bug {int(bid):03d} in {work} ===")
        status = {"bug_id": f"{int(bid):03d}", "dir": str(work)}

        for script, timeout in (("setup_codebase.sh", 900), ("setup_env.sh", 1800)):
            if not (work / script).exists():
                continue
            print(f"  running {script} (timeout {timeout}s) ...")
            rc, out = _run(["bash", script], work, timeout)
            status[script] = rc
            if rc != 0:
                print(f"  {script} FAILED rc={rc}")
                print(_tail(out))
                break
        else:
            print("  running run_repro.sh ...")
            rc, out = _run(["bash", "run_repro.sh"], work, 900)
            status["run_repro.sh"] = rc
            status["repro_output"] = out[-8000:]
            if rc != 0:
                print(f"  GOOD: repro fails as expected (rc={rc})")
                status["usable"] = True
            else:
                print("  PROBLEM: repro exited 0 -- the bug does not reproduce here. "
                      "Pick a different bug.")
                status["usable"] = False
            print(_tail(out))

        results[str(int(bid))] = status

    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "verify.json"
    p.write_text(json.dumps(results, indent=2))
    print(f"\nwrote {p}")
    usable = [k for k, v in results.items() if v.get("usable")]
    print(f"usable bugs: {usable or 'NONE -- pick different bugs'}")


def _run(cmd, cwd, timeout):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           timeout=timeout)
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired as e:
        return 124, f"TIMEOUT after {timeout}s\n{e.stdout or ''}{e.stderr or ''}"


def _tail(text, n=25):
    lines = (text or "").strip().splitlines()
    return "\n".join("      " + l for l in lines[-n:])


# -------------------------------------------------------------- make-gold
def cmd_make_gold(args):
    """Turn hand-recovered .patch files into the shared gold label format."""
    from dataclasses import asdict
    from common import parse_patch_locations

    gold_dir = OUT / "gold"
    if not gold_dir.exists():
        raise SystemExit(f"put your recovered patches in {gold_dir}/<bug_id>.patch first")

    gold = {}
    verify = {}
    vp = OUT / "verify.json"
    if vp.exists():
        verify = json.loads(vp.read_text())

    for patch_file in sorted(gold_dir.glob("*.patch")):
        bid = patch_file.stem
        patch = patch_file.read_text()
        locs = parse_patch_locations(patch)
        d = _bug_dir(bid)
        gold[f"{int(bid):03d}"] = {
            "instance_id": f"{int(bid):03d}",
            "bug_report": (d / "bug_report.txt").read_text(errors="ignore")
                          if (d / "bug_report.txt").exists() else "",
            "gold_patch": patch,
            "gold_locations": [asdict(l) for l in locs],
            "repro_output": verify.get(str(int(bid)), {}).get("repro_output", ""),
            "verify_dir": verify.get(str(int(bid)), {}).get("dir"),
        }
        print(f"{bid}: {len(locs)} gold location(s) across "
              f"{len({l.file for l in locs})} file(s)")
        for l in locs:
            print(f"     {l.file}:{l.start_line}-{l.end_line}")

    (OUT / "gold.json").write_text(json.dumps(gold, indent=2))
    print(f"\nwrote {OUT/'gold.json'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("fetch").set_defaults(fn=cmd_fetch)

    p = sub.add_parser("inspect")
    p.add_argument("bug_ids", nargs="*")
    p.add_argument("-n", type=int, default=10)
    p.set_defaults(fn=cmd_inspect)

    p = sub.add_parser("verify")
    p.add_argument("bug_ids", nargs="+")
    p.set_defaults(fn=cmd_verify)

    sub.add_parser("make-gold").set_defaults(fn=cmd_make_gold)

    a = ap.parse_args()
    sys.exit(a.fn(a))
