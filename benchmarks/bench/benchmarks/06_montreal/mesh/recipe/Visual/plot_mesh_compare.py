#!/usr/bin/env python
"""
plot_mesh_compare.py -- cell edges of two OpenFOAM meshes on the same plane, entire domain, one figure
per plane with mesh A on top and mesh B below (same axes, same scale).

    python plot_mesh_compare.py --case-a <dir> --label-a <text> --case-b <dir> --label-b <text> --out <dir>

Planes: xz at y = 0.001 m (y = 0 is a cell face of the D23 background), xy at z = 4 mm and z = 20 mm.
Domain: x 0-9.2 m, y -2.05-2.05 m, z 0-1.6 m. Red dashed line: incident probes, x = 1.0 m.
"""
import argparse, gc, os, time
import numpy as np
import pyvista as pv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

PLANES = [  # name, normal, origin, (a1, a2), limits, axis labels
    ("xz_y0",      "y", (0, 0.001, 0), (0, 2), ((0, 9.2), (0, 1.6)),     ("x [m]", "z [m]"), "y = 0"),
    ("xy_z004mm",  "z", (0, 0, 0.004), (0, 1), ((0, 9.2), (-2.05, 2.05)), ("x [m]", "y [m]"), "z = 4 mm"),
    ("xy_z020mm",  "z", (0, 0, 0.020), (0, 1), ((0, 9.2), (-2.05, 2.05)), ("x [m]", "y [m]"), "z = 20 mm"),
]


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
    print(f"read {case}: {m.n_cells:,} cells in {time.time() - t0:.0f} s", flush=True)
    return m


def segments(slc, a1, a2):
    e = slc.extract_all_edges()
    p = np.asarray(e.points)
    ln = np.asarray(e.lines)
    if ln.size and np.all(ln[::3] == 2):
        ij = ln.reshape(-1, 3)[:, 1:]
    else:
        ij, i = [], 0
        while i < len(ln):
            n = ln[i]; ij += [(ln[i + 1 + k], ln[i + 2 + k]) for k in range(n - 1)]; i += n + 1
        ij = np.array(ij)
    return np.stack([p[ij[:, 0]][:, [a1, a2]], p[ij[:, 1]][:, [a1, a2]]], axis=1).astype(np.float32)


def mesh_segments(case):
    m = load(case)
    n = m.n_cells
    out = {}
    for name, nrm, org, (a1, a2), *_ in PLANES:
        out[name] = segments(m.slice(normal=nrm, origin=org), a1, a2)
        print(f"  {name}: {len(out[name]):,} edges", flush=True)
    del m; gc.collect()
    return n, out


def main():
    ap = argparse.ArgumentParser()
    for k in ("case-a", "label-a", "case-b", "label-b", "out"):
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    meshes = [(a.label_a,) + mesh_segments(a.case_a), (a.label_b,) + mesh_segments(a.case_b)]

    for name, nrm, org, ax12, ((x0, x1), (y0, y1)), (xl, yl), ptxt in PLANES:
        w = 20.0
        h = w * (y1 - y0) / (x1 - x0)
        fig, axs = plt.subplots(2, 1, figsize=(w, 2 * h + 1.6), sharex=True)
        for ax, (lab, ncell, seg) in zip(axs, meshes):
            ax.add_collection(LineCollection(seg[name], linewidths=0.08, colors="k"))
            ax.axvline(1.0, color="r", lw=0.6, ls="--")
            ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
            ax.set_ylabel(yl)
            ax.set_title(f"{lab} ({ncell / 1e6:.2f} M cells), {ptxt}", fontsize=12)
        axs[-1].set_xlabel(xl)
        out = os.path.join(a.out, f"Montreal0_compare_{name}.png")
        fig.savefig(out, dpi=400, bbox_inches="tight"); plt.close(fig)
        print(f"wrote {out}", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
