"""OpenFOAM I/O helpers for LES-DT v2 (no PyFoam dependency)."""
import os
import re
import numpy as np

HEADER = r"""/*--------------------------------*- C++ -*----------------------------------*\
| =========                 |                                                 |
| \\      /  F ield         | OpenFOAM: The Open Source CFD Toolbox           |
|  \\    /   O peration     | Version:  v2012                                 |
|   \\  /    A nd           | LES-DT v2                                       |
|    \\/     M anipulation  |                                                 |
\*---------------------------------------------------------------------------*/
"""


def foam_header(cls, obj, location=None):
    loc = f'    location    "{location}";\n' if location else ""
    return (HEADER + "FoamFile\n{\n    version     2.0;\n    format      ascii;\n"
            f"    class       {cls};\n{loc}    object      {obj};\n}}\n"
            "// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //\n\n")


# --------------------------------------------------------------------------- mesh
def read_boundary(case):
    """Return ordered list of (name, type, nFaces, startFace) from polyMesh/boundary."""
    txt = open(os.path.join(case, "constant/polyMesh/boundary")).read()
    txt = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
    txt = re.sub(r"//.*", "", txt)
    body = txt[txt.find("FoamFile"):]
    body = body[body.find("}") + 1:]
    out = []
    for m in re.finditer(r"(\w+)\s*\{([^{}]*)\}", body):
        name, blk = m.group(1), m.group(2)
        t = re.search(r"\btype\s+(\w+)\s*;", blk)
        nf = re.search(r"\bnFaces\s+(\d+)\s*;", blk)
        sf = re.search(r"\bstartFace\s+(\d+)\s*;", blk)
        if t:
            out.append((name, t.group(1), int(nf.group(1)) if nf else 0,
                        int(sf.group(1)) if sf else 0))
    return out


def read_points(case):
    """Read polyMesh/points (ascii or binary) -> (N,3) array."""
    raw = open(os.path.join(case, "constant/polyMesh/points"), "rb").read()
    hdr_end = raw.find(b"}", raw.find(b"FoamFile")) + 1
    binary = b"binary" in raw[:hdr_end]
    m = re.search(rb"\n\s*(\d+)\s*\n\s*\(", raw[hdr_end:])
    n = int(m.group(1))
    s = hdr_end + m.end()
    if binary:
        return np.frombuffer(raw[s:s + 24 * n], dtype="<f8").reshape(-1, 3).copy()
    txt = raw[s:].decode().replace("(", " ").replace(")", " ").split()
    return np.array(txt[:3 * n], float).reshape(-1, 3)


def inlet_plane_levels(case, x_inlet=0.0, tol=1e-7):
    """Unique y and z node levels on the inlet plane x = x_inlet.

    Works for structured (blockMesh / snappy background) inlet planes.
    Returns (y_nodes, z_nodes, y_centres, z_centres).
    """
    p = read_points(case)
    q = p[np.abs(p[:, 0] - x_inlet) < 1e-6]
    yn = np.unique(np.round(q[:, 1], 9))
    zn = np.unique(np.round(q[:, 2], 9))
    return yn, zn, 0.5 * (yn[1:] + yn[:-1]), 0.5 * (zn[1:] + zn[:-1])


# --------------------------------------------------------------------------- probes
def read_probes(path):
    """Read an OpenFOAM probes vector file (one or several restart dirs).

    path: .../postProcessing/<name>  (all time sub-dirs are concatenated)
          or a single .../<name>/<t>/U file.
    Returns t (nt,), locs (np,3), U (nt,np,3)
    """
    if os.path.isdir(path):
        subs = sorted((d for d in os.listdir(path) if _isnum(d)), key=float)
        files = [os.path.join(path, d, "U") for d in subs]
    else:
        files = [path]
    T, D, locs = [], [], None
    for f in files:
        t, l, d = _read_probe_file(f)
        if locs is None:
            locs = l
        T.append(t)
        D.append(d)
    # restart overlaps: a later restart dir supersedes the earlier data from its first time on
    for k in range(len(T) - 1):
        if len(T[k + 1]):
            keep = T[k] < T[k + 1][0] - 1e-9
            T[k], D[k] = T[k][keep], D[k][keep]
    t = np.concatenate(T)
    U = np.concatenate(D, axis=0)
    o = np.argsort(t, kind="stable")
    return t[o], locs, U[o]


def _isnum(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def _read_probe_file(fname):
    locs, rows = [], []
    with open(fname) as f:
        for line in f:
            if line.startswith("#"):
                m = re.match(r"#\s*Probe\s+\d+\s*\(([^)]*)\)", line)
                if m:
                    locs.append([float(v) for v in m.group(1).split()])
                continue
            if line.strip():
                rows.append(line)
    npb = len(locs)
    arr = np.array(" ".join(rows).replace("(", " ").replace(")", " ").split(), float)
    arr = arr.reshape(len(rows), 1 + 3 * npb)
    return arr[:, 0], np.array(locs), arr[:, 1:].reshape(len(rows), npb, 3)
