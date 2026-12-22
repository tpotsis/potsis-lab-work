"""Figure 12: synoptic vs non-synoptic wind profiles, from closed-form expressions only.
(a) vertical profiles: synoptic ABL power law (open terrain, alpha 1/6.5, z_g 274 m, as Figure 3) against the
    downburst outflow of Wood et al. (2001), J. Wind Eng. Ind. Aerodyn. 89, 1599-1615:
    U/U_max = 1.55 (z/delta)^(1/6) [1 - erf(0.70 z/delta)], delta = height where U = U_max/2 (here 400 m).
(b) tornado tangential velocity: Rankine vortex and Burgers-Rott vortex V ~ (1 - exp(-r^2/r_c^2))/r, both scaled
    to V_max = 1 at r = r_max."""
import numpy as np
from scipy.special import erf
from bookstyle import *

fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.2), gridspec_kw=dict(width_ratios=[1, 1.15]))
fig.subplots_adjust(left=0.09, right=0.985, bottom=0.15, top=0.96, wspace=0.30)

z = np.linspace(0.5, 600, 1200)
syn = np.minimum((z / 274.0)**(1 / 6.5), 1.0)
d = 400.0
db = 1.55 * (z / d)**(1 / 6) * (1 - erf(0.70 * z / d))
db /= db.max()
a.plot(syn, z, color=BLUE, lw=1.6, label="Synoptic ABL, power law")
a.plot(db, z, color=ORANGE, lw=1.6, label="Downburst outflow (Wood et al., 2001)")
k = db.argmax()
a.plot(1, z[k], "o", ms=4, color=ORANGE)
a.annotate(f"nose, $z$ = {z[k]:.0f} m", (1, z[k]), (0.36, z[k] + 25), fontsize=8.5, color=ORANGE,
           arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.6))
a.axhline(274, color=BLUE, lw=0.6, ls=(0, (3, 2)))
a.text(0.03, 280, "$z_g$ = 274 m", fontsize=8.5, color=BLUE, va="bottom")
a.set_xlim(0, 1.12); a.set_ylim(0, 600)
a.set_xlabel(r"$U/U_{max}$"); a.set_ylabel("$z$ (m)")
a.text(0.66, 175, "Synoptic ABL\n(power law)", fontsize=8.5, color=BLUE, ha="right")
a.text(0.47, 430, "Downburst outflow\n(Wood et al., 2001)", fontsize=8.5, color=ORANGE, ha="left")
a.text(-0.20, 1.0, "(a)", transform=a.transAxes, fontsize=10, weight="bold", va="top")

r = np.linspace(1e-3, 5, 1000)
rank = np.where(r < 1, r, 1 / r)
br = (1 - np.exp(-r**2)) / r
rm = r[br.argmax()]
br /= br.max()
b.plot(r / rm, br, color=AQUA, lw=1.6, label="Burgers-Rott vortex")
b.plot(r, rank, color=INK2, lw=1.2, ls=(0, (4, 2)), label="Rankine vortex")
b.axvline(1, color=LIGHT, lw=0.8)
b.text(1.06, 0.03, "core radius $r_{max}$", fontsize=8.5, color=INK2, va="bottom")
b.text(3.0, 0.70, r"$V\propto 1/r$" + "\n(potential vortex)", fontsize=8.5, color=INK2, ha="center")
b.text(0.55, 0.10, r"$V\propto r$" + "\n(solid body)", fontsize=8.5, color=INK2, ha="center")
b.set_xlim(0, 4); b.set_ylim(0, 1.1)
b.set_xlabel(r"$r/r_{max}$"); b.set_ylabel(r"$V_\theta/V_{max}$")
b.legend(loc="upper right", frameon=False, fontsize=8)
b.text(-0.20, 1.0, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
for ax in (a, b):
    ax.spines[["top", "right"]].set_visible(False)
save(fig, "fig12_synoptic_nonsynoptic_v1")
