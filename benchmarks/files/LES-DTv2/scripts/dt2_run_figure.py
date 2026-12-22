#!/usr/bin/env python3
"""
dt2_run_figure.py  --  one run: incident profiles (row 1) and u spectra at 3 heights (row 2)

    python dt2_run_figure.py --case <case> --label <name> [--pp postProcessing] [--tstart 2.0]
                             [--heights 0.02 0.08 0.3] [--legend it2] --out <png>

Row 1: U, TI_u, Lux at the incident probes (Lux = U int_0^0.1s |R|, the definition of the CWT target),
       CWT target, imposed inflow (dashed, from <case>/inflow_report_<label>).
Row 2: fS_u/sigma_u^2, estimator of Monitor/monitor.py (Welch, nperseg = min(4096, N/4), 50 % overlap,
       no smoothing); CWT target series with the same estimator; von Karman with the target U and Lux.
"""
import argparse
import glob
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2.foamio import read_probes                                  # noqa: E402
from lesdt2.spectra import von_karman                                  # noqa: E402
from dt2_post import load_target, target_series, probe_stats           # noqa: E402
from dt2_spec_monitor import spec                                      # noqa: E402

CRUN, CINF = "#00838F", "#00838F"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--pp", default="postProcessing")
    ap.add_argument("--tstart", type=float, default=2.0)
    ap.add_argument("--heights", type=float, nargs=3, default=[0.02, 0.08, 0.3])
    ap.add_argument("--legend", default=None)
    ap.add_argument("--ti_max", type=float, default=0.6, help="x-axis upper limit of the TI_u panel")
    ap.add_argument("--lux_max", type=float, default=0.6, help="x-axis upper limit of the Lux panel [m]")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    leg = a.legend or a.label
    tg = load_target()
    t, l, U = read_probes(os.path.join(a.case, a.pp, "probesIncident"))
    st, dt, Ut = probe_stats(t, U, a.tstart)
    z = l[:, 2]
    fi = sorted(glob.glob(os.path.join(a.case, f"inflow_report_{a.label}", "inflow_stats_*.csv")))
    inf = np.loadtxt(fi[0], delimiter=",", skiprows=1) if fi else None

    fig, axs = plt.subplots(2, 3, figsize=(17, 11), gridspec_kw=dict(height_ratios=[1.15, 1]))
    xl = ["U [m/s]", r"TI$_u$ [-]", r"$L_{ux}$ [m]"]
    for k in range(3):
        ax = axs[0, k]
        ax.plot(tg[:, k + 1], tg[:, 0], "k*-", ms=7, lw=1.2, label="CWT target (incident)")
        ax.plot(st[:, k], z, "o-", color=CRUN, ms=5, lw=2, label=f"{leg}  LES x = {l[0, 0]:g} m")
        if inf is not None:
            ax.plot(inf[:, k + 1], inf[:, 0] / 1e3, "^--", color=CINF, ms=4, lw=1, alpha=0.6,
                    label=f"{leg}  imposed inflow x = 0")
        for h in a.heights:
            ax.axhline(h, color="0.75", lw=0.8, ls=":")
        ax.set_xlabel(xl[k])
        ax.set_ylim(0, 0.47)
        ax.set_xlim(0, [None, a.ti_max, a.lux_max][k])
        ax.grid(alpha=0.25)
        for s_ in ("top", "right"):
            ax.spines[s_].set_visible(False)
    axs[0, 0].set_ylabel("z [m]")
    axs[0, 0].legend(fontsize=9.5, frameon=False, loc="upper left")

    print(f"{leg}: t = {a.tstart:g}-{t[-1]:.2f} s")
    for ax, h in zip(axs[1], a.heights):
        j = int(np.argmin(abs(z - h)))
        Utg, TItg, Ltg = [np.interp(z[j], tg[:, 0], tg[:, i]) for i in (1, 2, 3)]
        ts = target_series(z[j])
        if ts is not None:
            f, s = spec(ts)
            ax.loglog(f, s, color="0.45", lw=1.0, label="CWT target (WT series)")
        f, s = spec(Ut[:, j, 0], 1.0 / dt)
        ax.loglog(f, s, color=CRUN, lw=1.0, alpha=0.9, label=f"{leg}  LES")
        ff = np.logspace(-1, np.log10(500), 300)
        ax.loglog(ff, von_karman(ff, Utg, Ltg), "k--", lw=1.6, label="von Karman (target U, Lux)")
        ax.axvline(st[j, 0] / (2 * 0.023), color="0.4", ls=":", lw=1)
        ax.set_title(f"z = {z[j] * 1e3:.0f} mm\nU = {st[j, 0]:.2f} ({Utg:.2f}) m/s,  TI = {st[j, 1]:.3f} ({TItg:.3f}),"
                     f"  Lux = {st[j, 2]:.3f} ({Ltg:.3f}) m", fontsize=10.5)
        ax.set_xlim(0.1, 500)
        ax.set_ylim(5e-3, 1)
        ax.set_xlabel("f [Hz]")
        ax.grid(True, which="both", alpha=0.2)
        print(f"  z = {z[j] * 1e3:.0f} mm  U {st[j, 0]:.2f}/{Utg:.2f}  TI {st[j, 1]:.3f}/{TItg:.3f}  Lux {st[j, 2]:.3f}/{Ltg:.3f}")
    axs[1, 0].set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[1, 0].legend(fontsize=9, frameon=False, loc="lower left")
    fig.suptitle(f"{leg}: incident flow at x = {l[0, 0]:g} m, y = 0, t = {a.tstart:g}-{t[-1]:.1f} s   "
                 f"(target in brackets; dotted: LES cut-off U/2$\\Delta$)", fontsize=12)
    fig.tight_layout()
    fig.savefig(a.out, dpi=120)
    print("written", a.out)


if __name__ == "__main__":
    main()
