#!/usr/bin/env python3
"""
dt2_runs_figure.py  --  several runs: incident profiles (row 1) and u spectra at 3 heights (row 2)

    python dt2_runs_figure.py --out <png> <case>:<pp>:<tstart>:<legend> ...

Same layout and estimators as dt2_run_figure.py (Lux = U int_0^0.1s |R|; spectra with the Welch
estimator of Monitor/monitor.py), one colour per run, imposed inflow not drawn.
"""
import argparse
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

COL = ["#C62828", "#1565C0", "#EF6C00", "#2E7D32", "#6A1B9A"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--heights", type=float, nargs=3, default=[0.02, 0.08, 0.3])
    ap.add_argument("--ti_max", type=float, default=0.6)
    ap.add_argument("--lux_max", type=float, default=0.6)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tg = load_target()
    runs = []
    for r in a.runs:
        case, pp, ts, leg = r.split(":")
        t, l, U = read_probes(os.path.join(case, pp, "probesIncident"))
        st, dt, Ut = probe_stats(t, U, float(ts))
        runs.append(dict(leg=leg, z=l[:, 2], x=l[0, 0], st=st, dt=dt, U=Ut, t0=float(ts), t1=t[-1]))
        print(f"{leg}: t = {ts}-{t[-1]:.2f} s")

    fig, axs = plt.subplots(2, 3, figsize=(17, 11.5), gridspec_kw=dict(height_ratios=[1.15, 1]))
    xl = ["U [m/s]", r"TI$_u$ [-]", r"$L_{ux}$ [m]"]
    for k in range(3):
        ax = axs[0, k]
        ax.plot(tg[:, k + 1], tg[:, 0], "k*-", ms=7, lw=1.2, label="CWT target (incident)")
        for r, c in zip(runs, COL):
            ax.plot(r["st"][:, k], r["z"], "o-", color=c, ms=4, lw=1.6,
                    label=f"{r['leg']}  LES x = {r['x']:g} m, t = {r['t0']:g}-{r['t1']:.1f} s")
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

    z = runs[0]["z"]
    for ax, h in zip(axs[1], a.heights):
        j = int(np.argmin(abs(z - h)))
        Utg, TItg, Ltg = [np.interp(z[j], tg[:, 0], tg[:, i]) for i in (1, 2, 3)]
        ts = target_series(z[j])
        if ts is not None:
            f, s = spec(ts)
            ax.loglog(f, s, color="0.45", lw=1.0, label=f"CWT  TI {TItg:.3f}, Lux {Ltg:.3f} m")
        print(f"  z = {z[j] * 1e3:.0f} mm  target TI {TItg:.3f} Lux {Ltg:.3f}")
        for r, c in zip(runs, COL):
            f, s = spec(r["U"][:, j, 0], 1.0 / r["dt"])
            ax.loglog(f, s, color=c, lw=0.9, alpha=0.85,
                      label=f"{r['leg']}  TI {r['st'][j, 1]:.3f}, Lux {r['st'][j, 2]:.3f} m")
            print(f"    {r['leg']}  U {r['st'][j, 0]:.2f}  TI {r['st'][j, 1]:.3f}  Lux {r['st'][j, 2]:.3f}")
        ff = np.logspace(-1, np.log10(500), 300)
        ax.loglog(ff, von_karman(ff, Utg, Ltg), "k--", lw=1.6, label="von Karman (target U, Lux)")
        ax.axvline(Utg / (2 * 0.023), color="0.4", ls=":", lw=1)
        ax.set_title(f"z = {z[j] * 1e3:.0f} mm", fontsize=11)
        ax.set_xlim(0.1, 500)
        ax.set_ylim(5e-3, 1)
        ax.set_xlabel("f [Hz]")
        ax.grid(True, which="both", alpha=0.2)
        ax.legend(fontsize=8.5, frameon=False, loc="lower left")
    axs[1, 0].set_ylabel(r"$fS_u/\sigma_u^2$")
    fig.suptitle(f"Incident flow at x = {runs[0]['x']:g} m, y = 0: " + ", ".join(r["leg"] for r in runs) +
                 "   (dotted: LES cut-off U/2$\\Delta$ with target U)", fontsize=12)
    fig.tight_layout()
    fig.savefig(a.out, dpi=120)
    print("written", a.out)


if __name__ == "__main__":
    main()
