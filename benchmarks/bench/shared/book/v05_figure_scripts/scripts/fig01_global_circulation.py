"""Figure 1: global atmospheric circulation (schematic).
Redrawn from the figure package script fig01; cell directions corrected:
air rises at 0 and 60 deg, sinks at 30 deg and at the poles."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch
from bookstyle import *

W, H = 6.5, 5.0
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(-2.08, 2.08)
ax.set_ylim(-1.6, 1.6)
ax.set_aspect("equal")
ax.axis("off")
D = np.radians

# globe and latitude circles
ax.add_patch(Circle((0, 0), 1, fc="#f3f6fa", ec=INK, lw=1.4, zorder=1))
for lat in (-60, -30, 0, 30, 60):
    c, s = np.cos(D(lat)), np.sin(D(lat))
    ax.plot([-c, c], [s, s], color=INK2, lw=1.1 if lat == 0 else 0.7,
            ls="-" if lat == 0 else (0, (5, 3)), zorder=2)


def arrow(x, y, color, lw, ms, z=4):
    ax.plot(x[:-2], y[:-2], color=color, lw=lw, zorder=z)
    ax.add_patch(FancyArrowPatch((x[-4], y[-4]), (x[-1], y[-1]), arrowstyle="-|>",
                 mutation_scale=ms, color=color, lw=0.5, zorder=z + 1, shrinkA=0, shrinkB=0))


def wind(x0, y0, x1, y1, color):
    """Surface wind, leaves along the meridian and is turned by the Coriolis effect.
    Drawn in the plane of the figure so that east is always to the right."""
    s = np.linspace(0, 1, 40)
    for sign in (1, -1):
        arrow(x0 + (x1 - x0) * s**1.6, sign * (y0 + (y1 - y0) * s), color, 2.0, 13)


for x in (-0.48, 0.52, 0.80):
    wind(x, 0.45, x - 0.30, 0.09, ORANGE)
wind(-0.74, 0.56, -0.52, 0.80, BLUE)
wind(-0.50, 0.56, -0.26, 0.82, BLUE)
wind(0.25, 0.56, 0.49, 0.82, BLUE)
wind(0.50, 0.55, 0.68, 0.70, BLUE)
wind(-0.06, 0.965, -0.32, 0.895, AQUA)
wind(0.21, 0.955, -0.05, 0.895, AQUA)

for sign, t in ((1, "Northeast\ntrade winds"), (-1, "Southeast\ntrade winds")):
    ax.text(-0.13, sign * 0.25, t, ha="center", va="center", fontsize=10, zorder=6)
    ax.text(0, sign * 0.685, "Westerlies", ha="center", va="center", fontsize=10, zorder=6)

# meridional cells on the right limb (height exaggerated)
R0, R1 = 1.035, 1.20


def cell(a_rise, a_sink, color):
    """Closed loop: rises at a_rise, flows aloft to a_sink, sinks, returns at the surface."""
    pad = 2.2 * np.sign(a_sink - a_rise)
    a, b = a_rise + pad, a_sink - pad
    th = np.linspace(a, b, 40)
    seg = np.linspace(0, 1, 12)
    for sign in (1, -1):
        def P(ang, rad):
            return rad * np.cos(D(ang)), sign * rad * np.sin(D(ang))
        arrow(*P(np.full(12, a), R0 + (R1 - R0) * seg), color, 1.5, 9)
        arrow(*P(th, np.full(40, R1)), color, 1.5, 9)
        arrow(*P(np.full(12, b), R1 - (R1 - R0) * seg), color, 1.5, 9)
        arrow(*P(th[::-1], np.full(40, R0)), color, 1.5, 9)


cell(0, 30, ORANGE)
cell(60, 30, BLUE)
cell(60, 90, AQUA)
for mid, name in ((15, "Hadley cell"), (45, "Ferrel cell"), (75, "Polar cell")):
    for sign in (1, -1):
        ax.text(1.27 * np.cos(D(mid)), sign * 1.27 * np.sin(D(mid)), name,
                ha="left", va="center", fontsize=10)

# polar easterlies: label outside, with a leader
for sign in (1, -1):
    ax.annotate("Polar easterlies", xy=(-0.27, sign * 0.935), xytext=(-0.55, sign * 1.14),
                ha="right", va="center", fontsize=10, zorder=7,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7, shrinkA=2, shrinkB=0))

# latitudes and pressure belts on the left limb
belts = {60: ("60°", "Subpolar low", "rising air"),
         30: ("30°", "Subtropical high", "sinking air"),
         0: ("0°", "Equatorial low (ITCZ)", "rising air")}
for lat, (deg, belt, air) in belts.items():
    for sign in ((1,) if lat == 0 else (1, -1)):
        hemi = "" if lat == 0 else (" N" if sign > 0 else " S")
        ax.text(-np.cos(D(lat)) - (0.11 if lat == 60 else 0.06), sign * (np.sin(D(lat)) + (0.05 if lat == 60 else 0)), f"{deg}{hemi}, {belt}\n({air})",
                ha="right", va="center", fontsize=9, linespacing=1.15)
for sign, n in ((1, "N"), (-1, "S")):
    ax.text(-0.06, sign * 1.33, f"90° {n}, Polar high\n(sinking air)", ha="right", va="center",
            fontsize=9, linespacing=1.15)

# axis and direction of rotation (west to east, seen from outside)
for s in (1, -1):
    ax.plot([0, 0], [s, s * 1.42], color=INK2, lw=1.0, zorder=0)
t = np.linspace(D(200), D(340), 40)
arrow(0.18 * np.cos(t), -1.46 + 0.05 * np.sin(t), INK2, 1.2, 9)
ax.text(0.24, -1.49, "Rotation of the Earth (west to east)", ha="left", va="center",
        fontsize=9, color=INK2)
save(fig, "fig01_global_circulation_v1")
