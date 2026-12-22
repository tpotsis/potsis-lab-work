#!/usr/bin/env python
"""
plot_mesh_slices.py -- cell edges of an OpenFOAM mesh on descriptive planes (same planes and windows
for every mesh, so two meshes can be compared figure by figure).

    python plot_mesh_slices.py --case <dir with constant/polyMesh> --label <name> --out <dir>

Planes (y = 0.001 and not 0 because y = 0 is a cell face of the D23 background):
  xz at y = 0.001 m : full domain; x 0-3.5 m; inlet to incident x 0.6-1.6 m (z < 0.15 m);
                      building rows x 1.1-3.1 m (z < 0.5 m)
  xy at z = 0.004, 0.02, 0.06, 0.15, 0.31 m : x 0.5-3.5 m, |y| < 1.3 m; z = 0.004 also zoomed
  yz at x = 0.5, 1.0, 2.0 m : full section, and |y| < 0.5 m, z < 0.15 m
"""
import argparse, os, time
import numpy as np
import pyvista as pv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

AX = {"x": 0, "y": 1, "z": 2}


def load(case):
    foam = os.path.join(case, "mesh.foam")
    if not os.path.exists(foam):
        open(foam, "w").close()
    t0 = time.time()
    r = pv.OpenFOAMReader(foam)
    r.case_type = "reconstructed"
    for n in r.patch_array_names:
        if n != "internalMesh":
            r.disable_patch_array(n)
    for n in r.cell_array_names:
        r.disable_cell_array(n)
    for n in r.point_array_names:
        r.disable_point_array(n)
    m = r.read()["internalMesh"]
    print(f"read {m.n_cells:,} cells in {time.time() - t0:.0f} s", flush=True)
    return m


def segments(slc, a1, a2):
    e = slc.extract_all_edges()
    p = np.asarray(e.points)
    ln = np.asarray(e.lines)
    if ln.size and np.all(ln[::3] == 2):
        ij = ln.reshape(-1, 3)[:, 1:]
    else:                                     # general polylines
        ij, i = [], 0
        while i < len(ln):
            n = ln[i]; ij += [(ln[i + 1 + k], ln[i + 2 + k]) for k in range(n - 1)]; i += n + 1
        ij = np.array(ij)
    return np.stack([p[ij[:, 0]][:, [a1, a2]], p[ij[:, 1]][:, [a1, a2]]], axis=1)


def draw(seg, lim, xl, yl, title, out, lw):
    (x0, x1), (y0, y1) = lim
    keep = ((seg[:, :, 0].max(1) >= x0) & (seg[:, :, 0].min(1) <= x1) &
            (seg[:, :, 1].max(1) >= y0) & (seg[:, :, 1].min(1) <= y1))
    s = seg[keep]
    w = 12.0
    h = min(max(w * (y1 - y0) / (x1 - x0), 2.5), 14.0)
    fig, ax = plt.subplots(figsize=(w, h + 0.8))
    ax.add_collection(LineCollection(s, linewidths=lw, colors="k"))
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
    ax.set_xlabel(xl); ax.set_ylabel(yl); ax.set_title(title, fontsize=10)
    fig.savefig(out, dpi=300, bbox_inches="tight"); plt.close(fig)
    print(f"  {os.path.basename(out)}: {len(s):,} edges", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    m = load(a.case)
    tag = f"{a.label} ({m.n_cells / 1e6:.1f} M cells)"
    f = lambda n: os.path.join(a.out, f"{a.label}_{n}.png")

    # xz at y = 0.001
    s = segments(m.slice(normal="y", origin=(0, 0.001, 0)), 0, 2)
    draw(s, ((0, 9.2), (0, 1.6)), "x [m]", "z [m]", f"{tag}: y = 0, full domain", f("xz_y0_full"), 0.05)
    draw(s, ((0, 3.5), (0, 0.6)), "x [m]", "z [m]", f"{tag}: y = 0, x 0-3.5 m", f("xz_y0_x0-3.5"), 0.08)
    draw(s, ((0.6, 1.6), (0, 0.15)), "x [m]", "z [m]", f"{tag}: y = 0, inlet section to incident probes (x = 1 m)", f("xz_y0_x0.6-1.6"), 0.1)
    draw(s, ((1.1, 3.1), (0, 0.5)), "x [m]", "z [m]", f"{tag}: y = 0, building rows", f("xz_y0_buildings"), 0.06)
    del s
    # xy at heights
    for z in [0.004, 0.02, 0.06, 0.15, 0.31]:
        s = segments(m.slice(normal="z", origin=(0, 0, z)), 0, 1)
        draw(s, ((0.5, 3.5), (-1.3, 1.3)), "x [m]", "y [m]", f"{tag}: z = {z * 1000:.0f} mm", f(f"xy_z{z * 1000:03.0f}mm"), 0.05)
        if z == 0.004:
            draw(s, ((1.8, 2.4), (-0.3, 0.3)), "x [m]", "y [m]", f"{tag}: z = 4 mm, detail", f("xy_z004mm_detail"), 0.1)
        del s
    # yz at x
    for x in [0.5, 1.0, 2.0]:
        s = segments(m.slice(normal="x", origin=(x, 0, 0)), 1, 2)
        draw(s, ((-2.05, 2.05), (0, 1.6)), "y [m]", "z [m]", f"{tag}: x = {x} m", f(f"yz_x{x:.1f}m_full"), 0.05)
        draw(s, ((-0.5, 0.5), (0, 0.15)), "y [m]", "z [m]", f"{tag}: x = {x} m, near ground", f(f"yz_x{x:.1f}m_ground"), 0.1)
        del s
    print("done", flush=True)


if __name__ == "__main__":
    main()
