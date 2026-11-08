#!/bin/bash
#SBATCH -J fl-setup
#SBATCH -p rtx4060ti16g
#SBATCH -N 1
#SBATCH --time=04:00:00
#SBATCH -o fl-setup-%j.out
# One-time setup as a batch job. Submit from the TAI4SE folder (not from BeeGFS):
#   export FL_WORK=/mnt/beegfs/$USER/tai4se-fl && sbatch fl/slurm/setup.sbatch
bash fl/setup_arc.sh
