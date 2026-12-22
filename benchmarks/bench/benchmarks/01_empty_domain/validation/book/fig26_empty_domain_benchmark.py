"""Figure 26: empty-domain benchmark, real LES-DT run (no synthetic data).
Run DTv2_hyb_zm_s20_D23_it8 (supervisor, job 28777653): empty Concordia WT domain, polyMeshV2_D23mm (1.69 M cells),
LES-DTv2 hybrid inflow, 12 s, statistics t = 2-12 s (fig26_data.py).
Target: Concordia BLWT incident flow at the model location (zenodo_montreal_les_wt/IncidentFlow/statistics.csv).
Imposed inflow at x = 0: inflow_report_DTv2_hyb_zm_s20_D23_it8/inflow_stats (U_in, TI_in).
(a) U(z), (b) TI_u(z) at x = 0 (imposed), 0.05, 1.0 and 3.0 m with the +-10 % band of the target;
(c) TI_u against fetch x at z = 20, 80 and 300 mm."""
import os
import numpy as np
import pandas as pd
from bookstyle import *

D = os.environ.get("STATS", "/scratch/potsis/potsis-lab/benchmarks/book/figures/data/fig26_it8_fetch_stats.csv")
TGT = os.environ.get("TGT", "/home/potsis/links/scratch/TS1/zenodo_montreal_les_wt/IncidentFlow/statistics.csv")
INF = os.environ.get("INF", "/scratch/potsis/LES-DT1/inflow_report_DTv2_hyb_zm_s20_D23_it8/inflow_stats_DTv2_hyb_zm_s20_D23_it8.csv")

s = pd.read_csv(D)
t = pd.read_csv(TGT); t = t[t.source == "CWT"]
inf = pd.read_csv(INF)

fig, (a, b, c) = plt.subplots(1, 3, figsize=(6.5, 3.0), gridspec_kw=dict(width_ratios=[1, 1, 1.25]))
fig.subplots_adjust(left=0.085, right=0.985, bottom=0.255, top=0.95, wspace=0.42)

for ax, col, inc in ((a, "U_mps", "U_in"), (b, "TIu", "TI_in")):
    tv = t.U_mps if col == "U_mps" else t.TI
    ax.fill_betweenx(t.z_m, 0.9 * tv, 1.1 * tv, color=LIGHT, alpha=0.6, lw=0, label=r"Target $\pm$10 %")
    ax.plot(tv, t.z_m, "k*-", ms=4, lw=0.9, label="Target (BLWT incident)")
    ax.plot(inf[inc], inf.z_mm / 1000, ls=(0, (3, 2)), color=INK2, lw=0.9, label="Imposed inflow, $x$ = 0")
    for x, colr, mk, lab in ((0.05, ORANGE, "s", "LES, $x$ = 0.05 m"), (1.0, BLUE, "o", "LES, $x$ = 1.0 m"),
                             (3.0, AQUA, "^", "LES, $x$ = 3.0 m")):
        d = s[np.isclose(s.x_m, x)]
        ax.plot(d[col], d.z_m, marker=mk, color=colr, ms=3, lw=1.1, label=lab)
    ax.set_ylim(0, 0.47)
    ax.spines[["top", "right"]].set_visible(False)
a.set_xlim(0, 13); a.set_xlabel(r"$U$ (m/s)"); a.set_ylabel(r"$z$ (m)")
b.set_xlim(0, 0.6); b.set_xlabel(r"$I_u = \sigma_u/U$")
a.text(-0.30, 1.0, "(a)", transform=a.transAxes, fontsize=10, weight="bold", va="top")
b.text(-0.22, 1.0, "(b)", transform=b.transAxes, fontsize=10, weight="bold", va="top")
h, l = a.get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=3, frameon=False, fontsize=8, bbox_to_anchor=(0.5, -0.01))

f = s[s.probe == "probesV2Fetch"]
for z, colr, mk in ((0.02, ORANGE, "s"), (0.08, BLUE, "o"), (0.30, AQUA, "^")):
    d = f[np.isclose(f.z_m, z)].sort_values("x_m")
    tz = float(t.TI[np.isclose(t.z_m, z)].iloc[0])
    iz = float(inf.TI_in[inf.z_mm == round(z * 1000)].iloc[0])
    c.axhspan(0.9 * tz, 1.1 * tz, color=colr, alpha=0.12, lw=0)
    c.axhline(tz, color=colr, lw=0.8, ls=(0, (3, 2)))
    c.plot(np.r_[0, d.x_m], np.r_[iz, d.TIu], marker=mk, color=colr, ms=3, lw=1.1, label=f"$z$ = {z * 1000:.0f} mm")
c.axvline(2.1, color=INK2, lw=0.8, ls=":")
c.text(2.07, 0.015, "turntable\ncentre", fontsize=7.5, color=INK2, va="bottom", ha="right")
c.set_xlim(-0.05, 3.1); c.set_ylim(0, 0.45)
c.set_xlabel(r"Fetch $x$ (m)"); c.set_ylabel(r"$I_u$")
c.legend(loc="upper right", frameon=False, fontsize=8)
c.spines[["top", "right"]].set_visible(False)
c.text(-0.30, 1.0, "(c)", transform=c.transAxes, fontsize=10, weight="bold", va="top")
save(fig, "fig26_empty_domain_benchmark_v1")
