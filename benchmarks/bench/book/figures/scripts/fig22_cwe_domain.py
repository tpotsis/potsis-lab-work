"""Figure 22: computational domain and boundary conditions for a building of height H.
Dimensions after Franke et al. (2007), COST Action 732 best practice guideline, and Tominaga et al. (2008), AIJ
guidelines: inlet 5H upstream, outlet 15H downstream (AIJ: at least 10H), sides and top 5H from the building,
blockage ratio below 3 %. Boundary types as used in OpenFOAM for LES-DT and RANS."""
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 4.4))
s = fig.add_axes([0.02, 0.50, 0.96, 0.48]); p = fig.add_axes([0.02, 0.00, 0.96, 0.48])
B = 1.0
for a in (s, p):
    a.set_xlim(-10.2, 19.6); a.set_aspect("equal"); a.axis("off")
s.set_ylim(-1.3, 7.4); p.set_ylim(-7.0, 6.5)


def dim(a, p0, p1, txt, off=(0, 0.25), **kw):
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>", mutation_scale=6, color=INK2, lw=0.7,
                                shrinkA=0, shrinkB=0))
    a.text((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1], txt, ha="center", va="center",
           fontsize=8.5, bbox=dict(fc="white", ec="none", pad=0.2), **kw)


def lab(a, x, y, title, bc, ha="center", va="center", rot=0, col=BLUE):
    a.text(x, y, f"{title}\n{bc}", ha=ha, va=va, fontsize=8, color=col, rotation=rot, linespacing=1.1)


# side view
s.add_patch(Rectangle((-5, 0), 20 + B, 6, fc="#f7f9fc", ec=INK, lw=1.0))
s.add_patch(Rectangle((0, 0), B, 1, fc="#e6c5b0", ec=INK, lw=0.8))
s.plot([-5.6, 16.6], [0, 0], color=INK, lw=1.4)
lab(s, -5.25, 3.0, "Inlet", "ABL profile (RANS),\nLES-DT inflow", ha="right")
lab(s, 16.25, 3.0, "Outlet", "zeroGradient $U$,\n$p$ = 0", ha="left")
lab(s, 5.5, 6.25, "Top", "symmetry (slip)", va="bottom")
lab(s, 7.5, -0.25, "Ground", "rough wall, wall functions", va="top", col=INK2)
s.text(0.5, 1.15, "Building, no-slip", ha="center", va="bottom", fontsize=8)
dim(s, (-5, 5.3), (0, 5.3), "5$H$", off=(0.8, 0.25))
dim(s, (B, 5.3), (B + 15, 5.3), "15$H$ (AIJ: ≥ 10$H$)")
dim(s, (2.6, 1.0), (2.6, 6.0), "5$H$", off=(0.45, 0))
dim(s, (-0.5, 0), (-0.5, 1), "$H$", off=(-0.4, 0))
z = __import__("numpy").linspace(0, 5.6, 50)
s.plot(-4.6 + 2.2 * (z / 5.6)**0.25, z, color=BLUE, lw=1.3)
s.text(-10.2, 7.3, "(a) Side view", fontsize=9.5, weight="bold", va="top")

# plan view
p.add_patch(Rectangle((-5, -5.5), 20 + B, 11, fc="#f7f9fc", ec=INK, lw=1.0))
p.add_patch(Rectangle((0, -0.5), B, B, fc="#e6c5b0", ec=INK, lw=0.8))
lab(p, -5.25, 0, "Inlet", "", ha="right")
lab(p, 16.25, 0, "Outlet", "", ha="left")
lab(p, 5.5, 5.65, "Side", "symmetry or periodic", va="bottom")
lab(p, 5.5, -5.65, "Side", "symmetry or periodic", va="top")
dim(p, (0.5, 0.5), (0.5, 5.5), "5$H$", off=(0.45, 0))
dim(p, (0.5, -0.5), (0.5, -5.5), "5$H$", off=(0.45, 0))
p.annotate("", (-2.0, 0), (-4.2, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4))
p.text(-3.1, 0.3, "Wind", fontsize=8.5, color=BLUE, ha="center", va="bottom")
p.text(9.0, -2.4, r"Blockage $A_{building}/A_{domain}$ < 3 %", fontsize=8.5, ha="center",
       bbox=dict(fc="white", ec=INK2, lw=0.6, pad=0.3))
p.text(-10.2, 6.4, "(b) Plan view", fontsize=9.5, weight="bold", va="top")
save(fig, "fig22_cwe_domain_v1")
