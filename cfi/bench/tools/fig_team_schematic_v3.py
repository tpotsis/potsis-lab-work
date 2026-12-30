"""Team schematic v3 (asterisk = ECR, cycle 64; v2 for 03 section 2.1 cycle 63). Black and white, Times-metric serif (Liberation Serif),
square boxes, measured text wrapping (no overlaps). Same content as v1 (facts from 03 v2 and the
Volt-Age Impact page). Coordinates in points, y downward from the top. Usage: python3 fig_team_schematic_v2.py out_stem
Writes out_stem.png (300 dpi) and out_stem.pdf (vector)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextToPath
from matplotlib.patches import Rectangle, FancyArrowPatch

stem = sys.argv[1]
FAM = "Liberation Serif"
FS_H, FS_S, FS_B = 8.6, 7.4, 7.0      # column header, sub-header, body (pt at final size)
LEAD = 1.22                           # line spacing factor
LW_BOX, LW_RULE = 0.7, 0.45
W = 468.0                             # 6.5 in text width
T2P = TextToPath()
ops = []                              # deferred drawing ops (need final height first)


def fp(size, weight="normal", style="normal"):
    return FontProperties(family=FAM, size=size, weight=weight, style=style)


def tw(s, prop):
    return T2P.get_text_width_height_descent(s, prop, ismath=False)[0]


def wrap(s, prop, width):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, prop) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    lines.append(cur)
    return lines


def text(x, y, s, prop, ha="left"):
    ops.append(("t", x, y, s, prop, ha))


def para(x, y, s, prop, width):
    """Wrapped paragraph, top of first line at y. Returns y below last line."""
    for ln in wrap(s, prop, width):
        text(x, y, ln, prop)
        y += prop.get_size() * LEAD
    return y


def box(x, y, w, h, dashed=False, lw=LW_BOX):
    ops.append(("b", x, y, w, h, dashed, lw))


def hrule(x0, x1, y, lw=LW_RULE):
    ops.append(("l", [x0, x1], [y, y], lw, "-"))


def arrow(p, q, dashed=False):
    ops.append(("a", p, q, dashed))


B, R, I = fp(FS_B, "bold"), fp(FS_B), fp(FS_B, style="italic")
HB, SB = fp(FS_H, "bold"), fp(FS_S, "bold")
PAD = 6.0
GAPC = 20.0                                   # gap between columns (holds the arrows)
XT, WT = 0.0, 202.0                           # team
XF, WF = XT + WT + GAPC, 118.0                # facility
XR = XF + WF + GAPC; WR = W - XR              # research capacities
TOP = 2.0
Y0 = TOP + FS_H * 1.6                          # top of the boxes


def header(x, w, s):
    text(x + w / 2, TOP, s, HB, ha="center")


header(XT, WT, "Team")
header(XF, WF, "Facility")
header(XR, WR, "Research capacities")

# ---------------- team ----------------
team = [
    ("Concordia University", [("Stathopoulos", "wind loads and codes (team leader)", 0),
                              ("Wang", "urban microclimate, CFD, Data-Assimilated Wind Twin (team leader)", 0),
                              ("Ge", "building envelopes, wind-driven rain", 0),
                              ("Poullis", "computer vision, 3D reconstruction", 0),
                              ("Wong", "robotics, safe autonomous systems", 1)]),
    ("École de technologie supérieure", [("Snaiki", "physics-informed machine learning of wind hazards", 1)]),
    ("McGill University", [("Romanic", "thunderstorm winds, downbursts, lidar", 0)]),
    ("Université de Montréal and Mila", [("Hernandez-Garcia", "active learning, generative flow networks", 1)]),
    ("Université de Sherbrooke", [("Qi", "ventilation, smoke, buoyant plumes", 0)]),
    ("University of Ottawa", [("Doudak", "timber structures, codes", 0)]),
]
name_w = max(tw(n + ("*" if e else ""), B) for _, m in team for n, _, e in m)
XE = XT + PAD + name_w + 7.0                 # expertise column
WE = XT + WT - PAD - XE
y = Y0 + PAD
for k, (inst, mem) in enumerate(team):
    if k:
        hrule(XT + PAD, XT + WT - PAD, y - 3.2)
    text(XT + PAD, y, inst, I)
    y += FS_B * LEAD + 0.8
    for n, e, ecr in mem:
        text(XT + PAD, y, n + ("*" if ecr else ""), B)
        y = para(XE, y, e, R, WE)
    y += 4.4
team_bot = y - 4.4 + PAD - 1.5

# ---------------- facility ----------------
mods = ["Active flow control", "Environment monitoring", "Robotics-integrated data collection",
        "Data-Assimilated Wind Twin"]
mfs = [("Advanced atmospheric simulation and environmental monitoring", "Modules 1 and 2"),
       ("Robotics-integrated autonomous experimentation", "Modules 2 and 3"),
       ("Data-Assimilated Wind Twin", "Modules 2 and 4")]
XN = XF + PAD + tw("4", B) + 6.0
WN = XF + WF - PAD - XN


def lay_fac(ex):
    y = Y0 + PAD
    text(XF + PAD, y, "Four modules", SB); y += FS_S * LEAD + 2.5
    for k, m in enumerate(mods, 1):
        text(XF + PAD, y, str(k), B)
        y = para(XN, y, m, R, WN) + 1.6 + ex
    y += 2.0 + ex
    hrule(XF + PAD, XF + WF - PAD, y)
    y += 5.0 + ex
    text(XF + PAD, y, "Three major functionalities", SB); y += FS_S * LEAD + 2.5
    for k, (m, used) in enumerate(mfs, 1):
        text(XF + PAD, y, str(k), B)
        y = para(XN, y, m, R, WN)
        text(XN, y, "(" + used + ")", I); y += FS_B * LEAD + (3.0 + ex if k < 3 else 0)
    return y


# ---------------- research capacities ----------------
caps = [("A", "Structural wind engineering and code development", "Wang, Stathopoulos, Doudak"),
        ("B", "Environmental wind engineering and urban microclimate", "Wang, Ge, Snaiki, Qi"),
        ("C", "Urban turbulence and data assimilation", "Wang, Stathopoulos, Poullis"),
        ("D", "Extreme wind modeling", "Stathopoulos, Romanic, Snaiki"),
        ("E", "Autonomous systems and AI in physical experiments", "Hernandez-Garcia, Wong")]
XC = XR + PAD + tw("E", B) + 6.0
WC = XR + WR - PAD - XC


def lay_caps(ex):
    y = Y0 + PAD
    for k, (l, t, who) in enumerate(caps):
        if k:
            hrule(XR + PAD, XR + WR - PAD, y - 3.6 - ex / 2)
        text(XR + PAD, y, l, B)
        y = para(XC, y, t, R, WC)
        y = para(XC, y, who, I, WC)
        if k < 4:
            y += 5.6 + ex
    return y


# dry runs to measure, then distribute the free height so all three columns end together
n0 = len(ops)
hf, hc = lay_fac(0.0), lay_caps(0.0)
del ops[n0:]
END = max(team_bot - PAD + 1.5, hf, hc)
lay_fac((END - hf) / 8.0)
lay_caps((END - hc) / 4.0)
BOT = END + PAD - 1.5
for x, w in ((XT, WT), (XF, WF), (XR, WR)):
    box(x, Y0, w, BOT - Y0)
ym = (Y0 + BOT) / 2
arrow((XT + WT + 3, ym), (XF - 3, ym))
arrow((XF + WF + 3, ym), (XR - 3, ym))

# ---------------- expansion ----------------
YX = BOT + 26.0
text(W / 2, YX - FS_S * 1.75, "Potential expansion through existing links", SB, ha="center")
arrow((XF + WF / 2, BOT + 2), (XF + WF / 2, YX - FS_S * 1.9 - 1), dashed=True)
half = (W - 12.0) / 2
y1 = para(PAD, YX + PAD, "Research groups of the six team institutions", I, half - 2 * PAD)
y1 = para(PAD, y1, "Concordia University, École de technologie supérieure, McGill University, "
          "Université de Montréal and Mila, Université de Sherbrooke, University of Ottawa", R, half - 2 * PAD)
x2 = half + 12.0
y2 = para(x2 + PAD, YX + PAD, "Partners of the Volt-Age Impact project", I, half - 2 * PAD)
y2 = para(x2 + PAD, y2, "RWDI, National Research Council Canada, Environment and Climate Change Canada, "
          "Natural Resources Canada", R, half - 2 * PAD)
YXB = max(y1, y2) + PAD - 1.5
box(0, YX, half, YXB - YX, dashed=True)
box(x2, YX, half, YXB - YX, dashed=True)
text(0, YXB + 5.0, "* Early-career researcher", R)
H = YXB + 5.0 + FS_B * LEAD + 1.0

# ---------------- render ----------------
M = 1.5
fig = plt.figure(figsize=((W + 2 * M) / 72, (H + 2 * M) / 72))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(-M, W + M); ax.set_ylim(H + M, -M); ax.axis("off")
for op in ops:
    if op[0] == "t":
        _, x, y_, s, prop, ha = op
        ax.text(x, y_ + 0.80 * prop.get_size(), s, fontproperties=prop, ha=ha, va="baseline", color="black")
    elif op[0] == "b":
        _, x, y_, w, h, d, lw = op
        ax.add_patch(Rectangle((x, y_), w, h, fill=False, ec="black", lw=lw, ls=(0, (3, 2)) if d else "-"))
    elif op[0] == "l":
        _, xs, ys, lw, ls = op
        ax.plot(xs, ys, color="black", lw=lw, ls=ls, solid_capstyle="butt")
    elif op[0] == "a":
        _, p, q, d = op
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>,head_length=4,head_width=2", color="black", lw=0.7,
                                     ls=(0, (3, 2)) if d else "-", shrinkA=0, shrinkB=0, mutation_scale=1))
fig.savefig(stem + ".png", dpi=300, facecolor="white")
fig.savefig(stem + ".pdf", facecolor="white")
print("size in", round((W + 2 * M) / 72, 2), "x", round((H + 2 * M) / 72, 2))
