"""Module 4 closed-loop diagram for 03 (Figure 5). Colours follow Figure 1 (Concordia_CFI_v7)."""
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

fig = plt.figure(figsize=(6.5, 4.2), dpi=200, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 13); ax.set_ylim(0, 8.4); ax.axis("off")


def box(x, y, w, h, col, title, body, fill="white", lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fill, ec=col, lw=lw))
    ax.text(x + 0.14, y + h - 0.16, title, color=col, fontsize=6.6, fontweight="bold", va="top", ha="left")
    ax.text(x + 0.14, y + h - 0.50, body, color=INK, fontsize=5.6, va="top", ha="left", linespacing=1.35)


def arrow(p, q, col, dashed=False, rad=0.0, lw=1.1, label=None, lxy=None, lcol=None):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, color=col, lw=lw,
                                 linestyle=(0, (3, 2)) if dashed else "-",
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=1, shrinkB=1))
    if label:
        ax.text(*lxy, label, color=lcol or col, fontsize=5.3, ha="center", va="center", style="italic",
                bbox=dict(fc=BG, ec="none", pad=0.6))


# column headers
ax.text(1.95, 8.05, "Measurements", fontsize=7.2, family=SERIF, color=INK, ha="center", fontweight="bold")
ax.text(6.5, 8.05, "Module 4 on the GPU server (4a, 4b)", fontsize=7.2, family=SERIF, color=C4, ha="center", fontweight="bold")
ax.text(11.05, 8.05, "Commands and outputs", fontsize=7.2, family=SERIF, color=INK, ha="center", fontweight="bold")

# Module 4 frame
ax.add_patch(FancyBboxPatch((4.3, 0.55), 4.4, 7.2, boxstyle="round,pad=0.02,rounding_size=0.2",
                            fc="#f3e9ec", ec=C4, lw=1.4))
ax.text(6.5, 0.75, "4 × NVIDIA H200, real-time control and data acquisition software",
        fontsize=5.4, color=C4, ha="center", va="center")

rows = [  # y of box bottom, height
    (5.95, 1.55), (3.4, 1.55), (0.95, 1.55)]
W = 3.3

# Row 1: inflow loop (Pillar 1)
y, h = rows[0]
box(0.3, y, W, h, C1, "Inflow (1c)", "5 multi-hole probes at the\nturntable entrance: mean velocity,\nturbulence intensity, length\nscale, spectra")
box(4.55, y, 3.9, h, C4, "Reinforcement learning (Pillar 1)", "Compares the inflow with the target\nprofile (code exposure, field data,\ngust signature) and sets the\nnext grid and roughness pattern")
box(9.4, y, W, h, C1, "Inflow control (1a, 1b)", "100 flaps of the active grid\n72 motorized roughness elements\n(172 actuators)")
# Row 2: sampling loop (Pillar 2)
y, h = rows[1]
box(0.3, y, W, h, C3, "Flow around the model", "14-hole probes on the arms (3b)\nProCAP mean velocity maps (2a)\nCamera check of positions (3c)")
box(4.55, y, 3.9, h, C4, "Active learning (Pillar 2)", "Selects the next measurement\npoints where the expected\ninformation gain is highest,\nwithin reach and collision limits")
box(9.4, y, W, h, C3, "Robotic arms (3a)", "2 × FANUC CRX-30iA move the\nprobes to the selected points;\none arm can stay fixed as a\nreference")
# Row 3: assimilation (Pillar 3)
y, h = rows[2]
box(0.3, y, W, h, C2, "All observations", "Probe statistics (1c, 3b)\nProCAP mean velocity maps (2a)\nMulti-view smoke images (2b, 3c)")
box(4.55, y, 3.9, h, C4, "Neural field (Pillar 3)", "Fits one continuous 3D field to all\nobservations, with the governing\nequations as soft constraints")
box(9.4, y, W, h, C4, "DAWT database", "Each scenario stored with inflow,\nmorphology and wind direction;\nphase-averaged events; public\nreleases for CWE validation and ML", fill="#fbf3f5")

# measurement arrows (solid) and command arrows (dashed), as in Figure 1
for (y, h), col in zip(rows[:2], [C1, C3]):
    ym = y + h / 2
    arrow((3.6, ym), (4.55, ym), col)
    arrow((8.45, ym), (9.4, ym), col, dashed=True)
ym = rows[2][0] + rows[2][1] / 2
arrow((3.6, ym), (4.55, ym), C2)
arrow((8.45, ym), (9.4, ym), C4)

# loop closures through the tunnel flow (routed below each row)
for (y, h), col, lab in zip(rows[:2], [C1, C3], ["new inflow in the tunnel", "probes moved to new points"]):
    yl = y - 0.32
    ax.plot([11.05, 11.05, 1.95], [y, yl, yl], color=col, lw=0.8)
    arrow((1.95, yl), (1.95, y), col, lw=0.8)
    ax.text(10.9, yl - 0.02, lab, color=col, fontsize=5.3, ha="right", va="center", style="italic",
            bbox=dict(fc=BG, ec="none", pad=0.6))

# links between loops (grey, inside Module 4)
arrow((5.6, rows[0][0]), (5.6, rows[1][0] + rows[1][1]), GREY, lw=0.8)
ax.text(5.7, rows[0][0] - 0.62, "verified inflow starts each campaign", fontsize=5.0, color=GREY, ha="left", va="center", style="italic")
arrow((5.6, rows[1][0]), (5.6, rows[2][0] + rows[2][1]), GREY, lw=0.8)
ax.text(5.7, rows[1][0] - 0.62, "each measurement enters the DAWT", fontsize=5.0, color=GREY, ha="left", va="center", style="italic")

# legend
ax.plot([0.35, 0.85], [0.35, 0.35], color=INK, lw=1); ax.annotate("", (0.9, 0.35), (0.8, 0.35), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
ax.text(1.0, 0.35, "Measurements", fontsize=5.6, va="center")
ax.plot([2.6, 3.1], [0.35, 0.35], color=INK, lw=1, linestyle=(0, (3, 2))); ax.annotate("", (3.15, 0.35), (3.05, 0.35), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1))
ax.text(3.25, 0.35, "Control commands", fontsize=5.6, va="center")

fig.savefig(out, dpi=200, facecolor=BG)
