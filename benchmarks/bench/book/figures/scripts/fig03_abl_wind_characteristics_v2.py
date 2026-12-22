"""Figure 3 v2: ABL wind characteristics for exposures A, B and C.
Constants of ASCE 7-98 Commentary Table C6-4 (mean hourly power law alpha-bar, gradient height zg,
Iu = c (10/z)^(1/6), Lu = l (z/10)^eps-bar, valid for z >= zmin; below zmin the value at zmin is used).
Exposure A (large city centres) was removed from ASCE 7 from the 2002 edition on; it is kept here as urban terrain.
Change from v1: Iu and Lu start at zmin of each exposure and stay constant below it, as in the standard."""
import numpy as np
from bookstyle import *

FT = 0.3048
#               alpha    zg (m)     c     l (m)      eps     zmin (m)
EXP = {"A (urban)": (1/3.0, 1500 * FT, 0.45, 180 * FT, 1/2.0, 60 * FT, ORANGE, "-"),
       "B (suburban)": (1/4.0, 1200 * FT, 0.30, 320 * FT, 1/3.0, 30 * FT, BLUE, (0, (5, 2))),
       "C (open)": (1/6.5, 900 * FT, 0.20, 500 * FT, 1/5.0, 15 * FT, AQUA, (0, (6, 2, 1.2, 2)))}
fig, axs = plt.subplots(1, 3, figsize=(6.5, 3.5), sharey=True)
fig.subplots_adjust(left=0.085, right=0.975, bottom=0.235, top=0.93, wspace=0.12)
for name, (al, zg, c, l, eps, zmin, col, ls) in EXP.items():
    zu = np.linspace(0, zg, 600)
    axs[0].plot(np.r_[(zu / zg)**al, 1], np.r_[zu, 500], color=col, ls=ls, lw=1.8, label="Exposure " + name)
    z = np.r_[0, np.linspace(zmin, zg, 300)]
    ze = np.maximum(z, zmin)
    axs[1].plot(100 * c * (10 / ze)**(1 / 6), z, color=col, ls=ls, lw=1.8)
    axs[2].plot(l * (ze / 10)**eps, z, color=col, ls=ls, lw=1.8)
axs[0].set_ylabel("Height above ground, $z$ (m)")
for a, lab, xl, tag in zip(axs, ("Mean wind speed, $U(z)/U_g$", "Turbulence intensity, $I_u$ (%)",
                                 "Integral length scale, $L_u^x$ (m)"), ((0, 1.1), (0, 50), (0, 400)), "abc"):
    a.set(xlabel=lab, xlim=xl, ylim=(0, 500))
    a.set_title(f"({tag})", fontsize=10, loc="left", pad=4)
    a.grid(color="#e6e6e6", lw=0.6)
    a.set_axisbelow(True)
    a.spines[["top", "right"]].set_visible(False)
eq = dict(fontsize=10, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1.5))
axs[0].text(0.33, 430, r"$U/U_g=(z/z_g)^{\bar\alpha}$", **eq)
axs[1].text(38, 430, r"$I_u=c\,(10/z)^{1/6}$", **eq)
axs[2].text(120, 430, r"$L_u^x=\ell\,(z/10)^{\bar\epsilon}$", **eq)
fig.legend(*axs[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False, handlelength=3)
save(fig, "fig03_abl_wind_characteristics_v2")
