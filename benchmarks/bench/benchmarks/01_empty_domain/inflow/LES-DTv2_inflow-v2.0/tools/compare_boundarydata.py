"""Compare two boundaryData/<patch> folders (e.g. a regenerated inflow vs the archived one).

python compare_boundarydata.py <new_inlet_dir> <ref_inlet_dir> [--every 600]

Checks: points identical, same set of time-dir names, and U values on every
`every`-th time dir (plus first and last 5). Prints max |diff| and the share of
exactly matching values. Pass: same times, max |diff| <= 1e-4 (last written digit).
"""
import argparse
import os
import sys

import numpy as np


def times(d):
    out = []
    for n in os.listdir(d):
        try:
            float(n)
            out.append(n)
        except ValueError:
            pass
    return sorted(out, key=float)


def readU(path):
    with open(path) as f:
        rows = [ln.strip()[1:-1] for ln in f if ln.startswith("(") and len(ln.strip()) > 2]
    return np.array([[float(x) for x in r.split()] for r in rows])


ap = argparse.ArgumentParser()
ap.add_argument("new")
ap.add_argument("ref")
ap.add_argument("--every", type=int, default=600)
a = ap.parse_args()

ok = True
pn, pr = open(os.path.join(a.new, "points")).read(), open(os.path.join(a.ref, "points")).read()
print("points identical:", pn == pr)
ok &= pn == pr
tn, tr = times(a.new), times(a.ref)
print(f"time dirs: new {len(tn)}, ref {len(tr)}, same names: {tn == tr}")
ok &= tn == tr
idx = sorted(set(list(range(0, len(tr), a.every)) + list(range(5)) + list(range(len(tr) - 5, len(tr)))))
dmax, nexact, ntot = 0.0, 0, 0
for i in idx:
    un = readU(os.path.join(a.new, tr[i], "U"))
    ur = readU(os.path.join(a.ref, tr[i], "U"))
    d = np.abs(un - ur)
    dmax = max(dmax, d.max())
    nexact += int((d == 0).sum())
    ntot += d.size
print(f"compared {len(idx)} time dirs: max |dU| = {dmax:.2e} m/s, exact matches {100 * nexact / ntot:.3f} %")
ok &= dmax <= 1e-4 + 1e-12
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
