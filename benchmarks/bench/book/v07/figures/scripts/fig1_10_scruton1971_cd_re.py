"""Figure 1.10 (v0.7): drag coefficient against Reynolds number for square sections with corner radius r/h = 0.021,
0.167 and 0.333 and for the circular cylinder (r/h = 0.5) with three sand roughnesses k/d, redrawn after Scruton and
Rogers (1971). Values read from the original figure (course Lectures 4-5, slide 10); approximate."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from matplotlib.patches import FancyBboxPatch, Circle
from bookstyle import *
from ch1_digitized_data import SCRUTON


def curve(pts):
    x, y = np.array(pts).T
    lx = np.log10(x)
    f = PchipInterpolator(lx, y)
    xx = np.linspace(lx[0], lx[-1], 300)
    return 10 ** xx, f(xx)


fig, axs = plt.subplots(4, 1, figsize=(5.6, 6.2), sharex=True)
fig.subplots_adjust(left=0.11, right=0.74, bottom=0.08, top=0.98, hspace=0.12)
cols = {"smooth": INK, "k/d = 0.002": BLUE, "k/d = 0.007": ORANGE, "k/d = 0.020": AQUA}
for ax, (key, d) in zip(axs, SCRUTON.items()):
    for lab, pts in d["curves"].items():
        x, y = curve(pts)
        ax.semilogx(x, y, color=cols.get(lab, BLUE), lw=1.4, label=lab or None)
    ax.set_ylim(*d["ylim"]); ax.set_xlim(1e4, 1e7)
    ax.set_ylabel("$C_D$")
    ax.grid(True, which="major", color=LIGHT, lw=0.5)
    ax.text(0.015, 0.90, "(%s)" % key, transform=ax.transAxes, fontsize=9, weight="bold", va="top")
    # section sketch in the margin
    sk = fig.add_axes([0.77, ax.get_position().y0 + 0.02, 0.10, ax.get_position().height - 0.04])
    sk.set_aspect("equal"); sk.axis("off"); sk.set_xlim(-1, 1); sk.set_ylim(-1, 1)
    r = float(d["rh"]) * 1.2
    if key == "d":
        sk.add_patch(Circle((0, 0), 0.6, fc="#eeeeee", ec=INK, lw=0.9))
    else:
        sk.add_patch(FancyBboxPatch((-0.6 + r, -0.6 + r), 1.2 - 2 * r, 1.2 - 2 * r,
                                    boxstyle="round,pad=%.3f" % r, fc="#eeeeee", ec=INK, lw=0.9))
    sk.annotate("", (-0.65, 0), (-1.0, 0), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.8))
    fig.text(0.885, ax.get_position().y0 + ax.get_position().height / 2,
             "$r/h$ = %s%s" % (d["rh"], "\n(circular)" if key == "d" else ""), va="center", fontsize=8.5)
axs[3].legend(loc="upper right", fontsize=7.5, frameon=False, ncol=2)
axs[3].set_xlabel("Reynolds number $Re$")
for x, t in ((3e4, "sub-critical"), (3.5e5, "critical"), (3e6, "super-critical")):
    axs[3].text(x, 0.25, t, ha="center", fontsize=8, color=INK2)
save(fig, "fig1_10_scruton1971_cd_re_v1")
