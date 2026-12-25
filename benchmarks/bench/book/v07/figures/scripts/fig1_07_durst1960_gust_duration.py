"""Figure 1.7 (v0.7): gust duration curve, ratio of the t-second mean speed to the hourly mean speed, redrawn after
Durst (1960), non-hurricane winds. Values read from the original curve (course Lecture 3, slide 40)."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from bookstyle import *
from ch1_digitized_data import DURST

t, r = np.array(DURST).T
f = PchipInterpolator(np.log10(t), r)
tt = np.logspace(0, np.log10(3600), 400)

fig, ax = plt.subplots(figsize=(4.6, 3.0))
fig.subplots_adjust(left=0.14, right=0.97, bottom=0.16, top=0.96)
ax.semilogx(tt, f(np.log10(tt)), color=BLUE, lw=1.5)
for ti, lab in ((3, "3 s gust"), (60, "1 min"), (600, "10 min"), (3600, "1 h")):
    v = float(f(np.log10(ti)))
    ax.plot(ti, v, "o", ms=4, color=ORANGE, zorder=5)
    ax.annotate("%s: %.2f" % (lab, v), (ti, v), xytext=(6, 6), textcoords="offset points", fontsize=8.5)
ax.set_xlim(1, 1e4); ax.set_ylim(0.98, 1.70)
ax.set_xlabel("Averaging time $t$ (s)")
ax.set_ylabel("$U_t\\,/\\,U_{3600}$")
ax.grid(True, which="major", color=LIGHT, lw=0.5)
ax.text(1.3, 1.05, "Example: $U_{60}$ = 120 mph gives\n$U_3$ = 120 (1.53 / 1.25) = 147 mph", fontsize=8.5,
        va="bottom")
save(fig, "fig1_07_durst1960_gust_duration_v1")
