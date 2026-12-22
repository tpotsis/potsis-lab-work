#!/bin/bash
# Case study 04: TPU low-rise 12 x 16 x 24 m (1:400), LES-DT v1.0, JWEIA 2026 (doi:10.1016/j.jweia.2025.106295).
# Builds a run folder and its job scripts. Light: run it on the login node; the jobs do the work.
#
#   ./build_case.sh <CA00_45|CA03_90|CA01_45> <run_dir> [mesh=archived|rebuilt] [cores=192] [hours=168]
#   rebuilt mesh:  lab submit <run_dir>/mesh_<NAME>.sh  first (8 cores), then the run job
#   lab submit <run_dir>/run_<NAME>.sh                  (cores > 192 need the supervisor's approval: --approved "...")
#
# mesh=archived copies the polyMesh of the paper run (45_00_proper for CA00_45, 90_03 for CA03_90);
# mesh=rebuilt makes it from the recipe (build_mesh.sh, OpenFOAM v2312). CA01_45 has no archived run.
# Inflow: the DT v1.0 inflow of the paper runs (constant/boundaryData/inlet of LESDT_Suburban_400,
# verified against the inlet values of both runs at t = 12 s, see README), stored as one tar in inflow/
# and extracted by the run job on each node into $SLURM_TMPDIR. Its first 0.1 s is missing in the
# archive: OpenFOAM interpolates linearly between t = 0.0004 s and 0.1 s.
# The run job is restart-safe (startFrom latestTime): resubmit it to continue.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
V=${1:?usage: ./build_case.sh <variant> <run_dir> [mesh] [cores] [hours]}
RUN=${2:?run_dir}
MESHSRC=${3:-archived}
NP=${4:-192}
HOURS=${5:-168}
M=/project/6076309/potsis/Migrate/2025/LESDT_Suburban_400
TAR=$HERE/inflow/LESDT_Suburban_400_inlet_DTv1.tar
case $V in
  CA00_45) ARCH=$M/postProcessing45_00_proper ;;
  CA03_90) ARCH=$M/postProcessing90_03 ;;
  CA01_45) ARCH= ; [ "$MESHSRC" = archived ] && { echo "CA01_45 has no archived mesh: use mesh=rebuilt"; exit 1; } ;;
  *) echo "unknown variant $V"; exit 1 ;;
esac
[ -e "$RUN" ] && { echo "$RUN exists: choose a new run_dir"; exit 1; }
[ -f "$TAR" ] || { echo "inflow tar missing: $TAR (jobs/pack_inflow.sh)"; exit 1; }
( cd "$HERE/inflow" && md5sum -c --quiet LESDT_Suburban_400_inlet_DTv1.tar.md5 ) || { echo "inflow tar checksum failed"; exit 1; }
RUN=$(mkdir -p "$RUN" && cd "$RUN" && pwd)
NAME=TPUlow_${V}_${MESHSRC}_$(basename "$RUN")
NODES=$(( (NP + 191) / 192 ))
PERNODE=$(( (NP + NODES - 1) / NODES ))

if [ "$MESHSRC" = archived ]; then
    # same set-up files as build_mesh.sh, mesh copied from the paper run
    cp -r "$HERE"/template/0 "$HERE"/template/system "$HERE"/template/constant "$RUN"/
    cp "$HERE"/variants/$V/probesTPU "$RUN"/system/
    cp -r "$ARCH"/constant/polyMesh "$RUN"/constant/polyMesh
    rm -rf "$RUN"/constant/polyMesh/sets
    sed -i 's/probesTPU_90_01/probesTPU/' "$RUN"/system/controlDict
    [ "$V" = CA00_45 ] && sed -i '/^ *iuc *$/,/^ *} *$/d' "$RUN"/0/U "$RUN"/0/p "$RUN"/0/nut
    echo "mesh: copy of $ARCH/constant/polyMesh" > "$RUN"/MESH_SOURCE
else
    cat > "$RUN/mesh_$NAME.sh" <<EOF
#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=mesh_$NAME
#SBATCH --nodes=1
#SBATCH --ntasks=8
#SBATCH --mem=32G
#SBATCH --time=02:00:00
#SBATCH --output=$RUN/mesh_${NAME}_%j.log
set -e
module load python/3.13 scipy-stack
module load openfoam/v2312
bash $HERE/build_mesh.sh $V $RUN/case_tmp 8
mv $RUN/case_tmp/* $RUN/ && rmdir $RUN/case_tmp
echo "mesh: rebuilt by build_mesh.sh, job \$SLURM_JOB_ID" > $RUN/MESH_SOURCE
EOF
    chmod +x "$RUN/mesh_$NAME.sh"
fi
echo "inflow: $(cat "$HERE"/inflow/LESDT_Suburban_400_inlet_DTv1.tar.md5)" > "$RUN"/INFLOW_SOURCE

cat > "$RUN/run_$NAME.sh" <<EOF
#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=$NAME
#SBATCH --nodes=$NODES
#SBATCH --ntasks-per-node=$PERNODE
#SBATCH --mem=0
#SBATCH --time=$HOURS:00:00
#SBATCH --output=$RUN/parallel_${NAME}_%j.log
set -e
cd $RUN
[ -d constant/polyMesh ] || { echo "no mesh: run mesh_$NAME.sh first"; exit 1; }
# inflow: one identical copy per node at the same \$SLURM_TMPDIR path
srun --ntasks-per-node=1 --ntasks=\$SLURM_JOB_NUM_NODES bash -c "mkdir -p \$SLURM_TMPDIR/boundaryData/inlet && tar -C \$SLURM_TMPDIR/boundaryData/inlet -xf $TAR"
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: rename it first"; exit 1
fi
ln -sfn \$SLURM_TMPDIR/boundaryData constant/boundaryData
NBD=\$(ls \$SLURM_TMPDIR/boundaryData/inlet | wc -l)
echo "inflow: \$NBD entries (expected 26483)"
[ "\$NBD" -eq 26483 ] || exit 1
module purge; module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3 openfoam/v2012
if [ ! -d processor0 ]; then
    foamDictionary -entry numberOfSubdomains -set $NP system/decomposeParDict > /dev/null
    decomposePar > log.decomposePar_$NAME 2>&1
fi
[ -d processor$((NP - 1)) ] || { echo "decomposition does not match $NP cores"; exit 1; }
mpirun -np $NP pimpleFoam -parallel > log.pimpleFoam_${NAME}_\${SLURM_JOB_ID} 2>&1
EOF
chmod +x "$RUN/run_$NAME.sh"
echo "built $RUN ($NAME, $NP cores on $NODES node(s))"
[ "$MESHSRC" = rebuilt ] && echo "first: lab submit $RUN/mesh_$NAME.sh"
if [ "$NP" -gt 192 ]; then echo "then (approval needed, $NP cores): lab submit $RUN/run_$NAME.sh --approved \"...\""
else echo "then: lab submit $RUN/run_$NAME.sh"; fi
