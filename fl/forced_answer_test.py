"""TEST ONLY: forced final answer for runs that hit the step limit.

For each stuck run, take its raw history, apply the mask processor (as the next step
would), add one instruction, and make ONE model call that must use submit_localization.
Uses SWE-agent's own model, tool schemas and parser, so the call is the same as in a run.

Usage (vLLM must run; FL_API_BASE set):
    python forced_answer_test.py CELL_DIR OUT_DIR ID [ID ...]
"""

import json
import os
import sys
from pathlib import Path

import yaml
from sweagent.agent.history_processors import LastNObservations
from sweagent.agent.models import GenericAPIModelConfig, get_model
from sweagent.tools.tools import ToolConfig
from sweagent.utils.serialization import merge_nested_dicts

from common import FL_DIR, load_tasks
from convert import parse_submission, score
from run_cell import bundles

FINAL = ("You have reached the step limit. You cannot run more commands. Call submit_localization now "
         "with a ranked list of at most 10 file paths (most likely first), based on what you have seen.")


def main(cell_dir: str, out_dir: str, ids: list) -> int:
    cfg = {}
    for f in ("fl_base.yaml", "qwen25coder3b.yaml"):
        merge_nested_dicts(cfg, yaml.safe_load((FL_DIR / "configs" / f).read_text()))
    tools_cfg = cfg["agent"]["tools"]
    tools_cfg["bundles"] = bundles()
    tc = ToolConfig(**tools_cfg)
    mcfg = cfg["agent"]["model"]
    mcfg["api_base"] = os.environ["FL_API_BASE"]
    mcfg["completion_kwargs"]["tool_choice"] = {"type": "function", "function": {"name": "submit_localization"}}
    model = get_model(GenericAPIModelConfig(**mcfg), tc)

    tasks = {t["instance_id"]: t for t in load_tasks()}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for iid in ids:
        traj = json.loads((Path(cell_dir) / f"{iid}.traj").read_text())
        hist = [m for m in traj["history"] if m.get("message_type") in ("system_prompt", "observation", "action")]
        hist = LastNObservations(n=5)(hist)
        hist.append({"role": "user", "content": FINAL, "agent": "main", "message_type": "user"})
        rec = {"instance_id": iid, "gold_files": tasks[iid]["gold_files"]}
        try:
            resp = model.query(hist)
            thought, action = tc.parse_function(resp, tc.commands)
            files = parse_submission(action)
            rec.update(thought=thought, action=action, submitted_files=files, **score(files, rec["gold_files"]))
        except Exception as e:  # record and continue
            rec.update(error=repr(e)[:300], submitted_files=[], **score([], rec["gold_files"]))
        rows.append(rec)
        print(iid, "hit@1", rec["hit@1"], "hit@10", rec["hit@10"], "files", rec["submitted_files"][:3], rec.get("error", ""), flush=True)
    (out / "forced_answers.json").write_text(json.dumps(rows, indent=1))
    n = len(rows)
    print(f"n={n} answered={sum(bool(r['submitted_files']) for r in rows)} "
          f"hit@1={sum(r['hit@1'] for r in rows)} hit@10={sum(r['hit@10'] for r in rows)} "
          f"errors={sum('error' in r for r in rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
