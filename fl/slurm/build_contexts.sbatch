#!/bin/bash
#SBATCH -J fl-ctx
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --time=04:00:00
#SBATCH -o fl-ctx-%j.out
# CPU work only: run the compress tools once for all 50 tasks x 7 conditions.
# Submit from the TAI4SE folder (not from BeeGFS):  sbatch fl/slurm/build_contexts.sbatch
set -eo pipefail
source fl/arc_env.sh
conda activate "$FL_SWEA_ENV"
cd fl && python build_contexts.py
