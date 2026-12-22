#!/usr/bin/env python3
"""Verify a blockMesh case: spacing at inlet / incident and probe-cell mapping."""
import sys, re, numpy as np
case = sys.argv[1]
raw = open(f"{case}/constant/polyMesh/points", "rb").read()
hdr_end = raw.find(b"// * * *", raw.find(b"FoamFile"))
m = re.search(rb"\n(\d+)\n\(", raw[hdr_end:])
n = int(m.group(1)); s = hdr_end + m.end()
fmt_bin = b"binary" in raw[:hdr_end]
if fmt_bin:
    p = np.frombuffer(raw[s:s + 24 * n], dtype="<f8").reshape(-1, 3)
else:
    txt = raw[s:].decode().replace("(", " ").replace(")", " ").split()
    p = np.array(txt[:3 * n], float).reshape(-1, 3)
X = np.unique(np.round(p[:, 0], 7)); Y = np.unique(np.round(p[:, 1], 7)); Z = np.unique(np.round(p[:, 2], 7))
dx, dy, dz = np.diff(X), np.diff(Y), np.diff(Z)
print(f"{case}: points {n:,}  nx={len(X)-1} ny={len(Y)-1} nz={len(Z)-1}")
for xx in (0.0, 0.5, 1.0, 1.2, 2.1, 3.0):
    i = min(np.searchsorted(X, xx, side="right") - 1, len(dx) - 1)
    print(f"  dx at x={xx:4.1f}: {dx[i]*1000:7.3f} mm")
jy = np.searchsorted(Y, 0.0) ; print(f"  dy at y=0: {dy[min(jy,len(dy)-1)]*1000:.3f} mm ; dy at y=1.9: {dy[np.searchsorted(Y,1.9)-1]*1000:.2f} mm")
print(f"  z first cells (mm): {np.round(dz[:6]*1000,3)} ... max ratio between neighbours {np.max(np.maximum(dz[1:]/dz[:-1], dz[:-1]/dz[1:])):.3f}")
print("  probe height -> cell [zlo, zhi] (mm), cell dz")
for zp in [0.003,0.005,0.008,0.01,0.012,0.015,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.1,0.13,0.16,0.2,0.25,0.3,0.35,0.4,0.45]:
    k = np.searchsorted(Z, zp) - 1
    print(f"    z={zp*1000:5.0f}: [{Z[k]*1000:7.2f},{Z[k+1]*1000:7.2f}] dz={dz[k]*1000:6.2f}  cell#{k}")
