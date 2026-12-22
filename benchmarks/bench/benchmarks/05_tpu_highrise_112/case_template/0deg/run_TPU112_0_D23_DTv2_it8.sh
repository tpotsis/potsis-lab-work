#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=TPU112_0_D23_DTv2_it8
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=7-00:00:00
#SBATCH --output=/home/potsis/links/scratch/LES-DT1/parallel_TPU112_0_D23_DTv2_it8_%j.log

module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012

cd /home/potsis/links/scratch/LES-DT1
# TPU112_0_D23_DTv2_it8: mesh TPU112_D23_0deg, inflow DTv2_hyb_zm_s20_D23_it8; restart-safe (startFrom latestTime)
mpirun -np 192 pimpleFoam -parallel > log.pimpleFoam_TPU112_0_D23_DTv2_it8_${SLURM_JOB_ID} 2>&1
