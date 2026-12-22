"""Figure 18: the LES filter and the sub-grid scale model.
(a) a synthetic velocity record with a -5/3 spectrum (random phases, seed 3), its top-hat filtered part
    (width Delta = 0.05 of the record) and the residual u' = u - u_bar that the SGS model must represent.
(b) the filter on the spectrum: resolved E(k) for k < k_c, SGS part above, energy transfer across k_c.
Equations: Smagorinsky (1963) and WALE (Nicoud and Ducros, 1999)."""
import numpy as np
from bookstyle import *

rng = np.random.default_rng(3)
N = 4096
x = np.arange(N) / N
k = np.fft.rfftfreq(N, 1 / N)
amp = np.zeros_like(k); amp[1:] = k[1:]**(-5 / 6) * (1 + (4 / k[1:])**2)**(-1)   # E ~ k^-5/3, low-k roll-off
u = np.fft.irfft(amp * np.exp(2j * np.pi * rng.random(k.size)), N)
u = 1 + 0.25 * u / u.std()
D = int(0.05 * N)
ub = np.convolve(np.r_[u[-D:], u, u[:D]], np.ones(D) / D, "same")[D:-D]
up = u - ub

fig = plt.figure(figsize=(6.5, 5.0))
a1 = fig.add_axes([0.10, 0.66, 0.48, 0.30])
a2 = fig.add_axes([0.10, 0.44, 0.48, 0.18], sharex=a1)
b = fig.add_axes([0.10, 0.08, 0.48, 0.24])
a1.plot(x, u, color=LIGHT, lw=0.6, label="$u$ (full signal)")
a1.plot(x, ub, color=BLUE, lw=1.5, label=r"$\bar{u}$ (resolved, filter width $\Delta$)")
a1.legend(loc="upper right", frameon=False, fontsize=8, ncol=2, bbox_to_anchor=(1.0, 1.12))
a1.set_ylabel("$u/U$")
a1.annotate("", (0.30, 0.42), (0.35, 0.42), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.7,
                                                            mutation_scale=6))
a1.text(0.325, 0.36, r"$\Delta$", ha="center", va="top", fontsize=9, color=INK2)
a1.set_ylim(0.25, 1.75)
plt.setp(a1.get_xticklabels(), visible=False)
a2.plot(x, up, color=ORANGE, lw=0.6)
a2.set_ylabel("$u'/U$")
a2.set_xlabel("$x/L$")
a2.set_xlim(0, 1)
a2.text(0.01, 0.92, r"sub-grid part $u'=u-\bar{u}$, modelled", transform=a2.transAxes, fontsize=8.5,
        color=ORANGE, va="top", bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.9))
a1.text(-0.19, 1.05, "(a)", transform=a1.transAxes, fontsize=10, weight="bold", va="top")

kk = np.logspace(0, 3, 300)
E = kk**(-5 / 3) * (1 + (4 / kk)**2)**(-2)
kc = np.pi / 0.05
b.loglog(kk, E, color=INK, lw=1.2)
b.fill_between(kk, 1e-9, E, where=kk <= kc, color=BLUE, alpha=0.25, lw=0)
b.fill_between(kk, 1e-9, E, where=kk >= kc, color=ORANGE, alpha=0.25, lw=0)
b.axvline(kc, color=BLUE, lw=0.8, ls=(0, (3, 2)))
b.annotate("", (kc * 4, 2e-6), (kc / 4, 2e-6), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.0))
b.text(kc, 4e-6, r"transfer $\Pi$ = SGS dissipation", fontsize=8, color=INK2, ha="center")
b.text(kc * 1.1, 1e-2, r"$\kappa_c=\pi/\Delta$", fontsize=8.5, color=BLUE)
b.set_ylim(1e-7, 0.1); b.set_xlim(1, 1e3)
b.set_xlabel(r"$\kappa L$"); b.set_ylabel(r"$E(\kappa)$")
b.text(-0.19, 1.08, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
for ax in (a1, a2, b):
    ax.spines[["top", "right"]].set_visible(False)

t = fig.add_axes([0.62, 0.05, 0.37, 0.92]); t.axis("off")
eqs = [
    (0.97, "Filtered momentum equation", "bold", 9),
    (0.89, r"$\frac{\partial\bar{u}_i}{\partial t}+\frac{\partial(\bar{u}_i\bar{u}_j)}{\partial x_j}="
           r"-\frac{1}{\rho}\frac{\partial\bar{p}}{\partial x_i}+\nu\nabla^2\bar{u}_i"
           r"-\frac{\partial\tau_{ij}}{\partial x_j}$", None, 9),
    (0.79, "SGS stress, unknown", "bold", 9),
    (0.72, r"$\tau_{ij}=\overline{u_iu_j}-\bar{u}_i\bar{u}_j$", None, 9.5),
    (0.63, "Eddy-viscosity closure", "bold", 9),
    (0.56, r"$\tau_{ij}-\frac{1}{3}\tau_{kk}\delta_{ij}=-2\nu_{sgs}\bar{S}_{ij}$", None, 9.5),
    (0.46, "Smagorinsky (1963)", "bold", 9),
    (0.39, r"$\nu_{sgs}=(C_s\Delta)^2|\bar{S}|$,  $C_s\approx0.1$ to $0.2$", None, 9.5),
    (0.29, "WALE (Nicoud and Ducros, 1999)", "bold", 9),
    (0.21, r"$\nu_{sgs}=(C_w\Delta)^2\frac{(S^d_{ij}S^d_{ij})^{3/2}}"
           r"{(\bar{S}_{ij}\bar{S}_{ij})^{5/2}+(S^d_{ij}S^d_{ij})^{5/4}}$", None, 9.5),
    (0.12, "$\\nu_{sgs}\\to 0$ at walls without damping;\n$C_w$ = 0.325 in LES-DT (Buildings 2022)", None, 8.5),
]
for y, s, w, fs in eqs:
    t.text(0.0, y, s, fontsize=fs, weight=w, va="center")
save(fig, "fig18_sgs_model_concept_v1")
