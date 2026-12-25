"""Fig N5 (Ch2 v0.4, Section 2.1.5): theoretical energy spectrum E(k) vs k with the
energy-containing range, the inertial subrange and the viscous (dissipation) range.
Model spectrum of Pope (2000), Turbulent Flows, Eq. (6.246):
  E(k) = C eps^(2/3) k^(-5/3) f_L(kL) f_eta(k eta)
  f_L   = (kL / sqrt((kL)^2 + c_L))^(5/3 + p0),  p0 = 2
  f_eta = exp(-beta ([(k eta)^4 + c_eta^4]^(1/4) - c_eta)),  beta = 5.2
Range limits after Pope (2000), Fig. 6.2: l_EI = L/6, l_DI = 60 eta (k = 2 pi / l).
Here L/eta = 1e5 (Re_L about 5e6), normalised by L and eps."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK, INK2, BLUE, ORANGE, AQUA

C, P0, BETA = 1.5, 2.0, 5.2
C_L, C_ETA = 6.78, 0.40          # high-Re values (Pope 2000, Table 6.2 limit)
L, ETA, EPS = 1.0, 1.0e-5, 1.0

k = np.logspace(-1.0, np.log10(3.0 / ETA), 1500)
fL = (k * L / np.sqrt((k * L) ** 2 + C_L)) ** (5.0 / 3.0 + P0)
fE = np.exp(-BETA * (((k * ETA) ** 4 + C_ETA ** 4) ** 0.25 - C_ETA))
E = C * EPS ** (2 / 3) * k ** (-5 / 3) * fL * fE

k_EI = 2 * np.pi / (L / 6.0)
k_DI = 2 * np.pi / (60.0 * ETA)

fig, ax = plt.subplots(figsize=(6.5, 3.9))
ax.loglog(k, E, color=INK, lw=1.6)
ax.set_xlim(k[0], k[-1])
ymin, ymax = 1e-14, 3
ax.set_ylim(ymin, ymax)
for (a, b, c) in [(k[0], k_EI, BLUE), (k_EI, k_DI, AQUA), (k_DI, k[-1], ORANGE)]:
    ax.axvspan(a, b, color=c, alpha=0.10, lw=0)
for kk in (k_EI, k_DI):
    ax.axvline(kk, color=INK2, lw=0.7, ls="--")

# -5/3 guide line in the inertial subrange
kg = np.logspace(np.log10(k_EI * 3), np.log10(k_DI / 3), 10)
ax.loglog(kg, 8.0 * C * kg ** (-5 / 3), color=INK2, lw=0.9, ls=":")
km = np.sqrt(k_EI * k_DI)
ax.text(km * 1.4, 8.0 * C * km ** (-5 / 3) * 1.5, r"$E(k) = C\,\varepsilon^{2/3}k^{-5/3}$",
        fontsize=10, color=INK)

ytxt = 3e-10
ax.text(np.sqrt(k[0] * k_EI), ytxt, "Energy-containing\nrange\n\nadvection and\npressure gradient\n(production)",
        ha="center", va="center", fontsize=8.5, color=INK)
ax.text(km, ytxt, "Inertial subrange\n\nadvection\n(transfer to smaller scales)",
        ha="center", va="center", fontsize=8.5, color=INK)
ax.text(k_DI * 4.0, 3e-12, "Viscous\nrange\n\ndiffusion\n(dissipation)",
        ha="center", va="center", fontsize=8.5, color=INK)

# cascade arrow
ax.annotate("", xy=(k_DI * 0.9, 3e-13), xytext=(k_EI * 1.1, 3e-13),
            arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
ax.text(km, 8e-13, "energy cascade", ha="center", fontsize=8.5, style="italic")

ax.text(k_EI, ymax * 1.5, r"$k_{EI} = 2\pi/(L/6)$", ha="center", va="bottom", fontsize=8.5)
ax.text(k_DI, ymax * 1.5, r"$k_{DI} = 2\pi/(60\,\eta)$", ha="center", va="bottom", fontsize=8.5)
ax.set_xlabel(r"Wavenumber $k$ (1/m), with $L$ = 1 m and $L/\eta = 10^5$")
ax.set_ylabel(r"$E(k)$ (m$^3$/s$^2$), $\varepsilon$ = 1 m$^2$/s$^3$")
fig.tight_layout()
save(fig, "figN5_energy_cascade_v1")
