"""Fig N8 (Ch2 v0.4, Section 2.3.5): LES filter kernels G(x) in physical space and their
transfer functions G_hat(k) in spectral space (after Sagaut 2006, Sect. 2.1.5, Figs 2.1-2.3).
All kernels share the same filter width Delta (equal second moment Delta^2/12 for the
box, Gaussian and differential filters).
  Box (top-hat):          G = 1/Delta for |x| <= Delta/2,       G_hat = sin(k Delta/2)/(k Delta/2)
  Gaussian (gamma = 6):   G = sqrt(6/pi)/Delta exp(-6 x^2/Delta^2), G_hat = exp(-k^2 Delta^2/24)
  Sharp spectral:         G = sin(pi x/Delta)/(pi x),            G_hat = 1 for k <= k_c = pi/Delta
  Germano (1986) differential (Helmholtz, 1D): phi = phi_bar - D^2 d2(phi_bar)/dx2,
                          G = exp(-|x|/D)/(2D),                  G_hat = 1/(1 + k^2 D^2),
                          D = Delta/sqrt(24) (second moment 2 D^2 = Delta^2/12)."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK, INK2, BLUE, ORANGE, AQUA

D = 1.0 / np.sqrt(24.0)
x = np.linspace(-2.0, 2.0, 4001)
k = np.linspace(1e-6, 4.0 * np.pi, 2000)      # k Delta

box = np.where(np.abs(x) <= 0.5, 1.0, 0.0)
gau = np.sqrt(6 / np.pi) * np.exp(-6 * x ** 2)
with np.errstate(invalid="ignore", divide="ignore"):
    shp = np.where(np.abs(x) < 1e-9, 1.0, np.sin(np.pi * x) / (np.pi * x))
ger = np.exp(-np.abs(x) / D) / (2 * D)

Tbox = np.sin(k / 2) / (k / 2)
Tgau = np.exp(-k ** 2 / 24)
Tshp = np.where(k <= np.pi, 1.0, 0.0)
Tger = 1.0 / (1.0 + (k * D) ** 2)

sty = [("Box (top-hat)", INK, "-"), ("Gaussian", BLUE, "-"),
       ("Sharp spectral", ORANGE, "-"), ("Germano differential", AQUA, "--")]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.5, 2.9))
for (lab, c, ls), g in zip(sty, (box, gau, shp, ger)):
    a1.plot(x, g, color=c, ls=ls, lw=1.3, label=lab)
a1.axhline(0, color=INK2, lw=0.5)
a1.set_xlim(-2, 2)
a1.set_ylim(-0.3, 2.6)
a1.set_xlabel(r"$x/\Delta$")
a1.set_ylabel(r"$G(x)\,\Delta$")
a1.text(0.03, 0.95, "(a)", transform=a1.transAxes, va="top")

for (lab, c, ls), g in zip(sty, (Tbox, Tgau, Tshp, Tger)):
    a2.plot(k / np.pi, g, color=c, ls=ls, lw=1.3, label=lab)
a2.axhline(0, color=INK2, lw=0.5)
a2.axvline(1.0, color=INK2, lw=0.6, ls=":")
a2.text(1.04, 0.9, r"$k_c = \pi/\Delta$", fontsize=9, color=INK2)
a2.set_xlim(0, 4)
a2.set_ylim(-0.3, 1.1)
a2.set_xlabel(r"$k\Delta/\pi$")
a2.set_ylabel(r"$\hat{G}(k)$")
a2.text(0.03, 0.05, "(b)", transform=a2.transAxes, va="bottom")
a2.legend(frameon=False, loc="upper right", fontsize=8)
fig.tight_layout()
save(fig, "figN8_filter_kernels_v1")
