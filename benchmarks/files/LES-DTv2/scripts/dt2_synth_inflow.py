#!/usr/bin/env python3
"""
dt2_synth_inflow.py  --  synthetic inflow (Melaku & Bitsuamlak 2021 spectra and coherence) + LES-DT steps 2, 3

    python dt2_synth_inflow.py configs/<run>.json            # report only (check first)
    python dt2_synth_inflow.py configs/<run>.json --write    # then write boundaryData

layout "lines": 22 control heights, uniform in y (two lateral lines).   layout "plane": every inlet face.
Report in <case>/inflow_report_<name>/ : inflow_stats csv, profiles, spectra, correlations + inlet flux.
"""
import argparse
import json
import os
import shutil
import sys
import time

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2 import inflow, synthetic as sy                      # noqa: E402
from lesdt2.spectra import psd, log_smooth, lux                 # noqa: E402

HS = (0.005, 0.02, 0.05, 0.1, 0.2, 0.3)
CRUN, CTGT, CVK, CDT = "#1565C0", "k", "#2E7D32", "#C62828"


def step3_targets(cfg, z, zt, T, P):
    """Imposed U and sigma_u at heights z (csv z_mm,U_in,sigma_in as ratios to the target)."""
    mod = cfg["modification"]
    if mod["mode"] == "none":
        return P[:, 0], P[:, 1]
    if mod["mode"] != "inflow_target":
        raise ValueError(mod)
    a = np.loadtxt(mod["path"], delimiter=",", skiprows=1)
    rU = np.interp(zt, a[:, 0] / 1e3, a[:, 1]) / T[:, 0]
    rS = np.interp(zt, a[:, 0] / 1e3, a[:, 2]) / T[:, 1]
    return P[:, 0] * np.interp(z, zt, rU), P[:, 1] * np.interp(z, zt, rS)


def zcorr(u, i0):
    d = u - u.mean(0)
    d /= d.std(0)
    return (d * d[:, [i0]]).mean(0)


def lowpass(u, fs, fc=5.0):
    from scipy.signal import butter, sosfiltfilt
    return sosfiltfilt(butter(4, fc, fs=fs, output="sos"), u - u.mean(0), axis=0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    name, case, f_in, t_end = cfg["name"], cfg["case"], cfg["f_in"], cfg["t_end"]
    rep = os.path.join(case, f"inflow_report_{name}")
    os.makedirs(rep, exist_ok=True)
    shutil.copy(a.config, os.path.join(rep, f"config_{name}.json"))
    lf = open(os.path.join(rep, f"log.dt2_synth_{name}"), "w")

    def log(s):
        print(s, flush=True)
        lf.write(s + "\n")
        lf.flush()

    t0 = time.time()
    zt, T = sy.read_target(cfg["target_series"])
    U_coh = float(np.interp(cfg["U_coh_z"], zt, T[:, 0]))
    C = np.array(cfg["C"], float)
    log(f"{name}: layout {cfg['layout']}, step 2 '{cfg['step2']}' (K = {cfg['K']}), U_coh = {U_coh:.2f} m/s, C = {C.tolist()}")

    if cfg["layout"] == "lines":
        y, z = np.array(cfg["y_lines"]), zt
        P = sy.profile(z, zt, T)
        s = sy.lines(z, P, f_in, t_end, U_coh, cfg["step2"], cfg["K"], C, cfg["seed"])
        s[:, :, 0] += P[:, 0]
        s[:, :, 1:] -= s[:, :, 1:].mean(0)
        Ui, Si = step3_targets(cfg, z, zt, T, P)
        before = s.copy()
        s = inflow.apply_modification(s, Ui / s[:, :, 0].mean(0), Si / s[:, :, 0].std(0))
        series = {c: s[:, :, c] for c in range(3)}              # (N, nz)
        stats = [np.c_[series[c].mean(0), series[c].std(0)] for c in range(3)]
        zz = np.r_[0.0, z, 1.6]
        Q = np.trapezoid(np.c_[np.zeros(len(s)), series[0], series[0][:, -1]], zz, axis=1) / 1.6
        Qz = np.trapezoid(np.c_[np.zeros(len(s)), series[0]], zz[:-1], axis=1) / 1.6
        lat = None
        gen_lux = [P[j, 0] * lux(before[:, j, 0], 1 / f_in, 0.1, "abs") / before[:, j, 0].mean() for j in range(len(z))]
        step3 = Si / before[:, :, 0].std(0)
    else:
        y, dy, z, dz = sy.face_grid(os.path.join(cfg["mesh_case"], "system/blockMeshDict"))
        P = sy.profile(z, zt, T)
        Ui, Si = step3_targets(cfg, z, zt, T, P)
        jc = int(np.argmin(abs(y)))
        core = abs(y) < 1.1
        area = dy[:, None] * dz[None]
        ctrl = np.array([int(np.argmin(abs(z - h))) for h in zt])
        series, stats, mult = {}, [], None
        fields = []
        for c in range(3):
            x = sy.plane_component(y, z, P, f_in, t_end, U_coh, c, cfg["step2"], cfg["K"], C, cfg["seed"], log=log)
            x -= x.mean(0)
            if c == 0:
                g = x.std(0)
                mult = Si[None] / g                            # step 3, every control point (face)
                gen_lux = [P[j, 0] * lux(x[:, jc, j] + 1.0, 1 / f_in, 0.1, "abs") for j in ctrl]
                step3 = mult.mean(0)
            x *= mult.astype(np.float32)
            if c == 0:
                x += Ui[None, None].astype(np.float32)
                Q = np.tensordot(x, area, ([1, 2], [0, 1])) / area.sum()
                zl = z <= 0.45
                iy0 = int(np.argmin(abs(z - 0.2)))
                lat = (y, zcorr(x[:, :, iy0].astype(float), jc), y[core])
                Qz = np.tensordot(x[:, :, zl], area[:, zl], ([1, 2], [0, 1])) / area.sum()
            stats.append(np.c_[x[:, core].mean((0, 1)), x[:, core].std(0).mean(0)])
            series[c] = x[:, jc, :].astype(float)
            if a.write:
                fields.append(x)
            log(f"   component {'uvw'[c]} done ({time.time() - t0:.0f} s)")
            del x
        if not a.write:
            fields = None
    u0 = series[0]

    # ---------------- table at the control heights
    cz = np.arange(len(z)) if cfg["layout"] == "lines" else ctrl
    Lg = np.array([lux(u0[:, j], 1 / f_in, 0.1, "abs") for j in cz])
    log("\n z_mm | U tgt  U_in | s_u tgt   gen-based mult   s_in | TI tgt TI_in | Iv tgt  Iv_in | Iw tgt  Iw_in | Lux tgt  gen  step3")
    rows = []
    for k, j in enumerate(cz):
        tt = T[k] if cfg["layout"] == "lines" else sy.profile([z[j]], zt, T)[0]
        U_, su = stats[0][j]
        rows.append([z[j] * 1e3, U_, su / U_, Lg[k], tt[0], tt[1] / tt[0], tt[4], stats[1][j, 1] / U_, stats[2][j, 1] / U_,
                     Ui[j] / P[j, 0], step3[j]])
        log(f"{z[j] * 1e3:5.0f} | {tt[0]:5.2f} {U_:6.2f} | {tt[1]:5.2f} x{step3[j]:4.2f} -> {su:5.2f} | {tt[1] / tt[0]:.3f} {su / U_:.3f} |"
            f" {tt[2] / tt[0]:.3f} {stats[1][j, 1] / U_:.3f} | {tt[3] / tt[0]:.3f} {stats[2][j, 1] / U_:.3f} | {tt[4]:.3f} {gen_lux[k]:.3f} {Lg[k]:.3f}")
    rows = np.array(rows)
    np.savetxt(os.path.join(rep, f"inflow_stats_{name}.csv"), rows, delimiter=",", comments="", fmt="%.6g",
               header="z_mm,U_in,TI_in,Lux_in,U_tgt,TI_tgt,Lux_tgt,Iv_in,Iw_in,lmmu,lmmurms")
    log(f"\ninlet flux Q/H: mean {Q.mean():.2f} m/s, sigma {Q.std():.3f} m/s (part below 450 mm {Qz.std():.3f}); "
        f"hybrid it2 had sigma 0.86")

    # ---------------- profiles
    tgP = sy.profile(zt, zt, T)
    fig, ax = plt.subplots(1, 5, figsize=(21, 6), sharey=True)
    pan = [(rows[:, 1], tgP[:, 0], "U [m/s]"), (rows[:, 2], tgP[:, 1] / tgP[:, 0], r"$I_u$"),
           (rows[:, 7], tgP[:, 2] / tgP[:, 0], r"$I_v$"), (rows[:, 8], tgP[:, 3] / tgP[:, 0], r"$I_w$"),
           (rows[:, 3], tgP[:, 4], r"$L_{ux}$ [m]")]
    for k, (v, tg, xl) in enumerate(pan):
        ax[k].plot(tg, zt, "k*:", ms=6, lw=0.9, label="target (CWT incident)")
        ax[k].plot(v, rows[:, 0] / 1e3, "o-", color=CRUN, ms=4, lw=1.8, label=f"inflow after step 3")
        ax[k].set_xlabel(xl)
        ax[k].set_xlim(left=0)
        ax[k].grid(alpha=0.25)
    ax[4].plot(gen_lux, rows[:, 0] / 1e3, "^--", color=CDT, ms=4, lw=1, label="generated (step 2), before step 3")
    ax[0].set_ylabel("z [m]")
    ax[0].set_ylim(0, 0.47)
    ax[0].legend(fontsize=9, frameon=False)
    ax[4].legend(fontsize=8.5, frameon=False, loc="upper left")
    ax[4].set_xlim(0, 0.6)
    fig.suptitle(f"Inflow profiles, {name} (DFSR {cfg['layout']}, step 2 '{cfg['step2']}')")
    fig.tight_layout()
    fig.savefig(os.path.join(rep, f"inflow_profiles_{name}.png"), dpi=120)
    plt.close(fig)

    # ---------------- spectra u at 6 heights (normalised)
    ff = np.logspace(-0.6, np.log10(f_in / 2), 400)
    fig, axs = plt.subplots(2, 3, figsize=(17, 10), sharex=True, sharey=True)
    for ax_, h in zip(axs.flat, HS):
        j = int(np.argmin(abs(z - h)))
        p = sy.profile([z[j]], zt, T)[0]
        S1 = sy.vonk(ff, p[0], p[1], p[4], 0)
        SD = sy.vonk(ff / cfg["K"], p[0], p[1], p[4], 0) / cfg["K"]
        S2 = sy.target_psd(ff, p[0], p[1], p[4], 0, cfg["K"], cfg["step2"])
        v2 = np.trapezoid(S2, ff)
        raw = np.loadtxt(os.path.join(cfg["target_series"], f"{h * 1e3:.3f} (Ve).txt"), skiprows=1)[:, 0]
        fw, Sw = log_smooth(*psd(raw, 1000.0, 2048))
        ax_.loglog(fw, fw * Sw / raw.var(), color="0.55", lw=1.6, label="CWT target series")
        ax_.loglog(ff, ff * S1 / p[1] ** 2, "--", color=CVK, lw=1.3, label="von Karman (target U, Lux)")
        ax_.loglog(ff, ff * SD / p[1] ** 2, "--", color=CDT, lw=1.3, label=f"DT{int(cfg['K'] * 1000)} of von Karman")
        ax_.loglog(ff, ff * S2 / v2, ":", color="k", lw=1.6, label="step 2 target (own variance)")
        fo, So = log_smooth(*psd(u0[:, j], f_in, 8192))
        ax_.loglog(fo, fo * So / u0[:, j].var(), color=CRUN, lw=1.8, label="inflow after step 3 (own variance)")
        ax_.axvline(Ui[j] / (2 * 0.023), color="0.4", ls=":", lw=1)
        ax_.set_title(f"z = {h * 1e3:.0f} mm")
        ax_.set_xlim(0.3, 2500)
        ax_.set_ylim(3e-3, 1)
        ax_.grid(True, which="both", alpha=0.2)
    for x_ in axs[1]:
        x_.set_xlabel("f [Hz]")
    for x_ in axs[:, 0]:
        x_.set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[0, 0].legend(fontsize=8.5, frameon=False, loc="lower left")
    fig.suptitle(f"Inflow u spectra, {name}; dotted: LES cut-off U/2$\\Delta$, $\\Delta$ = 23 mm")
    fig.tight_layout()
    fig.savefig(os.path.join(rep, f"inflow_spectra_{name}.png"), dpi=120)
    plt.close(fig)

    # ---------------- correlations and flux
    i0 = int(np.argmin(abs(z - 0.1)))
    m = z <= 0.46
    ulow = lowpass(u0[:, m][::5], f_in / 5)
    fig, axs = plt.subplots(1, 3, figsize=(17, 5.2))
    axs[0].plot(z[m], zcorr(u0[:, m], i0), "o-", color=CRUN, ms=4, label="all frequencies")
    axs[0].plot(z[m], zcorr(ulow, i0), "s--", color=CVK, ms=4, label="below 5 Hz")
    axs[0].set_xlabel("z [m]")
    axs[0].set_title("u correlation with u at z = 100 mm (y = 0)", fontsize=11)
    if lat is not None:
        axs[1].plot(lat[0], lat[1], "o-", color=CRUN, ms=3)
        axs[1].set_title("u correlation with y = 0, z = 200 mm", fontsize=11)
    else:
        axs[1].axhline(1.0, color=CRUN)
        axs[1].set_title("lateral correlation: 1 (uniform in y)", fontsize=11)
    axs[1].set_xlabel("y [m]")
    ti = np.arange(len(Q)) / f_in
    axs[2].plot(ti[ti < 3], Q[ti < 3], color=CRUN, lw=0.8)
    axs[2].set_title(f"inlet flux Q/H: sigma = {Q.std():.2f} m/s", fontsize=11)
    axs[2].set_xlabel("t [s]")
    for x_ in axs[:2]:
        x_.grid(alpha=0.25)
        x_.set_ylim(-0.2, 1.05)
    axs[0].legend(frameon=False)
    fig.suptitle(name)
    fig.tight_layout()
    fig.savefig(os.path.join(rep, f"inflow_correlation_{name}.png"), dpi=120)
    plt.close(fig)

    if a.write:
        sys.exit("writing is done after the figures are approved: call inflow.write_boundary_data for 'lines' "
                 "(the plane writer is not implemented yet)")
    log(f"done in {time.time() - t0:.0f} s, report in {rep}")


if __name__ == "__main__":
    main()
