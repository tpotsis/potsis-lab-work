"""Figure 1.12: mean pressure coefficients on a house at full scale and on its 1:20 model in boundary layers of
different roughness (Jensen and Franck 1965). Redrawn for the book from the values printed on the original
figure (data and source in fig1_12_jensen1965_house_data.py); not a copy of the original drawing.
Supervisor, 2026-12-25: "find it from Jensen and then rebuild it based on python as we do - do not copy it as is".
v2 (supervisor, 2026-12-25 18:37Z): arrow legend text removed, full scale (b) drawn in orange, bottom arrows read
"smoother terrain" (left) and "rougher terrain" (right) as in Jensen and Franck (1965)."""
import numpy as np
from matplotlib.patches import Polygon, FancyArrowPatch
from bookstyle import *
from fig1_12_jensen1965_house_data import CASES, Z_WALL

W, H = 7.5, 8.0                  # model section: width and wall height (cm)
R = W / 2 / 10                   # ridge rise, pitch 1/10
S = 3.0                          # arrow length per unit |Cp| (cm of drawing)


def roof_z(x):
    return H + R * (1 - abs(x - W / 2) / (W / 2))


def taps(case):
    """Tap points, outward unit normals and |Cp| for one case, in drawing order around the section."""
    _, ww, rf, lw = CASES[case]
    pts, nrm, val, side = [], [], [], []
    for i, v in enumerate(lw[::-1]):                       # leeward wall, bottom to top
        z = Z_WALL[len(lw) - 1 - i] * H
        pts.append((0, z)); nrm.append((-1, 0)); val.append(v); side.append("lee")
    for i, v in enumerate(rf):                             # roof, leeward to windward
        x = W * (i + 0.5) / 6
        s = -1 if x < W / 2 else 1
        n = np.array([s * R / (W / 2), 1.0]); n /= np.linalg.norm(n)
        pts.append((x, roof_z(x))); nrm.append(tuple(n)); val.append(v); side.append("roof")
    for i, v in enumerate(ww):                             # windward wall, top to bottom
        pts.append((W, Z_WALL[i] * H)); nrm.append((1, 0)); val.append(v); side.append("wind")
    return np.array(pts, float), np.array(nrm, float), np.array(val), side


def tips(case):
    p, n, v, side = taps(case)
    return p + n * (v * S)[:, None], side


def panel(ax, case, overlay=True, labels=True, col=BLUE):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-4.2, W + 4.4); ax.set_ylim(-1.2, H + 6.0)
    ax.plot([-4.0, W + 4.2], [0, 0], color=INK, lw=0.9)
    ax.add_patch(Polygon([(0, 0), (0, H), (W / 2, H + R), (W, H), (W, 0)], closed=True, fc="#eeeeee",
                         ec=INK, lw=0.9, zorder=3))
    p, n, v, side = taps(case)
    t = p + n * (v * S)[:, None]
    for (x0, y0), (x1, y1), s in zip(p, t, side):
        a, b = ((x1, y1), (x0, y0)) if s == "wind" else ((x0, y0), (x1, y1))   # pressure into, suction out
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=5, color=col, lw=0.6,
                                     shrinkA=0, shrinkB=0, zorder=4))
    for grp in ("lee", "roof", "wind"):
        k = [i for i, s in enumerate(side) if s == grp]
        ax.plot(t[k, 0], t[k, 1], color=col, lw=1.0, zorder=4)
    if overlay:
        tf, sf = tips("full")
        for grp in ("lee", "roof", "wind"):
            k = [i for i, s in enumerate(sf) if s == grp]
            ax.plot(tf[k, 0], tf[k, 1], color=ORANGE, lw=1.0, ls=(0, (3, 2)), zorder=5)
    if labels:
        for (x1, y1), (nx, ny), val, s in zip(t, n, v, side):
            bb = dict(fc="white", ec="none", pad=0.15, alpha=0.8)
            if s == "roof":
                ax.text(x1 + nx * 0.25, y1 + ny * 0.25, "%.2f" % val, rotation=90, ha="center", va="bottom",
                        fontsize=5.5, color=INK2, zorder=6, bbox=bb)
            else:
                ax.text(x1 - 0.15 if s == "lee" else x1 + 0.15, y1, "%.2f" % val,
                        ha="right" if s == "lee" else "left", va="center", fontsize=5.5, color=INK2, zorder=6,
                        bbox=bb)
    ax.add_patch(FancyArrowPatch((W + 4.3, H + 5.3), (W + 2.3, H + 5.3), arrowstyle="-|>", mutation_scale=7,
                                 color=INK, lw=0.9))
    ax.text(W + 3.3, H + 5.5, r"$U$", ha="center", va="bottom", fontsize=8)
    ax.text(W / 2, -0.4, CASES[case][0], ha="center", va="top", fontsize=9)


fig = plt.figure(figsize=(6.5, 4.0))
# (a) the house, oblique sketch with dimensions
ax = fig.add_axes([0.0, 0.52, 0.30, 0.46]); ax.set_aspect("equal"); ax.axis("off")
L, k = 15.2, 0.45
dx, dz = k * W * np.cos(np.radians(35)), k * W * np.sin(np.radians(35))
front = [(0, 0), (L, 0), (L, H), (0, H)]
ax.add_patch(Polygon(front, closed=True, fc="#eeeeee", ec=INK, lw=0.8))
ax.add_patch(Polygon([(L, 0), (L + dx, dz), (L + dx, H + dz), (L + dx / 2, H + dz / 2 + R), (L, H)], closed=True,
                     fc="#dddddd", ec=INK, lw=0.8))
ax.add_patch(Polygon([(0, H), (L, H), (L + dx / 2, H + dz / 2 + R), (dx / 2, H + dz / 2 + R)], closed=True,
                     fc="#f6f6f6", ec=INK, lw=0.8))
ax.add_patch(Polygon([(dx / 2, H + dz / 2 + R), (L + dx / 2, H + dz / 2 + R), (L + dx, H + dz), (dx, H + dz)],
                     closed=True, fc="#e6e6e6", ec=INK, lw=0.8))
xs = L / 2                                                   # tap section at mid length
ax.plot([xs + dx, xs + dx / 2, xs], [H + dz, H + dz / 2 + R, H], color=BLUE, lw=0.9,
        ls=(0, (2, 1.5)))
ax.plot([xs, xs], [0.3, H], color=BLUE, lw=0.9, ls=(0, (2, 1.5)))
ax.text(L / 2, -0.7, "15.2 (305)", ha="center", va="top", fontsize=7.5)
ax.text(L + dx / 2 + 0.6, dz / 2 - 0.4, "7.5 (150)", ha="left", va="top", fontsize=7.5)
ax.text(-0.5, H / 2, "$h$ = 8.0\n(160)", ha="right", va="center", fontsize=7.5)
ax.text(L / 2, H + dz + 1.6, "Model 1:20, cm (full scale)\nroof pitch 1/10, taps on the mid section",
        ha="center", va="bottom", fontsize=7.5)
ax.set_xlim(-5, L + dx + 1.5); ax.set_ylim(-2.5, H + dz + 5.5)
ax.text(-5, H + dz + 5.5, "(a)", fontsize=9, weight="bold", va="top")

# (b) full scale
ax = fig.add_axes([0.36, 0.50, 0.26, 0.49]); panel(ax, "full", overlay=False, col=ORANGE)
ax.text(-4.2, H + 6.0, "(b)", fontsize=9, weight="bold", va="top")
# legend
ax = fig.add_axes([0.66, 0.60, 0.33, 0.34]); ax.axis("off")
ax.plot([0.02, 0.16], [0.80, 0.80], color=BLUE, lw=1.0)
ax.text(0.20, 0.80, "wind tunnel, $|C_p|$", va="center", fontsize=8)
ax.plot([0.02, 0.16], [0.62, 0.62], color=ORANGE, lw=1.0)
ax.text(0.20, 0.62, "full scale, $|C_p|$ (dashed in (c) to (f))", va="center", fontsize=8)
ax.set_xlim(0, 1); ax.set_ylim(0, 1)

# (c) to (f) wind tunnel, smooth to rough
for j, (case, lab) in enumerate((("inf", "(c)"), ("4400", "(d)"), ("170", "(e)"), ("13", "(f)"))):
    ax = fig.add_axes([0.01 + j * 0.2475, 0.055, 0.24, 0.47]); panel(ax, case)
    ax.text(-4.2, H + 6.0, lab, fontsize=9, weight="bold", va="top")
ax = fig.add_axes([0, 0, 1, 0.05]); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.add_patch(FancyArrowPatch((0.30, 0.5), (0.03, 0.5), arrowstyle="-|>", mutation_scale=8, color=INK2, lw=0.8))
ax.add_patch(FancyArrowPatch((0.70, 0.5), (0.97, 0.5), arrowstyle="-|>", mutation_scale=8, color=INK2, lw=0.8))
ax.text(0.31, 0.5, "smoother terrain", ha="left", va="center", fontsize=8.5)
ax.text(0.69, 0.5, "rougher terrain", ha="right", va="center", fontsize=8.5)
save(fig, "fig1_12_jensen1965_house_v2")
