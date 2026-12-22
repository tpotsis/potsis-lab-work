#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=empty_mesh_D23
#SBATCH --ntasks=1
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/jobs/empty_mesh_D23_%j.log
# Rebuilds the D23 empty-domain mesh (9.2 x 4.1 x 1.6 m, 217 x 130 x 60, 1,692,600 hexahedra)
# from mesh/system into runs/mesh_D23. Optional: build_case.sh uses the supervisor's mesh by default.
module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
C=/scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain
mkdir -p $C/runs/mesh_D23
cp -r $C/mesh/system $C/runs/mesh_D23/
cd $C/runs/mesh_D23
blockMesh > log.blockMesh 2>&1
checkMesh > log.checkMesh 2>&1
grep -E "cells:|Mesh OK|Failed" log.checkMesh
