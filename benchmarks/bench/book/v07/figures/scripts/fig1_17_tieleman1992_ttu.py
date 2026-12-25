"""Figure 1.17 (v0.7): full-scale and wind tunnel pressure coefficients on the Texas Tech experimental building
against wind azimuth, (a) wall tap, (b) roof corner tap; redrawn after Tieleman (1992). Values read from the
original figure (course Lectures 4-5, slide 24); approximate. Full scale: points; CSU wind tunnel: line.
The UWO points of the original are not redrawn."""
import numpy as np
from bookstyle import *
from ch1_digitized_data import TIELEMAN as T

rows = (("max", "$C_{p,max}$", "$-C_{p,min}$"), ("rms", "$C_{p,rms}$", "$C_{p,rms}$"),
        ("mean", "$C_{p,mean}$", "$-C_{p,mean}$"))
fig, axs = plt.subplots(3, 2, figsize=(6.5, 5.2), sharex=True)
fig.subplots_adjust(left=0.10, right=0.98, bottom=0.10, top=0.94, hspace=0.10, wspace=0.28)
for i, (q, la, lb) in enumerate(rows):
    for j, (side, lab) in enumerate((("a", la), ("b", lb))):
        ax = axs[i, j]
        kq = "min" if (side == "b" and q == "max") else q
        c = np.array(T["%s_%s_csu" % (side, kq)]); p = np.array(T["%s_%s_fs" % (side, kq)])
        ax.plot(c[:, 0], c[:, 1], color=BLUE, lw=1.2, label="wind tunnel (CSU)")
        ax.plot(p[:, 0], p[:, 1], "s", color=ORANGE, ms=3.5, label="full scale")
        ax.set_ylabel(lab)
        ax.grid(True, color=LIGHT, lw=0.5)
        ax.set_xlim(0, 360); ax.set_xticks(range(0, 361, 90))
axs[0, 0].set_title("(a) wall tap", fontsize=9)
axs[0, 1].set_title("(b) roof corner tap", fontsize=9)
for ax in axs[2]:
    ax.set_xlabel("Wind azimuth (deg)")
axs[0, 1].legend(loc="upper left", fontsize=8, frameon=False)
save(fig, "fig1_17_tieleman1992_ttu_v1")
