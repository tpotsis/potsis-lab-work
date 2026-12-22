"""Figure 10: the Concordia boundary layer wind tunnel, after Potsis and Stathopoulos (2022), Buildings 12, 788,
Fig. 1 (CC BY). Facts from that paper: open return circuit, 12.00 m long, 1.80 m wide, roof height 1.40 to
1.80 m, fan up to 14 m/s, eight roughness blocks of 1.20 m (9.60 m), stations PO, A, B, C, EP at 0, 0.20, 0.60,
1.25 and 1.80 m after PO, PO 0.40 m after the carpet, turntable 1.20 m, scale 1:400, velocity in the lowest
0.45 m at 19 heights. Cobra probe 1000 Hz and pressures 300 Hz: Potsis (2024) thesis, Ch. 4.
(a) whole tunnel, heights exaggerated 1.5 times; (b) testing section to scale. Roughness heights schematic."""
import numpy as np
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 4.5))
A = fig.add_axes([0, 0.50, 1, 0.50])
B = fig.add_axes([0, 0.0, 1, 0.47])
A.set_xlim(-2.75, 12.45); A.set_ylim(-0.98, 2.40)
B.set_xlim(9.30, 12.20); B.set_ylim(-0.33, 0.62)
for ax in (A, B):
    ax.axis("off")
PO = 10.0
ST = {"PO": PO, "A": PO + 0.20, "B": PO + 0.60, "C": PO + 1.25, "EP": PO + 1.80}
TT = (ST["C"] - 0.60, ST["C"] + 0.60)


def dim(ax, x0, x1, y, txt, fs=8.5, above=True):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="<|-|>", mutation_scale=6, color=INK2,
                                 lw=0.7, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, y + (0.03 if above else -0.03), txt, ha="center", va="bottom" if above else "top",
            fontsize=fs, bbox=dict(fc="white", ec="none", pad=0.4))


def arrow(ax, p0, p1, col=INK2, lw=1.2, ms=10):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                 shrinkA=0, shrinkB=0))


# ---------------- (a) whole tunnel ----------------
A.add_patch(Rectangle((0, -0.08), 12, 0.08, fc=LIGHT, ec="none"))
A.plot([0, 12], [0, 0], color=INK, lw=1.2)
A.plot([0, 12], [1.8, 1.8], color=INK, lw=1.2)
A.plot([0, 12], [1.4, 1.4], color=INK2, lw=0.8, ls=(0, (4, 3)))
A.text(4.8, 1.6, "Roof adjustable, 1.40 to 1.80 m", ha="center", va="center", fontsize=9)
A.text(6.0, 2.13, "Test section 12.00 m long, 1.80 m wide, open return circuit", ha="center", va="center",
       fontsize=9.5)
# fan and contraction
A.add_patch(Rectangle((-2.55, 0.10), 1.15, 1.60, fc="#eeeeee", ec=INK, lw=1.0))
A.add_patch(Polygon([(-1.40, 0.10), (0, 0), (0, 1.8), (-1.40, 1.70)], closed=True, fc="#f6f6f6", ec=INK, lw=1.0))
for s in (1, -1):
    A.add_patch(Polygon([(-1.975, 0.9), (-1.975 + 0.32, 0.9 + s * 0.30), (-1.975 + 0.08, 0.9 + s * 0.42)],
                        closed=True, fc=INK2, ec="none"))
A.plot([-1.975, -1.975], [0.55, 1.25], color=INK, lw=1.0)
A.text(-1.975, 0.30, "Fan", ha="center", va="center", fontsize=9)
arrow(A, (-1.1, 0.9), (0.5, 0.9), BLUE, 1.6, 12)
A.text(0.62, 0.9, "$U$ ≤ 14 m/s", ha="left", va="center", fontsize=9, color=BLUE)
arrow(A, (12.0, 0.9), (12.42, 0.9), INK2, 1.2, 9)
# roughness carpet: eight blocks of 1.20 m, taller elements near the fan
for b in range(8):
    h = 0.13 if b < 4 else 0.07
    for k in range(4):
        A.add_patch(Rectangle((b * 1.2 + 0.12 + k * 0.28, 0), 0.10, h, fc=INK2, ec="none"))
A.text(4.8, 0.30, "Roughness elements", ha="center", va="bottom", fontsize=9)
# stations, model, zoom box
for n, x in ST.items():
    A.plot([x, x], [0, 0.55], color=INK2, lw=0.5, ls=(0, (2, 2)))
A.add_patch(Rectangle((ST["C"] - 0.05, 0), 0.10, 0.20, fc=ORANGE, ec=INK, lw=0.5))
A.add_patch(Rectangle((9.30, -0.02), 2.90, 0.66, fc="none", ec=INK, lw=0.7, ls=(0, (3, 2))))
A.text(9.30, 0.70, "(b)", ha="left", va="bottom", fontsize=9.5, weight="bold")
dim(A, 0, 1.2, -0.30, "1.20 m", above=False)
dim(A, 1.2, 2.4, -0.30, "1.20 m", above=False)
dim(A, 0, 9.6, -0.58, "9.60 m, 8 blocks of roughness", above=False)
dim(A, 0, 12.0, -0.86, "12.00 m", above=False)
A.text(-2.70, 2.30, "(a)", ha="left", va="top", fontsize=10, weight="bold")
A.text(12.40, -0.60, "heights\n×1.5", ha="right", va="center", fontsize=8, color=INK2)

# ---------------- (b) testing section, to scale ----------------
B.add_patch(Rectangle((9.30, -0.04), 2.90, 0.04, fc=LIGHT, ec="none"))
B.add_patch(Rectangle((TT[0], -0.04), TT[1] - TT[0], 0.04, fc="#9a9a9a", ec=INK, lw=0.6))
B.plot([9.30, 12.20], [0, 0], color=INK, lw=1.2)
for x in (9.36, 9.46, 9.56):                                      # end of the carpet
    B.add_patch(Rectangle((x - 0.015, 0), 0.03, 0.035, fc=INK2, ec="none"))
for n, x in ST.items():
    B.plot([x, x], [0.30 if n == "C" else 0, 0.50], color=INK2, lw=0.6, ls=(0, (2, 2)))
    B.text(x + (0.015 if n == "A" else 0), 0.515, n, ha="left" if n == "A" else "center", va="bottom",
           fontsize=9, weight="bold")
B.text(9.38, 0.50, "Flow", ha="left", va="center", fontsize=9, color=BLUE)
arrow(B, (9.53, 0.50), (9.74, 0.50), BLUE, 1.4, 10)
# mean profile at PO, 19 heights in the lowest 0.45 m, open terrain alpha 0.14 (Buildings 2022)
zz = np.linspace(0.012, 0.45, 19)
z = np.linspace(0, 0.47, 200)
B.plot(PO + 0.45 * (z / 0.45)**0.14, z, color=BLUE, lw=1.6)
B.plot(PO + 0.45 * (zz / 0.45)**0.14, zz, "o", ms=2.6, mfc="white", mec=BLUE, mew=0.8)
B.text(PO + 0.49, 0.40, "$U(z)$ at PO,\n19 heights in\nthe lowest 0.45 m", ha="left", va="center",
       fontsize=8.5, color=BLUE, linespacing=1.1,
       bbox=dict(fc="white", ec="none", pad=0.5))
# cobra probe on its traverse, upstream of PO
xp = PO
B.plot([xp, xp], [0.22, 0.49], color=INK, lw=1.6)
B.plot([xp - 0.07, xp], [0.22, 0.22], color=INK, lw=1.2)
B.text(xp - 0.03, 0.30, "Cobra probe\non traverse,\n1000 Hz", ha="right", va="center", fontsize=8.5,
       linespacing=1.1)
# model with taps, tubes to the scanner under the floor
xc = ST["C"]
B.add_patch(Rectangle((xc - 0.05, 0), 0.10, 0.20, fc="#fbd6c2", ec=INK, lw=0.8, zorder=3))
for h in (0.04, 0.09, 0.14, 0.18):
    B.plot(xc - 0.05, h, "o", ms=2.4, color=INK, zorder=4)
B.text(xc, 0.215, "Model, 1:400", ha="center", va="bottom", fontsize=8.5,
       bbox=dict(fc="white", ec="none", pad=0.3))
for dx in (-0.02, 0.0, 0.02):
    B.plot([xc + dx, xc + dx], [0.01, -0.20], color=INK2, lw=0.6)
B.add_patch(Rectangle((xc - 0.27, -0.29), 0.54, 0.09, fc="#eeeeee", ec=INK, lw=0.7))
B.text(xc, -0.245, "Pressure scanner, 300 Hz", ha="center", va="center", fontsize=8)
B.text(xc - 0.065, 0.11, "pressure\ntaps", ha="right", va="center", fontsize=8, linespacing=1.0)
dim(B, TT[0], TT[1], -0.10, "", above=False)
B.text(TT[0] - 0.03, -0.10, "Turntable, 1.20 m", ha="right", va="center", fontsize=8.5)
B.text(9.32, -0.10, "end of the carpet\n0.40 m before PO", ha="left", va="center", fontsize=8,
       linespacing=1.0)
B.text(12.18, -0.30, "to scale", ha="right", va="bottom", fontsize=8, color=INK2)
B.text(9.32, 0.62, "(b)", ha="left", va="top", fontsize=10, weight="bold")
save(fig, "fig10_wind_tunnel_v1")
