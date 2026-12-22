#!/usr/bin/env python3
"""
dt2_inflow.py  --  LES-DT v2 inflow generator (steps 1-3)

    python dt2_inflow.py configs/<run>.json            # report only (check first)
    python dt2_inflow.py configs/<run>.json --write    # then write boundaryData

Reads the WT database, enriches each record (method v202 or hybrid), applies
the step-3 multipliers, maps the series onto the inlet face heights of the
mesh and writes constant/boundaryData/<patch>. A report (statistics at the WT
heights, spectra) is written to <case>/inflow_report_<name>/.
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
from lesdt2 import inflow, foamio                          # noqa: E402
from lesdt2.spectra import psd, log_smooth, stats, von_karman   # noqa: E402
from lesdt2.paths import TARGET_CSV, resolve                    # noqa: E402




def load_target(path=TARGET_CSV, source="CWT"):
    """Target incident profile: z_m, U, TI, Lux (statistics.csv format)."""
    r = [l.strip().split(",") for l in open(path)][1:]
    return np.array([[float(x[1]), float(x[3]), float(x[4]), float(x[5])] for x in r if x[0] == source])


def multipliers(cfg, z_mm, ser):
    """Step-3 multipliers at the WT heights.

    mode none          : 1, 1
    mode user          : lists lmmu, lmmurms
    mode file          : csv z_mm,lmmu,lmmurms
    mode inflow_target : csv z_mm,U_in,sigma_in (required inflow from the inflow -> incident
                         transfer, e.g. a secant step between two runs); lmmu = U_in/<u>,
                         lmmurms = sigma_in/sigma_u of the enriched series
    mode target_inflow : first guess of LES-DT step 3 with no incident result yet:
                         the inflow is set equal to the target (U_in = U_tgt, sigma_in = sigma_tgt),
                         i.e. lmmu = U_tgt/U_in, lmmurms = sigma_tgt/sigma_in (v1 convention).
    """
    mod = cfg.get("modification", {"mode": "none"})
    n = len(z_mm)
    if mod["mode"] == "none":
        return np.ones(n), np.ones(n)
    if mod["mode"] == "user":
        return np.asarray(mod["lmmu"], float), np.asarray(mod["lmmurms"], float)
    if mod["mode"] == "file":                       # csv: z_mm,lmmu,lmmurms
        a = np.loadtxt(mod["path"], delimiter=",", skiprows=1)
        return (np.interp(z_mm, a[:, 0], a[:, 1]), np.interp(z_mm, a[:, 0], a[:, 2]))
    if mod["mode"] == "inflow_target":
        a = np.loadtxt(mod["path"], delimiter=",", skiprows=1)
        return (np.interp(z_mm, a[:, 0], a[:, 1]) / ser[:, :, 0].mean(0),
                np.interp(z_mm, a[:, 0], a[:, 2]) / ser[:, :, 0].std(0))
    if mod["mode"] == "target_inflow":
        t = load_target(mod.get("target", TARGET_CSV))
        zt = z_mm / 1000.0
        Ut = np.interp(zt, t[:, 0], t[:, 1])
        St = Ut * np.interp(zt, t[:, 0], t[:, 2])
        return Ut / ser[:, :, 0].mean(0), St / ser[:, :, 0].std(0)
    raise ValueError(mod)


def load_config(path, case=None):
    """Read a run config. Paths in it may be relative to the config file and may use ~ and $VARS."""
    cfg = json.load(open(path))
    base = os.path.dirname(os.path.abspath(path))
    if case:
        cfg["case"] = os.path.abspath(case)
    for k in ("wt_dir", "case", "mesh_case"):
        if k in cfg:
            cfg[k] = resolve(cfg[k], base)
    mod = cfg.get("modification", {})
    for k in ("path", "target"):
        if k in mod:
            mod[k] = resolve(mod[k], base)
    return cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--write", action="store_true", help="write boundaryData (default: report only, check first)")
    ap.add_argument("--bd-dir", default=None,
                    help="boundaryData root to write into (default <case>/constant/boundaryData). "
                         "Use $SLURM_TMPDIR/boundaryData inside a job and link <case>/constant/boundaryData to it: "
                         "the ~120k inflow time dirs then never touch /scratch")
    ap.add_argument("--case", default=None,
                    help="case folder (overrides the config's 'case'; the report goes to <case>/inflow_report_<name>)")
    a = ap.parse_args()
    cfg = load_config(a.config, case=a.case)
    if not cfg.get("case"):
        sys.exit("no case folder: give --case (the release configs leave 'case' out)")
    t0 = time.time()
    name = cfg["name"]
    case = cfg["case"]
    rep = os.path.join(case, f"inflow_report_{name}")
    os.makedirs(rep, exist_ok=True)
    shutil.copy(a.config, os.path.join(rep, f"config_{name}.json"))
    json.dump(cfg, open(os.path.join(rep, f"config_resolved_{name}.json"), "w"), indent=1)
    logf = open(os.path.join(rep, f"log.dt2_inflow_{name}"), "a")

    def log(s):
        print(s, flush=True)
        logf.write(s + "\n")
        logf.flush()

    log(f"LES-DT v2 inflow  |  {name}  |  method={cfg['method']}  K={cfg['K']}  f_in={cfg['f_in']} Hz"
        f"  |  time_stretch={cfg.get('time_stretch', 1.0)}  |  zero_mean_vw={cfg.get('zero_mean_vw', True)}"
        f"  |  modification={cfg.get('modification', {}).get('mode', 'none')}  |  write={a.write}")

    # ---- steps 1-2
    z_mm, ser, infos = inflow.generate(cfg["wt_dir"], f_in=cfg["f_in"], fs_wt=cfg["fs_wt"],
                                       t_end=cfg["t_end"], t_offset=cfg.get("t_offset", 0.0),
                                       K=cfg["K"], method=cfg["method"], seed=cfg["seed"],
                                       time_stretch=cfg.get("time_stretch", 1.0),
                                       zero_mean_vw=cfg.get("zero_mean_vw", True), log=log)
    # ---- optional vertical coherence between the heights (phases only, spectra unchanged)
    coh = cfg.get("coherence")
    if coh:
        ser = inflow.impose_coherence(ser, z_mm / 1000.0, cfg["f_in"], C=coh.get("C", 10.0),
                                      U_coh=coh.get("U_coh", 10.8))
        log(f"vertical coherence imposed: exp(-C f dz / U), C = {coh.get('C', 10.0)}, U = {coh.get('U_coh', 10.8)} m/s")
    # ---- step 3
    lmmu, lmmurms = multipliers(cfg, z_mm, ser)
    ser = inflow.apply_modification(ser, lmmu, lmmurms)
    np.savetxt(os.path.join(rep, f"multipliers_{name}.csv"), np.c_[z_mm, lmmu, lmmurms],
               delimiter=",", header="z_mm,lmmu,lmmurms", comments="", fmt="%.6g")

    # ---- statistics at the WT heights (imposed inflow) and of the raw WT record
    z_raw, raw = inflow.read_wt_database(cfg["wt_dir"])
    i0 = int(round(cfg.get("t_offset", 0.0) * cfg["fs_wt"]))
    s_t = cfg.get("time_stretch", 1.0)
    fs_play = cfg["fs_wt"] / s_t                    # WT samples as played at the inlet
    n_used = int(round(cfg["t_end"] * fs_play))
    dt_in = 1.0 / cfg["f_in"]
    rows = []
    for i, z in enumerate(z_mm):
        si = stats(ser[:, i, 0], dt_in)
        sw = stats(raw[i0:i0 + n_used, i, 0], 1.0 / fs_play)
        rows.append([z, si["U"], si["TI"], si["Lux"], sw["U"], sw["TI"], sw["Lux"],
                     ser[:, i, 1].std() / si["U"], ser[:, i, 2].std() / si["U"], lmmu[i], lmmurms[i]])
    rows = np.array(rows)
    hdr = "z_mm,U_in,TI_in,Lux_in,U_wt,TI_wt,Lux_wt,Iv_in,Iw_in,lmmu,lmmurms"
    np.savetxt(os.path.join(rep, f"inflow_stats_{name}.csv"), rows, delimiter=",", header=hdr,
               comments="", fmt="%.6g")
    log("\nImposed inflow at the WT heights (after step 3)")
    log(" z_mm   U_in   TI_in  Lux_in   Iv_in  Iw_in |  U_wt  TI_wt  Lux_wt |  lmmu lmmurms")
    for r in rows:
        log(f"{r[0]:5.0f} {r[1]:6.2f} {r[2]:6.3f} {r[3]:6.3f}  {r[7]:6.3f} {r[8]:6.3f} |"
            f" {r[4]:6.2f} {r[5]:6.3f} {r[6]:6.3f} | {r[9]:5.3f} {r[10]:5.3f}")
    with open(os.path.join(rep, f"enrichment_info_{name}.json"), "w") as f:
        json.dump(infos, f, indent=1, default=float)

    # ---- profiles figure
    tg = load_target(cfg.get("modification", {}).get("target", TARGET_CSV))
    fig, ax = plt.subplots(1, 5, figsize=(21, 5.6), sharey=True)
    zt = z_mm / 1000.0
    panels = [(1, 4, None, "U [m/s]", 1), (2, 5, None, "TI_u", 2), (7, None, None, "I_v", None),
              (8, None, None, "I_w", None), (3, 6, None, "Lux [m]  (|R| to 0.1 s)", 3)]
    for k, (ci, cw, _, xl, ct) in enumerate(panels):
        ax[k].plot(rows[:, ci], zt, "o-", color="#1565C0", ms=4, label=f"imposed inflow ({name})")
        if cw is not None:
            ax[k].plot(rows[:, cw], zt, "s--", color="#2E7D32", ms=3, lw=0.8, label=f"WT source (played x{s_t:g})")
        if ct is not None:
            ax[k].plot(tg[:, ct], tg[:, 0], "k*:", ms=5, lw=0.8, label="target (incident)")
        ax[k].set_xlabel(xl)
        ax[k].grid(alpha=0.3)
    ax[0].set_ylabel("z [m]")
    ax[0].set_ylim(0, 0.47)
    ax[0].legend(fontsize=8, frameon=False)
    fig.suptitle(f"Inflow profiles imposed at the inlet: {name}  (method {cfg['method']}, "
                 f"modification {cfg.get('modification', {}).get('mode', 'none')}, mesh "
                 f"{os.path.basename(os.path.normpath(cfg['mesh_case']))})")
    fig.tight_layout()
    fig.savefig(os.path.join(rep, f"inflow_profiles_{name}.png"), dpi=130)
    plt.close(fig)

    # ---- spectra figure (each spectrum normalised by its own variance)
    zs_plot = [h for h in (5, 20, 50, 100, 200, 300) if h in z_mm]
    fig, axs = plt.subplots(2, 3, figsize=(16, 9))
    for ax_, h in zip(axs.flat, zs_plot):
        i = int(np.where(z_mm == h)[0][0])
        xw = raw[:, i, 0]
        fw, Sw = log_smooth(*psd(xw, cfg["fs_wt"], 8192))
        fD, SD = fw * cfg["K"], Sw / cfg["K"]
        fo, So = log_smooth(*psd(ser[:, i, 0], cfg["f_in"], 8192))
        vw, vo = xw.var(), ser[:, i, 0].var()
        ff = np.logspace(-1, np.log10(cfg["f_in"] / 2), 300)
        ax_.loglog(ff, von_karman(ff, rows[i, 1], rows[i, 3]), "k--", lw=1, label="von Karman (inflow U, Lux)")
        ax_.loglog(fw, fw * Sw / vw, color="#2E7D32", label="WT 1000 Hz, real time")
        if s_t != 1.0:
            ax_.loglog(fw / s_t, fw * Sw / vw, color="#2E7D32", ls="--", lw=1,
                       label=f"WT played x{s_t:g} ({cfg['fs_wt'] / s_t:.0f} Hz)")
        ax_.loglog(fD, fD * SD / vw, color="#C62828", label=f"DT{int(cfg['K']*cfg['fs_wt'])} (v1)")
        ax_.loglog(fo, fo * So / vo, color="#1565C0", label=f"imposed inflow ({cfg['method']})")
        fx = [d.get("fx") for d in infos if d["z_mm"] == h and d["comp"] == "u"]
        if fx and fx[0] is not None and np.isfinite(fx[0]):
            ax_.axvline(fx[0], color="0.5", ls=":", lw=0.8)
        ax_.set_title(f"z = {h} mm")
        ax_.set_xlabel("f [Hz]")
        ax_.grid(True, which="both", alpha=0.3)
        ax_.set_ylim(1e-3, 1)
    axs[0, 0].set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[1, 0].set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[0, 0].legend(fontsize=8, frameon=False)
    fig.suptitle(f"Inflow u spectra: {name}  (dotted: crossover f_x)")
    fig.tight_layout()
    fig.savefig(os.path.join(rep, f"inflow_spectra_{name}.png"), dpi=130)
    plt.close(fig)

    # ---- control points: the 22 WT heights on the lateral lines (LES-DT v1 layout);
    #      OpenFOAM (timeVaryingMappedFixedValue, planarInterpolation) maps them to the faces
    y_lines = cfg.get("y_lines", [-1.9, 1.9])
    log(f"\nControl points: {len(z_mm)} WT heights x {len(y_lines)} lines y = {y_lines}")
    if a.write:
        bd_root = a.bd_dir or os.path.join(case, "constant/boundaryData")
        inlet_dir = os.path.join(bd_root, cfg.get("patch", "inlet"))
        if os.path.isdir(inlet_dir) and os.listdir(inlet_dir):
            sys.exit(f"{inlet_dir} exists and is not empty; remove it first")
        inflow.write_boundary_data(inlet_dir, y_lines, z_mm / 1000.0, ser, cfg["f_in"], log=log)
        open(os.path.join(inlet_dir, f"WRITTEN_BY_{name}"), "w").write(json.dumps(cfg, indent=1))
    log(f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
