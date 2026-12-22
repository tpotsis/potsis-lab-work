"""Figure 21: Richards and Hoxey (1993) inlet profiles for RANS k-epsilon, and the wall-function conflict that
causes their decay along the domain (Blocken, Stathopoulos and Carmeliet, 2007, Atmos. Environ. 41, 238-252).
(a)-(c) U = u*/kappa ln((z+z0)/z0), k = u*^2/sqrt(C_mu), eps = u*^3/(kappa (z+z0)); full scale, z0 = 0.03 m
        (open terrain), U = 10 m/s at 10 m, kappa = 0.41, C_mu = 0.09.
(d) sand-grain roughness of the wall function equivalent to z0: k_s = 9.793 z0 / C_s (Blocken et al., 2007,
    Eq. 9), against the requirement that the first cell centre z_P be above k_s.
No downstream (degraded) profiles: they depend on the code and the mesh and need a run."""
import numpy as np
from bookstyle import *

kap, Cmu, z0, Ur, zr = 0.41, 0.09, 0.03, 10.0, 10.0
us = kap * Ur / np.log((zr + z0) / z0)
z = np.geomspace(0.05, 200, 300)
U = us / kap * np.log((z + z0) / z0)
k = us**2 / np.sqrt(Cmu) * np.ones_like(z)
e = us**3 / (kap * (z + z0))

fig, ax = plt.subplots(1, 4, figsize=(6.5, 2.9), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.35]))
fig.subplots_adjust(left=0.08, right=0.975, bottom=0.17, top=0.88, wspace=0.42)
for a, v, lab, c in ((ax[0], U, "$U$ (m/s)", BLUE), (ax[1], k, "$k$ (m$^2$/s$^2$)", AQUA),
                     (ax[2], e, r"$\epsilon$ (m$^2$/s$^3$)", ORANGE)):
    a.plot(v, z, color=c, lw=1.6)
    a.set_yscale("log"); a.set_ylim(0.05, 200); a.set_xlabel(lab)
    a.spines[["top", "right"]].set_visible(False)
ax[1].set_xlim(0, 3); ax[2].set_xscale("log")
ax[0].set_ylabel("$z$ (m)")
for a, l in zip(ax, "abcd"):
    a.text(0.0, 1.04, f"({l})", transform=a.transAxes, fontsize=10, weight="bold", va="bottom")
ax[0].text(0.97, 0.04, f"$u_*$ = {us:.2f} m/s\n$z_0$ = {z0} m", transform=ax[0].transAxes, fontsize=8,
           ha="right", va="bottom")

zz = np.geomspace(1e-3, 1.0, 100)
for Cs, ls in ((0.5, "-"), (0.7, (0, (4, 2))), (1.0, (0, (1, 1.5)))):
    ax[3].loglog(zz, 9.793 * zz / Cs, color=INK, lw=1.2, ls=ls, label=f"$k_s$, $C_s$ = {Cs}")
ax[3].fill_between(zz, 9.793 * zz / 0.5, 50, color=AQUA, alpha=0.15, lw=0)
ax[3].text(0.0013, 4, "allowed $z_P$\n($z_P > k_s$)", fontsize=8, color=AQUA)
ax[3].axhline(1.0, color=ORANGE, lw=0.8)
ax[3].text(0.0013, 1.15, "$z_P$ = 1 m", fontsize=7.5, color=ORANGE)
ax[3].set_xlim(1e-3, 1); ax[3].set_ylim(1e-2, 50)
ax[3].set_xlabel("$z_0$ (m)"); ax[3].set_ylabel("$k_s$ or $z_P$ (m)", labelpad=1)
ax[3].legend(loc="lower right", frameon=False, fontsize=7.5)
ax[3].spines[["top", "right"]].set_visible(False)
save(fig, "fig21_richards_hoxey_v1")
