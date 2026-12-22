"""Figure 8: vortex shedding and the Strouhal number.
(a) schematic von Karman street behind a square cylinder in smooth flow (St = 0.13, Lyn et al. 1995).
(b), (c) measured across-wind force coefficient of the TPU high-rise 1:1:2 model, 0 deg, file 025
(see fig08_data.py): time history and spectrum (Welch, 16 Hann segments of 2.05 s, full record 32.8 s)."""
import os
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *

HERE = os.path.dirname(os.path.abspath(__file__))
t, CD, CL = np.loadtxt(os.path.join(HERE, "../data/tpu112_0deg_CL_025.csv"), delimiter=",", unpack=True)
fn, S = np.loadtxt(os.path.join(HERE, "../data/tpu112_0deg_CL_psd_025.csv"), delimiter=",", unpack=True)
B, U = 0.1, 10.96
ST = fn[np.argmax(S / fn)]                    # peak of S itself, as in fig08_data.py

W, H = 6.5, 4.8
fig = plt.figure(figsize=(W, H))


def arr(ax, p, q, c, s=8, lw=0.9):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=s, color=c, lw=lw, shrinkA=0, shrinkB=0))


# (a) schematic street, axes in units of D
ax = fig.add_axes([0.0, 0.55, 1.0, 0.45])
ax.set(xlim=(-3.3, 15.2), ylim=(-2.7, 2.6), aspect="equal")
ax.axis("off")
ax.add_patch(Rectangle((-0.5, -0.5), 1, 1, fc="#d9d9d9", ec=INK, lw=1.3, zorder=3))
for y in (-1.6, -0.8, 0.0, 0.8, 1.6):
    arr(ax, (-2.6, y), (-1.4, y), INK2)
ax.text(-2.7, 0.0, "$U$", ha="right", va="center", fontsize=11)
# separated shear layers from the windward corners, rolling up into the first vortices
s = np.linspace(0, 1, 60)
for sg, c in ((1, ORANGE), (-1, BLUE)):
    xs = -0.5 + 2.6 * s
    ys = sg * (0.5 + 0.35 * np.sin(np.pi * s * 0.9))
    ax.plot(xs, ys, color=c, lw=1.2)
# vortices: upper row clockwise (orange), lower row counter-clockwise (blue), staggered by lambda/2
LAM, A0 = 5.0, 0.55
for k in range(4):
    up = k % 2 == 0
    cx, cy = 2.9 + k * LAM / 2, (A0 if up else -A0) * (1 + 0.12 * k)
    r0 = 0.48 + 0.06 * k
    th = np.linspace(0.6, 3.4 * np.pi, 200)
    r = r0 * th / th[-1]
    sg = -1 if up else 1                      # clockwise above, counter-clockwise below
    x, y = cx + r * np.cos(sg * th), cy + r * np.sin(sg * th)
    c = ORANGE if up else BLUE
    ax.plot(x[:-4], y[:-4], color=c, lw=1.1, alpha=1 - 0.1 * k)
    arr(ax, (x[-6], y[-6]), (x[-1], y[-1]), c, s=7)
    if k < 2:
        ax.plot(cx, cy, "o", ms=2, color=c)
ax.plot([2.9, 2.9], [0.55, 1.6], color=INK2, lw=0.6)
ax.plot([2.9 + LAM, 2.9 + LAM], [0.55 * 1.24, 1.6], color=INK2, lw=0.6)
ax.add_patch(FancyArrowPatch((2.9, 1.5), (2.9 + LAM, 1.5), arrowstyle="<|-|>", mutation_scale=7, color=INK, lw=0.8))
ax.text(2.9 + LAM / 2, 1.6, r"$\lambda = U_c / f_s$", ha="center", va="bottom", fontsize=10)
ax.text(2.0, -2.2, "Upper shear layer: clockwise vortices; lower shear layer: counter-clockwise.\n"
        "They are shed alternately at the frequency $f_s$; $U_c$ is their convection velocity.",
        ha="left", va="center", fontsize=9, color=INK2, linespacing=1.15)
ax.text(13.3, 1.55, r"$St = \dfrac{f_s D}{U}$", ha="center", va="center", fontsize=12)
ax.text(13.3, 0.15, "Square cylinder,\nsmooth flow:\n$St$ = 0.13\n(Lyn et al., 1995)", ha="center", va="center",
        fontsize=9, linespacing=1.15)
ax.text(0.5, -0.85, "$D$", ha="center", va="top", fontsize=10)
ax.text(-3.25, 2.45, "(a) Vortex street behind a square cylinder (schematic)", ha="left", va="center",
        fontsize=10.5, weight="bold")

# (b) measured C_L time history
bx = fig.add_axes([0.095, 0.09, 0.50, 0.36])
tau = t * U / B
m = tau <= 100
bx.plot(tau[m], CL[m], color=BLUE, lw=0.7)
bx.axhline(0, color=INK2, lw=0.5)
Ts = 1 / ST
t0 = 52.0
bx.add_patch(FancyArrowPatch((t0, -1.05), (t0 + Ts, -1.05), arrowstyle="<|-|>", mutation_scale=7, color=INK, lw=0.8))
bx.text(t0 + Ts / 2, -1.12, r"$T_s U_H/B = 1/St$ = %.1f" % Ts, ha="center", va="top", fontsize=9)
bx.set(xlim=(0, 100), ylim=(-1.4, 1.5), xlabel=r"$t\,U_H/B$", ylabel=r"$C_L$")
bx.text(0.0, 1.07, "(b) Across-wind force, TPU 1:1:2, 0°", transform=bx.transAxes, ha="left", va="bottom",
        fontsize=10.5, weight="bold")
bx.text(0.02, 0.95, r"rms $C_L$ = %.2f (32.8 s)" % CL.std(), transform=bx.transAxes, ha="left", va="top", fontsize=9)

# (c) spectrum
cx_ = fig.add_axes([0.70, 0.09, 0.28, 0.36])
cx_.semilogx(fn, S, color=BLUE, lw=1.0)
cx_.axvline(ST, color=ORANGE, lw=0.9, ls="--")
cx_.axvline(0.13, color=INK2, lw=0.8, ls=":")
cx_.text(ST * 0.9, S.max() * 0.98, "$St$ = %.3f" % ST, ha="right", va="top", fontsize=9, color=ORANGE)
cx_.text(0.14, S.max() * 0.55, "0.13", ha="left", va="center", fontsize=9, color=INK2)
cx_.set(xlim=(fn[0], 1.0), ylim=(0, S.max() * 1.1), xlabel=r"$f\,B/U_H$", ylabel=r"$f\,S_{C_L}/\sigma_{C_L}^2$")
cx_.text(0.0, 1.07, "(c) Spectrum of $C_L$", transform=cx_.transAxes, ha="left", va="bottom", fontsize=10.5,
         weight="bold")
save(fig, "fig08_vortex_shedding_v1")
