#!/usr/bin/env python3
"""fit_box.py -- put a castellated (not snapped) 0 deg mesh exactly on the building walls.

usage: python fit_box.py <case> <x_keep> [xc yc B D H]

The castellated walls lie on grid planes up to half a cell off the true walls. The point displacement
is a smooth function of the coordinates (piecewise linear in the direction of the shift), and it is
zero for x <= x_keep, so the mesh there stays the it8 mesh exactly. Overwrites constant/polyMesh/points
(binary mesh); the castellated points are kept as points_castellated outside polyMesh.
"""
import re
import shutil
import sys

import numpy as np

case, xk = sys.argv[1], float(sys.argv[2])
xc, yc, B, D, H = (float(v) for v in sys.argv[3:8]) if len(sys.argv) > 7 else (1.05, 0.0, 0.1, 0.1, 0.2)
pm = f"{case}/constant/polyMesh"


def lists(raw, dtypes):
    """binary OpenFOAM lists after the header: [(array, start byte, end byte)]"""
    pos = raw.index(b"// * * *", raw.index(b"FoamFile"))
    out = []
    for dt, width in dtypes:
        m = re.compile(rb"\n(\d+)\s*\(").search(raw, pos)
        n = int(m[1]) * width
        s, e = m.end(), m.end() + n * np.dtype(dt).itemsize
        out.append((np.frombuffer(raw[s:e], dtype=dt), s, e))
        pos = e
    return out


raw = open(f"{pm}/points", "rb").read()
assert b"binary" in raw[:900] and b"scalar=64" in raw[:900]
(flat, s, e), = lists(raw, [("<f8", 3)])
P = flat.reshape(-1, 3).copy()
off, lab = (a for a, _, _ in lists(open(f"{pm}/faces", "rb").read(), [("<i4", 1), ("<i4", 1)]))
b = open(f"{pm}/boundary").read()
nf, sf = map(int, re.search(r"building\s*\{.*?nFaces\s+(\d+);\s*startFace\s+(\d+);", b, re.S).groups())
wall = np.unique(lab[off[sf]:off[sf + nf]])
lo, hi = P[wall].min(0), P[wall].max(0)
print("castellated walls: min", lo.round(6), "max", hi.round(6))
tol = 1e-7
x, y, z = P.T.copy()
w = np.clip((x - xk) / (lo[0] - xk), 0, 1)                      # 0 upstream of x_keep, 1 from the front wall on
x1, y0, y1 = xc + D / 2, yc - B / 2, yc + B / 2
dx = np.interp(x, [xk, lo[0], hi[0], hi[0] + 0.1], [0, xc - D / 2 - lo[0], x1 - hi[0], 0])
dy = np.interp(y, [lo[1] - 0.1, lo[1], hi[1], hi[1] + 0.1], [0, y0 - lo[1], y1 - hi[1], 0])
dz = np.interp(z, [hi[2] - 0.1, hi[2], hi[2] + 0.1], [0, H - hi[2], 0])
Q = np.stack([x + dx, y + w * dy, z + w * dz], 1)
q = Q[wall]
on = ((abs(q[:, 0] - (xc - D / 2)) < tol) | (abs(q[:, 0] - x1) < tol) | (abs(q[:, 1] - y0) < tol)
      | (abs(q[:, 1] - y1) < tol) | (abs(q[:, 2] - H) < tol))
print(f"max shift {np.abs(Q - P).max()*1e3:.3f} mm; building points on the true walls: {on.sum()} of {len(on)}")
print("building extents now", q.min(0).round(7), q.max(0).round(7))
assert on.all(), "castellated building is not a clean box"
assert (Q[x <= xk] == P[x <= xk]).all()
shutil.move(f"{pm}/points", f"{case}/points_castellated")
open(f"{pm}/points", "wb").write(raw[:s] + Q.astype("<f8").tobytes() + raw[e:])
print("points written")
