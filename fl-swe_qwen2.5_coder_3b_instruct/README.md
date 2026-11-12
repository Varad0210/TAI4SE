# File-level fault localization: compress_tool × history processor × interface

SWE-agent + Qwen2.5-Coder-3B-Instruct on 50 SWE-bench Lite tasks.
7 tool conditions (C0–C6) × 3 history processors (`none`, `mask`, `custom`) = 21 cells, 1,050 runs per interface.
2 interfaces (`original`, `path_compatible`) = 2,100 runs.
The design, the results, and the conclusions are in
`results/swe_qwen2.5_coder_3b_instruct/EXPERIMENT_DESIGN.md`.

## Files

| File | What it does |
|---|---|
| `common.py` | Paths, conditions, interface (`FL_INTERFACE`), worktree helpers |
| `prepare_tasks.py` | Writes `$FL_WORK/tasks.json` (issue, base commit, gold file) |
| `prepare_repos.py` | Clones the 12 repos once into `$FL_WORK/repos` |
| `build_contexts.py` | Runs the compress tools once per task and condition (10K-token budget) |
| `run_cell.py` | Runs one cell: worktree → Singularity + `swerex-remote` → `sweagent run` → JSON |
| `convert.py` | `.traj` → nebius-style JSON with hit@k, MRR, and cost |
| `summarize.py` | Writes `all.jsonl`, `summary.csv`, and `summary.md` |
| `collect_results.py` | Copies the records and packs the `.traj` files into the layout kept in git |
| `configs/` | Agent prompt and tools (`fl_base.yaml`) and model settings (`qwen25coder3b.yaml`) |
| `tools/submit_localization` | The end action: a ranked list of at most 10 files |
| `tools/find_file_path_compatible` | `find_file` that also accepts a path (interface `path_compatible`) |
| `tools/windowed_ro.config.yaml` | Read-only copy of SWE-agent's windowed tools (no `create`) |
| `slurm/` | Slurm jobs for ARC (`setup`, `build_contexts`, `run_row`, `submit_all.sh`) |

The history configs are `../configs/{none,mask,custom}.yaml`.
The SWE-agent fixes and the `function_calling_thought` parser are in `../patches/swe-agent-lunxiao.patch`.

## Run on ARC

Do all steps on a compute node or in a Slurm job. Do not run work on the login node.
Set `FL_WORK` in each shell before you submit a job.

1. Set up once (about 1 h). This makes the named conda envs `fl-swea` and `fl-vllm`:
   ```bash
   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl      # your BeeGFS folder
   cd ~/TAI4SE && sbatch fl-swe_qwen2.5_coder_3b_instruct/slurm/setup.sbatch
   ```
2. Build the contexts (CPU only). Submit from the TAI4SE folder, not from BeeGFS:
   ```bash
   sbatch fl-swe_qwen2.5_coder_3b_instruct/slurm/build_contexts.sbatch
   ```
3. Run one interface: 3 jobs, one per history row (`mask`, `none`, `custom`).
   Each job runs C0–C6 on one exclusive node with 8 workers, and sends an email at END and FAIL:
   ```bash
   FL_INTERFACE=original bash fl-swe_qwen2.5_coder_3b_instruct/slurm/submit_all.sh
   FL_INTERFACE=path_compatible bash fl-swe_qwen2.5_coder_3b_instruct/slurm/submit_all.sh
   ```
   A job skips the tasks that are done. To run failed tasks again (for example, a `git worktree`
   collision when 3 jobs run at the same time), run one row again with `--retry-errors`:
   ```bash
   FL_INTERFACE=path_compatible sbatch fl-swe_qwen2.5_coder_3b_instruct/slurm/run_row.sbatch none --retry-errors
   ```
4. Summarize and collect (in a job or on a compute node):
   ```bash
   source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh && fl_activate fl-swea
   python fl-swe_qwen2.5_coder_3b_instruct/summarize.py
   python fl-swe_qwen2.5_coder_3b_instruct/collect_results.py $FL_RESULTS <out_dir>/$FL_INTERFACE $FL_INTERFACE
   ```

## Output

During a run, `results/swe_qwen2.5_coder_3b_instruct/<interface>/<cond>_<name>__<history>/` holds, for each task:
- `<instance_id>.json`: the record (nebius-style trajectory, metrics, cost)
- `<instance_id>.traj`: the raw SWE-agent trajectory
- `<instance_id>.sweagent.log`, `<instance_id>.container.log`: logs

Git keeps only the records, the summaries, and one `trajectories/<cell>.tar.xz` per cell
(`tar -xJf trajectories/<cell>.tar.xz`). The logs stay on ARC.
