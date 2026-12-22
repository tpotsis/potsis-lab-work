"""Figure 23: classification of LES inflow generation methods, after Tabor and Baba-Ahmadi (2010), Computers &
Fluids 39, 553-567, and the inflow review of Potsis (2024, thesis Ch. 2 to 3). The Dynamic Terrain method is a
separate branch, as in the draft caption, with a forward reference to Chapter 3."""
from matplotlib.patches import FancyBboxPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 4.0))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 6.5); ax.set_ylim(0, 4.0); ax.axis("off")


def box(x, y, w, h, s, fc="white", ec=INK, fs=8.2, weight=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.05",
                                fc=fc, ec=ec, lw=0.9))
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, weight=weight, linespacing=1.1)


def link(x0, y0, x1, y1):
    ym = (y0 + y1) / 2
    ax.plot([x0, x0, x1, x1], [y0, ym, ym, y1], color=INK2, lw=0.8)


box(3.25, 3.72, 2.6, 0.38, "LES inflow generation", fc="#eeeeee", fs=9.5, weight="bold")
fam = [(1.05, "Precursor and recycling", "#dfeaf8"), (3.25, "Synthetic", "#fdeee6"),
       (5.45, "Dynamic Terrain (LES-DT)", "#e7f6f1")]
for x, t, c in fam:
    link(3.25, 3.53, x, 3.17)
    box(x, 2.98, 2.0, 0.36, t, fc=c, fs=8.8, weight="bold")
leaves = {
    1.05: ["Separate precursor run,\nstored planes", "Recycling and rescaling\n(Lund et al., 1998)",
           "Concurrent precursor,\nmapped inlet"],
    3.25: ["Random Fourier modes\n(Smirnov et al., 2001;\nCDRFG, Aboshosha et al., 2015)",
           "Digital filter\n(Klein et al., 2003;\nXie and Castro, 2008)",
           "Synthetic eddies, vortex\n(Jarrin et al., 2006;\nMathey et al., 2006)"],
    5.45: ["Inlet velocities built\nfrom wind tunnel\nvelocity records",
           "Inlet frequency tunes\nthe spectrum\n(Potsis and Stathopoulos, 2022)",
           "Chapter 3: time series,\ntime-space discretisation,\nmean and $I_u$ calibration"],
}
ys = [2.38, 1.78, 1.18]
for x, ls in leaves.items():
    ax.plot([x - 0.92, x - 0.92], [2.80, ys[-1]], color=INK2, lw=0.8)
    for y, t in zip(ys, ls):
        ax.plot([x - 0.92, x - 0.86], [y, y], color=INK2, lw=0.8)
        box(x + 0.07, y, 1.84, 0.50, t, fs=7.6, ec="#9a9a9a", fc="#e7f6f1" if t.startswith("Chapter 3") else "white")
pros = {1.05: ("+ physical turbulence,\n   correct spectra", "– costly, long run-up;\n   hard to target a profile"),
        3.25: ("+ cheap, target $I_u$, $L_u$\n   and spectra prescribed", "– not divergence-free;\n   decay near the inlet"),
        5.45: ("+ matches a measured\n   wind tunnel flow", "– needs wind tunnel data;\n   inlet tuning step")}
for x, (pl, mi) in pros.items():
    ax.text(x - 0.92, 0.62, pl, fontsize=7.6, color=AQUA, va="center", ha="left", linespacing=1.05)
    ax.text(x - 0.92, 0.22, mi, fontsize=7.6, color=ORANGE, va="center", ha="left", linespacing=1.05)
save(fig, "fig23_inflow_generation_v1")
