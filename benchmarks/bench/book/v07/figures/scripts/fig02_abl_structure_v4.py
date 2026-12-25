"""Figure 2 (v4, zone A renamed Urban Exposure by the supervisor): change of the mean wind profile from open terrain to suburban terrain to the city
centre, drawn ON TOP of the supervisor's own city picture (draft v0.3, media/image3.png), which is
used unchanged (no crop, no recolour, native aspect ratio).
Vertical scale taken from the picture: the 400 m line is at pixel row 33 and the 200 m line at row 226
(193 px per 200 m), thus the bottom edge (row 418) is z = 1 m and the top edge (row 0) is z = 434 m.
Profiles: power law U/U_g = (z/z_g)^alpha with the constants of Figure 3:
open (C) 1/6.5, 274 m; suburban (B) 1/4, 366 m; urban (A) 1/3, 457 m."""
import os
import numpy as np
import matplotlib.patheffects as pe
from matplotlib.patches import FancyArrowPatch
from PIL import Image
from bookstyle import *

IMG = "/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/draft/media/media/image3.png"
im = np.asarray(Image.open(IMG).convert("RGB"))
NY, NX = im.shape[:2]                          # 418 x 1113
MPP = 200.0 / 193.0                            # m per pixel row
Z = lambda row: 200.0 + (226.0 - row) * MPP    # pixel edge row -> height (m)
ZB, ZT = Z(NY), Z(0)                           # 1.0 m, 434.2 m

XL, XR, YB, YT = -150, NX + 8, -62, 535        # data limits: x in pixels, y in m
W = 6.5
H = W * (YT - YB) / MPP / (XR - XL)           # keeps the picture at its own aspect ratio
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(XL, XR)
ax.set_ylim(YB, YT)
ax.axis("off")
ax.imshow(im, extent=[0, NX, ZB, ZT], aspect="auto", interpolation="lanczos", zorder=0)

# height axis, left of the picture
XA = -14
ax.plot([XA, XA], [0, 500], color=INK2, lw=0.8)
for z in range(0, 501, 100):
    ax.plot([XA - 8, XA], [z, z], color=INK2, lw=0.8)
    ax.text(XA - 13, z, str(z), ha="right", va="center", fontsize=9)
ax.text(-128, 250, "Height above ground, $z$ (m)", rotation=90, ha="center", va="center", fontsize=10)

# terrain zones under the picture
B1, B2 = 295, 508
for xa, xb, name in ((0, B1, "Open terrain\n(Exposure C)"), (B1, B2, "Suburban terrain\n(Exposure B)"),
                     (B2, NX, "Urban Exposure\n(Exposure A)")):
    ax.text((xa + xb) / 2, -8, name, ha="center", va="top", fontsize=9.5, linespacing=1.1)
for xb in (B1, B2):
    ax.plot([xb, xb], [-4, -55], color=INK2, lw=0.6)

# mean wind profiles, same gradient speed U_g in each zone
UG = 160                                       # profile width at z_g, pixels
PROF = ((72, 1 / 6.5, 274, AQUA, "1/6.5"), (368, 1 / 4, 366, BLUE, "1/4"),
        (600, 1 / 3, 457, ORANGE, "1/3"))
for xb, al, zg, col, alab in PROF:
    z = zg * np.linspace(0, 1, 400)**3
    ax.plot([xb, xb], [0, 505], color=col, lw=0.9, zorder=6)
    ax.plot(np.r_[xb + UG * (z / zg)**al, xb + UG], np.r_[z, 505], color=col, lw=2.2, zorder=7,
            path_effects=[pe.withStroke(linewidth=3.2, foreground="white")])
    for h in (0.12 * zg, 0.35 * zg, 0.65 * zg, zg):
        ax.add_patch(FancyArrowPatch((xb, h), (xb + UG * (h / zg)**al, h), arrowstyle="-|>",
                                     mutation_scale=7, color=col, lw=0.9, shrinkA=0, shrinkB=1,
                                     zorder=6))
    ax.plot([xb + UG - 12, xb + UG + 12], [zg, zg], color=INK, lw=1.0, zorder=8)
    ax.text(xb + UG + 16, zg, f"$z_g$ = {zg} m", ha="left", va="center", fontsize=9,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85), zorder=8)
    ax.text(xb + UG + 16, zg + 33, f"$\\alpha$ = {alab}", ha="left", va="center",
            fontsize=9, color=col, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85), zorder=8)

# wind direction
ax.add_patch(FancyArrowPatch((10, 515), (130, 515), arrowstyle="-|>", mutation_scale=12,
                             color=INK2, lw=1.4))
ax.text(142, 515, "Wind", ha="left", va="center", fontsize=10)
save(fig, "fig02_abl_structure_v4")
