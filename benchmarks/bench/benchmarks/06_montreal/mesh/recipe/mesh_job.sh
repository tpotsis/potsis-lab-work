#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=Montreal0_D23_mesh
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=theodore.potsis@concordia.ca
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --mem=120G
#SBATCH --time=3:00:00
#SBATCH --output=parallel_mesh_%j.log
# Montreal 0 deg on the D23 background. constant/polyMesh must hold the blockMesh output
# (blockMesh run with openfoam/v2012: identical to the it7 mesh, see log.blockMesh).
# snappyHexMesh as in MeshBirthNewMontreal (openfoam/v2312, castellated only, 32 cores).
set -e
module load StdEnv/2023 openfoam/v2312
cd /home/potsis/links/projects/def-statho/potsis/MeshBirthMontreal_D23
surfaceFeatureExtract > log.surfaceFeatureExtract 2>&1
decomposePar > log.decomposePar 2>&1
mpirun -np 32 snappyHexMesh -overwrite -parallel > log.snappyHexMesh 2>&1
reconstructParMesh -constant > log.reconstructParMesh 2>&1
checkMesh -constant > log.checkMesh 2>&1
