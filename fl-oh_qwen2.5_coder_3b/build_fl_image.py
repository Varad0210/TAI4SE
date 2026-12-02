"""Build the one agent-server image for all FL runs: OpenHands agent server on docker://python:3.11.

python:3.11 (full, not -slim: it has git) is the same base as the SWE-agent FL runs. No repo
dependencies are installed. The image has the patched SDK (oh-sdk.patch: ObservationTrimCondenser).

Run from ext/benchmarks (it imports the benchmarks package):
    cd ext/benchmarks && uv run python ../../fl-oh_qwen2.5_coder_3b/build_fl_image.py
Prints the image name. FORCE_BUILD=1 rebuilds it (for example after a change to the SDK patch).
"""

import subprocess
import sys

from benchmarks.utils.build_utils import build_image
from benchmarks.utils.constants import EVAL_AGENT_SERVER_IMAGE
from benchmarks.utils.version import SDK_SHORT_SHA

NAME = f"tai4se-fl-agent-server:{SDK_SHORT_SHA}"


def exists(image: str) -> bool:
    return subprocess.run(["docker", "image", "inspect", image], capture_output=True).returncode == 0


def main() -> int:
    import os
    if exists(NAME) and os.getenv("FORCE_BUILD", "") not in ("1", "true", "yes"):
        print(NAME)
        return 0
    out = build_image(base_image="python:3.11", target_image=EVAL_AGENT_SERVER_IMAGE,
                      custom_tag="fl-python311", target="source-minimal", push=False)
    if out.error or not out.tags:
        print(f"build failed: {out.error}", file=sys.stderr)
        return 1
    subprocess.run(["docker", "tag", out.tags[0], NAME], check=True)
    print(NAME)
    return 0


if __name__ == "__main__":
    sys.exit(main())
