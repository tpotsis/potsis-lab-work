#!/usr/bin/env python3
"""
dt2_inflow_check.py  --  review figures of LES-DT v2 inflows BEFORE writing boundaryData.

    python dt2_inflow_check.py --out <dir> configs/runA.json configs/runB.json ...

Figures (one set for all configs, overlaid):
  01_spectra_u_all_heights.png   fS_u/sigma_WT^2 at the 22 WT heights
  02_spectra_vw.png              v and w spectra at 20, 100, 300 mm
  03_timeseries_zoom.png         50 ms window: WT samples, v2 series, DT5000 (v1)
  04_profiles.png                U, TI, Iv, Iw, Lux: WT real time, DT5000 (v1), v2 inflows, Montreal target
  inflow_check_table.csv         all statistics
"""
import argparse
import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2 import inflow, foamio                                    # noqa: E402
from lesdt2.spectra import psd, log_smooth, lux, von_karman          # noqa: E402

TGT = "/home/potsis/links/scratch/TS1/zenodo_montreal_les_wt/IncidentFlow/statistics.csv"
COL = ["#1565C0", "#EF6C00", "#6A1B9A", "#00838F"]


def target():
    r = [l.strip().split(",") for l in open(TGT)][1:]
    return np.array([[float(x[1]), float(x[3]), float(x[4]), float(x[5])] for x in r if x[0] == "CWT"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("configs", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cfgs = [json.load(open(c)) for c in a.configs]
    c0 = cfgs[0]
    fs, f_in, K = c0["fs_wt"], c0["f_in"], c0["K"]
    z_mm, raw = inflow.read_wt_database(c0["wt_dir"])
    n_used = int(round(c0["t_end"] * fs))
    stride = int(round(f_in / fs))

    runs = []
    for c in cfgs:
        print(f"generating {c['name']} ...", flush=True)
        _, ser, infos = inflow.generate(c["wt_dir"], f_in=c["f_in"], fs_wt=c["fs_wt"], t_end=c["t_end"],
                                        t_offset=c.get("t_offset", 0.0), K=c["K"], method=c["method"],
                                        seed=c["seed"], log=lambda s: None)
        mod = c.get("modification", {"mode": "none"})
        if mod["mode"] == "user":
            ser = inflow.apply_modification(ser, np.asarray(mod["lmmu"]), np.asarray(mod["lmmurms"]))
        runs.append((c, ser, infos))

    wt = raw[:n_used]                         # real-time WT samples played
    dt5 = raw[: n_used * stride]              # v1 DT5000: the same number of inflow steps, compressed
    tg = target()

    # ---------- 01 spectra u, all heights
    nh = len(z_mm)
    nc = 6
    nr = int(np.ceil(nh / nc))
    fig, axs = plt.subplots(nr, nc, figsize=(4.0 * nc, 3.3 * nr), sharex=True, sharey=True)
    for i, ax in enumerate(axs.flat):
        if i >= nh:
            ax.axis("off")
            continue
        x = raw[:, i, 0]
        v = x.var()
        fw, Sw = log_smooth(*psd(x, fs, 8192))
        ax.loglog(fw, fw * Sw / v, color="#2E7D32", lw=1.2, label="WT 1000 Hz real time")
        ax.loglog(fw * K, fw * K * (Sw / K) / v, color="#C62828", lw=1.2, label=f"DT{int(K*fs)} (v1)")
        for k, (c, ser, _) in enumerate(runs):
            fo, So = log_smooth(*psd(ser[:, i, 0], f_in, 8192))
            ax.loglog(fo, fo * So / v, color=COL[k], lw=1.0, label=f"v2 {c['method']}")
        U, L = x.mean(), lux(x, 1 / fs)
        ff = np.logspace(-1, np.log10(f_in / 2), 200)
        ax.loglog(ff, von_karman(ff, U, L), "k--", lw=0.8, label="von Karman (WT U, Lux)")
        fx = [inf.get("fx", np.nan) for (c, s, infs) in runs for inf in infs
              if inf["z_mm"] == z_mm[i] and inf["comp"] == "u" and c["method"] == "hybrid"]
        if fx and np.isfinite(fx[0]):
            ax.axvline(fx[0], color="0.5", ls=":", lw=0.8)
        ax.axvline(fs / 2, color="0.7", ls="-", lw=0.6)
        ax.set_title(f"z = {z_mm[i]:.0f} mm", fontsize=10)
        ax.set_ylim(3e-3, 1)
        ax.grid(True, which="both", alpha=0.25)
    axs[0, 0].legend(fontsize=7, frameon=False, loc="lower left")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"$fS_u/\sigma^2_{u,WT}$")
    for ax in axs[-1, :]:
        ax.set_xlabel("f [Hz]")
    fig.suptitle("Inflow u spectra (all normalised by the WT variance). Dotted: hybrid crossover f_x; "
                 "grey line: WT Nyquist 500 Hz", fontsize=12)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "01_spectra_u_all_heights.png"), dpi=110)
    plt.close(fig)

    # ---------- 02 v, w spectra
    hs = [h for h in (20, 100, 300) if h in z_mm]
    fig, axs = plt.subplots(2, len(hs), figsize=(5 * len(hs), 7.5), sharex=True)
    for r, comp in enumerate((1, 2)):
        for j, h in enumerate(hs):
            i = int(np.where(z_mm == h)[0][0])
            ax = axs[r, j]
            x = raw[:, i, comp]
            v = x.var()
            fw, Sw = log_smooth(*psd(x, fs, 8192))
            ax.loglog(fw, fw * Sw / v, color="#2E7D32", label="WT real time")
            ax.loglog(fw * K, fw * Sw / v, color="#C62828", label="DT5000 (v1)")
            for k, (c, ser, _) in enumerate(runs):
                fo, So = log_smooth(*psd(ser[:, i, comp], f_in, 8192))
                ax.loglog(fo, fo * So / v, color=COL[k], label=f"v2 {c['method']}")
            ax.set_title(f"{'vw'[r]}  z = {h} mm")
            ax.set_ylim(3e-3, 1)
            ax.grid(True, which="both", alpha=0.25)
    axs[0, 0].legend(fontsize=8, frameon=False)
    for ax in axs[-1]:
        ax.set_xlabel("f [Hz]")
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "02_spectra_vw.png"), dpi=120)
    plt.close(fig)

    # ---------- 03 time series zoom
    fig, axs = plt.subplots(2, 1, figsize=(15, 8))
    t0, T = 0.5, 0.05
    for ax, h in zip(axs, (20, 100)):
        i = int(np.where(z_mm == h)[0][0])
        tt = np.arange(n_used * stride) / f_in
        m = (tt >= t0) & (tt < t0 + T)
        tw = np.arange(n_used) / fs
        mw = (tw >= t0) & (tw < t0 + T)
        for k, (c, ser, _) in enumerate(runs):
            ax.plot(tt[m] * 1000, ser[m, i, 0], "-", color=COL[k], lw=0.9, marker=".", ms=3,
                    label=f"v2 {c['method']} (5000 Hz)")
        ax.plot(tw[mw] * 1000, wt[mw, i, 0], "o", mfc="none", mec="k", ms=6, label="WT samples (1000 Hz, real time)")
        ax.plot(tt[m] * 1000, dt5[m, i, 0], "-", color="#C62828", lw=0.6, alpha=0.6, label="DT5000 (v1)")
        ax.set_title(f"z = {h} mm, t = {t0*1000:.0f}-{(t0+T)*1000:.0f} ms")
        ax.set_ylabel("u [m/s]")
        ax.grid(alpha=0.3)
    axs[0].legend(fontsize=8, ncol=4, frameon=False)
    axs[1].set_xlabel("t [ms]")
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "03_timeseries_zoom.png"), dpi=120)
    plt.close(fig)

    # ---------- 04 profiles + table
    def prof(series, dt):
        U = series[:, :, 0].mean(0)
        return np.c_[U, series[:, :, 0].std(0) / U, series[:, :, 1].std(0) / U, series[:, :, 2].std(0) / U,
                     [lux(series[:, i, 0], dt) for i in range(series.shape[1])]]
    P = {"WT real time": prof(wt, 1 / fs), "DT5000 (v1)": prof(dt5, 1 / f_in)}
    for c, ser, _ in runs:
        P[f"v2 {c['method']}"] = prof(ser, 1 / f_in)
    sty = {"WT real time": ("#2E7D32", "o-"), "DT5000 (v1)": ("#C62828", "s-")}
    fig, axs = plt.subplots(1, 5, figsize=(21, 5.5), sharey=True)
    for lab, p in P.items():
        col, mk = sty.get(lab, (COL[list(P).index(lab) - 2], "^-"))
        for k in range(5):
            axs[k].plot(p[:, k], z_mm, mk, color=col, ms=3, lw=1, label=lab)
    for k, j in ((0, 1), (1, 2), (4, 3)):
        axs[k].plot(tg[:, j], tg[:, 0] * 1000, "k*--", ms=5, lw=0.8, label="Montreal CWT target (incident)")
    for k, xl in enumerate(["U [m/s]", "TI_u", "I_v", "I_w", "Lux [m]  (|R| to 0.1 s)"]):
        axs[k].set_xlabel(xl)
        axs[k].grid(alpha=0.3)
    axs[0].set_ylabel("z [mm]")
    axs[0].legend(fontsize=8, frameon=False)
    fig.suptitle("Inflow profiles before step-3 modification (multipliers = 1)")
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "04_profiles.png"), dpi=120)
    plt.close(fig)
    cols, data = ["z_mm"], [z_mm]
    for lab, p in P.items():
        for k, q in enumerate(["U", "TI", "Iv", "Iw", "Lux"]):
            cols.append(f"{q}[{lab}]")
            data.append(p[:, k])
    np.savetxt(os.path.join(a.out, "inflow_check_table.csv"), np.column_stack(data), delimiter=",",
               header=",".join(cols), comments="", fmt="%.5g")

    print(f"written {a.out}")


if __name__ == "__main__":
    main()
