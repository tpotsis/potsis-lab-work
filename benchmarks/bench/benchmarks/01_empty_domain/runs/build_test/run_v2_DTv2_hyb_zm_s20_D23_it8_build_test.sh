#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=DTv2_hyb_zm_s20_D23_it8_build_test
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=56:00:00
#SBATCH --output=parallel_DTv2_hyb_zm_s20_D23_it8_build_test_%j.log
set -e
cd /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/runs/build_test
# ---- inflow, generated in node-local $SLURM_TMPDIR (single node: all ranks see it)
module load python/3.13 scipy-stack
BD=$SLURM_TMPDIR/boundaryData
python /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/scripts/dt2_inflow.py /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/configs/cwt_montreal_it8/cwt_montreal_it8.json --case /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/runs/build_test --write --bd-dir $BD \
    > log.dt2_inflow_DTv2_hyb_zm_s20_D23_it8_build_test_${SLURM_JOB_ID} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn $BD constant/boundaryData
NBD=$(ls $BD/inlet | wc -l)
echo "inflow: $NBD entries in $BD/inlet"
[ "$NBD" -gt 2 ] || { echo "inflow generation failed, see log.dt2_inflow_DTv2_hyb_zm_s20_D23_it8_build_test_${SLURM_JOB_ID}"; exit 1; }
module purge

module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012
# decompose only once; a restart (startFrom latestTime) reuses the processor dirs
if [ ! -d processor0 ]; then
    decomposePar > log.decomposePar_DTv2_hyb_zm_s20_D23_it8_build_test 2>&1
fi
mpirun -np 192 pimpleFoam -parallel > log.pimpleFoam_DTv2_hyb_zm_s20_D23_it8_build_test_${SLURM_JOB_ID} 2>&1
