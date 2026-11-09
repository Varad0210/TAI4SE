"""Copy the results of one interface into the layout that is kept in git.

For each cell folder in SRC:
  - copy <instance_id>.json (adds condition.interface if it is missing)
  - pack the raw <instance_id>.traj files into trajectories/<cell>.tar.xz
Also copies summary.csv and summary.md. Logs, all.jsonl, and other folders are not copied.

Usage:
    python fl-swe_qwen2.5_coder_3b_instruct/collect_results.py SRC DST INTERFACE [--jobs 8]
Example:
    python fl-swe_qwen2.5_coder_3b_instruct/collect_results.py $FL_RESULTS ~/collect/original original
To read a trajectory archive:  tar -xJf trajectories/<cell>.tar.xz
"""

import argparse
import json
import shutil
import tarfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


def pack(cell: Path, dst: Path) -> str:
    out = dst / "trajectories" / f"{cell.name}.tar.xz"
    with tarfile.open(out, "w:xz", preset=9) as tar:
        for f in sorted(cell.glob("*.traj")):
            tar.add(f, arcname=f"{cell.name}/{f.name}")
    return f"{cell.name}: {out.stat().st_size / 1e6:.2f} MB"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("src", type=Path)
    ap.add_argument("dst", type=Path)
    ap.add_argument("interface")
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()

    cells = sorted(p for p in a.src.glob("C*__*") if p.is_dir())
    (a.dst / "trajectories").mkdir(parents=True, exist_ok=True)
    n = 0
    for cell in cells:
        (a.dst / cell.name).mkdir(exist_ok=True)
        for f in sorted(cell.glob("*.json")):
            r = json.loads(f.read_text())
            r["condition"].setdefault("interface", a.interface)
            (a.dst / cell.name / f.name).write_text(json.dumps(r, indent=1))
            n += 1
    for name in ("summary.csv", "summary.md"):
        if (a.src / name).exists():
            shutil.copy(a.src / name, a.dst / name)
    with ProcessPoolExecutor(a.jobs) as pool:
        for line in pool.map(pack, cells, [a.dst] * len(cells)):
            print(line, flush=True)
    print(f"{len(cells)} cells, {n} records -> {a.dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
