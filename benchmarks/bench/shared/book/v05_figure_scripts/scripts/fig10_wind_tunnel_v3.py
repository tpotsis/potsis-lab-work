"""Figure 10 v3: the Concordia boundary layer wind tunnel, one panel, drawn to scale.
Supervisor, 2026-12-22: no panel (b); use the STL to make the turntable region look nice; remove "U <= 14 m/s"
and "heights x1.5"; add arrows that show the flow direction.
Facts (Potsis and Stathopoulos 2022, Buildings 12, 788, Fig. 1, CC BY): open return circuit, 12.00 m long,
1.80 m wide, roof 1.40 to 1.80 m, eight roughness blocks of 1.20 m (9.60 m), stations PO, A, B, C, EP at 0, 0.20,
0.60, 1.25, 1.80 m after PO, PO 0.40 m after the carpet, turntable 1.80 m disc on station C.
City model: Montreal_city_SW.stl (Zenodo Montreal data set, 1:500, disc centre (2.1, 0), wind +x), drawn in a
cabinet view (depth y shown as a vertical shift K*y) with painter's order and Lambert shading.
Roughness heights schematic. Velocity arrows: uniform after the contraction, power law (alpha 0.25) at PO,
shapes for illustration only.
The roughness fetch is drawn with a break (2.4 to 7.2 m not drawn) so the turntable region is larger; all
lengths true, dimensions give the full values."""
import numpy as np
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch, Ellipse
from matplotlib.collections import PolyCollection
from bookstyle import *

STL = "/scratch/potsis/TS1/zenodo_montreal_les_wt/geometry/Montreal_city_SW.stl"
PO = 10.0
ST = {"PO": PO, "A": PO + 0.20, "B": PO + 0.60, "C": PO + 1.25, "EP": PO + 1.80}
XC = ST["C"]
K = 0.30                                   # cabinet view: depth y drawn as a vertical shift K*y
B0, B1 = 2.4, 7.2                          # fetch break: blocks 3 to 6 of the carpet are not drawn
T = lambda x: np.where(np.asarray(x) <= B0, x, np.asarray(x) - (B1 - B0))

fig = plt.figure(figsize=(6.5, 2.2))
A = fig.add_axes([0, 0, 1, 1])
A.set_xlim(-2.7, 12.55 - (B1 - B0)); A.set_ylim(-1.18, 2.2)
A.set_aspect("equal"); A.axis("off")


def dim(x0, x1, y, txt):
    x0, x1 = float(T(x0)), float(T(x1))
    A.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>", mutation_scale=6, color=INK2,
                                lw=0.7, shrinkA=0, shrinkB=0))
    A.text((x0 + x1) / 2, y - 0.03, txt, ha="center", va="top", fontsize=8.5,
           bbox=dict(fc="white", ec="none", pad=0.4))


def arrow(p0, p1, col=BLUE, lw=1.1, ms=7):
    p0, p1 = (float(T(p0[0])), p0[1]), (float(T(p1[0])), p1[1])
    A.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                shrinkA=0, shrinkB=0, zorder=6))


# tunnel walls, floor, roof
for a, b in ((0, B0 - 0.05), (B1 + 0.05, 12)):
    a, b = float(T(a)), float(T(b))
    A.add_patch(Rectangle((a, -0.08), b - a, 0.08, fc=LIGHT, ec="none"))
    A.plot([a, b], [0, 0], color=INK, lw=1.2)
    A.plot([a, b], [1.8, 1.8], color=INK, lw=1.2)
    A.plot([a, b], [1.4, 1.4], color=INK2, lw=0.8, ls=(0, (4, 3)))
for dx in (-0.05, 0.05):                    # break marks on floor and roof
    for y in (0.0, 1.8):
        A.plot([B0 + dx - 0.07, B0 + dx + 0.07], [y - 0.13, y + 0.13], color=INK, lw=0.9)
A.text(B0, 0.9, "fetch\nshortened", ha="center", va="center", fontsize=8, color=INK2)
A.text(float(T(9.0)), 1.6, "Roof adjustable, 1.40 to 1.80 m", ha="center", va="center", fontsize=9)
A.text(float(T(12.0)) / 2, 2.05, "Test section 12.00 m long, 1.80 m wide, open return circuit", ha="center", va="center",
       fontsize=9.5)
# fan and contraction
A.add_patch(Rectangle((-2.55, 0.10), 1.15, 1.60, fc="#eeeeee", ec=INK, lw=1.0))
A.add_patch(Polygon([(-1.40, 0.10), (0, 0), (0, 1.8), (-1.40, 1.70)], closed=True, fc="#f6f6f6", ec=INK, lw=1.0))
for s in (1, -1):
    A.add_patch(Polygon([(-1.975, 0.9), (-1.975 + 0.32, 0.9 + s * 0.30), (-1.975 + 0.08, 0.9 + s * 0.42)],
                        closed=True, fc=INK2, ec="none"))
A.plot([-1.975, -1.975], [0.55, 1.25], color=INK, lw=1.0)
A.text(-1.975, 0.30, "Fan", ha="center", va="center", fontsize=9)

# flow direction: into the contraction, uniform after it, boundary layer at PO, out of the tunnel
for z in (0.45, 0.9, 1.35):
    arrow((-1.30, z * 0.94 + 0.05), (-0.45, z * 0.97 + 0.03), INK2, 1.0)
for z in np.linspace(0.2, 1.3, 5):
    arrow((0.15, z), (0.75, z))
zz = np.linspace(0.08, 1.30, 7)
for z in zz:
    arrow((PO - 1.15, z), (PO - 1.15 + 0.62 * (z / 1.3)**0.25, z))
A.plot(float(T(PO)) - 1.15 + 0.62 * (np.linspace(0, 1.3, 60) / 1.3)**0.25, np.linspace(0, 1.3, 60), color=BLUE, lw=0.8)
A.plot([float(T(PO)) - 1.15] * 2, [0, 1.35], color=BLUE, lw=0.6)
for z in (0.35, 1.45):
    arrow((12.05, z), (12.45, z), INK2, 1.0)

# roughness carpet: eight blocks of 1.20 m, taller elements near the fan (schematic heights)
for b in range(8):
    h = 0.10 if b < 4 else 0.06
    for k in range(4):
        xb = b * 1.2 + 0.12 + k * 0.28
        if xb + 0.08 < B0 or xb > B1:
            A.add_patch(Rectangle((float(T(xb)), 0), 0.08, h, fc=INK2, ec="none"))
A.text(float(T(8.4)) - 1.0, 0.22, "Roughness elements", ha="center", va="bottom", fontsize=9)
for n, x in ST.items():
    x = float(T(x))
    A.plot([x, x], [-0.10, -0.34], color=INK2, lw=0.5, ls=(0, (2, 1.5)))
    A.text(x + (0.05 if n == "A" else -0.05 if n == "PO" else 0), -0.36, n, ha="center", va="top",
           fontsize=7.5, weight="bold")

# turntable and the Montreal city model, cabinet view
A.add_patch(Ellipse((float(T(XC)), 0), 1.80, 1.80 * K, fc="#a9a9a9", ec=INK, lw=0.6, zorder=2))
v = []
with open(STL) as f:
    for line in f:
        s = line.split()
        if s and s[0] == "vertex":
            v.append([float(s[1]), float(s[2]), float(s[3])])
tri = np.array(v).reshape(-1, 3, 3)
tri = tri[tri[:, :, 2].max(1) > 1e-4]                       # buildings only; the disc is the ellipse
tri[:, :, 0] += float(T(XC)) - 2.1
nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-30
keep = (nrm[:, 1] < 0.2) | (nrm[:, 2] > 0.2)                 # faces seen from -y and above
tri, nrm = tri[keep], nrm[keep]
light = np.array([-0.55, -0.6, 0.75]); light /= np.linalg.norm(light)
sh = 0.55 + 0.45 * np.clip(nrm @ light, 0, 1)
base = np.array([0.93, 0.78, 0.68])
order = np.argsort(-(tri[:, :, 1].mean(1)) * 10 + tri[:, :, 2].mean(1))   # far first, then low first
P = np.stack([tri[:, :, 0], tri[:, :, 2] + K * tri[:, :, 1]], axis=2)[order]
A.add_collection(PolyCollection(P, fc=np.c_[np.outer(sh[order], base), np.ones(len(order))],
                                ec=np.c_[np.outer(sh[order] * 0.9, base), np.ones(len(order))], lw=0.15,
                                zorder=3))
A.text(float(T(XC)), 0.95, "Turntable, 1.80 m,\nMontreal model 1:500", ha="center", va="bottom", fontsize=8.5)

dim(0, 1.2, -0.30, "1.20 m")
dim(1.2, 2.4, -0.30, "1.20 m")
dim(0, 9.6, -0.64, "9.60 m, 8 blocks of roughness")
dim(0, 12.0, -0.96, "12.00 m")
save(fig, "fig10_wind_tunnel_v3")
