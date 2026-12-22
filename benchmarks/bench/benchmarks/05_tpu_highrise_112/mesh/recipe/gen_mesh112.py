#!/usr/bin/env python3
"""
gen_mesh112.py -- LES-DT v2 mesh for the TPU 1:1:2 high-rise (B = D = 0.1 m, H = 0.2 m, 1:400)

Builds one self-contained OpenFOAM mesh case per wind angle:

  1. Background: system/blockMeshDict from LES-DTv2/mesh/gen_blockMesh.py with the it8 arguments
     (--delta 0.023, defaults otherwise) = MeshBirthNewEmpty_Uniform/D23mm, the empty domain on
     which inflow DTv2_hyb_zm_s20_D23_it8 was calibrated (217 x 130 x 60 = 1,692,600 cells).
  2. Building: constant/triSurface/building_<A>deg.stl, a closed box rotated about its centre
     (XC, YC) by -A (clockwise seen from above), the convention of the old 112 probe files
     (LES-DT1/system/probesTPU112_30deg: "rotated 30 deg about (1.05, 1.05)", taps turned by -30).
     Default centre (1.05, 0.0): windward face at x = 1.0 m at 0 deg (supervisor, 2026-12-21),
     where the it8 incident flow was calibrated (probes x = 1.0, y = 0).
  3. Refinement: the 4-zone hierarchy of MeshBirthNew112CLE_H02/generateSnappyDict.py (zone 1
     rotates with the building; zones 2-4 stay wind-aligned, padded), levels 1-4 on the
     23 mm background: 11.5, 5.75, 2.875, 1.4375 mm (H/139 at the building surface).
     Upstream the zones are shortened (zone 4 from x = 0.874, zone 3 from 0.92, zone 2 from 0.95
     at 0 deg) and zone 4 is clipped to x >= X_KEEP (0.851 m = 37 background cells), so that the
     mesh for x < X_KEEP is the it8 empty mesh, cell for cell (check_upstream.py), and to
     x <= 3.404 m (end of the uniform 23 mm zone) so that level-1 cells stay 11.5 mm.
  4. system/: blockMeshDict, snappyHexMeshDict (castellated + snap, no layers),
     surfaceFeatureExtractDict, meshQualityDict, decomposeParDict, controlDict, fvSchemes,
     fvSolution, and mesh_job.sh (Slurm, 32 cores, openfoam/v2312 as MeshBirthMontreal_D23).

Usage:
    python gen_mesh112.py --angle 0            # writes cases/TPU112_D23_0deg
    python gen_mesh112.py --angle 45 --dry     # only print zones and checks
"""
import argparse
import math
import os
import shutil
import sys
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "LES-DTv2", "mesh"))
import gen_blockMesh as gbm  # noqa: E402  (bench copy of the LES-DT v2 generator)

# it8 background: exactly the arguments recorded in MeshBirthNewEmpty_Uniform/D23mm/system/blockMeshDict
BG_ARGS = dict(delta=0.023, x_fine_end=3.4, y_min=-2.05, y_max=2.05, y_fine=1.1, z_fine=0.6,
               h1_ratio=0.02, r_wall=1.2, r_coarse=1.1, dmax_factor=4.0, dmax=0.0)

# Refinement zones relative to the 0 deg building centre (MeshBirthNew112CLE_H02), level on 23 mm
ZONES = [  # name, level, (dx_min, dx_max), (dy_min, dy_max), (z_min, z_max)
    # upstream x extents shortened from (-0.75, -0.40, -0.175) so that x < 0.851 stays it8;
    # 3 buffer cells per level (nCellsBetweenLevels 3) sit upstream of each zone start
    ("refinementZone4", 1, (-0.176, 1.50), (-0.50, 0.50), (0.0, 0.50)),
    ("refinementZone3", 2, (-0.13, 0.75), (-0.33, 0.33), (0.0, 0.40)),
    ("refinementZone2", 3, (-0.10, 0.35), (-0.20, 0.20), (0.0, 0.275)),
    ("refinementZone1", 4, (-0.052, 0.052), (-0.052, 0.052), (0.0, 0.202)),
]
SURF_LEVEL = 4

# Recipe "cle" (2026-12-21, supervisor: about 3 M cells): the cheap mesh MeshBirthTPU112CLE/0.0005
# (2,543,850 cells, 20 mm background, building surface at level 3, tight boxes: L1 0.10 m upstream,
# L2 0.05 m, L3 5 mm off the walls, z 0.30/0.25/0.205) on the 23 mm it8 background. Level 3 = 2.875 mm
# (CLE 2.5 x 2.0 mm). Added to CLE: L3 shell 20 mm thick around the walls (distance mode, follows the
# building at any angle) and longer wake boxes L1/L2. Upstream starts chosen so that the 3 buffer cells
# per level end at x_keep.
ZONES_CLE = [
    ("refinementZone2", 1, (-0.125, 0.65), (-0.25, 0.25), (0.0, 0.30)),
    ("refinementZone1", 2, (-0.094, 0.35), (-0.15, 0.15), (0.0, 0.25)),
]
SHELL_CLE = 0.02
SHELL = 0.0

FOAM_HDR = """/*--------------------------------*- C++ -*----------------------------------*\\
  =========                 |
  \\\\      /  F ield         | OpenFOAM: The Open Source CFD Toolbox
   \\\\    /   O peration     | Version:  v2312
    \\\\  /    A nd           |
     \\\\/     M anipulation  |
\\*---------------------------------------------------------------------------*/
FoamFile
{{
    version     2.0;
    format      ascii;
    class       dictionary;
    object      {obj};
}}
// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //
"""


ROT_SIGN = -1  # wind angle A turns the building by -A (old 112 convention)


def rot(px, py, a):
    a = ROT_SIGN * a
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return px * c - py * s, px * s + py * c


def building_vertices(a, xc, yc, B, D, H, zbase=0.0):
    """zbase < 0 sinks the base below the floor (z = 0): the base face and its edges then lie
    outside the domain and are no snap features (with zbase = 0 they pulled points of the
    0.46 mm first floor cell and gave maxNonOrth 88 at 0 deg)."""
    base = [(-D / 2, -B / 2), (D / 2, -B / 2), (D / 2, B / 2), (-D / 2, B / 2)]
    v = []
    for z in (zbase, H):
        for lx, ly in base:
            rx, ry = rot(lx, ly, a)
            v.append((xc + rx, yc + ry, z))
    return v


def write_stl(path, name, v):
    tris = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 4, 7), (0, 7, 3),
            (1, 2, 6), (1, 6, 5), (0, 1, 5), (0, 5, 4), (3, 7, 6), (3, 6, 2)]
    with open(path, "w") as f:
        f.write(f"solid {name}\n")
        for t in tris:
            p0, p1, p2 = (v[i] for i in t)
            u = [p1[k] - p0[k] for k in range(3)]
            w = [p2[k] - p0[k] for k in range(3)]
            n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
            m = math.sqrt(sum(c * c for c in n)) or 1.0
            f.write(f"  facet normal {n[0]/m:.6e} {n[1]/m:.6e} {n[2]/m:.6e}\n    outer loop\n")
            for p in (p0, p1, p2):
                f.write(f"      vertex {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}\n")
            f.write("    endloop\n  endfacet\n")
        f.write(f"endsolid {name}\n")


def zone_boxes(a, xc, yc, x_keep, x_fine, B, D):
    """Zone 1 (building box) rotates with the building. Zones 2-4 (approach and wake) stay
    aligned with the wind (+x) and are padded by the growth of the building's projected
    half-size at angle a (MeshBirthNew112CLE_H02 rotated them too, which turns the wake box
    off the wind axis)."""
    ca, sa = abs(math.cos(math.radians(a))), abs(math.sin(math.radians(a)))
    px = D / 2 * ca + B / 2 * sa - D / 2
    py = D / 2 * sa + B / 2 * ca - B / 2
    out = []
    for name, lev, (x0, x1), (y0, y1), (z0, z1) in ZONES:
        if lev == SURF_LEVEL:
            pts = [rot(qx, qy, a) for qx in (x0, x1) for qy in (y0, y1)]
        else:
            pts = [(x0 - px, y0 - py), (x1 + px, y1 + py)]
        xmin = xc + min(p[0] for p in pts)
        xmax = xc + max(p[0] for p in pts)
        ymin = yc + min(p[1] for p in pts)
        ymax = yc + max(p[1] for p in pts)
        clip = []
        if xmin < x_keep:
            clip.append(f"xmin {xmin:.4f} -> {x_keep:.4f}")
            xmin = x_keep
        if xmax > x_fine:
            clip.append(f"xmax {xmax:.4f} -> {x_fine:.4f}")
            xmax = x_fine
        if xmin >= xmax:
            raise ValueError(name)
        out.append(dict(name=name, level=lev, min=(xmin, ymin, z0), max=(xmax, ymax, z1), clip=clip))
    return out


def snappy_dict(stl, emesh, boxes, loc, info, a, args):
    geo = "\n".join(
        f"    {b['name']}\n    {{\n        type  searchableBox;\n"
        f"        min   ( {b['min'][0]:.5f}  {b['min'][1]:.5f}  {b['min'][2]:.4f} );\n"
        f"        max   ( {b['max'][0]:.5f}  {b['max'][1]:.5f}  {b['max'][2]:.4f} );\n    }}"
        for b in boxes)
    shell = f"        building {{ mode distance; levels (({SHELL} {SURF_LEVEL})); }}\n" if SHELL else ""
    reg = shell + "\n".join(
        f"        {b['name']} {{ mode inside; levels ((1E15 {b['level']})); }}" for b in boxes)
    D = info["D"]
    levtxt = ", ".join(f"L{k} {D / 2**k * 1000:.4g} mm" for k in range(SURF_LEVEL + 1))
    return FOAM_HDR.format(obj="snappyHexMeshDict") + f"""//
// TPU 1:1:2 high-rise, {a:g} deg, on the LES-DT v2 D23 background (it8 empty domain).
// Generated by gen_mesh112.py: --angle {a:g} --xc {args.xc} --yc {args.yc} --x_keep {args.x_keep} --recipe {args.recipe} --shell {args.shell}
// Cell sizes: {levtxt}
// Recipe {args.recipe}. Building surface at level {SURF_LEVEL}, shell {SHELL} m. Castellated + snap, no layers.
// Zones x-clipped to [{args.x_keep}, {info['xf']:.4f}] m: mesh for x < {args.x_keep} m equals the it8 mesh.
//

castellatedMesh  true;
snap             {'false' if args.fit else 'true'};
addLayers        false;

mergeTolerance   1e-6;
{'mergePatchFaces  false;   // --freeze: keep castellated topology (job 29976230 merged 19,970 boundary faces)' if args.freeze else ''}

geometry
{{
    {stl}
    {{
        type  triSurfaceMesh;
        name  building;
    }}

{geo}
}}

castellatedMeshControls
{{
    maxLocalCells        3000000;
    maxGlobalCells      40000000;
    minRefinementCells          10;
    maxLoadUnbalance            0.10;
    nCellsBetweenLevels         3;

    features
    (
        {{ file "{emesh}"; level {SURF_LEVEL}; }}
    );

    refinementSurfaces
    {{
        building
        {{
            level  ({SURF_LEVEL} {SURF_LEVEL});
            patchInfo {{ type wall; }}
        }}
    }}

    resolveFeatureAngle     30;

    refinementRegions
    {{
{reg}
    }}

    locationInMesh  ({loc[0]}  {loc[1]}  {loc[2]});

    allowFreeStandingZoneFaces  true;
}}

snapControls
{{
    nSmoothPatch             3;
    tolerance                2.0;
    nSolveIter              100;
    nRelaxIter                5;
    nFeatureSnapIter         10;
    implicitFeatureSnap   false;
    explicitFeatureSnap    true;
    multiRegionFeatureSnap false;
}}

addLayersControls
{{
    relativeSizes           true;
    layers {{ }}
    expansionRatio          1.2;
    finalLayerThickness     0.5;
    minThickness            0.1;
    nGrow                   0;
    featureAngle            60;
    nRelaxIter              5;
    nSmoothSurfaceNormals   1;
    nSmoothNormals          3;
    nSmoothThickness       10;
    maxFaceThicknessRatio   0.5;
    maxThicknessToMedialRatio  0.3;
    minMedialAxisAngle     90;
    nBufferCellsNoExtrude   0;
    nLayerIter             50;
}}

meshQualityControls
{{
    #include "meshQualityDict"
    nSmoothScale    4;
    errorReduction  0.75;
}}

writeFlags ( scalarLevels );

debug 0;

// ************************************************************************* //
"""


def sfe_dict(stl):
    return FOAM_HDR.format(obj="surfaceFeatureExtractDict") + f"""
{stl}
{{
    extractionMethod    extractFromSurface;
    extractFromSurfaceCoeffs {{ includedAngle 150; }}
    subsetFeatures {{ nonManifoldEdges yes; openEdges yes; }}
    writeObj            no;
}}

// ************************************************************************* //
"""


JOB = """#!/bin/bash
#SBATCH --account=def-statho
#SBATCH --job-name=mesh_{case}
#SBATCH --nodes=1
#SBATCH --ntasks-per-node={np}
#SBATCH --mem=120G
#SBATCH --time=1:00:00
#SBATCH --output={casedir}/slurm_mesh_{case}_%j.log
# TPU 1:1:2 high-rise {a:g} deg on the it8 D23 background. Generated by gen_mesh112.py.
set -e
export UCX_VFS_ENABLE=n   # UCX monitoring thread segfaulted in getenv at MPI start (job 29974812)
module load StdEnv/2023 openfoam/v2312
cd {casedir}
blockMesh > log.blockMesh 2>&1
surfaceFeatureExtract > log.surfaceFeatureExtract 2>&1
decomposePar -force > log.decomposePar 2>&1
{snaprun}
{fit}checkMesh -constant > log.checkMesh 2>&1 || echo "checkMesh reported failed checks"
for s in nonOrthoFaces skewFaces; do
  [ -f constant/polyMesh/sets/$s ] && foamToVTK -constant -legacy -ascii -no-internal -no-boundary -faceSet $s > log.foamToVTK_$s 2>&1 || true
done
module load python/3.11 scipy-stack
python {here}/check_upstream.py {casedir} {ref} {xkeep} > log.check_upstream 2>&1
"""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--angle", type=float, required=True)
    p.add_argument("--xc", type=float, default=1.05)
    p.add_argument("--yc", type=float, default=0.0)
    p.add_argument("--B", type=float, default=0.1)
    p.add_argument("--D", type=float, default=0.1)
    p.add_argument("--H", type=float, default=0.2)
    p.add_argument("--x_keep", type=float, default=0.851, help="mesh for x < x_keep must equal it8")
    p.add_argument("--zbase", type=float, default=-0.01, help="building base z (< 0: below floor)")
    p.add_argument("--nprocs", type=int, default=32)
    p.add_argument("--ref", default="/home/potsis/links/projects/def-statho/potsis/MeshBirthNewEmpty_Uniform/D23mm",
                   help="it8 empty-domain mesh case, for the upstream check")
    p.add_argument("--outdir", default=os.path.join(HERE, "cases"))
    p.add_argument("--dry", action="store_true")
    p.add_argument("--recipe", choices=("full", "cle"), default="cle",
                   help="full: 9.1 M cells at 0 deg (level 4); cle: about 3 M cells (level 3)")
    p.add_argument("--fit", action="store_true",
                   help="0 deg only: castellated mesh moved onto the walls by fit_box.py, no snapping")
    p.add_argument("--freeze", action="store_true",
                   help="snap, then undo the snap displacement for x <= x_keep (freeze_upstream.py)")
    p.add_argument("--shell", type=float, default=SHELL_CLE, help="cle: thickness of the level 3 shell [m]")
    a = p.parse_args()
    if a.fit and a.angle:
        p.error("--fit needs --angle 0")
    if a.fit and a.freeze:
        p.error("--fit and --freeze exclude each other")
    if a.recipe == "cle":
        global ZONES, SURF_LEVEL, SHELL
        ZONES, SURF_LEVEL, SHELL = ZONES_CLE, 3, a.shell

    bg = SimpleNamespace(**BG_ARGS)
    xs, ys, zs, info = gbm.build(bg)
    boxes = zone_boxes(a.angle, a.xc, a.yc, a.x_keep, info["xf"], a.B, a.D)
    case = f"TPU112_D23_{a.angle:g}deg"
    casedir = os.path.join(os.path.abspath(a.outdir), case)

    # checks
    ok = True
    if abs(a.x_keep / bg.delta - round(a.x_keep / bg.delta)) > 1e-9:
        print(f"WARNING x_keep {a.x_keep} is not on a background cell face"); ok = False
    v = building_vertices(a.angle, a.xc, a.yc, a.B, a.D, a.H, a.zbase)
    bx0 = min(q[0] for q in v)
    print(f"{case}: building centre ({a.xc}, {a.yc}), front x = {bx0:.4f} m, "
          f"background {info['D']*1000:.0f} mm, surface {info['D']/2**SURF_LEVEL*1000:.4f} mm")
    for b in boxes:
        print(f"  {b['name']} L{b['level']}: x [{b['min'][0]:.4f}, {b['max'][0]:.4f}]  "
              f"y [{b['min'][1]:.4f}, {b['max'][1]:.4f}]  z [{b['min'][2]}, {b['max'][2]}]"
              + (f"   clipped: {'; '.join(b['clip'])}" if b["clip"] else ""))
    if a.dry:
        return 0 if ok else 1

    sysd = os.path.join(casedir, "system")
    tsd = os.path.join(casedir, "constant", "triSurface")
    os.makedirs(sysd, exist_ok=True)
    os.makedirs(tsd, exist_ok=True)
    gbm.write_dict(xs, ys, zs, info, os.path.join(sysd, "blockMeshDict"), bg)
    stl = f"building_{a.angle:g}deg.stl"
    write_stl(os.path.join(tsd, stl), f"building_{a.angle:g}deg", v)
    loc = (0.3110, 0.0117, 0.8110)
    with open(os.path.join(sysd, "snappyHexMeshDict"), "w") as f:
        f.write(snappy_dict(stl, stl.replace(".stl", ".eMesh"), boxes, loc, info, a.angle, a))
    with open(os.path.join(sysd, "surfaceFeatureExtractDict"), "w") as f:
        f.write(sfe_dict(stl))
    for fn in ("controlDict", "fvSchemes", "fvSolution", "meshQualityDict", "decomposeParDict"):
        shutil.copy(os.path.join(HERE, "templates", fn), os.path.join(sysd, fn))
    dp = os.path.join(sysd, "decomposeParDict")
    txt = open(dp).read()
    import re
    txt = re.sub(r"numberOfSubdomains\s+\d+;", f"numberOfSubdomains  {a.nprocs};", txt)
    open(dp, "w").write(txt)
    open(os.path.join(casedir, "case.foam"), "w").close()
    if a.freeze:   # keep castellated (time 1) and snapped (time 2); ramp ends halfway to the building front
        xr = a.x_keep + 0.5 * (bx0 - a.x_keep)
        snaprun = (f"mpirun -np {a.nprocs} snappyHexMesh -parallel > log.snappyHexMesh 2>&1\n"
                   f"reconstructParMesh -time 1:2 > log.reconstructParMesh 2>&1\n"
                   f"rm -rf processor*\n"
                   f"module load python/3.11 scipy-stack\n"
                   f"python {HERE}/freeze_upstream.py {casedir} {a.x_keep} {xr:.4f} > log.freeze_upstream 2>&1\n"
                   f"mv 1 castellated_time1; mv 2 snapped_time2")
    else:
        snaprun = (f"mpirun -np {a.nprocs} snappyHexMesh -overwrite -parallel > log.snappyHexMesh 2>&1\n"
                   f"reconstructParMesh -constant > log.reconstructParMesh 2>&1\n"
                   f"rm -rf processor*")
    with open(os.path.join(casedir, "mesh_job.sh"), "w") as f:
        f.write(JOB.format(case=case, np=a.nprocs, casedir=casedir, a=a.angle, here=HERE,
                           ref=a.ref, xkeep=a.x_keep,
                           fit=(f"module load python/3.11 scipy-stack\npython {HERE}/fit_box.py {casedir} {a.x_keep} "
                                f"{a.xc} {a.yc} {a.B} {a.D} {a.H} > log.fit_box 2>&1\n" if a.fit else ""),
                           snaprun=snaprun))
    print(f"  written {casedir}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
