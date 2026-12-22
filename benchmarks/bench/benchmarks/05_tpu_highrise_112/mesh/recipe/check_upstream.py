#!/usr/bin/env python3
"""Check that a building mesh equals the it8 empty-domain mesh upstream of x_keep.

usage: python check_upstream.py <case> <reference_case> <x_keep> [tol_m]

PASS when
  1. every it8 point with x < x_keep - 1e-6 has a case point within tol (default 5e-5 m,
     0.2 % of the 23 mm background cell), and
  2. every case point with x < x_keep - tol is within tol of an it8 point
     (no extra points upstream; the hanging nodes of refined faces on the plane x = x_keep
     may sit up to tol upstream of it after snapping).

snappyHexMesh's snap phase (nSolveIter 100) smooths the displacement many cells upstream, so
the it8 points move by a few micrometres (2026-12-21: 22 um at 0 deg, 2.7 um at 45 deg,
<= 0.04 % of the local z spacing). Version 1 of this check rounded to 1e-9 m and failed on
this (and on round-off); this version reports the displacement and applies a tolerance.
"""
import re
import sys

import numpy as np
from scipy.spatial import cKDTree


def read_points(case):
    raw = open(f"{case}/constant/polyMesh/points", "rb").read()
    hdr_end = raw.find(b"// * * *", raw.find(b"FoamFile"))
    m = re.search(rb"\n(\d+)\n\(", raw[hdr_end:])
    n = int(m.group(1))
    s = hdr_end + m.end()
    if b"binary" in raw[:hdr_end]:
        return np.frombuffer(raw[s:s + 24 * n], dtype="<f8").reshape(-1, 3)
    txt = raw[s:].decode().replace("(", " ").replace(")", " ").split()
    return np.array(txt[:3 * n], float).reshape(-1, 3)


def main():
    case, ref, xk = sys.argv[1], sys.argv[2], float(sys.argv[3])
    tol = float(sys.argv[4]) if len(sys.argv) > 4 else 5e-5
    p, q = read_points(case), read_points(ref)
    b = q[q[:, 0] < xk - 1e-6]
    a = p[p[:, 0] < xk + 1e-6]
    d_ref, i_ref = cKDTree(a).query(b)
    disp = a[i_ref] - b
    a_up = p[p[:, 0] < xk - tol]
    d_case, _ = cKDTree(b).query(a_up)
    n_missing = int((d_ref > tol).sum())
    n_extra = int((d_case > tol).sum())
    print(f"case {case}: {len(p):,} points, {len(a_up):,} with x < {xk} - tol")
    print(f"ref  {ref}: {len(q):,} points, {len(b):,} with x < {xk}")
    print(f"tolerance {tol:.1e} m")
    print(f"it8 points moved: max {d_ref.max()*1e6:.2f} um "
          f"(|dx| {np.abs(disp[:,0]).max()*1e6:.2f}, |dy| {np.abs(disp[:,1]).max()*1e6:.2f}, "
          f"|dz| {np.abs(disp[:,2]).max()*1e6:.2f} um); {int((d_ref > 1e-6).sum()):,} moved > 1 um")
    if (d_ref > 1e-6).any():
        mv = b[d_ref > 1e-6]
        print(f"moved region: x [{mv[:,0].min():.3f}, {mv[:,0].max():.3f}] "
              f"y [{mv[:,1].min():.3f}, {mv[:,1].max():.3f}] z [{mv[:,2].min():.4f}, {mv[:,2].max():.4f}] m")
    print(f"it8 points without a case point within tol: {n_missing}")
    print(f"case points upstream without an it8 point within tol: {n_extra}")
    ok = n_missing == 0 and n_extra == 0
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
