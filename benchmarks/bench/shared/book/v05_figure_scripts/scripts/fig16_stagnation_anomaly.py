"""Figure 16: stagnation-point anomaly of the standard k-epsilon model, from the model equations only.
(a) schematic: plane stagnation flow psi = A x (y - y_s) on the windward face of a block (y_s = 0.7 H), zone of
    high strain and spurious production of k.
(b) production over dissipation in pure strain (Omega = 0) against the strain parameter eta = S k / eps:
    standard k-eps       P/eps = C_mu eta^2                       (Launder and Spalding, 1974)
    Kato-Launder (1993)  P/eps = C_mu eta zeta, zeta = Omega k/eps = 0 at a stagnation point
    Durbin (1996)        T = min(k/eps, alpha / (sqrt(6) C_mu S)), alpha = 1  ->  P/eps = min(C_mu eta^2, eta/sqrt(6))
    Realizability in plane strain: u'^2 = 2k/3 - 2 nu_t S >= 0  ->  eta <= 1/(3 C_mu) = 3.7."""
import numpy as np
from matplotlib.patches import Rectangle, Ellipse
from bookstyle import *

Cmu = 0.09
fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.1), gridspec_kw=dict(width_ratios=[1, 1.1]))
fig.subplots_adjust(left=0.02, right=0.985, bottom=0.15, top=0.95, wspace=0.22)

ys = 0.7
x, y = np.meshgrid(np.linspace(-1.6, 0, 300), np.linspace(0.12, 1.4, 300))
psi = x * (y - ys)
a.contour(x, y, psi, levels=np.sort(np.r_[-np.geomspace(0.02, 1.0, 7), np.geomspace(0.02, 0.6, 6)]), colors=BLUE,
          linewidths=0.8, negative_linestyles="solid")
a.add_patch(Rectangle((0, 0), 0.5, 1.0, fc="#e3e3e3", ec=INK, lw=1.0))
a.add_patch(Ellipse((-0.12, ys), 0.40, 0.55, fc=ORANGE, alpha=0.30, ec="none"))
a.plot(0, ys, "o", ms=4, color=INK)
a.text(-0.40, ys + 0.38, "high strain $S$:\nstandard $k$-$\\epsilon$\nover-produces $k$", fontsize=8.5,
       color=ORANGE, ha="center", va="bottom", bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))
a.text(-0.08, ys - 0.30, "stagnation\npoint", fontsize=8, ha="right", va="center", bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))
a.text(0.25, 0.35, "Block", fontsize=9, ha="center", va="center", rotation=90)
a.annotate("", (-1.15, 1.36), (-1.55, 1.36), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.3))
a.text(-1.10, 1.36, "Wind", fontsize=9, color=BLUE, va="center")
a.plot([-1.6, 0.6], [0, 0], color=INK, lw=1.2)
a.set_xlim(-1.62, 0.62); a.set_ylim(-0.05, 1.62); a.set_aspect("equal"); a.axis("off")
a.text(-1.6, 1.62, "(a)", fontsize=10, weight="bold", va="top")
a.text(-0.55, -0.04, "schematic", fontsize=8, color=INK2, va="top", ha="center")

eta = np.linspace(0, 10, 400)
b.plot(eta, Cmu * eta**2, color=ORANGE, lw=1.6, label=r"Standard $k$-$\epsilon$: $C_\mu\eta^2$")
b.plot(eta, np.minimum(Cmu * eta**2, eta / np.sqrt(6)), color=BLUE, lw=1.6,
       label=r"Durbin (1996) limiter: $\eta/\sqrt{6}$")
b.plot(eta, 0 * eta, color=AQUA, lw=1.6, label=r"Kato-Launder (1993): 0 when $\Omega$ = 0")
b.axvline(1 / (3 * Cmu), color=INK2, lw=0.8, ls=(0, (3, 2)))
b.text(1 / (3 * Cmu) + 0.15, 6.3, "$\\overline{u'^2}<0$ for standard\n$k$-$\\epsilon$ beyond\n"
       "$\\eta = 1/(3C_\\mu) = 3.7$", fontsize=8, color=INK2, va="top")
b.set_xlim(0, 10); b.set_ylim(-0.3, 9.5)
b.set_xlabel(r"Strain parameter $\eta = S\,k/\epsilon$")
b.set_ylabel(r"$P_k/\epsilon$ in pure strain")
b.legend(loc="upper left", frameon=False, fontsize=8)
b.spines[["top", "right"]].set_visible(False)
b.text(-0.17, 1.0, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
save(fig, "fig16_stagnation_anomaly_v1")
