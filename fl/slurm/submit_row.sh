#!/bin/bash
# Submit the 7 cells of one history row:  bash fl/slurm/submit_row.sh mask [partition]
HISTORY=$1; PART=${2:-rtx4060ti16g}
for C in C0 C1 C2 C3 C4 C5 C6; do
  sbatch -p "$PART" -J "$C-$HISTORY" fl/slurm/run_cell.sbatch "$C" "$HISTORY"
done
