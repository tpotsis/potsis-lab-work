#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=Montreal_0_D23_DTv2_it8
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=theodore.potsis@concordia.ca
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=6-00:00:00
#SBATCH --output=parallel_Montreal_0_D23_DTv2_it8_%j.log

module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012

cd /home/potsis/links/scratch/LES-DT1
# Montreal 0 deg mesh MeshBirthMontreal_D23 (D23 for x <= 1.035 m), inflow DTv2_hyb_zm_s20_D23_it8; restart-safe (startFrom latestTime)
mpirun -np 384 pimpleFoam -parallel > log.pimpleFoam_Montreal_0_D23_DTv2_it8_${SLURM_JOB_ID} 2>&1
