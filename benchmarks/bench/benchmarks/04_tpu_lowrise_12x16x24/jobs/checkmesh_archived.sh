#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=tpulow_checkmesh_arch
#SBATCH --ntasks=1
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/jobs/%x_%j.log
# checkMesh on copies of the supervisor's archived meshes (runs 45_00_proper and 90_03),
# to compare skewness and non-orthogonality with our rebuilt meshes (job 29974216, 29974919).
# The archive is only read; checkMesh writes its sets into the copy.
module load openfoam/v2312
A=/project/6076309/potsis/Migrate/2025/LESDT_Suburban_400
C=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/runs
for r in 45_00_proper 90_03; do
  D=$C/archived_mesh_$r
  mkdir -p $D/constant
  cp -r $A/postProcessing$r/constant/polyMesh $D/constant/
  cp -r $A/postProcessing$r/system $D/
  echo "=== archived $r"
  checkMesh -case $D -constant -noFunctionObjects > $D/log.checkMesh 2>&1
  grep -E "cells:|non-orthogonality Max|skewness|Failed|Mesh OK|aspect ratio" $D/log.checkMesh
done
