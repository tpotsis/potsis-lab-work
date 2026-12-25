"""Figure 1.16 (v0.7): spectral procedure from gust to response, redrawn after Davenport (1967) (course Lectures 4-5,
slide 55). The curves are computed, not traced: von Karman gust spectrum, aerodynamic admittance
chi^2 = 1 / (1 + (2 f D / U)^(4/3)) (Vickery 1965 form), mechanical admittance of a single-degree-of-freedom
oscillator (f_n, damping ratio 6 %, chosen so that the background and resonant parts are both visible); time series are random-phase realisations of each spectrum."""
import numpy as np
from matplotlib.patches import FancyArrowPatch
from bookstyle import *

rng = np.random.default_rng(3)
U, Lu, D, fn, zeta = 30.0, 150.0, 40.0, 0.25, 0.06
f = np.linspace(0.002, 1.2, 4000)
Su = 4 * Lu / U / (1 + 70.8 * (f * Lu / U) ** 2) ** (5 / 6)
chi2 = 1 / (1 + (2 * f * D / U) ** (4 / 3))
H2 = 1 / ((1 - (f / fn) ** 2) ** 2 + (2 * zeta * f / fn) ** 2)
SF = chi2 * Su
SQ = H2 * SF


def series(S, n=1500, T=200.0):
    t = np.linspace(0, T, n)
    df = f[1] - f[0]
    a = np.sqrt(2 * S * df)
    ph = rng.uniform(0, 2 * np.pi, f.size)
    x = (a[None, :] * np.cos(2 * np.pi * f[None, :] * t[:, None] + ph[None, :])).sum(1)
    return t, x / x.std()


fig = plt.figure(figsize=(6.5, 4.6))
W, Hh = 0.165, 0.17
xs = [0.015 + i * 0.197 for i in range(5)]
rows = (0.75, 0.42, 0.06)


def box(x, y, w=W, h=Hh):
    ax = fig.add_axes([x, y, w, h])
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color(INK2); s.set_linewidth(0.7)
    return ax


def arrow(p0, p1):
    fig.patches.append(FancyArrowPatch(p0, p1, transform=fig.transFigure, arrowstyle="-|>", mutation_scale=8,
                                       color=INK2, lw=0.8))


# row 1: time series
for (x, S, mean, lab) in ((xs[0], Su, 2.0, "velocity $u(t)$"), (xs[2], SF, 2.0, "force $F(t)$"),
                          (xs[4], SQ, 1.4, "response $q(t)$")):
    t, s = series(S)
    ax = box(x, rows[0])
    ax.plot(t, mean + 0.35 * s, color=BLUE, lw=0.6)
    ax.axhline(mean, color=INK, lw=0.6)
    ax.set_ylim(0, 3.6)
    ax.set_xlabel(lab, fontsize=8, labelpad=2)
arrow((xs[0] + W, rows[0] + Hh / 2), (xs[2], rows[0] + Hh / 2))
arrow((xs[2] + W, rows[0] + Hh / 2), (xs[4], rows[0] + Hh / 2))

# row 2: spectra and admittances (frequency axes linear, same range)
panels = ((xs[0], f * Su, "gust spectrum", BLUE, True), (xs[1], chi2, "aerodynamic\nadmittance", INK, False),
          (xs[2], f * SF, "force spectrum", BLUE, True), (xs[3], H2, "mechanical\nadmittance", INK, False),
          (xs[4], f * SQ, "response spectrum", BLUE, True))
for i, (x, y, lab, c, fill) in enumerate(panels):
    ax = box(x, rows[1])
    if i == 3:
        ax.semilogy(f, y, color=c, lw=1.0); ax.set_ylim(0.3, 1e3); ax.set_yticks([]); ax.minorticks_off()
    else:
        ax.plot(f, y, color=c, lw=1.0)
        if fill:
            ax.fill_between(f, 0, y, color=c, alpha=0.18, lw=0)
        ax.set_ylim(0, 1.1 * y.max())
    ax.set_xscale("log"); ax.set_xlim(0.003, 1.2); ax.set_xticks([]); ax.minorticks_off(); ax.set_yticks([])
    ax.set_xlabel(lab + "\n(frequency)", fontsize=8, labelpad=2)
    if i < 4:
        fig.text(x + W + 0.016, rows[1] + Hh / 2, r"$\times$" if i % 2 == 0 else "=", ha="center", va="center",
                 fontsize=11)
for x in (xs[0], xs[2], xs[4]):
    arrow((x + W / 2, rows[0] - 0.07), (x + W / 2, rows[1] + Hh + 0.005))

# row 3: probability densities
z = np.linspace(-4, 4, 200)
for x, sig, lab in ((xs[0], 1.0, "$u$"), (xs[2], 1.0, "$F$"), (xs[4], 1.9, "$q$")):
    ax = box(x, rows[2])
    ax.plot(z, np.exp(-0.5 * (z / sig) ** 2) / sig, color=BLUE, lw=1.0)
    ax.axvline(0, color=INK, lw=0.6, ls=(0, (2, 2)))
    for s in (-sig, sig):
        ax.axvline(s, color=INK2, lw=0.5, ls=(0, (1, 2)))
    ax.set_ylim(0, 1.15); ax.set_xlim(-4.5, 4.5)
    ax.set_xlabel("probability density of " + lab, fontsize=8, labelpad=2)
    arrow((x + W / 2, rows[1] - 0.09), (x + W / 2, rows[2] + Hh + 0.005))
save(fig, "fig1_16_davenport1967_spectral_chain_v1")
