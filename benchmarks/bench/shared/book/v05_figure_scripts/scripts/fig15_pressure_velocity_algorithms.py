"""Figure 15: SIMPLE, PISO and PIMPLE as flowcharts, with the OpenFOAM keywords that control each loop
(fvSolution: SIMPLE/PISO/PIMPLE dictionaries, relaxationFactors). After Patankar (1980), Issa (1986) and the
OpenFOAM User Guide."""
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 4.6))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(-0.03, 3.15); ax.set_ylim(0, 4.6); ax.axis("off")
W, H = 0.64, 0.34


def box(x, y, s, fc="white", ec=INK, w=W):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - H / 2), w, H, boxstyle="round,pad=0.01,rounding_size=0.04",
                                fc=fc, ec=ec, lw=0.9))
    ax.text(x, y, s, ha="center", va="center", fontsize=7.8, linespacing=1.05)


def down(x, y0, y1):
    ax.add_patch(FancyArrowPatch((x, y0 - H / 2), (x, y1 + H / 2), arrowstyle="-|>", mutation_scale=8,
                                 color=INK2, lw=0.9, shrinkA=0, shrinkB=0))


def loop(x, y0, y1, side, col, label, dx=0.10):
    """Arrow from the box at y0 back up to the box at y1, on the given side (+1 right, -1 left)."""
    xe = x + side * (W / 2)
    xo = xe + side * dx
    ax.plot([xe, xo, xo], [y0, y0, y1], color=col, lw=1.0)
    ax.add_patch(FancyArrowPatch((xo, y1), (xe, y1), arrowstyle="-|>", mutation_scale=8, color=col, lw=1.0,
                                 shrinkA=0, shrinkB=0))
    yl = y0 + 0.25 if label == "yes" else (y0 + y1) / 2
    ax.text(xo + side * 0.015, yl, label, ha="left" if side > 0 else "right", va="center",
            fontsize=7.5, color=col, rotation=0, linespacing=1.0)


cols = {"SIMPLE": 0.50, "PISO": 1.50, "PIMPLE": 2.50}
sub = {"SIMPLE": "steady state (RANS)", "PISO": "transient, Co < 1 (LES)", "PIMPLE": "transient, Co > 1 allowed"}
for n, x in cols.items():
    ax.text(x, 4.47, n, ha="center", va="center", fontsize=10.5, weight="bold")
    ax.text(x, 4.27, sub[n], ha="center", va="center", fontsize=8.5, color=INK2)

ys = [3.85, 3.30, 2.75, 2.20, 1.65, 1.10, 0.55]
# SIMPLE
x = cols["SIMPLE"]
steps = ["Initial guess $p^*$, $\\mathbf{u}^*$", "Momentum predictor\n(under-relaxed, $\\alpha_U$)",
         "Pressure equation", "Correct $\\mathbf{u}$ and $p$\n(relax $p$, $\\alpha_p$)", "Turbulence ($k$, $\\epsilon$)",
         "Residuals below\ntolerance?"]
for i, s in enumerate(steps):
    box(x, ys[i], s, fc="#fdeee6" if i == 5 else "white")
    if i:
        down(x, ys[i - 1], ys[i])
loop(x, ys[5], ys[1], -1, ORANGE, "no", 0.05)
down(x, ys[5], ys[6]); box(x, ys[6], "Converged solution", fc="#e7f6f1")
ax.text(x + W / 2 + 0.02, (ys[5] + ys[6]) / 2, "yes", fontsize=7.5, color=AQUA, va="center")
# PISO
x = cols["PISO"]
steps = ["New time step\n$t+\\Delta t$", "Momentum predictor", "Pressure equation", "Correct $\\mathbf{u}$ (explicit)",
         "Turbulence / SGS", "$t < t_{end}$?"]
for i, s in enumerate(steps):
    box(x, ys[i], s, fc="#fdeee6" if i == 5 else "white")
    if i:
        down(x, ys[i - 1], ys[i])
loop(x, ys[3], ys[2], 1, BLUE, "nCorr-\nectors\n(2 to 3)", 0.05)
loop(x, ys[5], ys[0], -1, INK2, "yes", 0.05)
# PIMPLE
x = cols["PIMPLE"]
steps = ["New time step\n$t+\\Delta t$", "Momentum predictor\n(may be relaxed)", "Pressure equation",
         "Correct $\\mathbf{u}$", "Turbulence / SGS", "Outer loop\nconverged?"]
for i, s in enumerate(steps):
    box(x, ys[i], s, fc="#fdeee6" if i == 5 else "white")
    if i:
        down(x, ys[i - 1], ys[i])
loop(x, ys[3], ys[2], 1, BLUE, "nCorr-\nectors", 0.05)
loop(x, ys[5], ys[1], 1, ORANGE, "no:\nnOuter-\nCorr-\nectors", 0.13)
loop(x, ys[5], ys[0], -1, INK2, "yes", 0.05)
for xc in (1.0, 2.0):
    ax.plot([xc, xc], [0.3, 4.4], color=LIGHT, lw=0.7)
ax.text(1.5, 0.12, "PISO = PIMPLE with nOuterCorrectors 1.  Non-orthogonal meshes add an inner loop on the pressure "
        "equation (nNonOrthogonalCorrectors).", ha="center", va="center", fontsize=7.8, color=INK2)
save(fig, "fig15_pressure_velocity_algorithms_v1")
