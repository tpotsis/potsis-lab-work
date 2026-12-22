"""Figure 20: the Courant number and the time step.
(a) a fluid particle moving U dt along a row of cells: Co = U dt / dx = 0.5 stays within one cell, Co = 1.5 jumps
    a cell in one time step.
(b) dt = Co dx / U for U = 10 m/s (a model-scale roof-height speed), Co = 0.2 (Potsis and Stathopoulos, 2022),
    0.5 and 1 (maxCo of the case-study controlDict, adjustTimeStep yes); cell sizes of 1:400 LES meshes."""
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 2.9))
a = fig.add_axes([0.01, 0.05, 0.46, 0.88]); a.set_xlim(-0.2, 5.2); a.set_ylim(-0.3, 3.3); a.axis("off")
for row, (Co, col, lab) in enumerate(((0.5, AQUA, "Co = 0.5: moves half a cell"),
                                      (1.5, ORANGE, "Co = 1.5: skips a cell"))):
    y = 2.0 - 1.7 * row
    for i in range(5):
        a.add_patch(Rectangle((i, y), 1, 0.6, fc="#f4f4f4" if i != 1 else "#dfeaf8", ec=INK2, lw=0.8))
        a.plot(i + 0.5, y + 0.3, "o", ms=3, color=INK2)
    a.plot(1.5, y + 0.3, "o", ms=5, color=INK)
    a.add_patch(FancyArrowPatch((1.5, y + 0.3), (1.5 + Co, y + 0.3), arrowstyle="-|>", mutation_scale=10,
                                color=col, lw=1.8, shrinkA=0, shrinkB=0))
    a.text(2.15, y + 0.72, lab, fontsize=8.5, color=col, va="bottom")
    a.text(1.5 + Co / 2, y - 0.05, r"$U\Delta t$", fontsize=8.5, ha="center", va="top", color=col)
a.annotate("", (1, 2.70), (2, 2.70), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.7, mutation_scale=6))
a.text(1.5, 2.95, r"$\Delta x$", fontsize=9, ha="center", va="center")
a.text(3.1, 3.12, r"Co $=U\Delta t/\Delta x$", fontsize=10, ha="left", va="center")
a.text(-0.2, 3.3, "(a)", fontsize=10, weight="bold", va="top")

b = fig.add_axes([0.60, 0.17, 0.38, 0.75])
dx = np.logspace(-4, -1.7, 50)
U = 10.0
for Co, c, ls in ((0.2, BLUE, "-"), (0.5, AQUA, "-"), (1.0, ORANGE, "-")):
    b.loglog(dx * 1e3, Co * dx / U, color=c, lw=1.5, ls=ls, label=f"Co = {Co:g}")
b.axvspan(0.5, 2.0, color=LIGHT, alpha=0.5, lw=0)
b.text(1.0, 1.2e-3, "cells at the\nbuilding, 1:400", fontsize=8, ha="center", color=INK2)
b.set_xlabel(r"Cell size $\Delta x$ (mm)")
b.set_ylabel(r"$\Delta t$ (s)")
b.set_xlim(0.1, 20)
b.legend(loc="lower right", frameon=False, fontsize=8, title="$U$ = 10 m/s", title_fontsize=8)
b.spines[["top", "right"]].set_visible(False)
b.text(-0.27, 1.06, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
save(fig, "fig20_cfl_timestep_v1")
