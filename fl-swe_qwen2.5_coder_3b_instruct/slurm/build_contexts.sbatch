#!/bin/bash
#SBATCH -J fl-ctx
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --time=04:00:00
#SBATCH -o fl-ctx-%j.out
# CPU work only: run the compress tools once for all 50 tasks x 7 conditions.
# Submit from the TAI4SE folder (not from BeeGFS):  sbatch fl-swe_qwen2.5_coder_3b_instruct/slurm/build_contexts.sbatch
set -eo pipefail
source fl-swe_qwen2.5_coder_3b_instruct/arc_env.sh
fl_activate "$FL_SWEA_ENV"
cd fl-swe_qwen2.5_coder_3b_instruct && python build_contexts.py
