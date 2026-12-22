"""Figure 9: two wind tunnels and LES-DT on the same building.
High-rise 1:1:2, wind normal to a face, one tap row at z/H = 0.65 around the four faces (see fig09_data.py):
mean, std and governing peak Cp (EVA-I, 10 segments, 78 % fractile).
TPU wind tunnel (file 025), Concordia wind tunnel (75x75x150 mm, taps within 0.05 H of the TPU taps, row z/H = 0.69)
and the supervisor's LES-DT run (13.8 M cells). No full-scale data exist for this building."""
import os
import numpy as np
from bookstyle import *

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.loadtxt(os.path.join(HERE, "../data/fig09_row3.csv"), delimiter=",")
s = d[:, 0]

fig, axs = plt.subplots(3, 1, figsize=(6.5, 6.2), sharex=True)
lab = [r"Mean $C_p$", r"Std $C_p$", r"Peak $C_p$"]
lim = [(-1.5, 1.1), (0, 0.45), (-3.2, 2.2)]
for i, ax in enumerate(axs):
    for k in range(4):                                  # one line per face, no line across the corners
        g = slice(5 * k, 5 * k + 5)
        ax.plot(s[g], d[g, 1 + i], "-o", color=INK, ms=3.5, lw=1.1, label="TPU wind tunnel" if k == 0 else None)
        ax.plot(s[g], d[g, 4 + i], "-s", color=BLUE, ms=3.5, lw=1.1, label="LES-DT" if k == 0 else None)
    ax.plot(s, d[:, 7 + i], "^", color=ORANGE, ms=5, mfc="none", mew=1.1, label="Concordia wind tunnel")
    for x in (1, 2, 3):
        ax.axvline(x, color=LIGHT, lw=0.8, zorder=0)
    ax.axhline(0, color=LIGHT, lw=0.6, zorder=0)
    ax.set(ylabel=lab[i], ylim=lim[i], xlim=(0, 4))
    ax.text(0.005, 0.96, f"({'abc'[i]})", transform=ax.transAxes, va="top", ha="left")
    ax.tick_params(direction="in", top=True, right=True)
axs[0].legend(loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.12))
for k, n in enumerate(("Windward", "Side", "Leeward", "Side")):
    axs[0].text(k + 0.5, 1.03, n, transform=axs[0].get_xaxis_transform(), ha="center", va="bottom", color=INK2)
axs[2].set_xlabel(r"Distance along the perimeter, $s/B$")
axs[2].set_xticks(np.arange(0, 4.01, 0.5))
fig.subplots_adjust(left=0.11, right=0.98, top=0.88, bottom=0.08, hspace=0.08)
save(fig, "fig09_fullscale_comparison_v1")
