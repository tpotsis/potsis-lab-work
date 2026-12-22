#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=mesh_slices
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=120G
#SBATCH --time=2:00:00
#SBATCH --output=plot_mesh_%x_%j.log
# usage: sbatch plot_job.sh <case dir with constant/polyMesh> <label>
module load python/3.11 scipy-stack vtk/9.3.0
virtualenv --no-download -q $SLURM_TMPDIR/env
source $SLURM_TMPDIR/env/bin/activate
pip install --no-index -q pyvista
python /home/potsis/links/projects/def-statho/potsis/MeshBirthMontreal_D23/Visual/plot_mesh_slices.py \
    --case "$1" --label "$2" --out /home/potsis/links/scratch/LES-DTv2_compare/mesh_montreal
