#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=tpulow_mesh
#SBATCH --nodes=1
#SBATCH --ntasks=8
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/jobs/%x_%j.log
# Build check of the mesh recipes. Archived meshes to compare with:
#   CA00_45: 1,588,937 cells before layers (MeshBirthNITPU/Case45_00), 1,874,698 in the run 45_00_proper
#   CA03_90: 2,064,464 cells in the run 90_03
module load python/3.13 scipy-stack
module load openfoam/v2312
C=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24
for v in CA00_45 CA03_90; do
  bash $C/build_mesh.sh $v $C/runs/mesh_${v}_$SLURM_JOB_ID $SLURM_NTASKS || echo "FAILED $v"
done
