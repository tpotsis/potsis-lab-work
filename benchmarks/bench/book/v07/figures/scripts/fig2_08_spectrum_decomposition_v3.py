"""Fig 2.8 v3: decomposition of the energy spectrum for RANS, URANS, LES and DNS,
(v3 = v2 plus row (d) DNS at the end, supervisor 2026-12-27: all resolved, nothing modelled)
redrawn after Sagaut (2006), Large Eddy Simulation for Incompressible Flows,
3rd ed., Figs. 1.1, 1.2 and 1.3 (symbolic representation).
Each row: TOTAL = RESOLVED + MODELED. Black line art, as in the original."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK

k = np.linspace(0.0, 1.0, 2000)
KEND = 0.86          # spectrum ends (falls to zero) here
KC = 0.66            # LES cut-off


def hump(k, kp=0.10, a=1.0):
    """broad energy-containing hump, zero at k = 0, peak a at kp"""
    x = k / kp
    return a * x * np.exp(1.0 - x)


def gauss(k, k0, s, a):
    return a * np.exp(-0.5 * ((k - k0) / s) ** 2)


def tail(k):
    """slow decline after the second peak, then a fast drop to zero at KEND"""
    t = 0.30 - 0.22 * (k - 0.50) / 0.30
    t *= 1.0 / (1.0 + np.exp(-(k - 0.45) / 0.025))     # smooth start
    t *= 1.0 / (1.0 + np.exp((k - (KEND - 0.02)) / 0.008))  # drop to zero
    return t


def end_cut(k):
    return 1.0 / (1.0 + np.exp((k - KEND) / 0.006))


base = hump(k) + 0.05 * end_cut(k)
total = (base * end_cut(k) + gauss(k, 0.45, 0.028, 0.40) + tail(k)) * end_cut(k)
total[k == 0] = 0.0

# URANS: resolved = mean + coherent (two narrow peaks), modeled = smooth part
res_urans = gauss(k, 0.13, 0.025, 0.92) + gauss(k, 0.36, 0.018, 0.72)
res_urans += 0.10 * np.exp(-((k - 0.42) / 0.07) ** 2) / (1.0 + np.exp(-(k - 0.385) / 0.008))
mod_urans = (hump(k, 0.09, 0.95) + 0.18 * np.exp(-((k - 0.55) / 0.25) ** 2)) * end_cut(k)
mod_urans[k == 0] = 0.0

zero = np.full_like(k, np.nan)
rows = [
    ("(a) RANS", [(total, None), (zero, None), (total, None)]),
    ("(b) URANS", [(total, None), (res_urans, None), (mod_urans, None)]),
    ("(c) LES", [(total, None), (np.where(k <= KC, total, np.nan), KC),
                 (np.where(k >= KC, total, np.nan), KC)]),
    ("(d) DNS", [(total, None), (total, None), (zero, None)]),
]
labels = ["TOTAL", "RESOLVED", "MODELED"]

fig = plt.figure(figsize=(6.5, 8.6))
W, H = 0.20, 0.155
x0s = [0.16, 0.47, 0.78]
y0s = [0.795, 0.555, 0.315, 0.075]
for r, (name, panels) in enumerate(rows):
    y0 = y0s[r]
    fig.text(0.015, y0 + H * 0.55, name, fontsize=10, ha="left", va="center")
    for c, (curve, kc) in enumerate(panels):
        ax = fig.add_axes([x0s[c], y0, W, H])
        ax.plot(k, curve, color=INK, lw=0.9)
        if kc is not None:
            ax.plot([kc, kc], [0, 1.1], color=INK, lw=0.8, ls=(0, (4, 3)))
        ax.set_xlim(0, 1.0)
        ax.set_ylim(0, 1.15)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(INK)
            ax.spines[s].set_linewidth(0.8)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.plot(1.0, 0, ">", color=INK, ms=4, transform=ax.transAxes, clip_on=False)
        ax.plot(0, 1.0, "^", color=INK, ms=4, transform=ax.transAxes, clip_on=False)
        ax.text(-0.04, 1.0, r"$E(k)$", transform=ax.transAxes, ha="right", va="center")
        ax.text(0.95, -0.06, r"$k$", transform=ax.transAxes, ha="center", va="top")
        ax.text(0.35, -0.22, labels[c], transform=ax.transAxes, ha="center",
                va="top", fontsize=8.5)
        if kc is not None and c == 1:
            ax.text(kc, 1.12, r"$k_c$", ha="center", va="bottom", fontsize=9)
    fig.text((x0s[0] + W + x0s[1]) / 2, y0 + H * 0.45, "=", fontsize=18,
             ha="center", va="center")
    fig.text((x0s[1] + W + x0s[2]) / 2, y0 + H * 0.45, "+", fontsize=18,
             ha="center", va="center")

save(fig, "fig2_08_spectrum_decomposition_v3")
