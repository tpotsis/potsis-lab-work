#!/bin/bash
# Case study 05: isolated high-rise TPU 1:1:2 (0.1 x 0.1 x 0.2 m, 1:400), 0 deg, LES-DT v2,
# inflow it8 (release inflow-v2.0). Set-up = Ringo's (Loads) TPU112_0_D23_DTv2_it8, snapshot of
# 2026-12-21 (case_template/0deg, mesh/). Only the inflow handling differs: here the job
# generates the inflow in node-local $SLURM_TMPDIR from the pinned release (as case 01),
# instead of reading the boundaryData already in the LES-DT1 slot.
#
#   ./build_case.sh <run_dir> [mesh_case] [hours] [endTime]
#   lab submit <run_dir>/run_TPU112_0_D23_DTv2_it8_<run_dir name>.sh
#
# mesh_case: a folder holding constant/polyMesh. Default: mesh/TPU112_D23_0deg (copy of Ringo's
#            mesh job 29974996, 2,436,700 cells). To rebuild it: mesh/recipe/TPU112_D23_0deg.
# hours:     walltime. Default 24 (first job = timing test, as Ringo's 29976710); the run is
#            restart-safe (startFrom latestTime): resubmit the same script to continue.
# endTime:   default 12 s (supervisor's v1 run: about 10 s of LES used for the statistics).
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
RUN=${1:?usage: ./build_case.sh <run_dir> [mesh_case] [hours] [endTime]}
MESH=${2:-$HERE/mesh/TPU112_D23_0deg}
HOURS=${3:-24}
ENDT=${4:-12.0}
NAME=TPU112_0_D23_DTv2_it8_$(basename "$RUN")
T=$HERE/case_template/0deg
REL=$(cd "$HERE/../01_empty_domain/inflow/LES-DTv2_inflow-v2.0" && pwd)   # git archive of tag inflow-v2.0, shared with case 01
CFG=$(cd "$HERE/../01_empty_domain/inflow" && pwd)/cwt_montreal_it8_nibi.json   # it8 config, paths on /home/potsis/projects (Nibi; John 2026-12-23)
CWT=/scratch/potsis/TS1/zenodo_montreal_les_wt/IncidentFlow   # LESDT2_CWT_DIR (default in lesdt2/paths.py uses links/)

[ -e "$RUN/constant/polyMesh" ] && { echo "$RUN already has a mesh: choose a new run_dir"; exit 1; }
mkdir -p "$RUN/constant"
cp -r "$T/0" "$T/system" "$RUN/"
cp "$T/constant/transportProperties" "$T/constant/turbulenceProperties" "$RUN/constant/"
cp -r "$MESH/constant/polyMesh" "$RUN/constant/polyMesh"
cp "$T/init_U_TPU112_0_D23_DTv2_it8.py" "$RUN/init_U.py"
sed -i "s/^endTime .*/endTime         $ENDT;/" "$RUN/system/controlDict"
echo "inflow-v2.0 $(cat "$REL/RELEASE_COMMIT")" > "$RUN/INFLOW_RELEASE"

JOB=$RUN/run_$NAME.sh
cat > "$JOB" <<EOF
#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=$NAME
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=192
#SBATCH --mem=0
#SBATCH --time=$HOURS:00:00
#SBATCH --output=$RUN/parallel_${NAME}_%j.log
set -e
cd $RUN
# ---- inflow, generated in node-local \$SLURM_TMPDIR (single node: all ranks see it)
module load StdEnv/2023 python/3.13 scipy-stack
export LESDT2_CWT_DIR=$CWT
BD=\$SLURM_TMPDIR/boundaryData
python $REL/scripts/dt2_inflow.py $CFG --case $RUN --write --bd-dir \$BD \\
    > log.dt2_inflow_${NAME}_\${SLURM_JOB_ID} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn \$BD constant/boundaryData
NBD=\$(ls \$BD/inlet | wc -l)
echo "inflow: \$NBD entries in \$BD/inlet"
[ "\$NBD" -gt 2 ] || { echo "inflow generation failed, see log.dt2_inflow_${NAME}_\${SLURM_JOB_ID}"; exit 1; }

# ---- first job only: it8 initial U(z) on the building mesh, then 192 subdomains
if [ ! -d processor0 ]; then
    module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
    postProcess -func writeCellCentres -time 0 > log.writeCellCentres_$NAME 2>&1
    module purge; module load StdEnv/2023 python/3.13 scipy-stack
    python init_U.py $RUN > log.init_U_$NAME 2>&1
    mkdir -p cellCentres_$NAME
    for f in C Cx Cy Cz; do if [ -e 0/\$f ]; then mv 0/\$f cellCentres_$NAME/; fi; done
    module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
    decomposePar > log.decomposePar_$NAME 2>&1
fi
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
mpirun -np 192 pimpleFoam -parallel > log.pimpleFoam_${NAME}_\${SLURM_JOB_ID} 2>&1
EOF
chmod +x "$JOB"
echo "built $RUN ($NAME); submit with: lab submit $JOB"
