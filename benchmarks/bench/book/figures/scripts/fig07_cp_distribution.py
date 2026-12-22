"""Figure 7: mean pressure coefficient on a rectangular building, wind normal to one face.
Data: TPU wind tunnel, high-rise 1:1:2 (0.1 x 0.1 x 0.2 m), 0 deg, file 025 (see fig07_data.py).
The high-rise set has no roof taps: the roof arrows are schematic and carry no value."""
import os
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from bookstyle import *

HERE = os.path.dirname(os.path.abspath(__file__))
m = np.loadtxt(os.path.join(HERE, "../data/tpu112_0deg_meanCp_025.csv"), delimiter=",")
z = np.arange(0.95, 0, -0.1)                # z/H of the rows, top to bottom
W, H = 6.5, 3.7
fig = plt.figure(figsize=(W, H))
CM = LinearSegmentedColormap.from_list("cp", ["#0f4a8f", BLUE, "#a9cdf5", "#ffffff", "#fbd3bd", "#f9a47a", ORANGE])
NORM = TwoSlopeNorm(0, -1.2, 0.8)


def arr(ax, p, q, c, ls="-", s=7):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=s, color=c, lw=0.9, ls=ls, shrinkA=0, shrinkB=0))


# (a) section on the centre line, inches
bx = 2.75
ax = fig.add_axes([0, 0, bx / W, 1])
ax.set(xlim=(0, bx), ylim=(0, H))
ax.axis("off")
x0, x1, y0, h = 1.0, 1.9, 0.72, 1.8
K = 0.62                                    # inches per unit Cp
ax.plot([0.12, bx - 0.05], [y0, y0], color=INK, lw=1.2)
ax.add_patch(Rectangle((x0, y0), x1 - x0, h, fc="#d9d9d9", ec=INK, lw=1.3, zorder=3))
wc, lc = m[:, 2], m[:, 12]                  # middle column of the windward and leeward faces
yy = y0 + z * h
ax.plot(x0 - K * wc, yy, color=ORANGE, lw=1.6)
ax.plot(x1 - K * lc, yy, color=BLUE, lw=1.6)
for y, a, b in zip(yy, wc, lc):
    arr(ax, (x0 - K * a, y), (x0, y), ORANGE)
    arr(ax, (x1, y), (x1 - K * b, y), BLUE)
for f, l in ((0.08, .34), (0.29, .33), (0.5, .29), (0.71, .24), (0.92, .20)):
    x = x0 + f * (x1 - x0)
    arr(ax, (x, y0 + h), (x, y0 + h + l), INK2, (0, (2, 1.5)))
ax.text(1.45, y0 + h + 0.54, "Roof: suction\n(schematic)", ha="center", va="center", fontsize=9, linespacing=1.05)
ax.text(0.92, y0 + h + 0.19, "Windward\n$C_p$ > 0", ha="right", va="center", fontsize=9.5, linespacing=1.1)
ax.text(1.98, y0 + h + 0.19, "Leeward\n$C_p$ < 0", ha="left", va="center", fontsize=9.5, linespacing=1.1)
i, j = wc.argmax(), lc.argmin()
ax.text(x0 + 0.05, yy[i], f"{wc[i]:.2f}", ha="left", va="center", fontsize=9, zorder=5)
ax.text(x1 - 0.05, yy[j], f"$-${abs(lc[j]):.2f}", ha="right", va="center", fontsize=9, zorder=5)
arr(ax, (0.06, y0 + 0.62 * h), (0.42, y0 + 0.62 * h), INK, s=12)
ax.text(0.22, y0 + 0.62 * h + 0.11, "$U$", ha="center", va="center", fontsize=11)
ax.text(1.4, 0.33, r"$C_p = \dfrac{p - p_{\infty}}{\frac{1}{2}\,\rho\,U_{\mathrm{ref}}^2}$", ha="center", va="center", fontsize=12)
ax.text(0.08, H - 0.14, "(a) Centre line", ha="left", va="center", fontsize=10.5, weight="bold")

# (b) four walls, one cell for each tap; true proportions (H = 2B)
w, X, gap = 0.80, 3.02, 0.055
hb = 2 * w
yb = 1.02
fig.text((X - 0.04) / W, 1 - 0.14 / H, "(b) Walls, one cell for each tap", ha="left", va="center", fontsize=10.5, weight="bold")
ax = fig.add_axes([X / W, yb / H, (4 * w + 3 * gap) / W, hb / H])
for k, name in enumerate(("Windward", "Side", "Leeward", "Side")):
    d = m[:, 5 * k:5 * k + 5]
    a = k * (w + gap)
    ax.imshow(d, extent=(a, a + w, 0, 1), cmap=CM, norm=NORM, aspect="auto", interpolation="nearest")
    ax.add_patch(Rectangle((a, 0), w, 1, fc="none", ec=INK, lw=1.1, clip_on=False))
    for r in (0, 2, 4, 6, 8):
        for c in (1, 3):
            v = d[r, c]
            ax.text(a + (c + 0.5) * w / 5, 0.95 - 0.1 * r, f"{v:.1f}".replace("-", "\u2212"), ha="center", va="center",
                    fontsize=8, color="white" if v < -0.62 else INK)
    fig.text((X + a + w / 2) / W, (yb + hb + 0.12) / H, name, ha="center", va="center", fontsize=10)
ax.set(xlim=(0, 4 * w + 3 * gap), ylim=(0, 1))
ax.axis("off")
cb = fig.add_axes([(X + 0.4) / W, 0.62 / H, 2.55 / W, 0.10 / H])
c = fig.colorbar(plt.cm.ScalarMappable(NORM, CM), cax=cb, orientation="horizontal", ticks=[-1.2, -0.8, -0.4, 0, 0.4, 0.8])
c.ax.set_xscale("linear")
c.set_ticks([-1.2, -0.8, -0.4, 0, 0.4, 0.8])
c.outline.set_linewidth(0.6)
c.set_label("Mean pressure coefficient, $C_p$", labelpad=1)
save(fig, "fig07_cp_distribution_v1")
