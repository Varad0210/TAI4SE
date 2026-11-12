"""Clone each repo of the 50 tasks once into $FL_WORK/repos and check the base commits.

Usage:
    python fl-swe_qwen2.5_coder_3b_instruct/prepare_repos.py
"""

import subprocess
import sys

from common import git, load_tasks, repo_dir


def main() -> int:
    tasks = load_tasks()
    errors = 0
    for repo in sorted({t["repo"] for t in tasks}):
        dest = repo_dir(repo)
        if not dest.exists():
            print(f"clone {repo}", flush=True)
            dest.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["git", "clone", "--quiet", f"https://github.com/{repo}.git", str(dest)], check=True)
        for t in (t for t in tasks if t["repo"] == repo):
            try:
                git("cat-file", "-e", t["base_commit"] + "^{commit}", cwd=dest)
            except subprocess.CalledProcessError:
                print(f"missing commit {t['base_commit']} for {t['instance_id']}", file=sys.stderr)
                errors += 1
    print("repos ready" if not errors else f"{errors} missing commits")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
