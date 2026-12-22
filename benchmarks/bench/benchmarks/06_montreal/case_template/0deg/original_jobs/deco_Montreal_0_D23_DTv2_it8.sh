#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=deco_Montreal_0_D23_DTv2_it8
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=theodore.potsis@concordia.ca
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=120G
#SBATCH --time=4:00:00
#SBATCH --output=parallel_deco_Montreal_0_D23_DTv2_it8_%j.log

module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012

cd /home/potsis/links/scratch/LES-DT1
# 384 subdomains of the 28.76 M cell Montreal 0 deg mesh MeshBirthMontreal_D23; fails if processor dirs exist
decomposePar > log.decomposePar_Montreal_0_D23_DTv2_it8 2>&1
