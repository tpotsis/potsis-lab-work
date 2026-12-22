#!/usr/bin/env python3
"""
compare_lengthscale.py

Compute the integral length scale Lux from LES-DT probe time series
and compare with TPU Wind-2 (α=1/4) data.

Lux is computed from the autocorrelation of the u' fluctuation time series
using Taylor's hypothesis: Lux = Umean * T_int
where T_int = integral of the autocorrelation function from 0 to the first
zero crossing.
"""
import os
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ============================================================================
# HARD-CODED INPUTS
# ============================================================================

PROBE_FILE = "/home/potsis/links/scratch/LES-DTB/postProcessingNewMeshEmpty/probesIncident/0/U"
LES_TRIM_START = 1.0   # seconds to discard from start
OUTPUT_FS = 200.0       # Hz - downsample to this frequency
SCALE = 400             # geometric scale factor (1:400)

H = 0.2   # m - building height

# TPU Wind-2 (α = 1/4), S = 1/400
# z in cm, Lux in cm
TPU_Z_CM   = np.array([2.5,  5.0, 10.0])
TPU_IU_PCT = np.array([27.8, 24.9, 20.7])
TPU_LUX_CM = np.array([22.0, 34.0, 41.0])

TPU_Z_OVER_H   = TPU_Z_CM / 20.0       # H = 20 cm
TPU_LUX_OVER_H = TPU_LUX_CM / 20.0     # normalize by H

# Concordia Wind Tunnel data
WT_DIR = "/home/potsis/links/projects/def-statho/potsis/Urban_PO"
WT_FS = 1000.0   # Hz

# Output
OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"

# ============================================================================


def parse_probes(filepath, trim_start):
    """Parse OpenFOAM probes U file. Return heights, dt, and Ux time series."""
    heights = []
    header_lines = 0
    with open(filepath) as f:
        for line in f:
            header_lines += 1
            m = re.match(r'# Probe \d+ \(([\d.e+-]+) ([\d.e+-]+) ([\d.e+-]+)\)', line)
            if m:
                heights.append(float(m.group(3)))
            if line.startswith('#') and 'Time' in line:
                break

    n_probes = len(heights)
    heights = np.array(heights)

    print(f"  Reading {filepath} ...")
    print(f"  {n_probes} probes, skipping {header_lines} header lines")

    # Fast bulk read: extract all numbers, reshape
    all_lines = []
    with open(filepath) as f:
        for _ in range(header_lines):
            next(f)
        for line in f:
            nums = re.findall(r'[\d.e+-]+', line)
            if len(nums) >= 1 + 3 * n_probes:
                all_lines.append([float(x) for x in nums[:1 + 3 * n_probes]])

    data = np.array(all_lines)
    times = data[:, 0]

    # Trim start
    mask = times >= trim_start
    times = times[mask]
    data = data[mask]

    native_dt = np.median(np.diff(times))
    native_fs = 1.0 / native_dt

    # Extract Ux for each probe (columns: time, ux0, uy0, uz0, ux1, uy1, uz1, ...)
    ux_all = [data[:, 1 + 3*i] for i in range(n_probes)]

    # Downsample to OUTPUT_FS
    skip = max(1, int(round(native_fs / OUTPUT_FS)))
    times = times[::skip]
    ux_all = [u[::skip] for u in ux_all]
    dt = np.median(np.diff(times))

    print(f"  Parsed {data.shape[0]} timesteps, downsampled to {len(times)} "
          f"({times[0]:.3f} - {times[-1]:.3f} s), dt={dt:.6f} s ({1/dt:.0f} Hz)")
    print(f"  Heights: {heights[0]:.3f} - {heights[-1]:.3f} m")

    return heights, dt, ux_all


def compute_lux(ux_series, dt, u_mean):
    """
    Compute integral length scale Lux using autocorrelation + Taylor's hypothesis.
    Lux = Umean * integral(R(tau), tau=0..tau_0)
    where tau_0 is the first zero crossing of R(tau).
    Traditional direct autocorrelation (unbiased estimator).
    """
    u_prime = ux_series - u_mean
    n = len(u_prime)
    variance = np.var(u_prime)
    if variance < 1e-12:
        return 0.0

    # Direct autocorrelation: R(k) = 1/(N-k) * sum_{i=0}^{N-k-1} u'(i)*u'(i+k)
    max_lag = n // 2
    autocorr = np.zeros(max_lag)
    for k in range(max_lag):
        autocorr[k] = np.mean(u_prime[:n-k] * u_prime[k:n])
    autocorr = autocorr / autocorr[0]  # normalize so R(0) = 1

    # Integrate |R(tau)| from 0 to 0.1 s
    max_tau_idx = min(max_lag, int(round(0.1 / dt)) + 1)
    T_int = np.trapezoid(np.abs(autocorr[:max_tau_idx]), dx=dt)

    Lux = u_mean * T_int
    return Lux


def compute_wt_lux(wt_dir, wt_fs, duration_sec):
    """Compute Lux for all Concordia WT heights, truncated to duration_sec."""
    import glob
    files = glob.glob(os.path.join(wt_dir, "*.txt"))
    results = []
    for fpath in sorted(files):
        h_mm = int(os.path.basename(fpath).replace(".txt", ""))
        h_m = h_mm / 1000.0
        data = np.loadtxt(fpath)
        ux = data[:, 0]
        n_use = int(duration_sec * wt_fs)
        ux = ux[:n_use]
        dt = 1.0 / wt_fs

        u_mean = np.mean(ux)
        lux = compute_lux(ux, dt, u_mean)
        results.append((h_m, lux, u_mean))
        print(f"  WT z={h_mm:3d} mm (z/H={h_m/H:.2f}), Umean={u_mean:.2f} m/s, "
              f"Lux={lux:.4f} m = {lux/H:.2f} H")

    results.sort(key=lambda x: x[0])
    wt_z = np.array([r[0] for r in results])
    wt_lux = np.array([r[1] for r in results])
    return wt_z, wt_lux


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Parsing LES probes ...")
    heights, dt, ux_all = parse_probes(PROBE_FILE, LES_TRIM_START)

    les_duration = len(ux_all[0]) * dt
    print(f"  LES duration: {les_duration:.1f} s")

    print("\nComputing LES integral length scales ...")
    les_z = []
    les_lux = []
    les_umean = []
    for i, z in enumerate(heights):
        u_mean = np.mean(ux_all[i])
        lux = compute_lux(ux_all[i], dt, u_mean)
        les_z.append(z)
        les_lux.append(lux)
        les_umean.append(u_mean)
        print(f"  z={z:.3f} m (z/H={z/H:.2f}), Umean={u_mean:.2f} m/s, "
              f"Lux={lux:.4f} m = {lux/H:.2f} H")

    les_z = np.array(les_z)
    les_lux = np.array(les_lux)
    les_z_over_H = les_z / H

    print(f"\nComputing Concordia WT integral length scales "
          f"(truncated to {les_duration:.1f} s) ...")
    wt_z, wt_lux = compute_wt_lux(WT_DIR, WT_FS, les_duration)
    wt_z_over_H = wt_z / H

    # Filter to z/H <= 1.5
    les_mask = les_z_over_H <= 1.5
    wt_mask = wt_z_over_H <= 1.5

    # Reference Lux values for normalization
    # LES-DT and Concordia WT: z = 0.02 m
    les_ref_idx = np.argmin(np.abs(les_z - 0.02))
    les_lux_ref = les_lux[les_ref_idx]
    wt_ref_idx = np.argmin(np.abs(wt_z - 0.02))
    wt_lux_ref = wt_lux[wt_ref_idx]
    # TPU: z = 2.5 cm = 0.025 m (lowest available point)
    tpu_lux_ref = TPU_LUX_CM[0] / 100.0  # 22 cm -> 0.22 m

    print(f"\n  Reference Lux for normalization:")
    print(f"    LES-DT at z=0.020 m:  Lux_ref = {les_lux_ref:.4f} m")
    print(f"    Conc WT at z=0.020 m: Lux_ref = {wt_lux_ref:.4f} m")
    print(f"    TPU at z=0.025 m:     Lux_ref = {tpu_lux_ref:.4f} m")

    les_lux_norm = les_lux / les_lux_ref
    wt_lux_norm = wt_lux / wt_lux_ref
    tpu_lux_norm = (TPU_LUX_CM / 100.0) / tpu_lux_ref

    # Plot
    fig, ax = plt.subplots(figsize=(5, 8))

    tpu_ref_fs = tpu_lux_ref * SCALE
    wt_ref_fs = wt_lux_ref * SCALE
    les_ref_fs = les_lux_ref * SCALE

    ax.plot(tpu_lux_norm, TPU_Z_OVER_H, 'ks', markersize=8,
            label=f'TPU (α=1/4), L$_{{ux,ref}}$ = {tpu_ref_fs:.0f} m')
    ax.plot(wt_lux_norm[wt_mask], wt_z_over_H[wt_mask], 'b-o', markersize=5,
            label=f'Concordia WT, L$_{{ux,ref}}$ = {wt_ref_fs:.0f} m')
    ax.plot(les_lux_norm[les_mask], les_z_over_H[les_mask], 'r-s', markersize=5,
            label=f'LES-DT, L$_{{ux,ref}}$ = {les_ref_fs:.0f} m')
    ax.set_xlabel("L$_{ux}$ / L$_{ux,ref}$ [-]")
    ax.set_ylabel("z / H [-]")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, 2.0)
    ax.set_xlim(0, None)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "lengthscale_comparison.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")


if __name__ == "__main__":
    main()
