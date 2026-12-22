"""Figure 13: energy spectrum and the scales resolved by DNS, LES and RANS.
Model spectrum of Pope (2000), Turbulent Flows, Eq. 6.246: E = C eps^(2/3) k^(-5/3) f_L(kL) f_eta(k eta),
C = 1.5, p0 = 2, c_L = 6.78, beta = 5.2, c_eta = 0.40; Re_L = 10^4 so eta/L = Re_L^(-3/4) = 10^-3.
LES filter cut-off placed in the inertial range at k_c L = 30."""
import numpy as np
from matplotlib.patches import Rectangle
from bookstyle import *

L, eta, C = 1.0, 1e-3, 1.5
k = np.logspace(-1.3, np.log10(2.5 / eta), 600)
fL = (k * L / np.sqrt((k * L)**2 + 6.78))**(5 / 3 + 2)
fe = np.exp(-5.2 * (((k * eta)**4 + 0.40**4)**0.25 - 0.40))
E = C * k**(-5 / 3) * fL * fe
kc, kd = 30.0, 1 / eta

fig = plt.figure(figsize=(6.5, 4.0))
a = fig.add_axes([0.10, 0.37, 0.86, 0.60])
b = fig.add_axes([0.10, 0.115, 0.86, 0.17], sharex=a)
a.loglog(k, E, color=INK, lw=1.6)
a.fill_between(k, 1e-12, E, where=k <= kc, color=BLUE, alpha=0.25, lw=0)
a.fill_between(k, 1e-12, E, where=k >= kc, color=ORANGE, alpha=0.25, lw=0)
a.axvline(kc, color=BLUE, lw=0.9, ls=(0, (4, 2)))
a.text(kc * 1.12, 3e-1, "LES filter cut-off\n$\\kappa_c = \\pi/\\Delta$", fontsize=8.5, color=BLUE, va="top")
a.axvline(kd, color=INK2, lw=0.8, ls=(0, (1, 2)))
a.text(kd * 0.88, 3e-1, "Kolmogorov\nscale $1/\\eta$", fontsize=8.5, color=INK2, ha="right", va="top")
kk = np.array([3, 300.0])
a.loglog(kk, 2.6 * kk**(-5 / 3), color=INK2, lw=0.8)
a.text(120, 2.6 * 120**(-5 / 3) * 2.5, "$-5/3$", fontsize=9, color=INK2)
a.text(1.6, 2e-4, "resolved by LES\n(energy-containing and\nlarge inertial scales)", fontsize=8.5,
       color=BLUE, ha="center")
a.text(250, 1e-7, "modelled by the\nSGS model", fontsize=8.5, color=ORANGE, ha="center")
a.set_ylim(1e-9, 2); a.set_xlim(k[0], k[-1])
a.set_ylabel(r"$E(\kappa)$ (normalised)")
plt.setp(a.get_xticklabels(), visible=False)
a.spines[["top", "right"]].set_visible(False)

rows = [("DNS", [(k[0], k[-1], "res")]),
        ("LES", [(k[0], kc, "res"), (kc, k[-1], "mod")]),
        ("RANS", [(k[0], k[-1], "mod")])]
for i, (name, segs) in enumerate(rows):
    y = 2 - i
    for x0, x1, kind in segs:
        b.add_patch(Rectangle((x0, y - 0.32), x1 - x0, 0.64, fc=BLUE if kind == "res" else "white",
                              ec=BLUE if kind == "res" else ORANGE, hatch=None if kind == "res" else "////",
                              lw=0.8, alpha=0.8))
    b.text(k[0] * 0.85, y, name, ha="right", va="center", fontsize=9, weight="bold")
b.set_ylim(-0.5, 2.5); b.set_yticks([])
b.set_xscale("log")
b.set_xlabel(r"Wavenumber $\kappa L$")
b.spines[["top", "right", "left"]].set_visible(False)
b.add_patch(Rectangle((0.0, 1.06), 0.03, 0.10, transform=b.transAxes, fc=BLUE, alpha=0.8, clip_on=False))
b.text(0.04, 1.11, "resolved", transform=b.transAxes, fontsize=8.5, va="center")
b.add_patch(Rectangle((0.16, 1.06), 0.03, 0.10, transform=b.transAxes, fc="white", ec=ORANGE, hatch="////",
                      clip_on=False))
b.text(0.20, 1.11, "modelled", transform=b.transAxes, fontsize=8.5, va="center")
save(fig, "fig13_energy_spectrum_dns_les_rans_v1")
