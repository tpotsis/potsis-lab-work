#!/usr/bin/env python3
"""
dt2_setup_case.py  --  prepare an LES-DT v2 empty-domain (or building) case.

    python dt2_setup_case.py --case /scratch/LES-DT1 --mesh <meshCase> --name runA \
        [--endTime 12] [--maxDeltaT 1e-4] [--nprocs 192] [--hours 14] \
        [--init inflow_report_<name>/inflow_stats_<name>.csv] \
        [--inflow-config configs/<inflow>/<inflow>.json] [--account def-xxx] [--mail-user you@x]

With --inflow-config the job script generates the inflow at run time into node-local
$SLURM_TMPDIR and links constant/boundaryData to it (one node only).

Nothing is deleted. Whatever is replaced is renamed first:
    constant/polyMesh  -> constant/polyMesh_before_v2_<nCells>
    0                  -> 0_before_v2
    system/controlDict -> system/controlDict.before_v2   (same for decomposeParDict)
The 0 files are written from the patch names and types of the mesh boundary file.
"""
import argparse
import os
import re
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2.foamio import foam_header, read_boundary, read_points   # noqa: E402

HEIGHTS = [0.003, 0.005, 0.008, 0.01, 0.012, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06,
           0.07, 0.08, 0.1, 0.13, 0.16, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45]
# Domain y in [-2.05, 2.05] (4.1 m, MontrealE); centreline y = 0.
# Incident probes: the user's file templates/system/probesIncident (x = 1.0, y = 0, 22 heights,
# 1000 Hz) is copied verbatim as system/probesIncident. Extra sets for the inflow -> incident study:
PROBE_SETS = {                      # name : list of (x, y) stations
    "probesV2Lateral": [(1.0, -1.0), (1.0, 1.0)],     # domain y in [-2.05, 2.05], centre y = 0
    "probesV2Fetch": [(0.05, 0.0), (0.25, 0.0), (0.5, 0.0), (0.75, 0.0), (1.2, 0.0),
                      (1.5, 0.0), (2.1, 0.0), (3.0, 0.0)],
}


def free_name(path):
    if not os.path.exists(path):
        return path
    k = 2
    while os.path.exists(f"{path}_{k}"):
        k += 1
    return f"{path}_{k}"


def ncells_of(mesh_dir):
    with open(os.path.join(mesh_dir, "owner"), "rb") as f:
        head = f.read(2000).decode(errors="ignore")
    m = re.search(r"nCells:\s*(\d+)", head)
    return int(m.group(1)) if m else -1


# --------------------------------------------------------------------------- 0 files
def bc_U(name, typ):
    n = name.lower()
    if typ in ("symmetry", "symmetryPlane", "empty", "cyclic", "wedge"):
        return f"type {typ};"
    if "inlet" in n:
        return ("type            timeVaryingMappedFixedValue;\n        offset          (0 0 0);\n"
                "        setAverage      off;\n        mapMethod       planarInterpolation;")
    if "outlet" in n:
        return "type            inletOutlet;\n        inletValue      uniform (0 0 0);\n        value           uniform (0 0 0);"
    if typ == "wall":
        return "type            noSlip;"
    raise SystemExit(f"do not know the U condition for patch {name} ({typ})")


def bc_p(name, typ):
    if typ in ("symmetry", "symmetryPlane", "empty", "cyclic", "wedge"):
        return f"type {typ};"
    if "outlet" in name.lower():
        return "type            fixedValue;\n        value           uniform 0;"
    return "type            zeroGradient;"


def bc_nut(name, typ):
    if typ in ("symmetry", "symmetryPlane", "empty", "cyclic", "wedge"):
        return f"type {typ};"
    return "type            calculated;\n        value           uniform 0;"


def write_field(path, cls, obj, dims, internal, patches, bcfun):
    with open(path, "w") as f:
        f.write(foam_header(cls, obj, "0"))
        f.write(f"dimensions      {dims};\n\ninternalField   {internal};\n\nboundaryField\n{{\n")
        for name, typ, _, _ in patches:
            f.write(f"    {name}\n    {{\n        {bcfun(name, typ)}\n    }}\n")
        f.write("}\n\n// ************************************************************************* //\n")


def internal_U(case, init_csv, mesh_src):
    """Nonuniform U(z) initial field for a single-block blockMesh, else uniform 0."""
    bmd = os.path.join(mesh_src, "system/blockMeshDict")
    if not init_csv or not os.path.isfile(bmd) or open(bmd).read().count("hex (") != 1:
        return "uniform (0 0 0)", "uniform (0 0 0)"
    p = read_points(case)
    X, Y, Z = (np.unique(np.round(p[:, k], 9)) for k in range(3))
    nx, ny, nz = len(X) - 1, len(Y) - 1, len(Z) - 1
    nc = ncells_of(os.path.join(case, "constant/polyMesh"))
    if nx * ny * nz != nc:
        return "uniform (0 0 0)", "uniform (0 0 0)"
    a = np.loadtxt(init_csv, delimiter=",", skiprows=1)      # inflow_stats_<name>.csv: z_mm, U_in, ...
    zc = 0.5 * (Z[1:] + Z[:-1])
    Uz = np.interp(zc, a[:, 0] / 1000.0, a[:, 1])
    col = np.repeat(Uz, nx * ny)                 # blockMesh order: i fastest, then j, then k
    body = "\n".join(f"({u:.4f} 0 0)" for u in col)
    return f"nonuniform List<vector>\n{nc}\n(\n{body}\n)\n", f"profile from {init_csv}"


# --------------------------------------------------------------------------- system files
def probes_file(name, stations):
    pts = "\n".join(f"    ({x:g} {y:g} {z:g})" for x, y in stations for z in HEIGHTS)
    return (foam_header("dictionary", name, "system")
            + "type            probes;\nlibs            (sampling);\nwriteControl    runTime;\n"
              "writeInterval   0.001;\nfields          (U);\n\nprobeLocations\n(\n"
            + pts + "\n);\n\n// ************************************************************************* //\n")


def control_dict(a):
    inc = "\n".join(f"#includeFunc   {n}" for n in ["probesIncident", *PROBE_SETS])
    return foam_header("dictionary", "controlDict", "system") + f"""application     pimpleFoam;
startFrom       latestTime;
startTime       0;
stopAt          endTime;
endTime         {a.endTime};
deltaT          {a.maxDeltaT};
writeControl    runTime;
writeInterval   {a.writeInterval};
purgeWrite      0;
writeFormat     ascii;
writePrecision  8;
writeCompression off;
timeFormat      general;
timePrecision   15;
runTimeModifiable yes;
adjustTimeStep  yes;
maxCo           {a.maxCo};
maxDeltaT       {a.maxDeltaT};

// LES-DT v2: maxDeltaT = 1/(2 f_in): two solver steps per quasi-steady inflow value.

functions
{{
{inc}

    fieldAverage
    {{
        type            fieldAverage;
        libs            (fieldFunctionObjects);
        fields          ( U {{ mean yes; prime2Mean yes; base time; }} );
        timeStart       {a.avgStart};
        timeEnd         {a.endTime};
        executeControl  timeStep;
        executeInterval 5;
        writeControl    writeTime;
    }}

    yplus
    {{
        type            yPlus;
        libs            (fieldFunctionObjects);
        writeControl    writeTime;
        log             false;
    }}
}}

// ************************************************************************* //
"""


REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def inflow_block(a):
    """Job lines that generate the inflow into node-local $SLURM_TMPDIR and link it as
    constant/boundaryData: the ~120k time dirs never touch /scratch (inode quota). The
    generation is deterministic (seed in the config), so a restart regenerates the same inflow."""
    if not a.inflow_config:
        return "# inflow: constant/boundaryData must already be in the case\n"
    cfg = os.path.abspath(a.inflow_config)
    return f"""# ---- inflow, generated in node-local $SLURM_TMPDIR (single node: all ranks see it)
module load python/3.13 scipy-stack
BD=$SLURM_TMPDIR/boundaryData
python {REPO}/scripts/dt2_inflow.py {cfg} --case {os.path.abspath(a.case)} --write --bd-dir $BD \\
    > log.dt2_inflow_{a.name}_${{SLURM_JOB_ID}} 2>&1
if [ -e constant/boundaryData ] && [ ! -L constant/boundaryData ]; then
    echo "constant/boundaryData is a real folder: archive (rename) it first"; exit 1
fi
ln -sfn $BD constant/boundaryData
NBD=$(ls $BD/{a.patch} | wc -l)
echo "inflow: $NBD entries in $BD/{a.patch}"
[ "$NBD" -gt 2 ] || {{ echo "inflow generation failed, see log.dt2_inflow_{a.name}_${{SLURM_JOB_ID}}"; exit 1; }}
module purge
"""


def job_script(a):
    mail = (f"#SBATCH --mail-type=END,FAIL\n#SBATCH --mail-user={a.mail_user}\n" if a.mail_user else "")
    nodes_ok = a.nodes == 1 or not a.inflow_config
    if not nodes_ok:
        sys.exit("--inflow-config writes the inflow to node-local disk: use --nodes 1")
    return f"""#!/bin/bash
#SBATCH --account={a.account}
#SBATCH --job-name={a.name}
{mail}#SBATCH --nodes={a.nodes}
#SBATCH --ntasks-per-node={a.nprocs // a.nodes}
#SBATCH --mem=0
#SBATCH --time={a.hours}:00:00
#SBATCH --output=parallel_{a.name}_%j.log
set -e
cd {os.path.abspath(a.case)}
{inflow_block(a)}
module load StdEnv/2020 gcc/9.3.0 openmpi/4.0.3
module load openfoam/v2012
# decompose only once; a restart (startFrom latestTime) reuses the processor dirs
if [ ! -d processor0 ]; then
    decomposePar > log.decomposePar_{a.name} 2>&1
fi
mpirun -np {a.nprocs} pimpleFoam -parallel > log.pimpleFoam_{a.name}_${{SLURM_JOB_ID}} 2>&1
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--mesh", required=True, help="case dir holding constant/polyMesh")
    ap.add_argument("--name", required=True)
    ap.add_argument("--endTime", type=float, default=12.0)
    ap.add_argument("--maxDeltaT", type=float, default=1e-4)
    ap.add_argument("--maxCo", type=float, default=0.8)
    ap.add_argument("--avgStart", type=float, default=2.0)
    ap.add_argument("--writeInterval", type=float, default=2.0)
    ap.add_argument("--nprocs", type=int, default=192)
    ap.add_argument("--nodes", type=int, default=1)
    ap.add_argument("--hours", type=int, default=14)
    ap.add_argument("--init", default=None, help="inflow_stats_<name>.csv for the initial U(z)")
    ap.add_argument("--incident-probes", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "../templates/system/probesIncident"), help="probes file copied as system/probesIncident")
    ap.add_argument("--inflow-config", default=None,
                    help="run config (configs/...json): the job generates the inflow into $SLURM_TMPDIR "
                         "and links constant/boundaryData to it")
    ap.add_argument("--patch", default="inlet", help="inlet patch name (boundaryData/<patch>)")
    ap.add_argument("--account", default="def-statho")
    ap.add_argument("--mail-user", default=None, help="e-mail for END,FAIL notices (none by default)")
    a = ap.parse_args()
    case = os.path.abspath(a.case)
    log = []

    # ---- mesh
    src = os.path.join(a.mesh, "constant/polyMesh")
    dst = os.path.join(case, "constant/polyMesh")
    nnew = ncells_of(src)
    if os.path.isdir(dst):
        nold = ncells_of(dst)
        same = nold == nnew and open(os.path.join(dst, "boundary")).read() == open(os.path.join(src, "boundary")).read()
        if not same:
            keep = free_name(os.path.join(case, f"constant/polyMesh_before_v2_{nold}cells"))
            os.rename(dst, keep)
            log.append(f"renamed constant/polyMesh -> {os.path.basename(keep)}")
    if not os.path.isdir(dst):
        shutil.copytree(src, dst)
        log.append(f"copied mesh {src} ({nnew} cells)")
    named = os.path.join(case, f"constant/polyMeshV2_{os.path.basename(os.path.normpath(a.mesh))}")
    if not os.path.isdir(named):
        shutil.copytree(src, named)
        log.append(f"named copy {os.path.basename(named)}")

    # ---- 0
    patches = read_boundary(case)
    z0 = os.path.join(case, "0")
    if os.path.isdir(z0) and not os.path.isfile(os.path.join(z0, ".lesdt2")):
        keep = free_name(os.path.join(case, "0_before_v2"))
        os.rename(z0, keep)
        log.append(f"renamed 0 -> {os.path.basename(keep)}")
    os.makedirs(z0, exist_ok=True)
    intU, how = internal_U(case, a.init, a.mesh)
    write_field(os.path.join(z0, "U"), "volVectorField", "U", "[0 1 -1 0 0 0 0]", intU, patches, bc_U)
    write_field(os.path.join(z0, "p"), "volScalarField", "p", "[0 2 -2 0 0 0 0]", "uniform 0", patches, bc_p)
    write_field(os.path.join(z0, "nut"), "volScalarField", "nut", "[0 2 -1 0 0 0 0]", "uniform 0", patches, bc_nut)
    open(os.path.join(z0, ".lesdt2"), "w").write(f"written by dt2_setup_case.py for {a.name}\n")
    log.append(f"0/ written for patches {[p[0] for p in patches]}; internal U: {how}")

    # ---- system
    sysd = os.path.join(case, "system")
    for fn in ("controlDict", "decomposeParDict"):
        f = os.path.join(sysd, fn)
        if os.path.isfile(f) and not os.path.isfile(f + ".before_v2"):
            shutil.copy(f, f + ".before_v2")
            log.append(f"backup system/{fn}.before_v2")
    tpl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../templates")
    for fn in ("fvSchemes", "fvSolution"):
        if not os.path.isfile(os.path.join(sysd, fn)):
            shutil.copy(os.path.join(tpl, "system", fn), sysd)
    for fn in ("turbulenceProperties", "transportProperties"):
        if not os.path.isfile(os.path.join(case, "constant", fn)):
            shutil.copy(os.path.join(tpl, "constant", fn), os.path.join(case, "constant"))
    open(os.path.join(sysd, "controlDict"), "w").write(control_dict(a))
    open(os.path.join(sysd, "decomposeParDict"), "w").write(
        foam_header("dictionary", "decomposeParDict", "system")
        + f"numberOfSubdomains {a.nprocs};\n\nmethod          scotch;\n")
    for n, st in PROBE_SETS.items():
        open(os.path.join(sysd, n), "w").write(probes_file(n, st))
    pin = os.path.join(sysd, "probesIncident")
    src_pi = a.incident_probes
    if os.path.isfile(pin) and open(pin).read() != open(src_pi).read():
        if not os.path.isfile(pin + ".before_v2"):
            shutil.copy(pin, pin + ".before_v2")
            log.append("backup system/probesIncident.before_v2")
    if not os.path.isfile(pin) or open(pin).read() != open(src_pi).read():
        shutil.copy(src_pi, pin)
    for old in ("probesV2Incident", "probesV2Incident12"):      # sets of an earlier draft
        if os.path.isfile(os.path.join(sysd, old)):
            os.remove(os.path.join(sysd, old))
    js = os.path.join(case, f"run_v2_{a.name}.sh")
    open(js, "w").write(job_script(a))
    os.chmod(js, 0o750)
    log.append(f"system/controlDict, decomposeParDict ({a.nprocs}), probes {['probesIncident', *PROBE_SETS]}, {os.path.basename(js)}")
    print("\n".join(log))


if __name__ == "__main__":
    main()
