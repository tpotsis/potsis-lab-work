#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=mesh_compare
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=24G
#SBATCH --time=0:30:00
#SBATCH --output=plot_%x_%j.log
# current Montreal run mesh (top) vs MeshBirthMontreal_D23 (bottom), entire domain, 3 planes
module load python/3.11 scipy-stack vtk/9.3.0
virtualenv --no-download -q $SLURM_TMPDIR/env
source $SLURM_TMPDIR/env/bin/activate
pip install --no-index -q pyvista
V=/home/potsis/links/scratch/LES-DTv2_compare/mesh_montreal
python /home/potsis/links/projects/def-statho/potsis/MeshBirthMontreal_D23/Visual/plot_mesh_compare.py \
    --case-a $V/view_Montreal0_it7run --label-a "Current Montreal run mesh (postProcessingMontrealNew_0_v2)" \
    --case-b $V/view_Montreal0_D23    --label-b "New mesh MeshBirthMontreal_D23" \
    --out $V
