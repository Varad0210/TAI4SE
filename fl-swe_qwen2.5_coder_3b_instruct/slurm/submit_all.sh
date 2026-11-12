#!/bin/bash
# Submit the 3 history rows (mask first). Each row is one job on one exclusive node.
#   bash fl-swe_qwen2.5_coder_3b_instruct/slurm/submit_all.sh [partition]
PART=${1:-rtx4060ti16g}
for H in mask none custom; do
  sbatch -p "$PART" -J "row-$H" fl-swe_qwen2.5_coder_3b_instruct/slurm/run_row.sbatch "$H"
done
