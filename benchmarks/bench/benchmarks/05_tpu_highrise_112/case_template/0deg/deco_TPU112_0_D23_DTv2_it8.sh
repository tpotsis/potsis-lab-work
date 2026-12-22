#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=deco_TPU112_0_D23_DTv2_it8
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=16G
#SBATCH --time=1:00:00
#SBATCH --output=/home/potsis/links/scratch/LES-DT1/parallel_deco_TPU112_0_D23_DTv2_it8_%j.log

module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012

cd /home/potsis/links/scratch/LES-DT1
# TPU112_0_D23_DTv2_it8: initial U profile (it8) on the building mesh, then 192 subdomains; fails if processor dirs exist
set -e
postProcess -func writeCellCentres -time 0 > log.writeCellCentres_TPU112_0_D23_DTv2_it8 2>&1
module purge
module load StdEnv/2023 python/3.13 scipy-stack
python init_U_TPU112_0_D23_DTv2_it8.py /home/potsis/links/scratch/LES-DT1 > log.init_U_TPU112_0_D23_DTv2_it8 2>&1
mkdir -p cellCentres_TPU112_0_D23_DTv2_it8      # moved, not deleted: nothing is removed in a slot
for f in C Cx Cy Cz; do if [ -e 0/$f ]; then mv 0/$f cellCentres_TPU112_0_D23_DTv2_it8/; fi; done
module purge
module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012
decomposePar > log.decomposePar_TPU112_0_D23_DTv2_it8 2>&1
