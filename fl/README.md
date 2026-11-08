# File-level fault localization: compress_tool × history processor

SWE-agent + Qwen2.5-Coder-3B-Instruct on 50 SWE-bench Lite tasks.
7 tool conditions (C0–C6) × 3 history processors (`none`, `mask`, `custom`) = 21 cells, 1,050 runs.
The full design is in `EXPERIMENT_DESIGN.md` (kept outside this repo).

## Files

| File | What it does |
|---|---|
| `common.py` | Paths, conditions, worktree helpers |
| `prepare_tasks.py` | Writes `$FL_WORK/tasks.json` (issue, base commit, gold file) |
| `prepare_repos.py` | Clones the 12 repos once into `$FL_WORK/repos` |
| `build_contexts.py` | Runs the compress tools once per task and condition (10K-token budget) |
| `run_cell.py` | Runs one cell: worktree → Singularity + `swerex-remote` → `sweagent run` → JSON |
| `convert.py` | `.traj` → nebius-style JSON with hit@k, MRR, and cost |
| `summarize.py` | Writes `all.jsonl`, `summary.csv`, and `summary.md` |
| `configs/` | Agent prompt and tools (`fl_base.yaml`) and model settings (`qwen25coder3b.yaml`) |
| `tools/submit_localization` | The end action: a ranked list of at most 10 files |
| `reconvert.py` | Rebuilds the records from the `.traj` files after a converter change |
| `slurm/` | Slurm jobs for ARC (`setup`, `build_contexts`, `run_row`, `run_cell`) |

The history configs are `../configs/{none,mask,custom}.yaml`.

## Run on ARC

Do all steps on a compute node or in a Slurm job. Do not run work on the login node.

1. Set up once (about 1 h). This makes the named conda envs `fl-swea` and `fl-vllm`:
   ```bash
   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl      # your BeeGFS folder
   cd ~/TAI4SE && sbatch fl/slurm/setup.sbatch
   ```
2. Build the contexts (CPU only). Submit from the TAI4SE folder, not from BeeGFS:
   ```bash
   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl
   sbatch fl/slurm/build_contexts.sbatch
   ```
3. Run the pilot (see the design, section 9):
   ```bash
   P="psf__requests-863 django__django-10914 sympy__sympy-13647 pytest-dev__pytest-6116 scikit-learn__scikit-learn-13241"
   sbatch -J pilot-C0 --time=03:00:00 fl/slurm/run_cell.sbatch C0 mask --only $P
   sbatch -J pilot-C4 --time=03:00:00 fl/slurm/run_cell.sbatch C4 mask --only $P
   ```
4. Run the full experiment: 3 jobs, one per history row (`mask`, `none`, `custom`).
   Each job runs C0–C6 on one exclusive node with 8 workers, and sends an email at END and FAIL:
   ```bash
   bash fl/slurm/submit_all.sh            # or: sbatch -J row-mask fl/slurm/run_row.sbatch mask
   ```
5. Summarize:
   ```bash
   source fl/arc_env.sh && conda activate fl-swea && cd fl && python summarize.py
   ```

A job skips the tasks that are done. To run failed tasks again, add `--retry-errors` to the `run_cell.py` line in `slurm/run_cell.sbatch`.

## Output

`results/` is in `.gitignore`. All runs, `all.jsonl`, `summary.csv`, `summary.md`, and `logs/` go here.

`TAI4SE/results/swe_qwen2.5_coder_3b_instruct/<cond>_<name>__<history>/` holds, for each task:
- `<instance_id>.json`: the record (nebius-style trajectory, metrics, cost)
- `<instance_id>.traj`: the raw SWE-agent trajectory
- `<instance_id>.sweagent.log`, `<instance_id>.container.log`: logs
