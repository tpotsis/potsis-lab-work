"""Check whether the archived boundaryData of LESDT_Suburban_400 is the inflow of an archived run.

Compares the inlet face values written by the run at its last time step with the boundaryData
interpolated (linear in time, linear in space on the inlet plane, nearest outside the hull).
Usage: python check_inflow_match.py <run folder> <time folder> <points file>
Light: reads only the inlet patch of faces/points/U (about 1 min, 1 core).
"""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import LinearNDInterpolator, NearestNDInterpolator

BD = Path("/project/6076309/potsis/Migrate/2025/LESDT_Suburban_400/constant/boundaryData")


def foam_list_start(path):
    """Line index (0-based) of the first entry after 'N\\n(' in an ascii OpenFOAM list file."""
    with open(path) as f:
        prev = None
        for i, line in enumerate(f):
            if line.strip() == "(" and prev is not None and prev.strip().isdigit():
                return i + 1, int(prev)
            prev = line
    raise RuntimeError(path)


def read_lines(path, start, n):
    out = []
    with open(path) as f:
        for i, line in enumerate(f):
            if i >= start + n:
                break
            if i >= start:
                out.append(line)
    return out


def parse_vec(lines):
    return np.array([[float(v) for v in l.strip().strip("()").split()] for l in lines])


def read_bd_vectors(path):
    txt = Path(path).read_text()
    vals = re.findall(r"\(\s*([-\d.eE+]+)\s+([-\d.eE+]+)\s+([-\d.eE+]+)\s*\)", txt)
    return np.array(vals, dtype=float)


def main():
    run, tdir, pts_name = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    poly = run / "constant/polyMesh"
    btxt = (poly / "boundary").read_text()
    m = re.search(r"\binlet\s*\{[^}]*nFaces\s+(\d+);\s*startFace\s+(\d+);", btxt)
    nf, sf = int(m.group(1)), int(m.group(2))

    f0, _ = foam_list_start(poly / "faces")
    faces = [list(map(int, l.split("(")[1].split(")")[0].split())) for l in read_lines(poly / "faces", f0 + sf, nf)]
    need = sorted({p for f in faces for p in f})
    p0, _ = foam_list_start(poly / "points")
    idx = {}
    with open(poly / "points") as fh:
        want = set(need)
        for i, line in enumerate(fh):
            j = i - p0
            if j in want:
                idx[j] = [float(v) for v in line.strip().strip("()").split()]
                if len(idx) == len(want):
                    break
    centres = np.array([np.mean([idx[p] for p in f], axis=0) for f in faces])

    # run inlet values at the last time
    ufile = run / tdir / "U"
    with open(ufile) as fh:
        lines = fh.readlines()
    k = next(i for i, l in enumerate(lines) if l.strip() == "inlet" and "{" in lines[i + 1])
    k = next(i for i in range(k, k + 20) if lines[i].strip() == str(nf))
    urun = parse_vec(lines[k + 2 : k + 2 + nf])
    del lines

    # boundaryData at the two times around tdir
    t = float(tdir)
    times = sorted((float(d.name), d.name) for d in (BD / "inlet").iterdir() if d.name[0].isdigit())
    tv = np.array([x[0] for x in times])
    i1 = np.searchsorted(tv, t)
    i0 = i1 - 1
    w = (t - tv[i0]) / (tv[i1] - tv[i0]) if i1 < len(tv) else 0.0
    i1 = min(i1, len(tv) - 1)
    u0 = read_bd_vectors(BD / "inlet" / times[i0][1] / "U")
    u1 = read_bd_vectors(BD / "inlet" / times[i1][1] / "U")
    ubd = (1 - w) * u0 + w * u1
    bpts = read_bd_vectors(BD / pts_name)
    yz = bpts[:, 1:3]
    lin = LinearNDInterpolator(yz, ubd)
    near = NearestNDInterpolator(yz, ubd)
    up = lin(centres[:, 1:3])
    bad = np.isnan(up[:, 0])
    up[bad] = near(centres[bad, 1:3])

    print(f"run {run.name}, time {tdir}, inlet faces {nf}, centres y {centres[:,1].min():.3f}-{centres[:,1].max():.3f} z {centres[:,2].min():.4f}-{centres[:,2].max():.3f}")
    print(f"boundaryData times {times[i0][1]} / {times[i1][1]} (w {w:.3f}), points {pts_name} ({len(bpts)}), outside hull {bad.sum()}")
    inside = ~bad
    for lab, mask in (("inside hull", inside), ("all faces", np.ones(nf, bool))):
        d = up[mask] - urun[mask]
        print(f"{lab}: |dU| mean {np.abs(d).mean(axis=0)}, max {np.abs(d).max(axis=0)}; run U mean {urun[mask].mean(axis=0)}, rms of run Ux {urun[mask,0].std():.3f}")
    dm = np.linalg.norm(up[inside] - urun[inside], axis=1)
    print(f"inside hull |dU| percentiles 50/90/99: {np.percentile(dm,[50,90,99]).round(4)}; faces with |dU| < 0.01 m/s: {(dm<0.01).mean()*100:.1f} %")
    # null test: boundaryData at a different, far time
    far = read_bd_vectors(BD / "inlet" / times[len(times) // 2][1] / "U")
    upf = LinearNDInterpolator(yz, far)(centres[inside][:, 1:3])
    print(f"null test, boundaryData at t = {times[len(times)//2][1]}: |dU| mean {np.abs(upf - urun[inside]).mean(axis=0)}")


if __name__ == "__main__":
    main()
