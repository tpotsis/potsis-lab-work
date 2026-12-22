#!/usr/bin/env python3
"""
dt2_post.py  --  incident-flow evaluation of an LES-DT v2 run.

    python dt2_post.py --case /scratch/LES-DT1 --label runA_v202_D23 --delta 0.023 \
        [--pp postProcessing] [--tstart 2.0] [--inflow-report <case>/inflow_report_<name>]

Outputs in <case>/post_<label>/:
    incident_<probeset>.csv   z, U, TI, Lux (|R|, 0.1 s), Lux_zero, Iv, Iw, target and errors
    fetch.csv                 the same statistics at every x station (decay along the fetch)
    sr_rows.csv               one row per (x, z) with the inflow statistics -> regression database
    incident.png              profiles U, TI, Lux vs CWT target + spectra at 20 and 100 mm

Checks, in the order used to accept an iteration:
  CHECK 1  check1_spectra_incident.png / check1_spectral_bands.csv
           normalised fS_u/sigma_u^2 at the incident location (6 heights): LES vs
           CWT target series vs von Karman (target U, Lux) vs imposed v2 inflow vs
           DT5000 (v1), with the LES cut-off f_c = U/(2 delta).
           check1_energy_above_fc.csv: % of sigma_u^2 above f_c for each curve, i.e.
           whether the inflow energy beyond the cut-off survives the filter and the
           decay over the fetch.
           check1_spectra_fetch.png: the same at 20 and 100 mm along the fetch.
  CHECK 2  check2_lux.png / check2_lux.csv: Lux incident vs target and inflow,
           Lux along the fetch.
  Only if checks 1 and 2 pass are the mean and TI profiles modified (step 3).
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
from lesdt2.spectra import psd, log_smooth, lux, von_karman            # noqa: E402

from lesdt2.paths import CWT_DIR as TARGET_DIR                       # noqa: E402


def load_target():
    rows = [l.strip().split(",") for l in open(os.path.join(TARGET_DIR, "statistics.csv"))][1:]
    t = np.array([[float(r[1]), float(r[3]), float(r[4]), float(r[5])] for r in rows if r[0] == "CWT"])
    return t  # z_m, U, TI, Lux


def target_series(z_m):
    f = os.path.join(TARGET_DIR, "Model_A_emptyWT_900mm_from_centre_txt", f"{z_m*1000:.3f} (Ve).txt")
    return np.loadtxt(f, skiprows=1)[:, 0] if os.path.isfile(f) else None


def probe_stats(t, U, tstart):
    m = t >= tstart
    t, U = t[m], U[m]
    dt = np.median(np.diff(t))
    out = []
    for j in range(U.shape[1]):
        u = U[:, j, 0]
        um = u.mean()
        out.append([um, u.std() / um, lux(u, dt, 0.1, "abs"), lux(u, dt, mode="zero"),
                    U[:, j, 1].std() / um, U[:, j, 2].std() / um])
    return np.array(out), dt, U


def inflow_u_series(report):
    """Regenerate the imposed u series at the WT heights from an inflow report.
    Returns z_m, u (N, nh), f_in, raw WT u (nt, nh), fs_wt, K."""
    import glob
    import json
    from lesdt2 import inflow as infl
    cfg = json.load(open(sorted(glob.glob(os.path.join(report, "config_*.json")))[0]))
    z_mm, ser, _ = infl.generate(cfg["wt_dir"], f_in=cfg["f_in"], fs_wt=cfg["fs_wt"], t_end=cfg["t_end"],
                                 t_offset=cfg.get("t_offset", 0.0), K=cfg["K"], method=cfg["method"],
                                 seed=cfg["seed"], components=(0,), time_stretch=cfg.get("time_stretch", 1.0),
                                 log=lambda s: None)
    m = np.loadtxt(sorted(glob.glob(os.path.join(report, "multipliers_*.csv")))[0], delimiter=",", skiprows=1)
    ser = infl.apply_modification(ser, m[:, 1], m[:, 2])
    _, raw = infl.read_wt_database(cfg["wt_dir"])
    return dict(z=z_mm / 1000.0, u=ser[:, :, 0], f_in=float(cfg["f_in"]), raw=raw[:, :, 0],
                fs_wt=float(cfg["fs_wt"]), K=float(cfg["K"]))


def nspec(u, fs, nper):
    """Normalised spectrum: f, fS/sigma^2 (log smoothed)."""
    f, S = log_smooth(*psd(u, fs, nper))
    return f, f * S / np.var(u)


def frac(f, fSn, lo, hi):
    """Fraction of the variance in [lo, hi) from a normalised fS/sigma^2 curve."""
    m = (f >= lo) & (f < hi)
    return np.trapezoid(fSn[m] / f[m], f[m]) if m.sum() > 1 else np.nan


def spectral_checks(res, tgt, delta, out, label, inflow_rep, inflow_stats):
    locs, st, Ut, dt = res["probesIncident"]
    z = locs[:, 2]
    fs = 1.0 / dt
    fN = fs / 2
    hs = [0.005, 0.02, 0.05, 0.1, 0.2, 0.3]
    inf = None
    if inflow_rep:
        try:
            inf = inflow_u_series(inflow_rep)
        except Exception as e:                                     # report is optional
            print(f"  (inflow series not regenerated: {e})")
    fet = res.get("probesV2Fetch")
    ff = np.logspace(-1, np.log10(fN), 400)

    rows = []
    fig, axs = plt.subplots(2, 3, figsize=(17, 9.5))
    for ax, zz in zip(axs.flat, hs):
        j = int(np.argmin(np.abs(z - zz)))
        u = Ut[:, j, 0]
        fc = u.mean() / (2 * delta)
        i = int(np.argmin(np.abs(tgt[:, 0] - zz)))
        vk = von_karman(ff, tgt[i, 1], tgt[i, 3])
        ax.loglog(ff, vk, "k--", lw=1, label="von Karman (target U, Lux)")
        r = dict(vk=frac(ff, vk, fc, fN))
        w = target_series(tgt[i, 0])
        if w is not None:
            fw, Sw = nspec(w, 1000.0, 2048)
            ax.loglog(fw, Sw, color="#1565C0", lw=1.2, label="CWT target (WT series)")
            r["cwt"] = frac(fw, Sw, fc, fN)
        if inf is not None:
            k = int(np.argmin(np.abs(inf["z"] - zz)))
            K = inf["K"]
            fr, Sr = nspec(inf["raw"][:, k], inf["fs_wt"], 8192)
            ax.loglog(fr * K, Sr, color="#EF6C00", lw=1, label=f"DT{int(K*inf['fs_wt'])} (v1) inflow")
            r["dt5000"] = frac(fr * K, Sr, fc, fN)
            fi, Si = nspec(inf["u"][:, k], inf["f_in"], 8192)
            ax.loglog(fi, Si, color="0.5", lw=1, label="imposed inflow v2 (x = 0)")
            r["inflow"] = frac(fi, Si, fc, fN)
        if fet is not None:
            lf, _, Uf, dtf = fet
            kk = np.where((np.abs(lf[:, 0] - 0.05) < 1e-6) & (np.abs(lf[:, 2] - z[j]) < 1e-6))[0]
            if len(kk):
                f5, S5 = nspec(Uf[:, kk[0], 0], 1.0 / dtf, 2048)
                ax.loglog(f5, S5, color="#2E7D32", lw=1, label="LES x = 0.05 m")
                r["les005"] = frac(f5, S5, fc, fN)
        f, Sn = nspec(u, fs, 2048)
        ax.loglog(f, Sn, color="#C62828", lw=1.6, label=f"LES incident x = {locs[j, 0]:g} m")
        r["les_inc"] = frac(f, Sn, fc, fN)
        ax.axvline(fc, color="0.3", ls=":", lw=1.2)
        ax.text(fc * 1.05, 1.5e-3, r"$f_c=U/2\Delta$", fontsize=8)
        ax.set_title(f"z = {z[j]*1000:.0f} mm   f_c = {fc:.0f} Hz")
        ax.set_xlabel("f [Hz]")
        ax.set_ylabel(r"$fS_u/\sigma_u^2$")
        ax.set_xlim(0.1, fN)
        ax.set_ylim(1e-3, 1)
        ax.grid(True, which="both", alpha=0.3)
        cols = ("inflow", "dt5000", "les005", "les_inc", "vk", "cwt")
        rows.append([z[j], u.mean(), fc] + [100 * r.get(c, np.nan) for c in cols])
    axs[0, 0].legend(fontsize=7.5, frameon=False, loc="lower left")
    fig.suptitle(f"CHECK 1  incident u spectra: {label}, delta = {delta*1000:.1f} mm "
                 f"(dotted: LES cut-off U/2$\\Delta$)")
    fig.tight_layout()
    fig.savefig(os.path.join(out, f"check1_spectra_incident_{label}.png"), dpi=130)
    plt.close(fig)
    rows = np.array(rows)
    hdr = "z_m,U_inc,f_c,pct_inflow,pct_DT5000,pct_LES_x0.05,pct_LES_incident,pct_vonKarman,pct_CWT"
    np.savetxt(os.path.join(out, f"check1_energy_above_fc_{label}.csv"), rows, delimiter=",", header=hdr,
               comments="", fmt="%.4g")
    print(f"\nCHECK 1  % of sigma_u^2 between f_c = U/2delta and {fN:.0f} Hz (probe Nyquist)")
    print("  z[mm]  f_c[Hz] | inflow v2  DT5000 | LES x=0.05  LES incident | von Karman  CWT")
    for q in rows:
        print(f"  {q[0]*1000:5.0f}  {q[2]:6.0f}  |  {q[3]:6.1f}   {q[4]:6.1f}  |  {q[5]:6.1f}     {q[6]:6.1f}"
              f"     |  {q[7]:6.1f}   {q[8]:6.1f}")

    # fetch spectra at 20 and 100 mm (normalised)
    if fet is not None:
        lf, _, Uf, dtf = fet
        fig, axs = plt.subplots(1, 2, figsize=(14, 5.2))
        xs = sorted(set(np.round(lf[:, 0], 4)))
        cm = plt.cm.viridis(np.linspace(0, 0.9, len(xs)))
        for ax, zz in zip(axs, (0.02, 0.1)):
            if inf is not None:
                k = int(np.argmin(np.abs(inf["z"] - zz)))
                fi, Si = nspec(inf["u"][:, k], inf["f_in"], 8192)
                ax.loglog(fi, Si, color="0.6", lw=1, label="inflow x = 0")
            for c, x in zip(cm, xs):
                kk = np.where((np.abs(lf[:, 0] - x) < 1e-6) & (np.abs(lf[:, 2] - zz) < 1e-6))[0]
                if len(kk):
                    fx_, Sx = nspec(Uf[:, kk[0], 0], 1.0 / dtf, 2048)
                    ax.loglog(fx_, Sx, color=c, lw=1, label=f"x = {x:g} m")
            j = int(np.argmin(np.abs(z - zz)))
            fi_, Si_ = nspec(Ut[:, j, 0], fs, 2048)
            ax.loglog(fi_, Si_, color="#C62828", lw=1.8, label=f"incident x = {locs[j,0]:g} m")
            i = int(np.argmin(np.abs(tgt[:, 0] - zz)))
            ax.loglog(ff, von_karman(ff, tgt[i, 1], tgt[i, 3]), "k--", lw=1, label="von Karman target")
            ax.axvline(Ut[:, j, 0].mean() / (2 * delta), color="0.3", ls=":")
            ax.set_title(f"z = {zz*1000:.0f} mm  (decay along the fetch, y = 0)")
            ax.set_xlabel("f [Hz]")
            ax.set_ylabel(r"$fS_u/\sigma_u^2$")
            ax.set_xlim(0.1, fN)
            ax.set_ylim(1e-3, 1)
            ax.grid(True, which="both", alpha=0.3)
        axs[0].legend(fontsize=7, frameon=False, loc="lower left", ncol=2)
        fig.tight_layout()
        fig.savefig(os.path.join(out, f"check1_spectra_fetch_{label}.png"), dpi=130)
        plt.close(fig)

    # CHECK 2: Lux
    Lt = np.interp(z, tgt[:, 0], tgt[:, 3])
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.2))
    ax[0].plot(tgt[:, 3], tgt[:, 0], "o-", color="#1565C0", ms=4, label="CWT target")
    ax[0].plot(st[:, 2], z, "s-", color="#C62828", ms=4, label=f"LES incident x = {locs[0,0]:g} m")
    Lin = None
    if inflow_stats is not None:
        ax[0].plot(inflow_stats[:, 3], inflow_stats[:, 0] / 1000, "^--", color="0.5", ms=3, label="imposed inflow")
        Lin = np.interp(z, inflow_stats[:, 0] / 1000, inflow_stats[:, 3])
    ax[0].set_xlabel("Lux [m]  (U int_0^0.1s |R|)")
    ax[0].set_ylabel("z [m]")
    ax[0].legend(fontsize=8, frameon=False)
    if fet is not None:
        lf, sf, _, _ = fet
        for zz, c in zip((0.02, 0.1, 0.3), ("#6A1B9A", "#EF6C00", "#00838F")):
            kk = np.where(np.abs(lf[:, 2] - zz) < 1e-6)[0]
            kk = kk[np.argsort(lf[kk, 0])]
            ax[1].plot(lf[kk, 0], sf[kk, 2], "o-", color=c, label=f"z = {zz*1000:.0f} mm")
            ax[1].axhline(np.interp(zz, tgt[:, 0], tgt[:, 3]), color=c, ls=":", lw=1)
        ax[1].axvline(locs[0, 0], color="0.4", lw=0.8)
        ax[1].set_xlabel("x [m]")
        ax[1].set_ylabel("Lux [m]")
        ax[1].set_title("Lux along the fetch (dotted: target)")
        ax[1].legend(fontsize=8, frameon=False)
    for a_ in ax:
        a_.grid(alpha=0.3)
    fig.suptitle(f"CHECK 2  integral length scale: {label}")
    fig.tight_layout()
    fig.savefig(os.path.join(out, f"check2_lux_{label}.png"), dpi=130)
    plt.close(fig)
    tab = np.c_[z, st[:, 2], Lt, st[:, 2] / Lt, Lin if Lin is not None else np.full_like(z, np.nan)]
    np.savetxt(os.path.join(out, f"check2_lux_{label}.csv"), tab, delimiter=",", comments="", fmt="%.4g",
               header="z_m,Lux_inc,Lux_tgt,ratio_inc_tgt,Lux_inflow")
    print("\nCHECK 2  Lux  (incident / target)")
    print("  z[mm]  Lux_inc  Lux_tgt  ratio  Lux_inflow")
    for r in tab:
        print(f"  {r[0]*1000:5.0f}  {r[1]:6.3f}   {r[2]:6.3f}  {r[3]:5.2f}   {r[4]:6.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--delta", type=float, required=True)
    ap.add_argument("--pp", default="postProcessing")
    ap.add_argument("--tstart", type=float, default=2.0)
    ap.add_argument("--inflow-report", default=None)
    ap.add_argument("--out", default=None, help="output dir (default <case>/post_<label>)")
    a = ap.parse_args()
    pp = os.path.join(a.case, a.pp)
    out = a.out or os.path.join(a.case, f"post_{a.label}")
    os.makedirs(out, exist_ok=True)
    tgt = load_target()

    inflow = None
    if a.inflow_report:
        inflow = np.loadtxt(sorted(__import__("glob").glob(os.path.join(a.inflow_report, "inflow_stats*.csv")))[0], delimiter=",", skiprows=1)

    sr_rows, fetch_rows = [], []
    res = {}
    for name in ("probesIncident", "probesV2Lateral", "probesV2Fetch"):
        d = os.path.join(pp, name)
        if not os.path.isdir(d):
            continue
        t, locs, U = read_probes(d)
        st, dt, Ut = probe_stats(t, U, a.tstart)
        res[name] = (locs, st, Ut, dt)
        for j, (x, y, z) in enumerate(locs):
            row = [x, y, z, *st[j]]
            fetch_rows.append(row)
            if inflow is not None and y == 0.0:
                k = np.argmin(np.abs(inflow[:, 0] / 1000 - z))
                sr_rows.append([a.delta, x, z, inflow[k, 1], inflow[k, 2], inflow[k, 3], *st[j, :3]])
        if name == "probesIncident":
            zt = locs[:, 2]
            Ut_ = np.interp(zt, tgt[:, 0], tgt[:, 1])
            TIt = np.interp(zt, tgt[:, 0], tgt[:, 2])
            Lt = np.interp(zt, tgt[:, 0], tgt[:, 3])
            tab = np.c_[zt, st, Ut_, TIt, Lt, 100 * (st[:, 0] / Ut_ - 1), 100 * (st[:, 1] / TIt - 1),
                        100 * (st[:, 2] / Lt - 1)]
            np.savetxt(os.path.join(out, f"incident_{name}.csv"), tab, delimiter=",", comments="", fmt="%.5g",
                       header="z_m,U,TI,Lux,Lux_zero,Iv,Iw,U_tgt,TI_tgt,Lux_tgt,errU_pct,errTI_pct,errLux_pct")
            print(f"\n{name}  (t >= {a.tstart} s, {Ut.shape[0]} samples, dt = {dt:.4g} s)")
            print("  z[mm]    U   (tgt)  err% |   TI  (tgt)  err% |  Lux  (tgt)  err%")
            for r in tab:
                print(f"  {r[0]*1000:5.0f} {r[1]:6.2f} {r[7]:6.2f} {r[10]:+5.0f} | {r[2]:.3f} {r[8]:.3f} {r[11]:+5.0f}"
                      f" | {r[3]:.3f} {r[9]:.3f} {r[12]:+5.0f}")
    np.savetxt(os.path.join(out, "fetch.csv"), np.array(fetch_rows), delimiter=",", comments="", fmt="%.6g",
               header="x,y,z,U,TI,Lux,Lux_zero,Iv,Iw")
    if sr_rows:
        np.savetxt(os.path.join(out, "sr_rows.csv"), np.array(sr_rows), delimiter=",", comments="", fmt="%.6g",
                   header="delta,x,z,U_in,TI_in,Lux_in,U_inc,TI_inc,Lux_inc")

    # ---- figure (incident at x = 1.0 by default)
    key = "probesIncident" if "probesIncident" in res else next(iter(res))
    locs, st, Ut, dt = res[key]
    z = locs[:, 2]
    fig, ax = plt.subplots(1, 5, figsize=(19, 4.8))
    lab = f"LES-DT v2 x={locs[0,0]:g} m"
    for k, (col, xl) in enumerate([(0, "U [m/s]"), (1, "TI [-]"), (2, r"$L_{ux}$ [m]")]):
        ax[k].plot(tgt[:, k + 1], tgt[:, 0], "o-", color="#1565C0", ms=4, label="CWT target")
        ax[k].plot(st[:, col], z, "s-", color="#C62828", ms=4, label=lab)
        if inflow is not None:
            ax[k].plot(inflow[:, k + 1], inflow[:, 0] / 1000, "^--", color="0.5", ms=3, label="inflow")
        ax[k].set_xlabel(xl)
        ax[k].set_ylim(0, 0.46)
        ax[k].grid(alpha=0.3)
    ax[0].set_ylabel("z [m]")
    ax[0].legend(frameon=False, fontsize=8)
    for k, zz in zip((3, 4), (0.02, 0.1)):
        j = int(np.argmin(np.abs(z - zz)))
        u = Ut[:, j, 0]
        f, S = log_smooth(*psd(u, 1.0 / dt, 2048))
        ax[k].loglog(f, f * S / u.var(), color="#C62828", label="LES-DT v2")
        w = target_series(zz)
        if w is not None:
            fw, Sw = log_smooth(*psd(w, 1000.0, 2048))
            ax[k].loglog(fw, fw * Sw / w.var(), color="#1565C0", label="CWT target")
        i = int(np.argmin(np.abs(tgt[:, 0] - zz)))
        ff = np.logspace(-1, np.log10(500), 200)
        ax[k].loglog(ff, von_karman(ff, tgt[i, 1], tgt[i, 3]), "k--", lw=1, label="von Karman (target U, Lux)")
        fc = u.mean() / (2 * a.delta)
        ax[k].axvline(fc, color="0.4", ls=":", lw=1)
        ax[k].text(fc * 1.05, 0.0015, r"$U/2\Delta$", fontsize=8, color="0.3")
        ax[k].set_title(f"z = {zz*1000:.0f} mm")
        ax[k].set_xlabel("f [Hz]")
        ax[k].set_ylim(1e-3, 1)
        ax[k].grid(True, which="both", alpha=0.3)
    ax[3].set_ylabel(r"$fS_u/\sigma_u^2$")
    ax[3].legend(frameon=False, fontsize=8)
    fig.suptitle(f"{a.label}   (delta = {a.delta*1000:.1f} mm)")
    fig.tight_layout()
    fig.savefig(os.path.join(out, "incident.png"), dpi=140)

    # ---- fetch evolution figure
    if "probesV2Fetch" in res:
        fr = np.array(fetch_rows)
        fr = fr[fr[:, 1] == 0.0]
        xs = np.unique(fr[:, 0])
        fig, ax = plt.subplots(1, 3, figsize=(14, 4.8))
        cm = plt.cm.viridis(np.linspace(0, 1, len(xs)))
        for c, x in zip(cm, xs):
            r = fr[fr[:, 0] == x]
            r = r[np.argsort(r[:, 2])]
            for k, col in enumerate((3, 4, 5)):
                ax[k].plot(r[:, col], r[:, 2], "-", color=c, label=f"x={x:g}")
        for k, xl in enumerate(("U [m/s]", "TI", "Lux [m]")):
            ax[k].set_xlabel(xl)
            ax[k].set_ylim(0, 0.46)
            ax[k].grid(alpha=0.3)
            ax[k].plot(tgt[:, k + 1], tgt[:, 0], "o", color="#1565C0", ms=3)
        ax[0].legend(fontsize=7, frameon=False)
        fig.tight_layout()
        fig.savefig(os.path.join(out, "fetch.png"), dpi=140)
    if "probesIncident" in res:
        spectral_checks(res, tgt, a.delta, out, a.label, a.inflow_report, inflow)
    print(f"\nwritten {out}")


if __name__ == "__main__":
    main()
