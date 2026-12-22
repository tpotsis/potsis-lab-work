#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=TPU112_0_D23_DTv2_it8_build_test
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=24:00:00
#SBATCH --output=/scratch/potsis/potsis-lab/benchmarks/benchmarks/05_tpu_highrise_112/runs/build_test/parallel_TPU112_0_D23_DTv2_it8_build_test_%j.log
set -e
cd /scratch/potsis/potsis-lab/benchmarks/benchmarks/05_tpu_highrise_112/runs/build_test
# ---- inflow, generated in node-local $SLURM_TMPDIR (single node: all ranks see it)
module load StdEnv/2023 python/3.13 scipy-stack
BD=$SLURM_TMPDIR/boundaryData
python /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/scripts/dt2_inflow.py /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/inflow/LES-DTv2_inflow-v2.0/configs/cwt_montreal_it8/cwt_montreal_it8.json --case /scratch/potsis/potsis-lab/benchmarks/benchmarks/05_tpu_highrise_112/runs/build_test --write --bd-dir $BD \
    > log.dt2_inflow_TPU112_0_D23_DTv2_it8_build_test_${SLURM_JOB_ID} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn $BD constant/boundaryData
NBD=$(ls $BD/inlet | wc -l)
echo "inflow: $NBD entries in $BD/inlet"
[ "$NBD" -gt 2 ] || { echo "inflow generation failed, see log.dt2_inflow_TPU112_0_D23_DTv2_it8_build_test_${SLURM_JOB_ID}"; exit 1; }

# ---- first job only: it8 initial U(z) on the building mesh, then 192 subdomains
if [ ! -d processor0 ]; then
    module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
    postProcess -func writeCellCentres -time 0 > log.writeCellCentres_TPU112_0_D23_DTv2_it8_build_test 2>&1
    module purge; module load StdEnv/2023 python/3.13 scipy-stack
    python init_U.py /scratch/potsis/potsis-lab/benchmarks/benchmarks/05_tpu_highrise_112/runs/build_test > log.init_U_TPU112_0_D23_DTv2_it8_build_test 2>&1
    mkdir -p cellCentres_TPU112_0_D23_DTv2_it8_build_test
    for f in C Cx Cy Cz; do if [ -e 0/$f ]; then mv 0/$f cellCentres_TPU112_0_D23_DTv2_it8_build_test/; fi; done
    module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
    decomposePar > log.decomposePar_TPU112_0_D23_DTv2_it8_build_test 2>&1
fi
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
mpirun -np 192 pimpleFoam -parallel > log.pimpleFoam_TPU112_0_D23_DTv2_it8_build_test_${SLURM_JOB_ID} 2>&1
