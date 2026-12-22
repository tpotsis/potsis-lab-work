"""Fig N7 (Ch2 v0.4, Section 2.2.1): law of the wall.
(a) smooth wall, u+ against y+: viscous sublayer u+ = y+, log law u+ = ln(y+)/kappa + B,
    and the composite curve of Spalding (1961), which covers the buffer layer too:
    y+ = u+ + exp(-kappa B) [exp(kappa u+) - 1 - kappa u+ - (kappa u+)^2/2 - (kappa u+)^3/6].
    kappa = 0.41, B = 5.2 (Pope 2000, Section 7.1.4). Layer limits y+ = 5, 30 and y/delta ~ 0.3 (Pope 2000, Table 7.1).
(b) fully rough wall, the form used for the ABL: U/u* = ln(z/z0)/kappa, z0 = ks/30 (Nikuradse sand roughness),
    for z0 = 0.03 m (open), 0.3 m (suburban), 1.0 m (urban centre), typical values of the Davenport/Wieringa
    classification. Zero-plane displacement d = 0 for simplicity. No data: analytic curves only."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK, INK2, BLUE, ORANGE, AQUA, LIGHT

K, B = 0.41, 5.2

up = np.linspace(0, 30, 3000)
yp_sp = up + np.exp(-K * B) * (np.exp(K * up) - 1 - K * up - (K * up) ** 2 / 2 - (K * up) ** 3 / 6)

fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
fig.subplots_adjust(left=0.085, right=0.985, bottom=0.15, top=0.95, wspace=0.28)

# (a) smooth wall
for x0, x1, c in [(0.1, 5, "#f2f2f2"), (5, 30, "#e4e4e4")]:
    a.axvspan(x0, x1, color=c, lw=0)
ys = np.logspace(-1, np.log10(15), 100)
yl = np.logspace(np.log10(4), 4, 100)
a.semilogx(ys, ys, color=BLUE, lw=1.3, ls="--", label=r"$u^+ = y^+$")
a.semilogx(yl, np.log(yl) / K + B, color=ORANGE, lw=1.3, ls="--",
           label=r"$u^+ = \frac{1}{\kappa}\ln y^+ + B$")
m = (yp_sp >= 0.1) & (yp_sp <= 1e4)
a.semilogx(yp_sp[m], up[m], color=INK, lw=1.6, label="Spalding (1961)")
a.set_xlim(0.1, 1e4)
a.set_ylim(0, 30)
a.set_xlabel(r"$y^+ = y u_\tau/\nu$")
a.set_ylabel(r"$u^+ = \bar{u}/u_\tau$")
for x, t in [(0.7, "viscous\nsublayer"), (12.2, "buffer\nlayer"), (800, "log-law region")]:
    a.text(x, 27.6, t, ha="center", va="top", fontsize=8, color=INK2)
a.text(1e3, 2.0, r"$\kappa = 0.41$, $B = 5.2$", fontsize=8, color=INK2, va="bottom", ha="center")
a.legend(frameon=False, loc="center left", bbox_to_anchor=(0.0, 0.55), fontsize=8)
a.text(0.02, 0.98, "(a)", transform=a.transAxes, va="top", ha="left", fontsize=10,
       bbox=dict(fc="white", ec="none", pad=0.5))

# (b) fully rough wall, ABL form
z = np.logspace(0, np.log10(500), 200)
for z0, c, lab in [(0.03, AQUA, "open, $z_0$ = 0.03 m"), (0.3, BLUE, "suburban, $z_0$ = 0.3 m"),
                   (1.0, ORANGE, "urban centre, $z_0$ = 1.0 m")]:
    zz = z[z > 1.5 * z0]
    b.semilogy(np.log(zz / z0) / K, zz, color=c, lw=1.5, label=lab)
b.set_ylim(1, 500)
b.set_xlim(0, 30)
b.set_xlabel(r"$\bar{U}(z)/u_*$")
b.set_ylabel(r"Height $z$ (m)")
b.text(0.97, 0.42, r"$\bar{U}/u_* = \frac{1}{\kappa}\ln(z/z_0)$", transform=b.transAxes, ha="right",
       va="center", fontsize=9)
b.legend(frameon=False, loc="lower right", fontsize=8)
b.text(0.02, 0.98, "(b)", transform=b.transAxes, va="top", ha="left", fontsize=10)
for ax in (a, b):
    ax.grid(True, which="major", color="#ececec", lw=0.6)
    ax.set_axisbelow(True)
save(fig, "figN7_law_of_wall_v1")
