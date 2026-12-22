"""Imposed inflow u spectra of one LES-DT v2 config with the supervisor's estimator.

Estimator of Monitor/monitor.py, as in dt2_spec_monitor.py / dt2_inflow_compare.py /
dt2_run_figure.py: series bin-averaged to 1000 Hz, Welch nperseg = min(4096, N/4),
50 % overlap, Hann, no smoothing, fS_u/sigma_u^2; axes f = 0.1-500 Hz, fS/sigma^2 = 5e-3-1.
CWT target series with the same estimator; von Karman with the target U and Lux.

Curves per height:
  CWT target (WT series, incident)             full record, 1000 Hz
  WT source played x s (Urban_PO)              the samples the inlet uses in the window, at fs_wt/s
  imposed inflow (steps 1-3, u only)           regenerated from the config, nothing written
  LES incident x = 1 m (probesIncident)        optional, same window

Usage: python plot_inflow_spectra_monitor.py <config.json> <out_png> [slot_dir] [tstart]
"""
import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, CODE)
sys.path.insert(0, os.path.join(CODE, "scripts"))
from lesdt2 import inflow                      # noqa: E402
from lesdt2.foamio import read_probes          # noqa: E402
from lesdt2.spectra import lux, von_karman     # noqa: E402
import dt2_inflow as D                         # noqa: E402
from dt2_post import load_target, target_series  # noqa: E402
from dt2_spec_monitor import spec, bin_average   # noqa: E402

HEIGHTS = [5, 20, 50, 100, 200, 300]
C_TGT, C_WT, C_IN, C_LES = "0.45", "#2E7D32", "#C62828", "#1565C0"

cfg_path, out = sys.argv[1], sys.argv[2]
slot = sys.argv[3] if len(sys.argv) > 3 else None
tstart = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
c = D.load_config(cfg_path)
name, s_t = c["name"], c.get("time_stretch", 1.0)

# ---- imposed inflow, u only (the step-3 multipliers use u only)
z_mm, ser, info = inflow.generate(c["wt_dir"], f_in=c["f_in"], fs_wt=c["fs_wt"], t_end=c["t_end"],
                                  t_offset=c.get("t_offset", 0.0), K=c["K"], method=c["method"],
                                  seed=c["seed"], components=(0,), time_stretch=s_t,
                                  zero_mean_vw=c.get("zero_mean_vw", True), log=lambda s: None)
lmmu, lmmurms = D.multipliers(c, z_mm, ser)
u_in = inflow.apply_modification(ser, lmmu, lmmurms)[:, :, 0]
fx = {d["z_mm"]: d.get("fx", np.nan) for d in info if d["comp"] == "u"}

# check against the inflow report of the run (whole 0-12 s series)
st = np.genfromtxt(os.path.join(c["case"], f"inflow_report_{name}", f"inflow_stats_{name}.csv"),
                   delimiter=",", names=True)
TI_full = u_in.std(0) / u_in.mean(0)
print(f"max |TI_in - inflow_stats| / TI = {np.max(np.abs(TI_full - st['TI_in']) / st['TI_in']) * 100:.4f} %")

# WT source as played
_, wt = inflow.read_wt_database(c["wt_dir"])
fs_play = c["fs_wt"] / s_t
i0 = int(round(c.get("t_offset", 0.0) * c["fs_wt"]))

# LES incident
les = None
if slot:
    t, locs, U = read_probes(os.path.join(slot, f"postProcessing_{name}", "probesIncident"))
    m = t >= tstart
    les = (locs[:, 2], bin_average(t[m], U[m, :, 0]))

BANDS = [(0.0, 1.0), (1.0, 10.0), (10.0, 100.0), (100.0, 500.0)]


def bands(f, S):
    """fraction of sigma^2 per band from fS/sigma^2 (Welch bins, df uniform)."""
    df = f[1] - f[0]
    e = S / f * df
    return [e[(f > a) & (f <= b)].sum() for a, b in BANDS]


tab = []
tg = load_target()
nb = int(round(c["f_in"] / 1000.0))
fig, axs = plt.subplots(2, 3, figsize=(20, 11.5))
for ax, h in zip(axs.ravel(), HEIGHTS):
    j = int(np.argmin(abs(z_mm - h)))
    Utg, TItg, Ltg = [np.interp(h / 1e3, tg[:, 0], tg[:, i]) for i in (1, 2, 3)]
    ts = target_series(h / 1e3)
    if ts is not None:
        f, S = spec(ts)
        tab.append((h, "CWT target", bands(f, S)))
        ax.loglog(f, S, color=C_TGT, lw=1.0, label=f"CWT target (WT series)  TI {TItg:.3f}, Lux {Ltg:.3f} m")
    # WT samples played in the window: inlet t = tstart..t_end -> record i0 + tstart*fs_play ..
    x = wt[i0 + int(round(tstart * fs_play)): i0 + int(round(c["t_end"] * fs_play)), j, 0]
    f, S = spec(x, fs_play)
    tab.append((h, "WT played", bands(f, S)))
    ax.loglog(f, S, color=C_WT, lw=1.0, alpha=0.85,
              label=f"WT source played x{s_t:g} ({fs_play:.0f} Hz)  TI {x.std() / x.mean():.3f}, "
                    f"Lux {lux(x, 1 / fs_play, 0.1, 'abs'):.3f} m")
    u = u_in[int(round(tstart * c["f_in"])):, j]
    u = u[: len(u) // nb * nb].reshape(-1, nb).mean(1)
    f, S = spec(u, 1000.0)
    tab.append((h, "inflow x=0", bands(f, S)))
    ax.loglog(f, S, color=C_IN, lw=1.0, alpha=0.85,
              label=f"imposed inflow x = 0  TI {u.std() / u.mean():.3f}, Lux {lux(u, 1e-3, 0.1, 'abs'):.3f} m")
    if les is not None:
        k = int(np.argmin(abs(les[0] - h / 1e3)))
        ul = les[1][:, k]
        f, S = spec(ul, 1000.0)
        tab.append((h, "LES x=1m", bands(f, S)))
        ax.loglog(f, S, color=C_LES, lw=1.0, alpha=0.85,
                  label=f"LES incident x = 1 m  TI {ul.std() / ul.mean():.3f}, Lux {lux(ul, 1e-3, 0.1, 'abs'):.3f} m")
    ff = np.logspace(-1, np.log10(500), 300)
    ax.loglog(ff, von_karman(ff, Utg, Ltg), "k--", lw=1.6, label="von Karman (target U, Lux)")
    if np.isfinite(fx[z_mm[j]]) and fx[z_mm[j]] < 500:
        ax.axvline(fx[z_mm[j]], color="0.3", ls=":", lw=1.0)
    ax.set_title(f"z = {z_mm[j]:.0f} mm  (t = {tstart:g}-{c['t_end']:g} s;  dotted: crossover f_x = {fx[z_mm[j]]:.1f} Hz)")
    ax.set_xlabel("f [Hz]"); ax.set_xlim(0.1, 500); ax.set_ylim(5e-3, 1)
    ax.grid(True, which="both", alpha=0.2); ax.legend(fontsize=8.5, frameon=False, loc="lower left")
for ax in axs[:, 0]:
    ax.set_ylabel(r"$fS_u/\sigma_u^2$")
fig.suptitle(f"{name}: imposed inflow u spectra, estimator of Monitor/monitor.py "
             f"(bin-average 1000 Hz, Welch 4096, 50 % overlap, no smoothing)", fontsize=13)
fig.tight_layout()
fig.savefig(out, dpi=150)
print("written", out)
print("fraction of sigma_u^2 per band [%]: " + "  ".join(f"{a:g}-{b:g} Hz" for a, b in BANDS))
for h, leg, b in tab:
    print(f"{h:4d} mm  {leg:11s} " + " ".join(f"{100 * x:7.1f}" for x in b) + f"   sum {100 * sum(b):6.1f}")
