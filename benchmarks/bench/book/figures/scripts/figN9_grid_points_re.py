"""Fig N9 (Ch2 v0.4, Section 2.3.9): number of grid points against Reynolds number for
wall-modelled LES, wall-resolved LES and DNS of the turbulent boundary layer on a flat-plate
airfoil of aspect ratio 4 (both surfaces).
Lines: Choi and Moin (2011, CTR Annual Research Briefs), Eqs (2.3), (2.6), (2.11), with
  Re_x0 = 5e5, nx ny nz = 2500, ny/(dx+ dz+) = 1/200 (their Table 1).
  Lz/Lx = 8 reproduces their Table 1 (aspect ratio 4 times two surfaces); checked below.
Markers: Chapman (1979, AIAA J. 17, 1293), Table 5 (LES, sublayer modelled) and Table 7
  (LES with sublayer resolution) for an airfoil of span c/5, times 20 for aspect ratio 4
  (Chapman's own factor, p. 1305). Chapman's scalings: N ~ Re^0.4 and N ~ Re^1.8."""
import os
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK, INK2, BLUE, ORANGE, AQUA

RE0, NXYZ, NYDX, LZLX = 5e5, 2500.0, 1.0 / 200.0, 8.0


def n_wm(re):
    return 54.7 * LZLX * NXYZ * re ** (2 / 7) * ((re / RE0) ** (5 / 7) - 1)


def n_wr(re):
    return 0.021 * NYDX * LZLX * re ** (13 / 7) * (1 - (RE0 / re) ** (6 / 7))


def n_dns(re):
    return 0.000153 * LZLX * re ** (37 / 14) * (1 - (RE0 / re) ** (23 / 14))


# check against Choi and Moin (2011), Table 1
tab = {1e6: (3.63e7, 5.23e7), 1e7: (8.20e8, 7.76e9), 1e8: (9.09e9, 5.98e11), 1e9: (9.26e10, 4.34e13)}
rows = []
for re, (wm, wr) in tab.items():
    rows.append((re, n_wm(re), wm, n_wr(re), wr, n_dns(re)))
    print(f"Re {re:.0e}: Nwm {n_wm(re):.3e} (table {wm:.2e})  Nwr {n_wr(re):.3e} (table {wr:.2e})  Ndns {n_dns(re):.3e}")
here = os.path.dirname(os.path.abspath(__file__))
csv = os.path.normpath(os.path.join(here, "..", "data", "figN9_grid_points_check.csv"))
with open(csv, "w") as f:
    f.write("Re_c,Nwm_eq2.3,Nwm_table1,Nwr_eq2.6,Nwr_table1,Ndns_eq2.11\n")
    for r in rows:
        f.write(",".join(f"{v:.4e}" for v in r) + "\n")

re = np.logspace(np.log10(7.5e5), 10, 200)
ch_re = np.array([1e6, 1e7, 1e8])
ch_wm = 20 * np.array([8e6, 2e7, 5e7])
ch_wr = 20 * np.array([1.4e7, 4e8, 2e10])

fig, ax = plt.subplots(figsize=(6.5, 3.9))
ax.loglog(re, n_dns(re), color=INK, lw=1.6, label=r"DNS, $N \sim Re_{L_x}^{37/14}$")
ax.loglog(re, n_wr(re), color=ORANGE, lw=1.6, label=r"Wall-resolved LES, $N \sim Re_{L_x}^{13/7}$")
ax.loglog(re, n_wm(re), color=BLUE, lw=1.6, label=r"Wall-modelled LES, $N \sim Re_{L_x}$")
ax.loglog(ch_re, ch_wr, "s", mfc="white", mec=ORANGE, ms=6, mew=1.2,
          label=r"Chapman (1979), sublayer resolved, $N \sim Re^{1.8}$")
ax.loglog(ch_re, ch_wm, "o", mfc="white", mec=BLUE, ms=6, mew=1.2,
          label=r"Chapman (1979), sublayer modelled, $N \sim Re^{0.4}$")
ax.set_xlim(7e5, 1e10)
ax.set_ylim(1e6, 1e25)
ax.set_xlabel(r"Reynolds number $Re_{L_x} = U L_x/\nu$")
ax.set_ylabel(r"Number of grid points $N$")
ax.grid(True, which="major", color="#e6e6e6", lw=0.6)
ax.legend(frameon=False, loc="upper left", fontsize=8)
fig.tight_layout()
save(fig, "figN9_grid_points_re_v1")
