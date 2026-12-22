#!/bin/bash
# Build the mesh of one variant from a clean copy.
# Usage: ./build_mesh.sh <CA00_45|CA01_45|CA03_90> <new case folder> [cores]
# Needs: openfoam/v2312 and python with numpy. Run it inside a job, not on a login node.
set -eo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
V=$1; RUN=$2; NP=${3:-8}
case $V in
  CA00_45) CA=0;   ANG=45; TGT=NITPU_121624_45_A00.stl; SUR= ;;
  CA01_45) CA=0.1; ANG=45; TGT=NITPU_121624_45_A00.stl; SUR=NITPU_IUC_45_A05.stl ;;
  CA03_90) CA=0.3; ANG=90; TGT=NITPU_121624_90_A00.stl; SUR=NITPU_IUC_90_A05.stl ;;
  *) echo "unknown variant $V"; exit 1 ;;
esac
[ -e "$RUN" ] && { echo "$RUN exists, choose a new folder"; exit 1; }
mkdir -p "$RUN"
cp -r "$HERE"/template/. "$RUN"/
cp "$HERE"/variants/$V/snappyHexMeshDict "$HERE"/variants/$V/probesTPU "$RUN"/system/
cd "$RUN"
mkdir -p constant/triSurface
python "$HERE"/geometry/make_geometry.py $CA $ANG constant/triSurface
# the recipes keep the supervisor's file names; point them to the generated geometry
sed -i "s/$TGT/target.stl/" system/snappyHexMeshDict
[ -n "$SUR" ] && sed -i "s/$SUR/surroundings.stl/" system/snappyHexMeshDict
[ -z "$SUR" ] && sed -i '/^ *iuc *$/,/^ *} *$/d' 0/U 0/p 0/nut      # no surroundings patch
sed -i 's/probesTPU_90_01/probesTPU/' system/controlDict
foamDictionary -entry numberOfSubdomains -set $NP system/decomposeParDict > /dev/null

cells() { mpirun -np $NP checkMesh -parallel -constant > log.checkMesh_$1 2>&1 || true
          echo "$V $1: $(grep -m1 -E '^ *cells:' log.checkMesh_$1)"; grep -E 'non-orthogonality Max|Max skewness|Mesh OK|Failed' log.checkMesh_$1 || true; }

blockMesh > log.blockMesh
mv 0 0.orig; mkdir 0
decomposePar > log.decomposePar
mpirun -np $NP snappyHexMesh -parallel -overwrite > log.snappy_1_castellate_snap
cells snap
foamDictionary -entry castellatedMesh -set false system/snappyHexMeshDict > /dev/null
foamDictionary -entry snap -set false system/snappyHexMeshDict > /dev/null
foamDictionary -entry addLayers -set true system/snappyHexMeshDict > /dev/null
mpirun -np $NP snappyHexMesh -parallel -overwrite > log.snappy_2_layers
cells layers
reconstructParMesh -constant > log.reconstructParMesh
rm -rf processor* 0; mv 0.orig 0
echo "mesh ready in $RUN/constant/polyMesh"
