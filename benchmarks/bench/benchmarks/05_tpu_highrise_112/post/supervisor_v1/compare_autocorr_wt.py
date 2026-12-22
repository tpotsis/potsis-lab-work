#!/usr/bin/env python3
"""
compare_autocorr_wt.py

Compare autocorrelation function, Iu, and Lux between LES-DT and
Concordia Wind Tunnel data at z = 0.02 m (z/H = 0.1).
Both signals at 1000 Hz, truncated to the same duration.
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
LES_PROBE_FILE = "/home/potsis/links/scratch/LES-DTB/postProcessingNewMeshEmpty/probesIncident/0/U"
LES_TRIM_START = 1.0

WT_DIR = "/home/potsis/links/projects/def-statho/potsis/Urban_PO"
WT_FS = 1000.0  # Hz

TARGET_Z = 0.020  # m
H = 0.2           # m
SCALE = 400
MAX_LAG_SEC = 0.1  # s - max lag to plot

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"
# ============================================================================


def parse_les_single(filepath, trim_start, target_z):
    """Parse LES probe file, return Ux time series at probe closest to target_z."""
    heights = []
    with open(filepath) as f:
        for line in f:
            m = re.match(r'# Probe \d+ \(([\d.e+-]+) ([\d.e+-]+) ([\d.e+-]+)\)', line)
            if m:
                heights.append(float(m.group(3)))
            if line.startswith('#') and 'Time' in line:
                break

    n_probes = len(heights)
    heights = np.array(heights)
    probe_idx = np.argmin(np.abs(heights - target_z))
    actual_z = heights[probe_idx]
    print(f"  LES: target z={target_z}, using probe {probe_idx} at z={actual_z:.3f} m")

    header_lines = n_probes + 2
    all_lines = []
    with open(filepath) as f:
        for _ in range(header_lines):
            next(f)
        for line in f:
            nums = re.findall(r'[\d.e+-]+', line)
            if len(nums) >= 1 + 3 * n_probes:
                all_lines.append([float(nums[0]), float(nums[1 + 3*probe_idx])])

    data = np.array(all_lines)
    times = data[:, 0]
    ux = data[:, 1]

    mask = times >= trim_start
    times = times[mask]
    ux = ux[mask]

    dt = np.median(np.diff(times))
    fs = 1.0 / dt
    print(f"  LES: {len(times)} samples ({times[0]:.3f}-{times[-1]:.3f} s), "
          f"dt={dt:.6f} s ({fs:.0f} Hz)")

    return ux, dt, fs, actual_z


def parse_wt(wt_dir, height_mm, duration_sec, fs):
    """Parse wind tunnel file, return Ux truncated to duration_sec."""
    filepath = os.path.join(wt_dir, f"{height_mm}.txt")
    data = np.loadtxt(filepath)
    ux = data[:, 0]

    n_use = int(duration_sec * fs)
    ux = ux[:n_use]
    dt = 1.0 / fs
    print(f"  WT:  z={height_mm} mm, using {len(ux)} samples ({len(ux)/fs:.1f} s), "
          f"dt={dt:.6f} s ({fs:.0f} Hz)")

    return ux, dt


def compute_autocorr(ux, max_lag_samples):
    """Compute normalized autocorrelation using direct method."""
    u_prime = ux - np.mean(ux)
    n = len(u_prime)
    max_lag = min(n // 2, max_lag_samples)

    autocorr = np.zeros(max_lag)
    for k in range(max_lag):
        autocorr[k] = np.mean(u_prime[:n-k] * u_prime[k:n])
    autocorr /= autocorr[0]

    return autocorr


def compute_lux(ux, dt, max_tau=0.1):
    """Compute Lux using |R(tau)| integrated from 0 to max_tau."""
    u_mean = np.mean(ux)
    u_prime = ux - u_mean
    n = len(u_prime)

    max_lag_samples = min(n // 2, int(round(max_tau / dt)) + 1)
    autocorr = np.zeros(max_lag_samples)
    for k in range(max_lag_samples):
        autocorr[k] = np.mean(u_prime[:n-k] * u_prime[k:n])
    autocorr /= autocorr[0]

    T_int = np.trapezoid(np.abs(autocorr), dx=dt)
    Lux = u_mean * T_int
    return Lux


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # --- Parse LES data ---
    print("Parsing data ...")
    les_ux, les_dt, les_fs, les_z = parse_les_single(
        LES_PROBE_FILE, LES_TRIM_START, TARGET_Z)

    les_duration = len(les_ux) * les_dt
    print(f"  LES duration: {les_duration:.1f} s")

    # --- Parse WT data (same duration) ---
    wt_height_mm = int(TARGET_Z * 1000)
    wt_ux, wt_dt = parse_wt(WT_DIR, wt_height_mm, les_duration, WT_FS)

    # --- Compute autocorrelations ---
    max_lag_samples_les = int(round(MAX_LAG_SEC / les_dt)) + 1
    max_lag_samples_wt = int(round(MAX_LAG_SEC / wt_dt)) + 1

    print("\nComputing autocorrelations ...")
    autocorr_les = compute_autocorr(les_ux, max_lag_samples_les)
    autocorr_wt = compute_autocorr(wt_ux, max_lag_samples_wt)

    lags_les = np.arange(len(autocorr_les)) * les_dt
    lags_wt = np.arange(len(autocorr_wt)) * wt_dt

    # --- Statistics ---
    les_umean = np.mean(les_ux)
    les_iu = np.std(les_ux) / les_umean * 100.0
    les_lux = compute_lux(les_ux, les_dt, MAX_LAG_SEC)
    les_lux_fs = les_lux * SCALE

    wt_umean = np.mean(wt_ux)
    wt_iu = np.std(wt_ux) / wt_umean * 100.0
    wt_lux = compute_lux(wt_ux, wt_dt, MAX_LAG_SEC)
    wt_lux_fs = wt_lux * SCALE

    print(f"\n  LES-DT:  Umean={les_umean:.2f} m/s, Iu={les_iu:.1f}%, "
          f"Lux={les_lux*100:.2f} cm ({les_lux_fs:.0f} m full scale)")
    print(f"  ConcWT:  Umean={wt_umean:.2f} m/s, Iu={wt_iu:.1f}%, "
          f"Lux={wt_lux*100:.2f} cm ({wt_lux_fs:.0f} m full scale)")

    # --- Plot autocorrelation ---
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(lags_les, autocorr_les, 'r-', lw=1.5,
            label=f'LES-DT — L$_{{ux}}$ = {les_lux_fs:.0f} m, I$_u$ = {les_iu:.1f}%')
    ax.plot(lags_wt, autocorr_wt, 'b-', lw=1.5,
            label=f'Concordia WT — L$_{{ux}}$ = {wt_lux_fs:.0f} m, I$_u$ = {wt_iu:.1f}%')

    ax.axhline(0, color='k', lw=0.5)
    ax.set_xlabel("Lag τ [s]")
    ax.set_ylabel("R(τ) [-]")
    ax.set_title(f"Autocorrelation at z = {TARGET_Z*1000:.0f} mm (z/H = {TARGET_Z/H:.1f})")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, MAX_LAG_SEC)
    ax.set_ylim(-0.3, 1.05)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "autocorrelation_les_vs_wt.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")


if __name__ == "__main__":
    main()
