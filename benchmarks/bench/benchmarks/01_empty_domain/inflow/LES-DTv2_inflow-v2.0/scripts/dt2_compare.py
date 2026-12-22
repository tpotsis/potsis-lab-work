#!/usr/bin/env python3
"""
dt2_compare.py  --  incident profiles and spectra of several runs on one figure.

    python dt2_compare.py --out <dir> --tag <tag> <case>:<label>[:<pp>:<delta>:<tstart>:<legend>] ...

Optional per-run fields override --pp, --delta, --tstart (e.g. the LES-DT v1 run).
Probe records with a variable time step are resampled to the median dt.

<case>/postProcessing/probesIncident        : LES incident probes (t >= tstart)
<case>/inflow_report_<label>/inflow_stats_*  : imposed inflow profile (dashed)

compare_profiles_<tag>.png : U, TI, Lux at the incident location, target, inflows
compare_spectra_<tag>.png  : fS_u/sigma_u^2 at the incident location, target, von Karman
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
from lesdt2.foamio import read_probes                     # noqa: E402
from lesdt2.spectra import von_karman                     # noqa: E402
from dt2_post import load_target, target_series, probe_stats, nspec   # noqa: E402

COL = ["#C62828", "#1565C0", "#EF6C00", "#6A1B9A", "#2E7D32", "#00838F", "#AD1457", "#5D4037"]

# TPU suburban (alpha = 1/4) incident target, digitised (Monitor/monitor.py): the target of DT_v2 / v2.01
TPU_U = (np.array([1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40, 50]) / 100,
         np.array([0.38, 0.44, 0.48, 0.52, 0.55, 0.57, 0.59, 0.61, 0.65, 0.68, 0.73, 0.77, 0.80, 0.85,
                   0.90, 0.94, 0.97, 1.02]) / 0.80)
TPU_TI = (np.array([1, 2, 3, 5, 7, 10, 15, 20, 30, 40, 50]) / 100,
          np.array([27.0, 25.0, 24.0, 22.5, 21.5, 20.0, 18.0, 16.5, 14.0, 12.5, 11.0]) / 100)
TPU_L = (np.array([2.5, 5.0, 10.0]) / 100, np.array([22.0, 34.0, 41.0]) / 100)


def powerfit(z, U, zref, zmin, zmax):
    """U_ref = U(zref) (linear interpolation); alpha = slope of ln U vs ln z (least squares)."""
    z, U = np.asarray(z, float), np.asarray(U, float)
    o = np.argsort(z)
    z, U = z[o], U[o]
    Uref = float(np.interp(zref, z, U))
    m = (z >= zmin) & (z <= zmax) & (U > 0)
    alpha, _ = np.polyfit(np.log(z[m]), np.log(U[m]), 1)
    return Uref, float(alpha)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--tstart", type=float, default=2.0)
    ap.add_argument("--pp", default="postProcessing")
    ap.add_argument("--delta", type=float, default=0.023)
    ap.add_argument("--zref", type=float, default=0.2, help="U normalised by U(zref)")
    ap.add_argument("--fit_zmin", type=float, default=0.0, help="power-law fit range [m]")
    ap.add_argument("--fit_zmax", type=float, default=0.45)
    ap.add_argument("--no_inflow", action="store_true", help="do not draw the imposed inflow profiles")
    ap.add_argument("--tpu", action="store_true", help="also draw the TPU suburban target (DT_v2, v2.01)")
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    tgt = load_target()
    runs = []
    for spec in a.runs:
        f = spec.split(":")
        case, label = f[0], f[1]
        pp = f[2] if len(f) > 2 and f[2] else a.pp
        delta = float(f[3]) if len(f) > 3 and f[3] else a.delta
        tstart = float(f[4]) if len(f) > 4 and f[4] else a.tstart
        legend = f[5] if len(f) > 5 and f[5] else label
        t, locs, U = read_probes(os.path.join(case, pp, "probesIncident"))
        d = np.diff(t)
        if d.std() > 1e-3 * np.median(d):                       # variable dt -> uniform
            tu = np.arange(t[0], t[-1], np.median(d))
            U = np.stack([[np.interp(tu, t, U[:, j, c]) for c in range(3)] for j in range(U.shape[1])],
                         axis=0).transpose(2, 0, 1)
            t = tu
        st, dt, Ut = probe_stats(t, U, tstart)
        fi = sorted(glob.glob(os.path.join(case, f"inflow_report_{label}", "inflow_stats_*.csv")))
        inf = np.loadtxt(fi[0], delimiter=",", skiprows=1) if fi else None
        runs.append(dict(label=legend, z=locs[:, 2], x=locs[0, 0], st=st, U=Ut, dt=dt, inf=inf, delta=delta))
        print(f"{legend}: x = {locs[0, 0]} m, {Ut.shape[0]} samples, dt = {dt:.3g} s, t = {tstart:.2f}-{t[-1]:.2f} s")

    # ---------- profiles (U normalised by U(zref); power-law exponent from ln U vs ln z)
    fz = dict(zref=a.zref, zmin=a.fit_zmin, zmax=a.fit_zmax)
    lines = [("CWT target (incident)", tgt[:, 0], tgt[:, 1:4], "k", "*-", 6, 1.2, 1.0)]
    for r, c in zip(runs, COL):
        lines.append((f"{r['label']}  LES x = {r['x']:g} m", r["z"], r["st"][:, :3], c, "o-", 4, 1.4, 1.0))
        if r["inf"] is not None and not a.no_inflow:
            lines.append((f"{r['label']}  inflow x = 0", r["inf"][:, 0] / 1000, r["inf"][:, 1:4], c, "^--", 3, 0.8, 0.6))
    fig, axs = plt.subplots(1, 3, figsize=(17, 7), sharey=True)
    print(f"\nU_ref = U(z = {a.zref:g} m), alpha from ln U = alpha ln z + c over z = {a.fit_zmin:g}-{a.fit_zmax:g} m")
    for lab, z, q, c, mk, ms, lw, al in lines:
        Uref, alpha = powerfit(z, q[:, 0], **fz)
        print(f"  {lab:45s} U_ref = {Uref:6.2f} m/s  alpha = {alpha:.3f}")
        axs[0].plot(q[:, 0] / Uref, z, mk, color=c, ms=ms, lw=lw, alpha=al,
                    label=f"{lab}\n    $U_{{ref}}$ = {Uref:.2f} m/s, $\\alpha$ = {alpha:.3f}")
        axs[1].plot(q[:, 1], z, mk, color=c, ms=ms, lw=lw, alpha=al)
        axs[2].plot(q[:, 2], z, mk, color=c, ms=ms, lw=lw, alpha=al)
    if a.tpu:
        kw = dict(color="0.5", marker="s", ms=4, lw=1.0, ls="--", label="TPU suburban target (DT_v2, v2.01)")
        axs[0].plot(TPU_U[1], TPU_U[0], **kw)
        axs[1].plot(TPU_TI[1], TPU_TI[0], **kw)
        axs[2].plot(TPU_L[1], TPU_L[0], **kw)
    axs[0].axhline(a.zref, color="0.6", lw=0.6, ls=":")
    for ax, xl in zip(axs, [f"U / U(z = {a.zref:g} m) [-]", r"TI$_u$ [-]", r"$L_{ux}$ [m]"]):
        ax.set_xlabel(xl)
        ax.grid(alpha=0.3)
    axs[0].set_ylabel("z [m]")
    axs[0].set_ylim(0, 0.47)
    axs[0].legend(fontsize=7.5, frameon=False, loc="upper left")
    fig.suptitle(f"Incident profiles, y = 0;{'' if a.no_inflow else ' dashed: imposed inflow;'} power-law fit $U \\propto z^\\alpha$ "
                 f"over z = {a.fit_zmin * 1000:.0f}-{a.fit_zmax * 1000:.0f} mm")
    fig.tight_layout()
    p1 = os.path.join(a.out, f"compare_profiles_{a.tag}.png")
    fig.savefig(p1, dpi=130)
    plt.close(fig)

    # ---------- spectra
    hs = (0.005, 0.02, 0.05, 0.1, 0.2, 0.3)
    fig, axs = plt.subplots(2, 3, figsize=(17, 10))
    for ax, h in zip(axs.flat, hs):
        Ut_ = np.interp(h, tgt[:, 0], tgt[:, 1])
        Lt = np.interp(h, tgt[:, 0], tgt[:, 3])
        ff = np.logspace(-1, np.log10(500), 200)
        ax.loglog(ff, von_karman(ff, Ut_, Lt), "k--", lw=1, label="von Karman (target U, Lux)")
        ts = target_series(h)
        if ts is not None:
            f, s = nspec(ts, 1000.0, 2048)
            ax.loglog(f, s, color="0.45", lw=1.4, label="CWT target (WT series)")
        for r, c in zip(runs, COL):
            j = int(np.argmin(np.abs(r["z"] - h)))
            f, s = nspec(r["U"][:, j, 0], 1.0 / r["dt"], 2048)
            ax.loglog(f, s, color=c, lw=1.4, label=f"{r['label']}  LES x = {r['x']:g} m")
            fc = r["st"][j, 0] / (2 * r["delta"])
            ax.axvline(fc, color=c, ls=":", lw=0.9)
        ax.set_title(f"z = {h * 1000:.0f} mm")
        ax.set_xlim(0.1, 600)
        ax.set_ylim(3e-3, 1)
        ax.grid(True, which="both", alpha=0.25)
        ax.set_xlabel("f [Hz]")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[0, 0].legend(fontsize=8, frameon=False, loc="lower left")
    fig.suptitle("Incident u spectra (dotted: LES cut-off U/2$\\Delta$ of each run)")
    fig.tight_layout()
    p2 = os.path.join(a.out, f"compare_spectra_{a.tag}.png")
    fig.savefig(p2, dpi=120)
    plt.close(fig)
    print("written", p1, p2)


if __name__ == "__main__":
    main()
