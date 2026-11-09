"""Write $FL_WORK/tasks.json for the 50 tasks in 50-tasks.txt.

Each task has: instance_id, repo, base_commit, problem_statement, gold_files.
gold_files are the files that the gold patch changes ("diff --git a/X b/X").

Usage (needs the `datasets` package and Hugging Face access):
    python fl-swe_qwen2.5_coder_3b_instruct/prepare_tasks.py
"""

import json
import re
import sys

from common import TASKS_FILE, task_ids_from_txt

DIFF_RE = re.compile(r"^diff --git a/(\S+) b/(\S+)$", re.M)


def gold_files(patch: str) -> list:
    return sorted({b for _, b in DIFF_RE.findall(patch)})


def main() -> int:
    from datasets import load_dataset

    ids = task_ids_from_txt()
    ds = {r["instance_id"]: r for r in load_dataset("princeton-nlp/SWE-bench_Lite", split="test")}
    missing = [i for i in ids if i not in ds]
    if missing:
        print(f"missing in SWE-bench Lite: {missing}", file=sys.stderr)
        return 1
    tasks = []
    for i in ids:
        r = ds[i]
        tasks.append({
            "instance_id": i,
            "repo": r["repo"],
            "base_commit": r["base_commit"],
            "problem_statement": r["problem_statement"],
            "gold_files": gold_files(r["patch"]),
        })
    bad = [t["instance_id"] for t in tasks if len(t["gold_files"]) != 1]
    if bad:
        print(f"warning: tasks without exactly one gold file: {bad}", file=sys.stderr)
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    TASKS_FILE.write_text(json.dumps(tasks, indent=1))
    print(f"wrote {len(tasks)} tasks to {TASKS_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
