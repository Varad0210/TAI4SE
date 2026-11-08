"""Rebuild run records from the saved .traj files after a converter change.

The condition, timing, and repo_modified fields come from the old record.
The context comes from $FL_WORK/contexts. Records with no .traj stay as they are.

Usage:
    python fl/reconvert.py [CELL_DIR ...]      (default: all cells in $FL_RESULTS)
"""

import json
import sys
from pathlib import Path

from common import CONTEXTS_DIR, RESULTS_DIR, load_tasks
from convert import convert

TIMING_KEYS = ("env_setup_s", "tool_s", "agent_s", "total_s")


def main(argv) -> int:
    tasks = {t["instance_id"]: t for t in load_tasks()}
    cells = [Path(a) for a in argv] or sorted(p for p in RESULTS_DIR.iterdir() if p.is_dir() and p.name not in ("logs", "pilot"))
    n = 0
    for cell in cells:
        for f in sorted(cell.glob("*.json")):
            old = json.loads(f.read_text())
            traj_file = f.with_suffix(".traj")
            if not traj_file.exists():
                continue
            iid = old["instance_id"]
            ctx = json.loads((CONTEXTS_DIR / iid / f"{old['condition']['tool']}.json").read_text())
            timing = {k: old["cost"][k] for k in TIMING_KEYS}
            rec = convert(json.loads(traj_file.read_text()), tasks[iid], ctx, old["condition"], timing,
                          old["metrics"].get("repo_modified"))
            if "exit_note" in old:
                rec["exit_status"], rec["exit_note"] = old["exit_status"], old["exit_note"]
            f.write_text(json.dumps(rec, indent=1))
            n += 1
    print(f"rebuilt {n} records")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
