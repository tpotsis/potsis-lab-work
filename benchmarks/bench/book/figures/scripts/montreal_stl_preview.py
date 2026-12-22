"""Preview of the Montreal city model (Zenodo geometry, SW orientation, 1:500, metres),
to check the STL before it goes on the turntable of Figure 10 v2. Wind along +x."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

STL = "/home/potsis/links/scratch/TS1/zenodo_montreal_les_wt/geometry/Montreal_city_SW.stl"
OUT = "/scratch/potsis/potsis-lab/benchmarks/book/figures/png/montreal_SW_stl_preview.png"

v = []
with open(STL) as f:
    for line in f:
        s = line.split()
        if s and s[0] == "vertex":
            v.append([float(s[1]), float(s[2]), float(s[3])])
tri = np.array(v).reshape(-1, 3, 3)
lo, hi = tri.reshape(-1, 3).min(0), tri.reshape(-1, 3).max(0)
print("triangles", len(tri), "min", lo, "max", hi, "size", hi - lo)

tri = tri[tri[:, :, 2].max(1) > lo[2] + 1e-4]          # drop the floor triangles
n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-30
light = np.array([-0.4, -0.6, 0.7]); light /= np.linalg.norm(light)
shade = 0.45 + 0.55 * np.clip(np.abs(n @ light), 0, 1)
col = np.c_[0.55 * shade, 0.55 * shade, 0.70 * shade, np.ones_like(shade)]

fig = plt.figure(figsize=(6.5, 4.5))
ax = fig.add_subplot(111, projection="3d")
ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolors="none"))
ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
ax.set_box_aspect(hi - lo)
ax.view_init(elev=28, azim=-60)
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.set_zlabel("z (m)")
fig.savefig(OUT, dpi=170, bbox_inches="tight")
print(OUT)
