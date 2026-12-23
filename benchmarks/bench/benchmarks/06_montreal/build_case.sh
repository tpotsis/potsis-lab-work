#!/bin/bash
# Case study 06: Montreal downtown (SW wind, 1:500), LES-DT v2, inflow it8 (release inflow-v2.0).
# Set-up = the supervisor's Montreal_0_D23_DTv2_it8 (LES-DT1, job 29054733, Dec 2026), snapshot of
# 2026-12-21 in case_template/0deg. Mesh = MeshBirthMontreal_D23 (28,758,434 cells), read in place
# from /project (backed up, 3.1 GB, not copied). Only the inflow handling differs from his run:
# the jobs generate the inflow in node-local $SLURM_TMPDIR from the pinned release (as cases 01, 05).
#
#   ./build_case.sh <run_dir> [mesh_case] [hours=168] [endTime=12.0]
#   lab submit <run_dir>/deco_<NAME>.sh                 (1 core, 120 GB, decomposePar 384)
#   lab submit <run_dir>/run_<NAME>.sh --approved "..."  (2 nodes, 384 cores: NEEDS APPROVAL)
#
# The run is restart-safe (startFrom latestTime): resubmit run_<NAME>.sh to continue.
# Measured speed (job 29054733): 12.4 s per step, 1.0 s of flow in 106 h on 384 cores.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
RUN=${1:?usage: ./build_case.sh <run_dir> [mesh_case] [hours] [endTime]}
MESH=${2:-/project/6076309/potsis/MeshBirthMontreal_D23}
HOURS=${3:-168}
ENDT=${4:-12.0}
NAME=Montreal_0_D23_DTv2_it8_$(basename "$RUN")
T=$HERE/case_template/0deg
REL=$(cd "$HERE/../01_empty_domain/inflow/LES-DTv2_inflow-v2.0" && pwd)   # git archive of tag inflow-v2.0, shared with case 01
CFG=$(cd "$HERE/../01_empty_domain/inflow" && pwd)/cwt_montreal_it8_nibi.json   # it8 config, paths on /home/potsis/projects (Nibi; John 2026-12-23)
CWT=/scratch/potsis/TS1/zenodo_montreal_les_wt/IncidentFlow   # LESDT2_CWT_DIR (default in lesdt2/paths.py uses links/)

[ -e "$RUN/constant/polyMesh" ] && { echo "$RUN already has a mesh: choose a new run_dir"; exit 1; }
mkdir -p "$RUN/constant"
cp -r "$T/0" "$T/system" "$RUN/"
cp "$T/constant/transportProperties" "$T/constant/turbulenceProperties" "$RUN/constant/"
cp -r "$MESH/constant/polyMesh" "$RUN/constant/polyMesh"
sed -i "s/^endTime .*/endTime         $ENDT;/" "$RUN/system/controlDict"
echo "inflow-v2.0 $(cat "$REL/RELEASE_COMMIT")" > "$RUN/INFLOW_RELEASE"

# Inflow block shared by both jobs. srun puts one generator on each node, so every node has its
# own identical copy at the same $SLURM_TMPDIR path (the generator is deterministic).
INFLOW=$(cat <<EOF
module load StdEnv/2023 python/3.13 scipy-stack
export LESDT2_CWT_DIR=$CWT
BD=\$SLURM_TMPDIR/boundaryData
srun --ntasks-per-node=1 --ntasks=\$SLURM_JOB_NUM_NODES --cpus-per-task=1 python $REL/scripts/dt2_inflow.py $CFG --case $RUN --write --bd-dir \$BD > log.dt2_inflow_${NAME}_\${SLURM_JOB_ID} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn \$BD constant/boundaryData
NBD=\$(ls \$BD/inlet | wc -l)
echo "inflow: \$NBD entries in \$BD/inlet"
[ "\$NBD" -gt 2 ] || { echo "inflow generation failed, see log.dt2_inflow_${NAME}_\${SLURM_JOB_ID}"; exit 1; }
EOF
)

cat > "$RUN/deco_$NAME.sh" <<EOF
#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=deco_$NAME
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=120G
#SBATCH --time=4:00:00
#SBATCH --output=$RUN/parallel_deco_${NAME}_%j.log
set -e
cd $RUN
[ -d processor0 ] && { echo "processor0 exists: already decomposed"; exit 1; }
$INFLOW
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
decomposePar > log.decomposePar_$NAME 2>&1
EOF

cat > "$RUN/run_$NAME.sh" <<EOF
#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=$NAME
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=$HOURS:00:00
#SBATCH --output=$RUN/parallel_${NAME}_%j.log
set -e
cd $RUN
[ -d processor383 ] || { echo "not decomposed: run deco_$NAME.sh first"; exit 1; }
$INFLOW
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
mpirun -np 384 pimpleFoam -parallel > log.pimpleFoam_${NAME}_\${SLURM_JOB_ID} 2>&1
EOF
chmod +x "$RUN/deco_$NAME.sh" "$RUN/run_$NAME.sh"
echo "built $RUN ($NAME)"
echo "submit: lab submit $RUN/deco_$NAME.sh ; then (approval needed, 384 cores) lab submit $RUN/run_$NAME.sh --approved \"...\""
