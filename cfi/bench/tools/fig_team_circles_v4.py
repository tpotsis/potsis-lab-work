"""Team and facility diagram v4 (cycle 66): concentric circles. Centre = facility, ring 1 = four modules,
ring 2 = three major functionalities, ring 3 = five research capacities (one colour each), outer ring =
ten team members, each a small circle whose rim shows the colours of the capacities they contribute to.
Bottom band = potential expansion. Same facts as v3 (03 v2, Volt-Age Impact page).
Units: inches, y up. Usage: python3 fig_team_circles_v4.py out_stem -> out_stem.png (300 dpi), out_stem.pdf"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextToPath
from matplotlib.patches import Wedge, Circle, FancyBboxPatch, FancyArrowPatch

stem = sys.argv[1]
FAM = "Liberation Serif"
T2P = TextToPath()
W, H = 6.5, 7.62
CX, CY = W / 2, H - 3.20
NAVY, SLATE, MIST, INK = "#1c2b40", "#41566f", "#dfe5ec", "#1d1d1d"
CAPC = {"A": "#2f5d9e", "B": "#23867a", "C": "#6c4a9a", "D": "#b8434f", "E": "#c9861d"}


def fp(size, weight="normal", style="normal"):
    return FontProperties(family=FAM, size=size, weight=weight, style=style)


def wrap(s, prop, width_in):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if T2P.get_text_width_height_descent(t, prop, ismath=False)[0] / 72 <= width_in or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    lines.append(cur)
    return lines


fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.set_aspect("equal"); ax.axis("off")


def block(x, y, items, color=INK, lead=1.18):
    """items: list of (text, prop, wrap_width_in or None). Centred block at (x, y)."""
    lines = []
    for s, prop, wd in items:
        for ln in (wrap(s, prop, wd) if wd else [s]):
            lines.append((ln, prop))
    hs = [p.get_size() * lead / 72 for _, p in lines]
    y0 = y + sum(hs) / 2
    for (ln, p), h in zip(lines, hs):
        y0 -= h
        ax.text(x, y0 + 0.24 * h, ln, fontproperties=p, ha="center", va="baseline", color=color, zorder=10)


def pol(r, a):
    return CX + r * np.cos(np.radians(a)), CY + r * np.sin(np.radians(a))


GAP = dict(ec="white", lw=1.6)
# radii (in)
R0, R1, R2, R3 = 0.59, 1.11, 1.71, 2.38
RMX, RMY, RMR = 2.77, 2.90, 0.375   # members on an ellipse so the side circles stay inside 6.5 in


def awid(a, rw, cap):
    """Wrap width (in) of a horizontal label centred in a ring of width rw at angle a."""
    return min(cap, 0.84 * rw / max(abs(np.cos(np.radians(a))), 0.25))

# ---- ring 3: research capacities (5 x 72 deg, A centred at top, clockwise) ----
caps = [("A", "Structural wind engineering and code development"),
        ("B", "Environmental wind engineering and urban microclimate"),
        ("C", "Urban turbulence and data assimilation"),
        ("D", "Extreme wind modeling"),
        ("E", "Autonomous systems and AI in physical experiments")]
capang = {}
for k, (l, t) in enumerate(caps):
    ac = 90 - 72 * k
    capang[l] = ac
    ax.add_patch(Wedge((CX, CY), R3, ac - 36, ac + 36, width=R3 - R2, fc=CAPC[l], zorder=2, **GAP))
    x, y = pol((R2 + R3) / 2, ac)
    block(x, y, [("Research capacity " + l, fp(6.4, "bold"), awid(ac, R3 - R2, 1.25)), (t, fp(6.2), awid(ac, R3 - R2, 1.25))], color="white")

# ---- ring 2: three major functionalities ----
mfs = [("Major functionality 1", "Advanced atmospheric simulation and environmental monitoring", "Modules 1 and 2"),
       ("Major functionality 2", "Robotics-integrated autonomous experimentation", "Modules 2 and 3"),
       ("Major functionality 3", "Data-Assimilated Wind Twin", "Modules 2 and 4")]
for k, (h, t, u) in enumerate(mfs):
    ac = 90 - 120 * k - 60 + 60          # centres at 90, -30, -150
    ax.add_patch(Wedge((CX, CY), R2, ac - 60, ac + 60, width=R2 - R1, fc=MIST, zorder=2, **GAP))
    al = {90: 90, -30: -57, -150: -123}[ac]   # labels moved off the diagonals, where the ring is too narrow
    x, y = pol((R1 + R2) / 2, al)
    block(x, y, [(h, fp(6.2, "bold"), None), (t, fp(6.0), awid(ac, R2 - R1, 1.35)), ("(" + u + ")", fp(5.8, style="italic"), None)],
          color=NAVY)

# ---- ring 1: four modules ----
mods = ["Active flow control", "Environment monitoring", "Robotics-integrated data collection",
        "Data-Assimilated Wind Twin"]
for k, m in enumerate(mods):
    ac = 135 - 90 * k
    ax.add_patch(Wedge((CX, CY), R1, ac - 45, ac + 45, width=R1 - R0, fc=SLATE, zorder=2, **GAP))
    x, y = pol((R0 + R1) / 2 + 0.02, ac)
    block(x, y, [("Module " + str(k + 1), fp(6.2, "bold"), None), (m, fp(5.8), 0.58)], color="white")

# ---- centre ----
ax.add_patch(Circle((CX, CY), R0 - 0.02, fc=NAVY, ec="white", lw=1.6, zorder=3))
block(CX, CY, [("Next-generation", fp(6.6, "bold"), None), ("ABL wind tunnel", fp(6.6, "bold"), None),
               ("and 3D Wind Twin", fp(6.6, "bold"), None), ("Concordia University", fp(5.6, style="italic"), None)],
      color="white")

# ---- outer ring: team members, two per capacity sector ----
team = [  # name, ECR, expertise, institution, capacities; order = clockwise from A sector
    ("Doudak", 0, "Timber structures, codes", "University of Ottawa", "A"),
    ("Wang", 0, "Urban microclimate, CFD, Wind Twin", "Concordia University", "ABC"),
    ("Ge", 0, "Building envelopes, wind-driven rain", "Concordia University", "B"),
    ("Qi", 0, "Ventilation, smoke, buoyant plumes", "Université de Sherbrooke", "B"),
    ("Poullis", 0, "Computer vision, 3D reconstruction", "Concordia University", "C"),
    ("Stathopoulos", 0, "Wind loads and codes", "Concordia University", "ACD"),
    ("Snaiki", 1, "Physics-informed ML of wind hazards", "École de technologie supérieure", "BD"),
    ("Romanic", 0, "Thunderstorm winds, downbursts, lidar", "McGill University", "D"),
    ("Hernandez-Garcia", 1, "Active learning, generative flow networks", "Université de Montréal and Mila", "E"),
    ("Wong", 1, "Robotics, safe autonomous systems", "Concordia University", "E"),
]
for k, (n, ecr, ex, inst, cs) in enumerate(team):
    a = 90 + 18 - 36 * k
    x, y = CX + RMX * np.cos(np.radians(a)), CY + RMY * np.sin(np.radians(a))
    # thin spoke to the sector of the first capacity
    ax.add_patch(Circle((x, y), RMR, fc="white", ec="none", zorder=4))
    span = 360 / len(cs)
    for j, c in enumerate(cs):
        ax.add_patch(Wedge((x, y), RMR, 90 - span * (j + 1), 90 - span * j, width=0.055, fc=CAPC[c],
                           ec="white", lw=0.6, zorder=5))
    block(x, y + 0.01, [(n + ("*" if ecr else ""), fp(6.3 if len(n) < 12 else 4.7, "bold"), None),
                        (ex, fp(4.9), 0.56), (inst, fp(4.6, style="italic"), 0.58)], color=INK, lead=1.12)

# ---- bottom band: potential expansion ----
YB, HB = 0.10, 0.80
bw = (W - 0.30 - 0.16) / 2
for i, (title, body) in enumerate([
        ("Research groups of the six team institutions",
         "Concordia University, École de technologie supérieure, McGill University, Université de Montréal "
         "and Mila, Université de Sherbrooke, University of Ottawa"),
        ("Partners of the Volt-Age Impact project",
         "RWDI, National Research Council Canada, Environment and Climate Change Canada, "
         "Natural Resources Canada")]):
    x0 = 0.15 + i * (bw + 0.16)
    ax.add_patch(FancyBboxPatch((x0, YB), bw, HB, boxstyle="round,pad=0,rounding_size=0.08", fc="#f4f6f9",
                                ec=SLATE, lw=0.8, ls=(0, (3, 2)), zorder=1))
    block(x0 + bw / 2, YB + HB / 2, [(title, fp(6.6, "bold"), None), (body, fp(6.2), bw - 0.25)], color=NAVY)
ax.text(W / 2, YB + HB + 0.20, "Potential expansion through existing links", fontproperties=fp(7.2, "bold"),
        ha="center", va="baseline", color=NAVY)
ax.add_patch(FancyArrowPatch((CX, CY - R3 - 0.03), (CX, YB + HB + 0.34), arrowstyle="-|>,head_length=5,head_width=2.5",
                             color=SLATE, lw=0.8, ls=(0, (3, 2)), mutation_scale=1, zorder=1))
for xa in (0.15 + bw / 2, W - 0.15 - bw / 2):
    ax.add_patch(FancyArrowPatch((xa, YB + HB + 0.13), (xa, YB + HB + 0.01), arrowstyle="-|>,head_length=4,head_width=2",
                                 color=SLATE, lw=0.8, mutation_scale=1, zorder=1))

# ---- corner keys ----
ax.text(0.15, H - 0.20, "How to read", fontproperties=fp(6.8, "bold"), va="baseline", color=NAVY)
key = ["Centre: the facility", "Inner ring: four modules", "Middle ring: three major functionalities",
       "Coloured ring: five research capacities", "Outer circles: team members, rim colour", "= research capacities; * early-career"]
for i, s in enumerate(key):
    ax.text(0.15, H - 0.36 - 0.118 * i, s, fontproperties=fp(5.9), va="baseline", color=INK)
ax.text(W - 0.15, H - 0.20, "Research capacities", fontproperties=fp(6.8, "bold"), ha="right", va="baseline",
        color=NAVY)
for i, (l, _) in enumerate(caps):
    yk = H - 0.36 - 0.13 * i
    ax.add_patch(Circle((W - 0.22, yk + 0.025), 0.045, fc=CAPC[l], ec="none"))
    ax.text(W - 0.31, yk, "Research capacity " + l, fontproperties=fp(5.9), ha="right", va="baseline", color=INK)

fig.savefig(stem + ".png", dpi=300, facecolor="white")
fig.savefig(stem + ".pdf", facecolor="white")
print("size in", W, "x", H)
