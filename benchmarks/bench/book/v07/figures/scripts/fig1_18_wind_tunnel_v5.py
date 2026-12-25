"""Figure 1.18 (was v0.5 Fig 1.13, v0.3 Fig 10) v4: the Concordia boundary layer wind tunnel as a cut section.
Supervisor, 2026-12-25: "I want the stl of the model to be seen as inside the wind tunnel like a cut section".
v4: the test section is drawn in an oblique (cabinet) view with the near side wall and the roof cut away, so the
floor, the far wall, the roughness carpet, the turntable and the Montreal model are seen inside the tunnel.
Facts as v3 (Potsis and Stathopoulos 2022, Buildings 12, 788, Fig. 1, CC BY): 12.00 m long, 1.80 m wide, roof
1.40 to 1.80 m, eight roughness blocks of 1.20 m, stations PO, A, B, C, EP at 0, 0.20, 0.60, 1.25, 1.80 m after
PO, turntable 1.80 m on station C. City model Montreal_city_SW.stl (Zenodo, 1:500, disc centre (2.1, 0), wind +x).
Roughness sizes and layout schematic. Fetch drawn with a break (2.4 to 7.2 m not drawn).
v5 (supervisor, 2026-12-25 18:37Z): the STL must sit fully inside the tunnel with about 1 m left to the end, and be
coloured as in ParaView. The 1.80 m model disc is now centred 1.90 m before the end (downstream edge 1.00 m from the
outlet); stations PO, A, B, C, EP keep their spacing relative to C and the roughness fetch ends 0.40 m before PO.
Model drawn as a ParaView default solid surface (white, key light near the camera, no edges)."""
import os
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
from matplotlib.collections import PolyCollection
from bookstyle import *

# Zenodo Montreal_city_SW.stl is not on this mirror; the case 06 meshing STL is the same model (20,370 triangles,
# x 1.20-3.00, y -0.90-0.90, z max 0.41 m, identical bounds; Ringo confirmed STL = MeshBirthMontreal_D23 triSurface).
STL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../benchmarks/06_montreal/mesh/recipe/constant/triSurface/Montreal_OSM_FIXED_500_Circle_MESH.stl")
WID, HR = 1.80, 1.80                       # width, roof height (max)
XC = 12.0 - 1.0 - 0.9                      # model disc centre: downstream edge 1.00 m from the end
PO = XC - 1.25
RL = PO - 0.40                             # end of the roughness fetch
ST = {"PO": PO, "A": PO + 0.20, "B": PO + 0.60, "C": PO + 1.25, "EP": PO + 1.80}
B0, B1 = 2.4, 7.2
KX, KZ = 0.42, 0.30                        # oblique view: depth d (0 near wall, 1.8 far wall) -> (KX d, KZ d)
VIEW = np.array([KX, -1.0, KZ])            # world direction towards the viewer (x, y, z), y = depth


def T(x):
    x = np.asarray(x, float)
    return np.where(x <= B0, x, x - (B1 - B0))


def P(x, d, z):
    """world (x along tunnel, d depth from the near wall, z up) -> drawing (X, Y)."""
    return np.stack([T(x) + KX * np.asarray(d), np.asarray(z) + KZ * np.asarray(d)], axis=-1)


fig = plt.figure(figsize=(6.5, 3.0))
A = fig.add_axes([0, 0, 1, 1])
A.set_xlim(-2.75, 8.65); A.set_ylim(-1.15, 2.75)
A.set_aspect("equal"); A.axis("off")


def poly(pts, **kw):
    A.add_patch(Polygon(np.asarray(pts), closed=True, **kw))


def line(pts, **kw):
    pts = np.asarray(pts); A.plot(pts[:, 0], pts[:, 1], **kw)


segs = ((0.0, B0 - 0.05), (B1 + 0.05, 12.0))
# far wall, floor, cut floor slab (hatched), roof outline (cut away)
for a, b in segs:
    poly(P([a, b, b, a], [WID] * 4, [0, 0, HR, HR]), fc="#f4f4f4", ec="none", zorder=0)
    line(P([a, b], [WID] * 2, [HR] * 2), color=INK, lw=0.8, zorder=1)
    line(P([a, b], [WID] * 2, [1.4] * 2), color=INK2, lw=0.6, ls=(0, (4, 3)), zorder=1)
    poly(P([a, b, b, a], [0, 0, WID, WID], [0] * 4), fc="#e3e3e3", ec="none", zorder=1)
    line(P([a, b], [WID] * 2, [0] * 2), color=INK2, lw=0.6, zorder=1)
    poly(P([a, b, b, a], [0] * 4, [0, 0, -0.08, -0.08]), fc="white", ec=INK, lw=0.6, hatch="////", zorder=2)
    line(P([a, b], [0] * 2, [0] * 2), color=INK, lw=1.1, zorder=2)
    line(P([a, b], [0] * 2, [HR] * 2), color=INK, lw=1.1, zorder=7)          # cut edge of the near wall at roof
    poly(P([a, b, b, a], [0, 0, WID, WID], [HR] * 4), fc="none", ec=INK2, lw=0.5, ls=(0, (2, 2)), zorder=7)
# end frames (inlet and outlet), cut near wall shown as hatched strips
for x in (0.0, 12.0):
    line(P([x] * 5, [0, WID, WID, 0, 0], [0, 0, HR, HR, 0]), color=INK, lw=0.9, zorder=7 if x == 0 else 3)
for x0, x1 in ((0.0, 0.10), (11.90, 12.0)):
    poly(P([x0, x1, x1, x0], [0] * 4, [0, 0, HR, HR]), fc="white", ec=INK, lw=0.6, hatch="////",
         zorder=7 if x0 == 0 else 3)
for xb in (B0 - 0.05, B1 + 0.05):           # break marks
    for d, z in ((0, 0), (0, HR), (WID, 0), (WID, HR)):
        X, Y = P(xb, d, z)
        A.plot([X - 0.06, X + 0.06], [Y - 0.11, Y + 0.11], color=INK, lw=0.8, zorder=8)

# roughness carpet: blocks as small boxes (schematic sizes), staggered rows
boxes = []
for b in range(8):
    h, s = (0.10, 0.06) if b < 4 else (0.06, 0.05)
    for i in range(4):
        x = b * 1.2 + 0.15 + i * 0.28
        if x + s > RL:
            continue
        if not (x + s < B0 - 0.05 or x > B1 + 0.05):
            continue
        for j in range(6):
            d = 0.15 + j * 0.30 + (0.14 if i % 2 else 0)
            if d + s < WID:
                boxes.append((x, d, s, h))
boxes.sort(key=lambda q: (-q[1], q[0]))   # far first
for x, d, s, h in boxes:
    poly(P([x, x + s, x + s, x], [d, d, d + s, d + s], [h] * 4), fc="#9a9a9a", ec="none", zorder=3)   # top
    poly(P([x, x + s, x + s, x], [d] * 4, [0, 0, h, h]), fc="#6a6a6a", ec="none", zorder=3)          # near face
    poly(P([x + s] * 4, [d, d + s, d + s, d], [0, 0, h, h]), fc="#7f7f7f", ec="none", zorder=3)      # downstream

# turntable
th = np.linspace(0, 2 * np.pi, 200)
poly(P(XC + 0.9 * np.cos(th), 0.9 + 0.9 * np.sin(th), np.zeros_like(th)), fc="#a0a0a0", ec=INK, lw=0.6, zorder=3)

# Montreal model, back-face culling and painter's order along the view direction
v = []
with open(STL) as f:
    for ln in f:
        s = ln.split()
        if s and s[0] == "vertex":
            v.append([float(s[1]), float(s[2]), float(s[3])])
tri = np.array(v).reshape(-1, 3, 3)
tri = tri[tri[:, :, 2].max(1) > 1e-4]
tri[:, :, 0] += XC - 2.1                          # disc centre -> station C
tri[:, :, 1] += 0.9                               # y -> depth from the near wall (viewer at -y, as in v3)
nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-30
keep = nrm @ VIEW > 0
tri, nrm = tri[keep], nrm[keep]
light = np.array([-0.35, -0.75, 0.55]); light /= np.linalg.norm(light)   # ParaView-like key light near the camera
sh = 0.25 + 0.75 * np.clip(nrm @ light, 0, 1)
base = np.array([1.0, 1.0, 1.0])                 # ParaView default solid colour (white)
order = np.argsort(tri.mean(1) @ VIEW)            # far from the viewer first
XY = np.stack([T(tri[:, :, 0]) + KX * tri[:, :, 1], tri[:, :, 2] + KZ * tri[:, :, 1]], axis=2)[order]
col = np.c_[np.outer(sh[order], base), np.ones(len(order))]
A.add_collection(PolyCollection(XY, fc=col, ec=col, lw=0.1, zorder=4))

# fan and contraction (drawn on the centre plane)
c0 = P(0, WID / 2, 0)[0] - np.array([0, 0])
poly([(-2.6, 0.30), (-1.45, 0.30), (-1.45, 2.05), (-2.6, 2.05)], fc="#eeeeee", ec=INK, lw=0.9, zorder=6)
poly([(-1.45, 0.30), tuple(P(0, 0, 0)), tuple(P(0, 0, HR)), tuple(P(0, WID, HR)), (-1.45, 2.05)], fc="#f7f7f7", ec=INK, lw=0.9,
     zorder=6)
for sg in (1, -1):
    poly([(-2.025, 1.175), (-2.025 + 0.30, 1.175 + sg * 0.28), (-2.025 + 0.08, 1.175 + sg * 0.40)], fc=INK2,
         ec="none", zorder=7)
A.plot([-2.025, -2.025], [0.85, 1.50], color=INK, lw=0.9, zorder=7)
A.text(-2.025, 0.50, "Fan", ha="center", va="center", fontsize=9, zorder=7)


def arrow(p0, p1, col=BLUE, lw=1.0, ms=6, z=9):
    A.add_patch(FancyArrowPatch(tuple(p0), tuple(p1), arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                shrinkA=0, shrinkB=0, zorder=z))


for zz in (0.8, 1.2, 1.6):
    arrow((-1.35, zz), (-0.55, zz + 0.05), INK2)
dm = WID / 2                                    # velocity arrows on the centre plane
for z in np.linspace(0.25, 1.25, 5):
    arrow(P(0.2, dm, z), P(0.8, dm, z))
xp = PO - 0.15
for z in np.linspace(0.10, 1.00, 5):
    arrow(P(xp, dm, z), P(xp + 0.5 * (z / 1.05) ** 0.25, dm, z))
zz = np.linspace(0, 1.05, 60)
line(P(xp + 0.5 * (zz / 1.05) ** 0.25, dm, zz), color=BLUE, lw=0.8, zorder=9)
line(P([xp, xp], dm, [0, 1.05]), color=BLUE, lw=0.6, zorder=9)
for z in (0.5, 1.4):
    X, Y = P(12.0, dm, z)
    arrow((X + 0.15, Y), (X + 0.55, Y), INK2)

# stations on the near floor edge and labels
for n, x in ST.items():
    X, Y = P(x, 0, 0)
    A.plot([X, X], [Y - 0.10, Y - 0.30], color=INK2, lw=0.5, ls=(0, (2, 1.5)), zorder=8)
    A.text(X + (0.06 if n == "A" else -0.06 if n == "PO" else 0), Y - 0.32, n, ha="center", va="top",
           fontsize=7.5, weight="bold")
X, Y = P(B0, WID, 0.75); A.text(X - 0.75, Y + 0.2, "fetch\nshortened", ha="center", va="center", fontsize=8, color=INK2, zorder=8)
X, Y = P(5.4, WID, 1.4); A.text(X + 2.6, Y + 0.06, "roof adjustable, 1.40 to 1.80 m", ha="left", va="bottom",
                                fontsize=8, color=INK2, zorder=8)
X, Y = P(0.3, 0, 0.0); A.text(X + 0.15, Y + 0.25, "roughness elements", ha="left", va="bottom", fontsize=8.5,
                              zorder=10, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))
X, Y = P(XC, WID / 2, 1.05); A.text(X + 0.2, Y - 0.12, "turntable 1.80 m,\nMontreal model 1:500", ha="center", va="bottom",
                                   fontsize=8.5, zorder=8)
A.text(2.95, 2.62, "Test section 12.00 m long, 1.80 m wide, open return circuit (near wall and roof cut away)",
       ha="center", va="center", fontsize=9)


def dim(x0, x1, y, txt):
    x0, x1 = float(T(x0)), float(T(x1))
    A.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>", mutation_scale=6, color=INK2, lw=0.7,
                                shrinkA=0, shrinkB=0))
    A.text((x0 + x1) / 2, y - 0.03, txt, ha="center", va="top", fontsize=8.5,
           bbox=dict(fc="white", ec="none", pad=0.4))


dim(0, 1.2, -0.30, "1.20 m"); dim(1.2, 2.4, -0.30, "1.20 m")
dim(0, RL, -0.62, "roughness fetch")
dim(XC + 0.9, 12.0, -0.30, "1.00 m")
dim(0, 12.0, -0.92, "12.00 m")
save(fig, "fig1_18_wind_tunnel_v5")
