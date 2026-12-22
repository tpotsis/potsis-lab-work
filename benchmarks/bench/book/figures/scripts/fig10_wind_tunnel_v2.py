"""Figure 10: the Concordia boundary layer wind tunnel, after Potsis and Stathopoulos (2022), Buildings 12, 788,
Fig. 1 (CC BY). Facts from that paper: open return circuit, 12.00 m long, 1.80 m wide, roof height 1.40 to
1.80 m, fan up to 14 m/s, eight roughness blocks of 1.20 m (9.60 m), stations PO, A, B, C, EP at 0, 0.20, 0.60,
1.25 and 1.80 m after PO, PO 0.40 m after the carpet, turntable 1.20 m, scale 1:400, velocity in the lowest
0.45 m at 19 heights. Cobra probe 1000 Hz and pressures 300 Hz: Potsis (2024) thesis, Ch. 4.
(a) whole tunnel, heights exaggerated 1.5 times; (b) testing section to scale. Roughness heights schematic.
v2 (supervisor, 2026-12-22): (b) is a perspective view of the testing section with the Montreal city model of the
LES-DT Montreal case on the turntable: Montreal_city_SW.stl (Zenodo; byte-identical to the triSurface of
MeshBirthMontreal_D23, confirmed by Ringo), 1:500, disc 1.80 m, centre (2.1, 0) in the STL frame, wind +x."""
import numpy as np
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
from bookstyle import *

STL = "/home/potsis/links/scratch/TS1/zenodo_montreal_les_wt/geometry/Montreal_city_SW.stl"
fig = plt.figure(figsize=(6.5, 5.0))
A = fig.add_axes([0, 0.56, 1, 0.44])
A.set_xlim(-2.75, 12.45); A.set_ylim(-0.98, 2.40)
A.axis("off")
PO = 10.0
ST = {"PO": PO, "A": PO + 0.20, "B": PO + 0.60, "C": PO + 1.25, "EP": PO + 1.80}
TT = (ST["C"] - 0.60, ST["C"] + 0.60)


def dim(ax, x0, x1, y, txt, fs=8.5, above=True):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>", mutation_scale=6, color=INK2,
                                 lw=0.7, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + (0.03 if above else -0.03), txt, ha="center", va="bottom" if above else "top",
            fontsize=fs, bbox=dict(fc="white", ec="none", pad=0.4))


def arrow(ax, p0, p1, col=INK2, lw=1.2, ms=10):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                 shrinkA=0, shrinkB=0))


# ---------------- (a) whole tunnel ----------------
A.add_patch(Rectangle((0, -0.08), 12, 0.08, fc=LIGHT, ec="none"))
A.plot([0, 12], [0, 0], color=INK, lw=1.2)
A.plot([0, 12], [1.8, 1.8], color=INK, lw=1.2)
A.plot([0, 12], [1.4, 1.4], color=INK2, lw=0.8, ls=(0, (4, 3)))
A.text(4.8, 1.6, "Roof adjustable, 1.40 to 1.80 m", ha="center", va="center", fontsize=9)
A.text(6.0, 2.13, "Test section 12.00 m long, 1.80 m wide, open return circuit", ha="center", va="center",
       fontsize=9.5)
# fan and contraction
A.add_patch(Rectangle((-2.55, 0.10), 1.15, 1.60, fc="#eeeeee", ec=INK, lw=1.0))
A.add_patch(Polygon([(-1.40, 0.10), (0, 0), (0, 1.8), (-1.40, 1.70)], closed=True, fc="#f6f6f6", ec=INK, lw=1.0))
for s in (1, -1):
    A.add_patch(Polygon([(-1.975, 0.9), (-1.975 + 0.32, 0.9 + s * 0.30), (-1.975 + 0.08, 0.9 + s * 0.42)],
                        closed=True, fc=INK2, ec="none"))
A.plot([-1.975, -1.975], [0.55, 1.25], color=INK, lw=1.0)
A.text(-1.975, 0.30, "Fan", ha="center", va="center", fontsize=9)
arrow(A, (-1.1, 0.9), (0.5, 0.9), BLUE, 1.6, 12)
A.text(0.62, 0.9, "$U$ ≤ 14 m/s", ha="left", va="center", fontsize=9, color=BLUE)
arrow(A, (12.0, 0.9), (12.42, 0.9), INK2, 1.2, 9)
# roughness carpet: eight blocks of 1.20 m, taller elements near the fan
for b in range(8):
    h = 0.13 if b < 4 else 0.07
    for k in range(4):
        A.add_patch(Rectangle((b * 1.2 + 0.12 + k * 0.28, 0), 0.10, h, fc=INK2, ec="none"))
A.text(4.8, 0.30, "Roughness elements", ha="center", va="bottom", fontsize=9)
# stations, model, zoom box
for n, x in ST.items():
    A.plot([x, x], [0, 0.55], color=INK2, lw=0.5, ls=(0, (2, 2)))
for dx, h in ((-0.6, .06), (-.35, .12), (-.15, .25), (0.0, .30), (.15, .18), (.35, .10), (.6, .07)):
    A.add_patch(Rectangle((ST["C"] + dx - 0.05, 0), 0.10, h * 1.5, fc="#e6c5b0", ec=INK, lw=0.4))
A.add_patch(Rectangle((9.30, -0.02), 2.90, 0.66, fc="none", ec=INK, lw=0.7, ls=(0, (3, 2))))
A.text(9.30, 0.70, "(b)", ha="left", va="bottom", fontsize=9.5, weight="bold")
dim(A, 0, 1.2, -0.30, "1.20 m", above=False)
dim(A, 1.2, 2.4, -0.30, "1.20 m", above=False)
dim(A, 0, 9.6, -0.58, "9.60 m, 8 blocks of roughness", above=False)
dim(A, 0, 12.0, -0.86, "12.00 m", above=False)
A.text(-2.70, 2.30, "(a)", ha="left", va="top", fontsize=10, weight="bold")
A.text(12.40, -0.60, "heights\n×1.5", ha="right", va="center", fontsize=8, color=INK2)

A.add_patch(Rectangle((ST["C"] - 0.90, -0.035), 1.80, 0.035, fc="#9a9a9a", ec=INK, lw=0.5))

# ---------------- (b) testing section with the Montreal model, perspective, to scale ----------------
B = fig.add_axes([-0.12, -0.075, 1.24, 0.78], projection="3d", computed_zorder=False)
B.axis("off")
B.patch.set_alpha(0)
v = []
with open(STL) as f:
    for line in f:
        s = line.split()
        if s and s[0] == "vertex":
            v.append([float(s[1]), float(s[2]), float(s[3])])
tri = np.array(v).reshape(-1, 3, 3)
z0 = tri[:, :, 2].min()
tri = tri[tri[:, :, 2].max(1) > z0 + 1e-4]                 # buildings only, the disc is drawn below
tri[:, :, 0] += 1.25 - 2.1                                  # turntable centre on station C (PO = 0)
tri[:, :, 2] -= z0
nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-30
light = np.array([-0.5, -0.7, 0.8]); light /= np.linalg.norm(light)
sh = 0.50 + 0.50 * np.clip(np.abs(nrm @ light), 0, 1)
base = np.array([0.96, 0.84, 0.76])                          # the model colour of panel (a), lighter
col = np.c_[np.outer(sh, base), np.ones_like(sh)]

X0, X1, W = -0.62, 2.25, 0.90
B.add_collection3d(Poly3DCollection([[(X0, -W, 0), (X1, -W, 0), (X1, W, 0), (X0, W, 0)]], fc="#e6e6e6",
                                    ec=INK, lw=0.6, zorder=0))
for n, x in ST.items():                                     # measurement stations across the floor
    B.plot([x - PO] * 2, [-W, W], [0.001] * 2, color=INK2, lw=0.6, ls=(0, (2, 2)), zorder=0.5)
    B.text(x - PO, -W - 0.05, 0, n, ha="center", va="top", fontsize=8.5, weight="bold")
th = np.linspace(0, 2 * np.pi, 181)
B.add_collection3d(Poly3DCollection([np.c_[1.25 + 0.9 * np.cos(th), 0.9 * np.sin(th), np.zeros_like(th)]],
                                    fc="#a9a9a9", ec=INK, lw=0.6, zorder=1))
cubes = []                                                  # end of the roughness carpet
for i, x in enumerate(np.arange(X0 + 0.04, -0.40, 0.10)):
    for y in np.arange(-W + 0.06 + 0.05 * (i % 2), W - 0.03, 0.10):
        a, b, h = x, y, 0.035
        cubes += [[(a, b, h), (a + .03, b, h), (a + .03, b + .03, h), (a, b + .03, h)],
                  [(a, b, 0), (a + .03, b, 0), (a + .03, b, h), (a, b, h)],
                  [(a, b, 0), (a, b + .03, 0), (a, b + .03, h), (a, b, h)]]
B.add_collection3d(Poly3DCollection(cubes, fc="#6e6e6e", ec="none"))
B.add_collection3d(Poly3DCollection(tri, fc=col, ec="none", zorder=2))
# cobra probe at PO and the mean profile in the centre plane
B.plot([0, 0], [0, 0], [0.012, 0.45], color=INK, lw=1.4, zorder=3)
B.text(0.0, 0.0, 0.47, "Cobra probe at PO", ha="left", va="bottom", fontsize=8.5)
B.quiver(X0 + 0.02, 0, 0.30, 0.35, 0, 0, color=BLUE, lw=1.4, arrow_length_ratio=0.3)
B.text(X0 + 0.02, 0, 0.33, "Wind", ha="left", va="bottom", fontsize=9, color=BLUE)
B.text(1.25, W, 0.46, "Turntable with the Montreal model,\n1:500, disc 1.80 m",
       ha="center", va="bottom", fontsize=8.5)
B.text(X1, -W, 0, "  1.80 m wide", ha="left", va="center", fontsize=8.5, color=INK2)
B.set_xlim(X0, X1); B.set_ylim(-W, W); B.set_zlim(0, 0.55)
B.set_box_aspect((X1 - X0, 2 * W, 0.55), zoom=1.25)
B.view_init(elev=24, azim=-58)
fig.text(0.01, 0.545, "(b)", ha="left", va="top", fontsize=10, weight="bold")
save(fig, "fig10_wind_tunnel_v2")
