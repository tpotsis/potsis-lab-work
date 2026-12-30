"""Team schematic for 03 section 2.1 (draft, cycle 62): team expertise and institutions -> facility
(4 modules, 3 major functionalities) -> research capacities A-E -> potential expansion (team institutions,
Volt-Age Impact partners). Facts from 03 v2 (2.1 bios, 1.1 headings) and the Volt-Age Impact project page.
Usage: python3 fig_team_schematic.py out.png"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

out = sys.argv[1]
BG = "#f8f6f1"
C1, C2, C3, C4 = "#1f5f8b", "#1f7a5a", "#b5612a", "#8b1e3f"
INK, GREY = "#222222", "#6b6b6b"
SERIF = "DejaVu Serif"
FS_H, FS_T, FS_B = 7.4, 6.3, 5.5
W_IN, H_IN = 6.5, 4.3
XMAX, YMAX = 13.0, 13.0 * H_IN / W_IN
fig = plt.figure(figsize=(W_IN, H_IN), dpi=200, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, XMAX); ax.set_ylim(0, YMAX); ax.axis("off")
PT = XMAX / (W_IN * 72)
LS = 1.35


def rbox(x, y, w, h, ec, fc="white", lw=1.1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=ec, lw=lw))


def arrow(p, q, col, dashed=False, lw=1.2):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, color=col, lw=lw,
                                 linestyle=(0, (3, 2)) if dashed else "-", shrinkA=0, shrinkB=0))


def lines_h(n, fs):
    return n * fs * LS * PT


# column headers
YT = YMAX - 0.35
ax.text(2.35, YT, "Team: expertise and institutions", fontsize=FS_H, family=SERIF, fontweight="bold", color=INK, ha="center", va="center")
ax.text(6.75, YT, "Facility", fontsize=FS_H, family=SERIF, fontweight="bold", color=C4, ha="center", va="center")
ax.text(10.75, YT, "Research capacities", fontsize=FS_H, family=SERIF, fontweight="bold", color=INK, ha="center", va="center")

# ---- left: team by institution (ECR = early-career researcher)
team = [
    ("Concordia University", [("Stathopoulos", "wind loads and codes (team leader)", 0),
                              ("Wang", "urban microclimate, CFD, DAWT (team leader)", 0),
                              ("Ge", "building envelopes, wind-driven rain", 0),
                              ("Poullis", "computer vision, 3D reconstruction", 0),
                              ("Wong", "robotics, safe autonomous systems", 1)]),
    ("ÉTS", [("Snaiki", "physics-informed ML of wind hazards", 1)]),
    ("McGill University", [("Romanic", "thunderstorm winds, downbursts, lidar", 0)]),
    ("Université de Montréal and Mila", [("Hernandez-Garcia", "active learning, GFlowNets", 1)]),
    ("Université de Sherbrooke", [("Qi", "ventilation, smoke, buoyant plumes", 0)]),
    ("University of Ottawa", [("Doudak", "timber structures, codes", 0)]),
]
XL, WL = 0.2, 4.3
y = YT - 0.4
GAP = 0.12
left_boxes = []
for inst, mem in team:
    h = 0.16 + lines_h(1, FS_T) + lines_h(len(mem), FS_B) + 0.12
    rbox(XL, y - h, WL, h, C1)
    ax.text(XL + 0.15, y - 0.12, inst, fontsize=FS_T, fontweight="bold", color=C1, va="top")
    yy = y - 0.14 - lines_h(1, FS_T)
    for name, exp, ecr in mem:
        t = ax.text(XL + 0.15, yy, name, fontsize=FS_B, fontweight="bold", color=INK, va="top")
        bb = t.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
        x2 = bb.x1 + 0.06
        if ecr:
            t2 = ax.text(x2, yy, "ECR", fontsize=FS_B - 0.6, fontweight="bold", color="white", va="top",
                         bbox=dict(boxstyle="round,pad=0.15", fc=C3, ec="none"))
            bb2 = t2.get_window_extent(fig.canvas.get_renderer()).transformed(ax.transData.inverted())
            x2 = bb2.x1 + 0.08
        ax.text(x2, yy, exp, fontsize=FS_B, color=INK, va="top")
        yy -= lines_h(1, FS_B)
    left_boxes.append((y - h, y))
    y -= h + GAP
team_bot = y + GAP
team_top = YT - 0.4

# ---- middle: facility
XF, WF = 5.05, 3.7
fac_top, fac_bot = team_top, team_bot
rbox(XF, fac_bot, WF, fac_top - fac_bot, C4, fc="#f3e7ea", lw=1.5)
mods = [("Module 1", "Active flow control"), ("Module 2", "Environment monitoring"),
        ("Module 3", "Robotics-integrated data collection"), ("Module 4", "Data-Assimilated Wind Twin")]
yy = fac_top - 0.15
ax.text(XF + WF / 2, yy, "Four modules", fontsize=FS_T, fontweight="bold", color=C4, ha="center", va="top")
yy -= lines_h(1, FS_T) + 0.05
for m, d in mods:
    rbox(XF + 0.2, yy - 0.36, WF - 0.4, 0.36, C4, lw=0.8)
    ax.text(XF + 0.32, yy - 0.18, m, fontsize=FS_B, fontweight="bold", color=C4, va="center")
    ax.text(XF + 1.08, yy - 0.18, d, fontsize=FS_B - 0.4, color=INK, va="center")
    yy -= 0.41
yy -= 0.04
ax.text(XF + WF / 2, yy, "provide three major functionalities", fontsize=FS_T, fontweight="bold", color=C4, ha="center", va="top")
yy -= lines_h(1, FS_T) + 0.05
mfs = [("Major functionality 1", "Advanced atmospheric simulation and\nenvironmental monitoring\n(Modules 1, 2)"),
       ("Major functionality 2", "Robotics-integrated autonomous\nexperimentation\n(Modules 2, 3)"),
       ("Major functionality 3", "Data-Assimilated Wind Twin\n(Modules 2, 4)")]
space = yy - fac_bot - 0.15
hb = (space - 2 * 0.12) / 3
for t, d in mfs:
    rbox(XF + 0.2, yy - hb, WF - 0.4, hb, C4, lw=0.9)
    ax.text(XF + 0.32, yy - 0.1, t, fontsize=FS_B + 0.3, fontweight="bold", color=C4, va="top")
    ax.text(XF + 0.32, yy - 0.1 - lines_h(1, FS_T), d, fontsize=FS_B, color=INK, va="top", linespacing=LS)
    yy -= hb + 0.12

# ---- right: research capacities
caps = [("A", "Structural wind engineering and code development", "Wang, Stathopoulos, Doudak"),
        ("B", "Environmental wind engineering and urban microclimate", "Wang, Ge, Snaiki, Qi"),
        ("C", "Urban turbulence and data assimilation", "Wang, Stathopoulos, Poullis"),
        ("D", "Extreme wind modeling", "Stathopoulos, Romanic, Snaiki"),
        ("E", "Autonomous systems and AI in physical experiments", "Hernandez-Garcia, Wong")]
XR, WR = 9.25, 3.55
hc = ((fac_top - fac_bot) - 4 * 0.12) / 5
yy = fac_top
for k, t, who in caps:
    rbox(XR, yy - hc, WR, hc, C2)
    ax.text(XR + 0.15, yy - 0.1, "Research capacity " + k, fontsize=FS_T, fontweight="bold", color=C2, va="top")
    import textwrap
    ax.text(XR + 0.15, yy - 0.1 - lines_h(1, FS_T), textwrap.fill(t, 38) + "\n(" + who + ")", fontsize=FS_B,
            color=INK, va="top", linespacing=LS)
    yy -= hc + 0.12

# arrows team -> facility -> capacities
ym = (fac_top + fac_bot) / 2
arrow((XL + WL + 0.05, ym), (XF - 0.05, ym), C1, lw=1.6)
arrow((XF + WF + 0.05, ym), (XR - 0.05, ym), C2, lw=1.6)

# ---- bottom: potential expansion through existing links
YB_TOP = fac_bot - 0.55
hbt = 1.0
ax.text(XMAX / 2 + 1.6, YB_TOP + 0.24, "Potential expansion through existing links", fontsize=FS_H, family=SERIF,
        fontweight="bold", color=INK, ha="center", va="center")
rbox(XL, YB_TOP - hbt, 6.0, hbt, GREY, lw=1.0)
ax.text(XL + 0.15, YB_TOP - 0.1, "Research groups of the six team institutions", fontsize=FS_T, fontweight="bold", color=GREY, va="top")
ax.text(XL + 0.15, YB_TOP - 0.1 - lines_h(1, FS_T),
        "Concordia, ÉTS, McGill, Université de Montréal and Mila,\nUniversité de Sherbrooke, University of Ottawa",
        fontsize=FS_B, color=INK, va="top", linespacing=LS)
rbox(6.55, YB_TOP - hbt, XMAX - 0.25 - 6.55, hbt, GREY, lw=1.0)
ax.text(6.7, YB_TOP - 0.1, "Volt-Age Impact project partners", fontsize=FS_T, fontweight="bold", color=GREY, va="top")
ax.text(6.7, YB_TOP - 0.1 - lines_h(1, FS_T),
        "RWDI, National Research Council Canada (NRC),\nEnvironment and Climate Change Canada (ECCC),\nNatural Resources Canada (NRCan)",
        fontsize=FS_B, color=INK, va="top", linespacing=LS)
arrow((XF + WF / 2, fac_bot - 0.03), (XF + WF / 2, YB_TOP + 0.42), GREY, dashed=True)
assert YB_TOP - hbt > 0.25, YB_TOP - hbt
ax.text(XL, YB_TOP + 0.24, "ECR: early-career researcher", fontsize=FS_B - 0.3, color=C3, ha="left", va="center")
fig.savefig(out, dpi=200, facecolor=BG)
print("bottom", YB_TOP - hbt)
