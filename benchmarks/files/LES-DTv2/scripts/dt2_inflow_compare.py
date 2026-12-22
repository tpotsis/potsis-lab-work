#!/usr/bin/env python3
"""
dt2_inflow_compare.py  --  imposed inflow of several configs on one figure (review before writing).

    python dt2_inflow_compare.py --out <png> --title <t> <config.json>:<legend> ...

Row 1: U_in, TI_in, Lux_in (U int_0^0.1s |R|), I_v, I_w at the 22 control heights (from each
       inflow_report), CWT incident target for reference.
Row 2: fS_u/sigma_u^2 of the imposed u at 20, 80, 300 mm with the estimator of dt2_run_figure.py /
       Monitor/monitor.py: series bin-averaged to 1000 Hz, Welch nperseg = min(4096, N/4), 50 % overlap,
       no smoothing, t = tstart-t_end; CWT target series with the same estimator; von Karman with the
       target U and Lux. Runs that differ only by sigma have the same normalised spectrum.
The series are regenerated from the configs (steps 1-3, coherence if the config has it); nothing is written.
"""
import argparse, json, os, sys
import numpy as np
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lesdt2 import inflow            # noqa: E402
import dt2_inflow as D               # noqa: E402
from dt2_post import load_target, target_series, lux   # noqa: E402
from dt2_spec_monitor import spec                       # noqa: E402
from lesdt2.spectra import von_karman                   # noqa: E402

COL = ["#C62828", "#1565C0", "#2E7D32", "#EF6C00", "#6A1B9A"]
LS = ["-", "-", "-", "-", "-"]


def logavg(f, S, n=120):
    e = np.logspace(np.log10(f[1]), np.log10(f[-1]), n)
    i = np.digitize(f, e)
    ff = np.array([f[i == k].mean() for k in range(1, n) if np.any(i == k)])
    SS = np.array([S[i == k].mean() for k in range(1, n) if np.any(i == k)])
    return ff, SS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--heights", type=float, nargs=3, default=[20, 80, 300])
    ap.add_argument("--title", default="")
    ap.add_argument("--tstart", type=float, default=2.0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    base = None
    runs = []
    for r in a.runs:
        path, leg = r.split(":")
        c = json.load(open(path))
        if base is None:
            z_mm, ser, _ = inflow.generate(c["wt_dir"], f_in=c["f_in"], fs_wt=c["fs_wt"], t_end=c["t_end"],
                                           t_offset=c.get("t_offset", 0.0), K=c["K"], method=c["method"],
                                           seed=c["seed"], time_stretch=c.get("time_stretch", 1.0),
                                           zero_mean_vw=c.get("zero_mean_vw", True), log=lambda s: None)
            base = (z_mm, ser, json.dumps({k: c[k] for k in ("wt_dir", "method", "seed", "K", "time_stretch", "t_end")}))
        z_mm, ser, sig = base
        assert sig == json.dumps({k: c[k] for k in ("wt_dir", "method", "seed", "K", "time_stretch", "t_end")}), "configs differ in steps 1-2"
        s = ser
        if c.get("coherence"):
            s = inflow.impose_coherence(ser, z_mm / 1000.0, c["f_in"], C=c["coherence"]["C"], U_coh=c["coherence"]["U_coh"])
        s = inflow.apply_modification(s, *D.multipliers(c, z_mm, s))
        st = np.genfromtxt(os.path.join(c["case"], f"inflow_report_{c['name']}", f"inflow_stats_{c['name']}.csv"),
                           delimiter=",", names=True)
        runs.append(dict(leg=leg, st=st, u=s[:, :, 0], coh=bool(c.get("coherence")), fs=c["f_in"]))
        print(f"{leg}: {c['name']}  coherence={bool(c.get('coherence'))}")
    tg = load_target()

    fig, axs = plt.subplots(2, 5, figsize=(22, 10.5), gridspec_kw=dict(height_ratios=[1.1, 1]))
    cols = [("U_in", "U [m/s]", 1), ("TI_in", r"TI$_u$", 2), ("Lux_in", r"$L_{ux}$ [m]", 3), ("Iv_in", r"I$_v$", None), ("Iw_in", r"I$_w$", None)]
    for ax, (cn, xl, ti) in zip(axs[0], cols):
        if ti is not None:
            ax.plot(tg[:, ti], tg[:, 0], "k*-", ms=6, lw=1, label="CWT target (incident)")
        for r, c in zip(runs, COL):
            ax.plot(r["st"][cn], r["st"]["z_mm"] / 1e3, "o-", color=c, ms=4, lw=1.6,
                    label=f"{r['leg']} inflow" + ("  (coherent)" if r["coh"] else ""))
        ax.set_xlabel(xl); ax.set_ylim(0, 0.47); ax.grid(alpha=0.25)
        if cn in ("TI_in", "Iv_in", "Iw_in"):
            ax.set_xlim(0, 0.45)
        if cn == "Lux_in":
            ax.set_xlim(0, 0.6)
    axs[0, 0].set_ylabel("z [m]")
    axs[0, 1].legend(fontsize=9, frameon=False, loc="upper right")

    z_mm = runs[0]["st"]["z_mm"]
    for ax, h in zip(axs[1, :3], a.heights):
        j = int(np.argmin(abs(z_mm - h)))
        Utg, TItg, Ltg = [np.interp(h / 1e3, tg[:, 0], tg[:, i]) for i in (1, 2, 3)]
        ts = target_series(h / 1e3)
        if ts is not None:
            f, S = spec(ts)
            ax.loglog(f, S, color="0.45", lw=1.0, label=f"CWT target  TI {TItg:.3f}, Lux {Ltg:.3f} m")
        for r, c in zip(runs, COL):
            nb = int(round(r["fs"] / 1000.0))
            u = r["u"][int(round(a.tstart * r["fs"])):, j]
            u = u[: len(u) // nb * nb].reshape(-1, nb).mean(1)          # bin-average to 1000 Hz
            f, S = spec(u, 1000.0)
            ax.loglog(f, S, color=c, lw=1.0, alpha=0.85,
                      label=f"{r['leg']} inflow  TI {u.std() / u.mean():.3f}, Lux {lux(u, 1e-3, 0.1, 'abs'):.3f} m")
        ff = np.logspace(-1, np.log10(500), 300)
        ax.loglog(ff, von_karman(ff, Utg, Ltg), "k--", lw=1.6, label="von Karman (target U, Lux)")
        ax.set_title(f"z = {h:.0f} mm (imposed inflow, t = {a.tstart:g}-12 s)")
        ax.set_xlabel("f [Hz]"); ax.set_xlim(0.1, 500); ax.set_ylim(5e-3, 1)
        ax.grid(True, which="both", alpha=0.2); ax.legend(fontsize=8.5, frameon=False, loc="lower left")
    axs[1, 0].set_ylabel(r"$fS_u/\sigma_u^2$")
    # ratio panel: sigma_in of each run / sigma_in of the first run
    ax = axs[1, 3]
    s0 = runs[0]["st"]["U_in"] * runs[0]["st"]["TI_in"]
    for r, c in zip(runs, COL):
        ax.plot(r["st"]["U_in"] * r["st"]["TI_in"] / s0, z_mm / 1e3, "o-", color=c, ms=4, lw=1.6, label=r["leg"])
    ax.axvline(1, color="0.5", lw=0.8)
    ax.set_xlabel(rf"$\sigma_{{u,in}}$ / $\sigma_{{u,in}}$({runs[0]['leg']})"); ax.set_ylim(0, 0.47); ax.grid(alpha=0.25)
    ax.set_ylabel("z [m]"); ax.legend(fontsize=9, frameon=False)
    axs[1, 4].axis("off")
    txt = "sigma_u,in [m/s] at the control heights\n\n z [mm] " + " ".join(f"{r['leg']:>7s}" for r in runs) + "\n"
    for h in (3, 5, 20, 50, 80, 100, 160, 200, 300, 400, 450):
        k = int(np.argmin(abs(z_mm - h)))
        txt += f" {h:5.0f}  " + " ".join(f"{r['st']['U_in'][k] * r['st']['TI_in'][k]:7.2f}" for r in runs) + "\n"
    axs[1, 4].text(0.0, 1.0, txt, family="monospace", fontsize=10, va="top")
    fig.suptitle(a.title, fontsize=13)
    fig.tight_layout()
    fig.savefig(a.out, dpi=110)
    print("written", a.out)


if __name__ == "__main__":
    main()
