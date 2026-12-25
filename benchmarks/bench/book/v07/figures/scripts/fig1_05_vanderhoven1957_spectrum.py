"""Figure 1.5 (v0.7): spectrum of the horizontal wind speed over a wide frequency range, redrawn after
Van der Hoven (1957). Peak positions and relative heights read from the original figure (course Lecture 2, slide 29);
the curve is a sum of log-normal humps in relative units, as the original (n S(n) has no absolute scale there)."""
import numpy as np
from bookstyle import *
from ch1_digitized_data import VDH_STORM, VDH_BREEZE, VDH_BASE

n = np.logspace(np.log10(6e-5), np.log10(4e3), 2000)        # cycles per hour


def spec(peaks):
    s = np.full_like(n, VDH_BASE)
    for f0, h, w in peaks:
        s += h * np.exp(-0.5 * ((np.log10(n) - np.log10(f0)) / w) ** 2)
    return s


fig, ax = plt.subplots(figsize=(6.5, 3.2))
fig.subplots_adjust(left=0.08, right=0.98, bottom=0.33, top=0.96)
ax.semilogx(n, spec(VDH_STORM), color=BLUE, lw=1.4, label="strong wind (storm)")
m = n > 3
ax.semilogx(n[m], spec(VDH_BREEZE)[m], color=ORANGE, lw=1.2, ls=(0, (4, 2)), label="light wind (breeze)")
ax.axvspan(0.1, 6.0, color=LIGHT, alpha=0.35, lw=0)
ax.text(0.8, 0.62, "spectral gap\n(10 min to 1 h)", ha="center", va="center", fontsize=8.5, color=INK2)
ax.text(3e-3, 0.80, "macro-meteorological\n(mean wind)", ha="center", fontsize=9)
ax.text(150, 0.80, "micro-meteorological\n(gusts, turbulence)", ha="center", fontsize=9)
ax.set_xlim(6e-5, 4e3); ax.set_ylim(0, 0.92)
ax.set_xlabel("Frequency $n$ (cycles/h)")
ax.set_ylabel("$n\\,S(n)$ (relative)")
ax.set_yticks([])
ax.legend(loc="center", bbox_to_anchor=(0.52, 0.38), frameon=False, fontsize=8.5)
sec = ax.secondary_xaxis(-0.30)
per = {"1 year": 1 / 8766, "4 days": 1 / 96, "1 day": 1 / 24, "1 hour": 1, "5 min": 12, "1 min": 60, "5 s": 720}
sec.set_xticks(list(per.values())); sec.set_xticklabels(list(per.keys()))
sec.minorticks_off()
sec.set_xlabel("Period")
save(fig, "fig1_05_vanderhoven1957_spectrum_v1")
