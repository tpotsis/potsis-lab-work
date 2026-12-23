#!/bin/bash
# Case study 01: empty domain, LES-DT v2 inflow it8 (release inflow-v2.0).
# Builds a ready-to-run case in <run_dir>; the job script it writes generates the inflow
# at run time into node-local $SLURM_TMPDIR, so no boundaryData is written to /scratch.
#
#   ./build_case.sh <run_dir> [mesh_case] [hours]
#   lab submit <run_dir>/run_v2_<name>.sh
#
# mesh_case: a case folder holding constant/polyMesh. Default: the supervisor's D23 mesh
#            (read only, copied by the set-up script). To rebuild it from mesh/system,
#            run jobs/mesh.sh first and give its folder here.
# hours:     walltime of the job. Default 56 = 46.4 h measured (job 28777653) + 20 %.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
RUN=${1:?usage: ./build_case.sh <run_dir> [mesh_case] [hours]}
MESH=${2:-/home/potsis/projects/def-statho/potsis/MeshBirthNewEmpty_Uniform/D23mm}
HOURS=${3:-56}
NAME=DTv2_hyb_zm_s20_D23_it8_$(basename "$RUN")
REL=$HERE/inflow/LES-DTv2_inflow-v2.0     # git archive of tag inflow-v2.0 (commit in RELEASE_COMMIT)
# it8 config of inflow-v2.0 with wt_dir and mesh_case on /home/potsis/projects (the release copy
# uses /home/potsis/links/projects, absent on Nibi; John, 2026-12-23). mesh_case stays the empty
# D23 mesh: it only sets the inlet face grid.
CFG=$HERE/inflow/cwt_montreal_it8_nibi.json
export LESDT2_CWT_DIR=/scratch/potsis/TS1/zenodo_montreal_les_wt/IncidentFlow   # default in lesdt2/paths.py uses links/
INIT=$HERE/inflow/inflow_stats_DTv2_hyb_zm_s20_D23_it8.csv   # it8 inflow report (initial U(z) only)

module load python/3.13 scipy-stack
mkdir -p "$RUN/system"    # dt2_setup_case.py (inflow-v2.0) needs system/ to exist, else it writes a file named system
python "$REL/scripts/dt2_setup_case.py" --case "$RUN" --mesh "$MESH" --name "$NAME" \
    --endTime 12 --maxDeltaT 1e-4 --maxCo 0.8 --avgStart 2 --writeInterval 1 \
    --nprocs 192 --hours "$HOURS" \
    --inflow-config "$CFG" \
    --init "$INIT"
# the job script written by inflow-v2.0 does not set LESDT2_CWT_DIR: add it after the python module line
sed -i "s#^module load python/3.13 scipy-stack\$#&\nexport LESDT2_CWT_DIR=$LESDT2_CWT_DIR#" "$RUN/run_v2_$NAME.sh"
grep -q "^export LESDT2_CWT_DIR" "$RUN/run_v2_$NAME.sh" || { echo "LESDT2_CWT_DIR not set in the job script"; exit 1; }
echo "inflow-v2.0 $(cat "$REL/RELEASE_COMMIT")" > "$RUN/INFLOW_RELEASE"
echo "built $RUN ($NAME); submit with: lab submit $RUN/run_v2_$NAME.sh"
