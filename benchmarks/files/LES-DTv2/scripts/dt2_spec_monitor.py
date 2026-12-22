#!/usr/bin/env python3
"""
dt2_spec_monitor.py  --  incident u spectra with the estimator of Monitor/monitor.py

    python dt2_spec_monitor.py --out <dir> --tag <tag> <case>:<pp>:<tstart>:<legend> ...

As monitor.py: bin-average to 1000 Hz, Welch nperseg = min(4096, N/4), 50 % overlap, Hann, no smoothing,
fS/sigma^2; von Karman with the run's own U and Lu = U * T_int, T_int = integral of R to its first zero
(lags up to 2 s). The CWT target series (1000 Hz) is processed the same way.

spec_monitor_<tag>.png       : one panel per run at z = --z (default 80 mm, SPECTRUM_HEIGHT of monitor.py)
spec_monitor_heights_<tag>.png: all runs at 5, 20, 50, 100, 200, 300 mm
"""
import argparse
import os
import sys

import numpy as np
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2.foamio import read_probes                     # noqa: E402
from dt2_post import target_series                        # noqa: E402

COL = ["#C62828", "#1565C0", "#EF6C00", "#6A1B9A", "#2E7D32", "#00838F", "#AD1457", "#5D4037"]
FS = 1000.0


def bin_average(t, U, fs=FS):
    """monitor.py resample_bin_average: mean of the samples in each 1/fs bin."""
    k = np.floor((t - t[0]) * fs).astype(int)
    n = int((t[-1] - t[0]) * fs)
    m = k < n
    cnt = np.bincount(k[m], minlength=n).astype(float)
    out = np.stack([np.bincount(k[m], U[m, j], minlength=n) for j in range(U.shape[1])], 1)
    ok = cnt > 0
    out[ok] /= cnt[ok, None]
    for i in np.where(~ok)[0]:
        out[i] = out[i - 1]
    return out


def t_int(x, fs=FS, max_lag_s=2.0):
    x = x - x.mean()
    L = min(int(max_lag_s * fs), len(x) // 2)
    r = np.correlate(x[:2 * L], x[:2 * L], mode="full")[2 * L - 1:]
    r = r / r[0]
    i0 = np.where(r < 0)[0]
    return np.trapezoid(r[:i0[0] if len(i0) else len(r)], dx=1 / fs)


def spec(x, fs=FS):
    n = min(4096, len(x) // 4)
    f, S = signal.welch(x, fs=fs, nperseg=n, noverlap=n // 2)
    return f[1:], f[1:] * S[1:] / x.var()


def vk(f, U, L):
    e = f * L / U
    return 4 * e / (1 + 70.8 * e ** 2) ** (5 / 6)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--z", type=float, default=0.08)
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args()
    runs = []
    for spec_ in a.runs:
        case, pp, ts, leg = spec_.split(":")
        t, l, U = read_probes(os.path.join(case, pp, "probesIncident"))
        m = t >= float(ts)
        u = bin_average(t[m], U[m, :, 0])
        runs.append(dict(leg=leg, z=l[:, 2], x=l[0, 0], u=u))
        print(f"{leg}: x = {l[0, 0]} m, {len(u)} samples at 1000 Hz from t = {ts} s")

    def target(z):
        s = target_series(z)
        return None if s is None else s

    # ---- one panel per run at z
    n = len(runs) + 1
    nc = 4
    fig, axs = plt.subplots(int(np.ceil(n / nc)), nc, figsize=(20, 4.6 * np.ceil(n / nc)), sharex=True, sharey=True)
    axs = axs.ravel()
    tgt = target(a.z)
    items = [("CWT target (WT series)", tgt, "0.35")] + [(r["leg"], r["u"][:, int(np.argmin(abs(r["z"] - a.z)))], c)
                                                         for r, c in zip(runs, COL)]
    print(f"\nz = {a.z * 1e3:.0f} mm: U, TI, T_int (zero crossing), Lu = U T_int, f of the spectrum peak")
    for ax, (leg, x, c) in zip(axs, items):
        if x is None:
            ax.set_visible(False)
            continue
        Um, T = x.mean(), t_int(x)
        f, s = spec(x)
        ax.loglog(f, s, color=c, lw=1.1, label=leg)
        ff = np.logspace(-1, np.log10(475), 300)
        ax.loglog(ff, vk(ff, Um, Um * T), "k-", lw=2, alpha=0.4, label="von Karman (own U, Lu)")
        ax.set_title(f"{leg}\nU = {Um:.2f} m/s, TI = {x.std() / Um * 100:.1f}%, T = {T * 1e3:.1f} ms, "
                     f"Lu = {Um * T * 1e3:.0f} mm", fontsize=10)
        ax.grid(True, which="both", alpha=0.25)
        ax.set_xlim(0.1, 500)
        ax.set_ylim(5e-3, 1)
        sm = np.convolve(s, np.ones(9) / 9, mode="same")
        print(f"  {leg:28s} U {Um:6.2f}  TI {x.std() / Um:.3f}  T {T * 1e3:5.1f} ms  Lu {Um * T * 1e3:5.0f} mm"
              f"  fS/s2 at 0.24-1 Hz {s[f <= 1.0].mean():.3f}")
    for ax in axs[n:]:
        ax.set_visible(False)
    for ax in axs:
        ax.set_xlabel("f [Hz]")
    for ax in axs[::nc]:
        ax.set_ylabel(r"$fS_u/\sigma_u^2$")
    fig.suptitle(f"Incident u spectra at z = {a.z * 1e3:.0f} mm, estimator of Monitor/monitor.py "
                 "(Welch 4096, 50 % overlap, no smoothing; von Karman with each run's own U and Lu)")
    fig.tight_layout()
    p1 = os.path.join(a.out, f"spec_monitor_{a.tag}.png")
    fig.savefig(p1, dpi=110)
    plt.close(fig)

    # ---- all runs at 6 heights
    fig, axs = plt.subplots(2, 3, figsize=(18, 10), sharex=True, sharey=True)
    for ax, h in zip(axs.flat, (0.005, 0.02, 0.05, 0.1, 0.2, 0.3)):
        x = target(h)
        if x is not None:
            f, s = spec(x)
            ax.loglog(f, s, color="0.35", lw=1.6, label="CWT target (WT series)")
        for r, c in zip(runs, COL):
            f, s = spec(r["u"][:, int(np.argmin(abs(r["z"] - h)))])
            ax.loglog(f, s, color=c, lw=0.9, alpha=0.85, label=r["leg"])
        ax.set_title(f"z = {h * 1e3:.0f} mm")
        ax.grid(True, which="both", alpha=0.25)
        ax.set_xlim(0.1, 500)
        ax.set_ylim(5e-3, 1)
    for ax in axs[1]:
        ax.set_xlabel("f [Hz]")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"$fS_u/\sigma_u^2$")
    axs[0, 0].legend(fontsize=8, frameon=False, loc="lower left")
    fig.suptitle("Incident u spectra, estimator of Monitor/monitor.py (Welch 4096, 50 % overlap, no smoothing)")
    fig.tight_layout()
    p2 = os.path.join(a.out, f"spec_monitor_heights_{a.tag}.png")
    fig.savefig(p2, dpi=110)
    plt.close(fig)
    print("written", p1, p2)


if __name__ == "__main__":
    main()
