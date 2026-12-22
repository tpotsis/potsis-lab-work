#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=tpulow_pack_inflow
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=2G
#SBATCH --time=01:00:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/jobs/%x_%j.log
# Pack the DT v1.0 inflow of the JWEIA 2026 runs (45_00_proper, 90_03) into one tar file.
# Source: the supervisor's archive, read only. Its folders 0.00059999 to 0.09999999 (995) are empty
# (incomplete copy), so only the 26,482 time folders with a U file are packed, plus inlet/points.
set -euo pipefail
B=/project/6076309/potsis/Migrate/2025/LESDT_Suburban_400/constant/boundaryData/inlet
D=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/inflow
OUT=$D/LESDT_Suburban_400_inlet_DTv1.tar
[ -e $OUT ] && { echo "$OUT exists"; exit 1; }
LIST=$SLURM_TMPDIR/list.txt
{ echo points; sed 's|$|/U|' $D/inlet_times_with_U.txt; } > $LIST
wc -l $LIST
tar -C $B -cf $SLURM_TMPDIR/inlet.tar -T $LIST
cp $SLURM_TMPDIR/inlet.tar $OUT
# check: extract and compare every file with the source
mkdir $SLURM_TMPDIR/x
tar -C $SLURM_TMPDIR/x -xf $OUT
N=$(find $SLURM_TMPDIR/x -type f | wc -l)
echo "files in tar: $N (expected 26483)"
BAD=0
while read f; do cmp -s $B/$f $SLURM_TMPDIR/x/$f || { echo "DIFF $f"; BAD=$((BAD+1)); }; done < $LIST
echo "files differing from source: $BAD"
md5sum $OUT | sed "s|$D/||" > $D/LESDT_Suburban_400_inlet_DTv1.tar.md5
ls -l $OUT; cat $D/LESDT_Suburban_400_inlet_DTv1.tar.md5
