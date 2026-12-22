#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=deco_Montreal_0_D23_DTv2_it8_build_test
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=120G
#SBATCH --time=4:00:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/06_montreal/runs/build_test/parallel_deco_Montreal_0_D23_DTv2_it8_build_test_%j.log
set -e
cd /scratch/potsis/potsis-lab/benchmarks/benchmarks/06_montreal/runs/build_test
[ -d processor0 ] && { echo "processor0 exists: already decomposed"; exit 1; }
module load StdEnv/2023 python/3.13 scipy-stack
BD=$SLURM_TMPDIR/boundaryData
srun --ntasks-per-node=1 --ntasks=$SLURM_JOB_NUM_NODES --cpus-per-task=1 \    python /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/scripts/dt2_inflow.py /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/configs/cwt_montreal_it8/cwt_montreal_it8.json --case /scratch/potsis/potsis-lab/benchmarks/benchmarks/06_montreal/runs/build_test --write --bd-dir $BD \    > log.dt2_inflow_Montreal_0_D23_DTv2_it8_build_test_${SLURM_JOB_ID} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn $BD constant/boundaryData
NBD=$(ls $BD/inlet | wc -l)
echo "inflow: $NBD entries in $BD/inlet"
[ "$NBD" -gt 2 ] || { echo "inflow generation failed, see log.dt2_inflow_Montreal_0_D23_DTv2_it8_build_test_${SLURM_JOB_ID}"; exit 1; }
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
decomposePar > log.decomposePar_Montreal_0_D23_DTv2_it8_build_test 2>&1
