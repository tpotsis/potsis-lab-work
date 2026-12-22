"""Figure 2 (v2): change of the mean wind profile from open terrain to suburban terrain to the city
centre, drawn on the supervisor's city schematic with the 200 m and 400 m lines (draft v0.3, image3).
Power law U/U_g = (z/z_g)^alpha with the same constants as Figure 3 (ASCE 7-98 type table):
open (C) 1/6.5, 274 m; suburban (B) 1/4, 366 m; urban (A) 1/3, 457 m.
Heights are to scale (linear axis); trees and houses are drawn larger than scale so they are visible.
Buildings are fixed (no random numbers)."""
import numpy as np
from matplotlib.patches import Rectangle, Polygon, Ellipse, FancyArrowPatch
from bookstyle import *

W, H = 6.5, 3.6
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
YL0, YL1 = -95, 545
ax.set_xlim(0, W)
ax.set_ylim(YL0, YL1)
ax.axis("off")
K = (YL1 - YL0) / H                       # m per inch, to draw circles round
X0, X1 = 0.62, 6.42
CITY = "#9b97b4"                          # grey-violet of the supervisor's sketch

# ground and height axis
ax.add_patch(Rectangle((X0, -14), X1 - X0, 14, fc=LIGHT, ec="none"))
ax.plot([X0, X1], [0, 0], color=INK, lw=1.3, zorder=5)
ax.plot([X0, X0], [0, 500], color=INK2, lw=0.8)
for z in range(0, 501, 100):
    ax.plot([X0 - 0.05, X0], [z, z], color=INK2, lw=0.8)
    ax.text(X0 - 0.09, z, str(z), ha="right", va="center", fontsize=9)
ax.text(0.14, 250, "Height above ground, $z$ (m)", rotation=90, ha="center", va="center", fontsize=10)

# the 200 m and 400 m lines of the original sketch
for z in (200, 400):
    ax.plot([X0, X1], [z, z], color="#8c86aa", lw=0.9, zorder=1)
    ax.text(X1 - 0.02, z + 6, f"{z} m", ha="right", va="bottom", fontsize=9, color="#5f5a80")

# terrain zones
B1, B2 = 2.45, 4.20                       # open | suburban | urban
for xa, xb, name in ((X0, B1, "Open terrain\n(Exposure C)"), (B1, B2, "Suburban terrain\n(Exposure B)"),
                     (B2, X1, "City centre\n(Exposure A)")):
    ax.text((xa + xb) / 2, -30, name, ha="center", va="top", fontsize=9.5, linespacing=1.1)
for xb in (B1, B2):
    ax.plot([xb, xb], [-14, -70], color=INK2, lw=0.6)

# open terrain: grass and a few trees
for x in np.arange(0.70, B1 - 0.02, 0.09):
    ax.plot([x, x + 0.015], [0, 5], color="#6d8f5d", lw=0.6, zorder=4)
for x in (1.05, 1.18, 1.80, 2.22):
    ax.plot([x, x], [0, 9], color="#6b5b4b", lw=0.9, zorder=4)
    ax.add_patch(Ellipse((x, 15), 0.09, 0.09 * K, fc="#8fb07c", ec="#5d7a4e", lw=0.5, zorder=4))

# suburban terrain: houses with pitched roofs and trees
for i, x in enumerate(np.arange(B1 + 0.06, B2 - 0.12, 0.21)):
    w, h = 0.13, 11 + 4 * (i % 2)
    ax.add_patch(Rectangle((x, 0), w, h, fc=CITY, ec=INK, lw=0.5, zorder=4))
    ax.add_patch(Polygon([(x - 0.015, h), (x + w / 2, h + 9), (x + w + 0.015, h)], closed=True,
                         fc="#7f7a9c", ec=INK, lw=0.5, zorder=4))
    ax.plot([x + 0.175] * 2, [0, 7], color="#6b5b4b", lw=0.8, zorder=4)
    ax.add_patch(Ellipse((x + 0.175, 12), 0.06, 0.06 * K, fc="#8fb07c", ec="#5d7a4e", lw=0.5, zorder=4))

# city centre: towers rising to the core, heights in m (x, width, height)
for x, w, h in ((4.26, .12, 35), (4.40, .14, 55), (4.56, .12, 80), (4.70, .16, 120), (4.88, .13, 95),
                (5.03, .17, 175), (5.22, .14, 230), (5.38, .16, 150), (5.56, .12, 190), (5.70, .15, 110),
                (5.87, .13, 70), (6.02, .15, 90), (6.19, .12, 45)):
    ax.add_patch(Rectangle((x, 0), w, h, fc=CITY, ec=INK, lw=0.5, alpha=0.9, zorder=2))
ax.plot([5.29, 5.29], [230, 262], color=INK, lw=0.8, zorder=2)        # mast on the tallest tower

# mean wind profiles, same gradient speed U_g in each zone
UG = 1.05
PROF = (("C", 0.95, 1 / 6.5, 274, AQUA, "1/6.5"), ("B", 2.72, 1 / 4, 366, BLUE, "1/4"),
        ("A", 4.48, 1 / 3, 457, ORANGE, "1/3"))
for key, xb, al, zg, col, alab in PROF:
    z = zg * np.linspace(0, 1, 400)**3
    ax.plot([xb, xb], [0, 505], color=col, lw=0.7, zorder=6)
    ax.plot(np.r_[xb + UG * (z / zg)**al, xb + UG], np.r_[z, 505], color=col, lw=2.0, zorder=7)
    for h in (0.12 * zg, 0.35 * zg, 0.65 * zg, zg):
        ax.add_patch(FancyArrowPatch((xb, h), (xb + UG * (h / zg)**al, h), arrowstyle="-|>",
                                     mutation_scale=7, color=col, lw=0.7, shrinkA=0, shrinkB=1, zorder=6))
    ax.plot([xb + UG - 0.07, xb + UG + 0.07], [zg, zg], color=INK, lw=1.0, zorder=8)
    ax.text(xb + UG + 0.09, zg, f"$z_g$ = {zg} m", ha="left", va="center", fontsize=9,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85), zorder=8)
    ax.text(xb + UG + 0.09, zg - 34, f"$\\alpha$ = {alab}", ha="left", va="center",
            fontsize=9, color=col, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85), zorder=8)

# wind direction
ax.add_patch(FancyArrowPatch((0.75, 520), (1.55, 520), arrowstyle="-|>", mutation_scale=12,
                             color=INK2, lw=1.4))
ax.text(1.62, 520, "Wind", ha="left", va="center", fontsize=10)
save(fig, "fig02_abl_structure_v2")
