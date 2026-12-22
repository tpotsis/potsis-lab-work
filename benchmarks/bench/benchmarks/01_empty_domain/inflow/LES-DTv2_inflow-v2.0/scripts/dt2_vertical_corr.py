#!/usr/bin/env python3
"""
dt2_vertical_corr.py  --  vertical cross-correlation of u between heights, two or more runs.

    python dt2_vertical_corr.py --out <png> --inflow_dir <dir> <case>:<pp>:<tstart>:<legend>:<inflow_tag> ...

Row 1: zero-lag correlation rho(z_ref, z) at the inlet (imposed inflow, dotted) and at the
       incident location x = 1 m (solid), z_ref = 20, 100, 300 mm.
Row 2: root-coherence sqrt(gamma^2) between height pairs at x = 1 m (Welch, 1024 points at 1000 Hz),
       imposed inflow (dotted), and the Davenport form exp(-C f dz / U) with C = 10, U = 10.8 m/s
       (the coherence imposed in it4).
Printed: rho(20, 100 mm) and rho(100, 300 mm) along the fetch.
The CWT target and the Urban_PO source were measured one height at a time (rho ~ 0), so they give
no vertical-correlation target.
"""
import argparse, os, sys
import numpy as np
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lesdt2.foamio import read_probes   # noqa: E402

COL = ["#C62828", "#1565C0", "#EF6C00", "#2E7D32"]
ZREF = [0.02, 0.1, 0.3]
PAIRS = [(0.02, 0.05), (0.02, 0.1), (0.1, 0.3)]
FS = 1000.0


def rcoh(a, b):
    f, g = signal.coherence(a - a.mean(), b - b.mean(), fs=FS, nperseg=1024)
    return f[1:], np.sqrt(np.clip(g[1:], 0, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--inflow_dir", required=True)
    ap.add_argument("--tend", type=float, default=11.65)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    zin = np.load(os.path.join(a.inflow_dir, "inflow_z_mm.npy")) / 1000.0
    runs = []
    for r in a.runs:
        case, pp, ts, leg, itag = r.split(":")
        t, l, U = read_probes(os.path.join(case, pp, "probesIncident"))
        m = (t >= float(ts)) & (t <= a.tend)
        tf, lf, Uf = read_probes(os.path.join(case, pp, "probesV2Fetch"))
        mf = (tf >= float(ts)) & (tf <= a.tend)
        uin = np.load(os.path.join(a.inflow_dir, f"inflow_{itag}_u_1000Hz.npy"))
        n0 = int(round(float(ts) * FS))
        runs.append(dict(leg=leg, z=l[:, 2], u=U[m][:, :, 0], lf=lf, uf=Uf[mf][:, :, 0],
                         uin=uin[n0:int(round(a.tend * FS))]))
        print(f"{leg}: incident {m.sum()} samples, fetch {mf.sum()}, inflow {len(runs[-1]['uin'])}")

    fig, axs = plt.subplots(2, 3, figsize=(17, 10.5))
    for ax, zr in zip(axs[0], ZREF):
        for r, c in zip(runs, COL):
            j = int(np.argmin(abs(r["z"] - zr)))
            R = np.corrcoef(r["u"].T)[j]
            ki = int(np.argmin(abs(zin - zr)))
            Ri = np.corrcoef(r["uin"].T)[ki]
            ax.plot(Ri, zin, ":", color=c, lw=1.6, marker="^", ms=3, label=f"{r['leg']}  imposed inflow x = 0")
            ax.plot(R, r["z"], "-", color=c, lw=2, marker="o", ms=4, label=f"{r['leg']}  LES x = 1 m")
        ax.axhline(zr, color="0.6", lw=0.8, ls="--")
        ax.axvline(0, color="0.6", lw=0.8)
        ax.set_xlim(-0.2, 1.02)
        ax.set_ylim(0, 0.47)
        ax.set_xlabel(r"$\rho_{uu}(z_{ref}, z)$, zero lag")
        ax.set_title(f"z_ref = {zr * 1e3:.0f} mm")
        ax.grid(alpha=0.25)
    axs[0, 0].set_ylabel("z [m]")
    axs[0, 0].legend(fontsize=9, frameon=False, loc="upper right")

    for ax, (z1, z2) in zip(axs[1], PAIRS):
        for r, c in zip(runs, COL):
            j1, j2 = [int(np.argmin(abs(r["z"] - zz))) for zz in (z1, z2)]
            f, g = rcoh(r["u"][:, j1], r["u"][:, j2])
            ax.semilogx(f, g, "-", color=c, lw=1.3, label=f"{r['leg']}  LES x = 1 m")
            k1, k2 = [int(np.argmin(abs(zin - zz))) for zz in (z1, z2)]
            f, g = rcoh(r["uin"][:, k1], r["uin"][:, k2])
            ax.semilogx(f, g, ":", color=c, lw=1.3, label=f"{r['leg']}  imposed inflow")
        ff = np.logspace(-1, np.log10(500), 200)
        ax.semilogx(ff, np.exp(-10 * ff * (z2 - z1) / 10.8), "k--", lw=1.4, label="exp(-10 f dz / 10.8), imposed in it4")
        ax.axhline(np.sqrt(1.0 / 18), color="0.6", lw=0.8, ls=":")
        ax.set_xlim(0.9, 500)
        ax.set_ylim(0, 1.02)
        ax.set_xlabel("f [Hz]")
        ax.set_title(f"{z1 * 1e3:.0f} and {z2 * 1e3:.0f} mm (dz = {(z2 - z1) * 1e3:.0f} mm)")
        ax.grid(True, which="both", alpha=0.2)
    axs[1, 0].set_ylabel(r"root-coherence $\sqrt{\gamma^2}$")
    axs[1, 0].legend(fontsize=8.5, frameon=False, loc="upper right")
    fig.suptitle("Vertical cross-correlation of u: " + ", ".join(r["leg"] for r in runs) +
                 "   (row 2: grey dotted = bias level of the estimator, about 18 Welch segments)", fontsize=12)
    fig.tight_layout()
    fig.savefig(a.out, dpi=120)
    print("written", a.out)

    print("\nrho(z1, z2) zero lag along the fetch (x = 0 is the imposed inflow)")
    xs = [0.05, 0.25, 0.5, 1.0, 1.5, 2.1, 3.0]
    for z1, z2 in [(0.02, 0.05), (0.02, 0.1), (0.1, 0.3), (0.02, 0.3)]:
        for r in runs:
            out = [np.corrcoef(r["uin"][:, int(np.argmin(abs(zin - z1)))], r["uin"][:, int(np.argmin(abs(zin - z2)))])[0, 1]]
            for x in xs:
                if x == 1.0:
                    j1, j2 = [int(np.argmin(abs(r["z"] - zz))) for zz in (z1, z2)]
                    out.append(np.corrcoef(r["u"][:, j1], r["u"][:, j2])[0, 1])
                    continue
                ii = [np.where((abs(r["lf"][:, 0] - x) < 1e-6) & (abs(r["lf"][:, 1]) < 1e-6) & (abs(r["lf"][:, 2] - zz) < 1e-6))[0] for zz in (z1, z2)]
                out.append(np.corrcoef(r["uf"][:, ii[0][0]], r["uf"][:, ii[1][0]])[0, 1] if all(len(i) for i in ii) else np.nan)
            print(f"  {z1 * 1e3:3.0f}-{z2 * 1e3:3.0f} mm  {r['leg']:4s}  x = 0: {out[0]:.2f}   " +
                  "  ".join(f"{x:g}: {v:.2f}" for x, v in zip(xs, out[1:])))


if __name__ == "__main__":
    main()
