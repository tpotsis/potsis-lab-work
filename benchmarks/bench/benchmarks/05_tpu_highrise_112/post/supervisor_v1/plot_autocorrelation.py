#!/usr/bin/env python3
"""
plot_autocorrelation.py

Plot the autocorrelation function of Ux at z = 0.2 m (z/H = 1)
for different output frequencies (20, 200, 1000 Hz) to show how
the first zero crossing changes.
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
LES_TRIM_START = 1.0
TARGET_Z = 0.025        # m - height to analyze
OUTPUT_FREQS = [20, 100, 1000]  # Hz
MAX_LAG_SEC = 0.1       # seconds - max lag to plot

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"
# ============================================================================


def parse_probes_single(filepath, trim_start, target_z):
    """Parse probe file and return time series for the probe closest to target_z."""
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
    print(f"  Target z={target_z}, using probe {probe_idx} at z={heights[probe_idx]:.3f} m")

    header_lines = n_probes + 2
    all_lines = []
    with open(filepath) as f:
        for _ in range(header_lines):
            next(f)
        for line in f:
            nums = re.findall(r'[\d.e+-]+', line)
            if len(nums) >= 1 + 3 * n_probes:
                all_lines.append([float(nums[0])] + [float(nums[1 + 3*probe_idx])])

    data = np.array(all_lines)
    times = data[:, 0]
    ux = data[:, 1]

    mask = times >= trim_start
    times = times[mask]
    ux = ux[mask]

    print(f"  {len(times)} samples ({times[0]:.3f} - {times[-1]:.3f} s)")
    return times, ux


def compute_autocorr(ux, skip):
    """Compute normalized autocorrelation using direct method after downsampling."""
    ux_ds = ux[::skip]
    u_prime = ux_ds - np.mean(ux_ds)
    n = len(u_prime)
    max_lag = n // 2

    autocorr = np.zeros(max_lag)
    for k in range(max_lag):
        autocorr[k] = np.mean(u_prime[:n-k] * u_prime[k:n])
    autocorr = autocorr / autocorr[0]

    return autocorr


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Parsing probes ...")
    times, ux = parse_probes_single(PROBE_FILE, LES_TRIM_START, TARGET_Z)
    native_dt = np.median(np.diff(times))
    native_fs = 1.0 / native_dt
    print(f"  Native dt={native_dt:.6f} s ({native_fs:.0f} Hz)")

    fig, ax = plt.subplots(figsize=(10, 5))

    freq = OUTPUT_FREQS[0]
    skip = max(1, int(round(native_fs / freq)))
    actual_fs = native_fs / skip
    dt = 1.0 / actual_fs

    colors = ['b', 'r', 'g']

    for freq, color in zip(OUTPUT_FREQS, colors):
        skip = max(1, int(round(native_fs / freq)))
        actual_fs = native_fs / skip
        dt = 1.0 / actual_fs
        ux_ds = ux[::skip]
        n = len(ux_ds)

        print(f"\n  {freq} Hz (skip={skip}, actual={actual_fs:.0f} Hz, N={n})")

        autocorr = compute_autocorr(ux, skip)
        lags_sec = np.arange(len(autocorr)) * dt

        u_mean = np.mean(ux_ds)
        u_std = np.std(ux_ds)
        iu = u_std / u_mean * 100.0

        # Integrate |R(tau)| from 0 to MAX_LAG_SEC
        max_idx = min(len(autocorr), int(round(MAX_LAG_SEC / dt)) + 1)
        T_int = np.trapezoid(np.abs(autocorr[:max_idx]), dx=dt)
        Lux = u_mean * T_int
        Lux_fs = Lux * 400

        # First zero crossing for the vertical line
        zero_idx = len(autocorr) - 1
        for i in range(1, len(autocorr)):
            if autocorr[i] <= 0:
                zero_idx = i
                break
        zero_lag = zero_idx * dt

        plot_mask = lags_sec <= MAX_LAG_SEC
        ax.plot(lags_sec[plot_mask], autocorr[plot_mask], f'{color}-', lw=1.5,
                label=f'{int(actual_fs)} Hz — L$_{{ux}}$ = {Lux_fs:.0f} m, I$_u$ = {iu:.1f}%')
        ax.axvline(zero_lag, color=color, ls='--', lw=0.8, alpha=0.6)

        print(f"    Zero crossing = {zero_lag:.4f} s, Lux = {Lux_fs:.0f} m full scale, Iu = {iu:.1f}%")

    ax.axhline(0, color='k', lw=0.5)
    ax.set_xlabel("Lag τ [s]")
    ax.set_ylabel("R(τ) [-]")
    ax.set_title(f"Autocorrelation of u' at z = {TARGET_Z} m (z/H = {TARGET_Z/0.2:.1f})")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, MAX_LAG_SEC)
    ax.set_ylim(-0.3, 1.05)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "autocorrelation_comparison.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")


if __name__ == "__main__":
    main()
