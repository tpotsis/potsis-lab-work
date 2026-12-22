#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=TPUlow_CA00_45_archived_build_test_archived
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=168:00:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/runs/build_test_archived/parallel_TPUlow_CA00_45_archived_build_test_archived_%j.log
set -e
cd /scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/runs/build_test_archived
[ -d constant/polyMesh ] || { echo "no mesh: run mesh_TPUlow_CA00_45_archived_build_test_archived.sh first"; exit 1; }
# inflow: one identical copy per node at the same $SLURM_TMPDIR path
srun --ntasks-per-node=1 --ntasks=$SLURM_JOB_NUM_NODES bash -c "mkdir -p $SLURM_TMPDIR/boundaryData/inlet && tar -C $SLURM_TMPDIR/boundaryData/inlet -xf /scratch/potsis/potsis-lab/benchmarks/benchmarks/04_tpu_lowrise_12x16x24/inflow/LESDT_Suburban_400_inlet_DTv1.tar"
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: rename it first"; exit 1
fi
ln -sfn $SLURM_TMPDIR/boundaryData constant/boundaryData
NBD=$(ls $SLURM_TMPDIR/boundaryData/inlet | wc -l)
echo "inflow: $NBD entries (expected 26483)"
[ "$NBD" -eq 26483 ] || exit 1
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
if [ ! -d processor0 ]; then
    foamDictionary -entry numberOfSubdomains -set 192 system/decomposeParDict > /dev/null
    decomposePar > log.decomposePar_TPUlow_CA00_45_archived_build_test_archived 2>&1
fi
[ -d processor191 ] || { echo "decomposition does not match 192 cores"; exit 1; }
mpirun -np 192 pimpleFoam -parallel > log.pimpleFoam_TPUlow_CA00_45_archived_build_test_archived_${SLURM_JOB_ID} 2>&1
