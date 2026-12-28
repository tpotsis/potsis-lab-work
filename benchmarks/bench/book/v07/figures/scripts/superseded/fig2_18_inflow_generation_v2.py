"""Figure 2.18 v2: classification of LES inflow generation methods, after Tabor and Baba-Ahmadi (2010), Computers &
Fluids 39, 553-567, and the inflow review of Potsis (2024, thesis Ch. 2 to 3).
v2 (supervisor, 2026-12-27 23:48Z): DNS added as a fourth branch at the end (right), after LES-DT.
DNS references: Kim, Moin and Moser (1987) JFM 177, 133-166; Spalart (1988) JFM 187, 61-98;
Lee and Moser (2015) JFM 774, 395-415."""
from matplotlib.patches import FancyBboxPatch
from bookstyle import *

W, H = 8.6, 4.0
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")


def box(x, y, w, h, s, fc="white", ec=INK, fs=8.2, weight=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.05",
                                fc=fc, ec=ec, lw=0.9))
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, weight=weight, linespacing=1.1)


def link(x0, y0, x1, y1):
    ym = (y0 + y1) / 2
    ax.plot([x0, x0, x1, x1], [y0, ym, ym, y1], color=INK2, lw=0.8)


XC = W / 2
box(XC, 3.72, 2.6, 0.38, "LES inflow generation", fc="#eeeeee", fs=9.5, weight="bold")
xs = [1.07, 3.22, 5.37, 7.52]
fam = [(xs[0], "Precursor and recycling", "#dfeaf8"), (xs[1], "Synthetic", "#fdeee6"),
       (xs[2], "Dynamic Terrain (LES-DT)", "#e7f6f1"), (xs[3], "Direct numerical\nsimulation (DNS)", "#efe9f6")]
for x, t, c in fam:
    link(XC, 3.53, x, 3.17)
    box(x, 2.98, 2.0, 0.36, t, fc=c, fs=8.6 if "\n" not in t else 8.0, weight="bold")
leaves = {
    xs[0]: ["Separate precursor run,\nstored planes", "Recycling and rescaling\n(Lund et al., 1998)",
            "Concurrent precursor,\nmapped inlet"],
    xs[1]: ["Random Fourier modes\n(Smirnov et al., 2001;\nCDRFG, Aboshosha et al., 2015)",
            "Digital filter\n(Klein et al., 2003;\nXie and Castro, 2008)",
            "Synthetic eddies, vortex\n(Jarrin et al., 2006;\nMathey et al., 2006)"],
    xs[2]: ["Inlet velocities built\nfrom wind tunnel\nvelocity records",
            "Inlet frequency tunes\nthe spectrum\n(Potsis and Stathopoulos, 2022)",
            "Chapter 3: time series,\ntime-space discretisation,\nmean and $I_u$ calibration"],
    xs[3]: ["Inlet planes from DNS\nof channel flow\n(Kim et al., 1987)",
            "Spatially developing\nboundary layer\n(Spalart, 1988)",
            "DNS databases at\nhigher Re$_\\tau$\n(Lee and Moser, 2015)"],
}
ys = [2.38, 1.78, 1.18]
for x, ls in leaves.items():
    ax.plot([x - 0.92, x - 0.92], [2.80, ys[-1]], color=INK2, lw=0.8)
    for y, t in zip(ys, ls):
        ax.plot([x - 0.92, x - 0.86], [y, y], color=INK2, lw=0.8)
        box(x + 0.07, y, 1.84, 0.50, t, fs=7.6, ec="#9a9a9a", fc="#e7f6f1" if t.startswith("Chapter 3") else "white")
pros = {xs[0]: ("+ physical turbulence,\n   correct spectra", "– costly, long run-up;\n   hard to target a profile"),
        xs[1]: ("+ cheap, target $I_u$, $L_u$\n   and spectra prescribed", "– not divergence-free;\n   decay near the inlet"),
        xs[2]: ("+ matches a measured\n   wind tunnel flow", "– needs wind tunnel data;\n   inlet tuning step"),
        xs[3]: ("+ all scales resolved,\n   no turbulence model", "– low Reynolds number only;\n   far from the ABL")}
for x, (pl, mi) in pros.items():
    ax.text(x - 0.92, 0.62, pl, fontsize=7.6, color=AQUA, va="center", ha="left", linespacing=1.05)
    ax.text(x - 0.92, 0.22, mi, fontsize=7.6, color=ORANGE, va="center", ha="left", linespacing=1.05)
save(fig, "fig2_18_inflow_generation_v2")
