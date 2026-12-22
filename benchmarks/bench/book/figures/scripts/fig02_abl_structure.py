"""Figure 2: structure of the atmospheric boundary layer (schematic).
Heights are placed on a square-root scale for a typical depth delta = 1000 m, so that the
surface layer and the buildings are visible. Buildings are fixed (no random numbers)."""
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *

DELTA = 1000.0
Y = lambda z: np.sqrt(np.asarray(z, float) / DELTA)
TOP = 1.36
fig = plt.figure(figsize=(6.5, 4.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 6.5)
ax.set_ylim(-0.13, 1.42)
ax.axis("off")
X0, X1 = 0.80, 6.38                       # section limits

for lo, hi, c in ((0, Y(100), "#fdeadf"), (Y(100), 1, "#e6f0fc"), (1, TOP, "#f7f7f7")):
    ax.add_patch(Rectangle((X0, lo), X1 - X0, hi - lo, fc=c, ec="none", zorder=0))
ax.add_patch(Rectangle((X0, -0.045), X1 - X0, 0.045, fc=LIGHT, ec="none"))
ax.plot([X0, X1], [0, 0], color=INK, lw=1.4, zorder=5)
ax.plot([X0, X1], [1, 1], color=INK, lw=1.2)
ax.plot([X0, X1], [Y(100)] * 2, color=INK2, lw=0.9, ls=(0, (5, 3)), zorder=1)

# height axis
for z, t in ((0, "0"), (100, "100"), (200, "200"), (500, "500"), (1000, "1000")):
    ax.plot([X0 - 0.06, X0], [Y(z)] * 2, color=INK2, lw=0.8)
    ax.text(X0 - 0.10, Y(z), t, ha="right", va="center", fontsize=9)
ax.plot([X0, X0], [0, TOP], color=INK2, lw=0.8)
ax.text(0.17, 0.6, "Height above ground, $z$ (m), not to scale", rotation=90, ha="center", va="center", fontsize=10)

# city: (x, width, height in m)
for x, w, h in ((1.62, .13, 12), (1.80, .12, 22), (1.97, .12, 40), (2.13, .13, 75), (2.30, .13, 120),
                (2.47, .15, 200), (2.66, .13, 90), (2.83, .13, 50), (3.0, .13, 25), (3.17, .13, 12)):
    ax.add_patch(Rectangle((x, 0), w, Y(h), fc="#8a8a8a", ec=INK, lw=0.5, zorder=4))


def dim(x, lo, hi, color):
    ax.add_patch(FancyArrowPatch((x, lo), (x, hi), arrowstyle="<|-|>", mutation_scale=9,
                                 color=color, lw=1.2, shrinkA=0, shrinkB=0, zorder=6))


dim(1.0, 0, Y(500), ORANGE)
ax.text(1.09, 0.545, "Wind engineering\nregion ($z$ ≤ 500 m)", ha="left", va="center", fontsize=9.5)

# turbulent eddies: size grows with the distance from the ground
for x, y, r in ((3.52, .075, .035), (3.48, .20, .055), (3.0, .43, .075), (2.75, .66, .10),
                (2.15, .84, .115), (3.28, .85, .125)):
    for a0 in (20, 200):
        a = np.radians(np.linspace(a0, a0 - 140, 40))
        k = (6.5 / 6.5) / (4.4 / 1.55)                  # y units per inch over x units per inch
        px, py = x + r / k * np.cos(a), y + r * np.sin(a)
        ax.plot(px[:-3], py[:-3], color=INK2, lw=0.9, zorder=2)
        ax.add_patch(FancyArrowPatch((px[-6], py[-6]), (px[-1], py[-1]), arrowstyle="-|>", mutation_scale=7,
                                     color=INK2, lw=0.4, shrinkA=0, shrinkB=0, zorder=2))

# mean velocity profile (power law up to delta, constant above)
XU, UG = 3.75, 1.05
z = 1000 * np.linspace(0, 1, 500)**6
ax.plot(XU + UG * (z / 1000)**0.25, Y(z), color=BLUE, lw=2.2, zorder=5)
ax.plot([XU + UG] * 2, [1, TOP - 0.03], color=BLUE, lw=2.2, zorder=5)
ax.plot([XU, XU], [0, TOP - 0.03], color=BLUE, lw=0.8, zorder=3)
for h in (20, 100, 260, 500, 780, 1000):
    ax.add_patch(FancyArrowPatch((XU, Y(h)), (XU + UG * (h / 1000)**0.25, Y(h)), arrowstyle="-|>",
                                 mutation_scale=8, color=BLUE, lw=0.8, shrinkA=0, shrinkB=1, zorder=4))
ax.add_patch(FancyArrowPatch((XU, 1.2), (XU + UG, 1.2), arrowstyle="-|>", mutation_scale=8, color=BLUE,
                             lw=0.8, shrinkA=0, shrinkB=1, zorder=4))
ax.text(XU + UG / 2, 1.255, "$U_g$", ha="center", va="center", fontsize=11)
ax.text(XU + 0.44, 0.785, "$U(z)$", ha="center", va="center", fontsize=11)

# layer names on the right
XT = 4.98
for y, name, sub in ((1.2, "Free atmosphere", "geostrophic wind, no effect\nof surface friction"),
                     (0.68, "Ekman (outer) layer", "friction and Coriolis effect,\nwind direction turns\nwith height"),
                     (0.18, "Surface layer", "about 0.1$\\delta$, 50 to 200 m,\nlogarithmic mean profile")):
    n = sub.count("\n") + 1
    ax.text(XT, y + 0.035 * n, name, ha="left", va="center", fontsize=10.5, weight="bold")
    ax.text(XT, y + 0.035 * n - 0.045, sub, ha="left", va="top", fontsize=9, linespacing=1.15)
ax.text(1.0, 1.045, "Top of the ABL, $\\delta$ ≈ 1 to 2 km (1 km drawn)", ha="left", va="center", fontsize=9.5)
save(fig, "fig02_abl_structure_v1")
