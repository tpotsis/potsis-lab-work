"""Figure 17: RANS vs LES vs experiment, surface-mounted cube in a channel (Re_H = 40,000).
Published numbers only, no invented flow fields:
Rottach-Egern LES workshop (Rodi et al., 1997, JWEIA 69-71, 55-75), Table 1 of the ERCOFTAC KB wiki UFR 3-14 Evaluation
page (https://www.kbwiki.ercoftac.org/w/index.php?title=UFR_3-14_Evaluation): front separation x_F, roof reattachment
x_T and rear reattachment x_R, in cube heights H. Experiment: Martinuzzi and Tropea (1993): x_F 1.040, no roof
reattachment, x_R 1.612.
(a) symmetry plane, sketch drawn to the published lengths (experiment vs standard k-eps); (b) all models."""
import numpy as np
from matplotlib.patches import Rectangle
from bookstyle import *

rows = [  # label, xF, xT, xR, kind
    ("Experiment, Martinuzzi and Tropea (1993)", 1.040, None, 1.612, "exp"),
    ("LES, Smagorinsky (UKAHY3)", 1.287, None, 1.696, "les"),
    ("LES, dynamic (UKAHY4)", 0.998, None, 1.432, "les"),
    ("LES, Smagorinsky (UBWM2)", 0.808, 0.837, 1.722, "les"),
    ("LES, Smagorinsky (IIS-KOBA)", 0.835, 0.814, 1.652, "les"),
    (r"RANS, standard $k$-$\epsilon$", 0.651, 0.432, 2.182, "rans"),
    (r"RANS, Kato-Launder $k$-$\epsilon$", 0.650, None, 2.728, "rans"),
    (r"RANS, two-layer $k$-$\epsilon$", 0.950, None, 2.731, "rans"),
    (r"RANS, $v^2$-$f$ unsteady", 0.732, None, 1.876, "rans"),
    (r"RANS, $v^2$-$f$ steady", 0.640, None, 3.315, "rans"),
]
COL = {"exp": INK, "les": BLUE, "rans": ORANGE}

fig = plt.figure(figsize=(6.5, 5.0))
a = fig.add_axes([0.01, 0.56, 0.98, 0.43])
b = fig.add_axes([0.375, 0.08, 0.60, 0.42])


def bez(p0, p1, p2, p3, n=80):
    s = np.linspace(0, 1, n)[:, None]
    return ((1 - s)**3 * p0 + 3 * (1 - s)**2 * s * p1 + 3 * (1 - s) * s**2 * p2 + s**3 * p3).T


def arc(x0, x1, h, n=60):  # half ellipse on the ground or on the roof
    th = np.linspace(np.pi, 0, n)
    return (x0 + x1) / 2 + (x1 - x0) / 2 * np.cos(th), h * np.sin(th)


# experiment (solid, black) and standard k-eps (dashed, orange); cube 0 <= x <= 1, 0 <= z <= 1
a.add_patch(Rectangle((0, 0), 1, 1, fc="#e3e3e3", ec=INK, lw=1.0, zorder=3))
for xF, xT, xR, c, ls, lab in ((1.040, None, 1.612, INK, "-", "Experiment"),
                               (0.651, 0.432, 2.182, ORANGE, (0, (4, 2)), r"Standard $k$-$\epsilon$")):
    x, z = arc(-xF, 0, 0.28 if c == INK else 0.22)
    a.plot(x, z, color=c, ls=ls, lw=1.3, label=lab)
    if xT is None:  # shear layer leaves the front edge and lands behind the cube
        x, z = bez(np.r_[0, 1], np.r_[0.35, 1.30], np.r_[1.0 + 0.45 * xR, 1.25], np.r_[1 + xR, 0])
    else:  # roof bubble to x_T, then from the rear edge to x_R
        xr, zr = arc(0, xT, 0.12)
        a.plot(xr, zr + 1, color=c, ls=ls, lw=1.3)
        x, z = bez(np.r_[1, 1], np.r_[1.25, 1.05], np.r_[1 + 0.6 * xR, 0.9], np.r_[1 + xR, 0])
    a.plot(x, z, color=c, ls=ls, lw=1.3)
    a.plot([-xF, 1 + xR], [0, 0], "v", color=c, ms=5, zorder=4)
a.annotate("", (-1.04, -0.16), (0, -0.16), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
a.text(-0.52, -0.20, "$x_F$ = 1.04$H$", fontsize=8.5, ha="center", va="top")
a.annotate("", (1, -0.16), (2.612, -0.16), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.8))
a.text(1.81, -0.20, "$x_R$ = 1.61$H$", fontsize=8.5, ha="center", va="top")
a.annotate("", (1, -0.52), (3.182, -0.52), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=0.8))
a.text(2.09, -0.56, "$x_R$ = 2.18$H$", fontsize=8.5, ha="center", va="top", color=ORANGE)
a.text(0.22, 1.22, "$x_T$ = 0.43$H$\n(roof reattachment)", fontsize=8, color=ORANGE, ha="left", va="bottom")
a.text(1.55, 1.30, "no roof reattachment\nin the experiment", fontsize=8, color=INK, ha="left", va="bottom")
a.text(0.5, 0.5, "Cube", fontsize=9, ha="center", va="center", zorder=5)
a.plot([-2.6, 4.2], [0, 0], color=INK, lw=1.2)
a.annotate("", (-1.85, 1.45), (-2.5, 1.45), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3))
a.text(-1.80, 1.45, "Flow, $Re_H$ = 40,000", fontsize=9, color=BLUE, va="center")
a.legend(loc="upper right", frameon=False, fontsize=8.5)
a.set_xlim(-2.6, 4.2); a.set_ylim(-0.85, 1.75); a.set_aspect("equal"); a.axis("off")
a.text(-2.6, 1.75, "(a)", fontsize=10, weight="bold", va="top")
a.text(4.2, -0.85, "symmetry plane, sketch to the published lengths", fontsize=7.5, color=INK2, ha="right", va="bottom")

y = np.arange(len(rows))[::-1]
b.axvline(1.040, color=INK, lw=0.8, ls=(0, (3, 2)))
b.axvline(1.612, color=INK, lw=0.8, ls=(0, (3, 2)))
for yi, (lab, xF, xT, xR, k) in zip(y, rows):
    b.plot([xF, xR], [yi, yi], color=LIGHT, lw=1.0, zorder=1)
    b.plot(xF, yi, "o", mfc="white", mec=COL[k], ms=5, zorder=3)
    b.plot(xR, yi, "o", color=COL[k], ms=5, zorder=3)
b.set_yticks(y); b.set_yticklabels([r[0] for r in rows], fontsize=8)
for tl, r in zip(b.get_yticklabels(), rows):
    tl.set_color(COL[r[4]])
b.set_xlim(0.4, 3.5); b.set_ylim(-0.6, len(rows) - 0.4)
b.set_xlabel(r"Length / $H$")
b.plot([], [], "o", mfc="white", mec=INK2, ls="", label="front separation $x_F$")
b.plot([], [], "o", color=INK2, ls="", label="rear reattachment $x_R$")
b.legend(loc="upper right", frameon=False, fontsize=8)
b.spines[["top", "right"]].set_visible(False)
b.text(-0.58, 1.02, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
save(fig, "fig17_rans_les_experiment_v1")
