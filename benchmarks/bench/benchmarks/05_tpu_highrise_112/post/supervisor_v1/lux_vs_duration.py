#!/usr/bin/env python3
"""
lux_vs_duration.py

Compute integral length scale Lux (first zero crossing method) for
different signal durations to study convergence.
"""
import os
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ============================================================================
PROBE_FILE = "/home/potsis/links/scratch/LES-DTB/postProcessingNewMeshEmpty/probesIncident/0/U"
LES_TRIM_START = 1.0
OUTPUT_FS = 200.0
SCALE = 400
H = 0.2

DURATIONS = [2, 4, 6, 8, 11]   # seconds of usable signal after trim

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"
# ============================================================================


def parse_probes_full(filepath, trim_start, output_fs):
    """Parse probe file, trim, downsample, return heights, times, ux arrays."""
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

    mask = times >= trim_start
    times = times[mask]
    data = data[mask]

    native_dt = np.median(np.diff(times))
    native_fs = 1.0 / native_dt

    ux_all = [data[:, 1 + 3*i] for i in range(n_probes)]

    skip = max(1, int(round(native_fs / output_fs)))
    times = times[::skip]
    ux_all = [u[::skip] for u in ux_all]
    dt = np.median(np.diff(times))

    print(f"  {n_probes} probes, {len(times)} samples after downsample "
          f"({times[0]:.3f} - {times[-1]:.3f} s), dt={dt:.6f} s ({1/dt:.0f} Hz)")

    return heights, times, dt, ux_all


def compute_lux_first_crossing(ux_segment, dt):
    """Lux via first zero crossing of autocorrelation."""
    u_mean = np.mean(ux_segment)
    u_prime = ux_segment - u_mean
    n = len(u_prime)
    if n < 10:
        return 0.0, u_mean

    max_lag = n // 2
    autocorr = np.zeros(max_lag)
    for k in range(max_lag):
        autocorr[k] = np.mean(u_prime[:n-k] * u_prime[k:n])
    autocorr /= autocorr[0]

    zero_idx = max_lag - 1
    for i in range(1, max_lag):
        if autocorr[i] <= 0:
            zero_idx = i
            break

    T_int = np.trapezoid(autocorr[:zero_idx+1], dx=dt)
    Lux = u_mean * T_int
    return Lux, u_mean


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Parsing probes ...")
    heights, times, dt, ux_all = parse_probes_full(PROBE_FILE, LES_TRIM_START, OUTPUT_FS)

    t0 = times[0]
    max_avail = times[-1] - t0
    print(f"  Available signal: {max_avail:.1f} s\n")

    n_h = len(heights)
    n_d = len(DURATIONS)

    lux_table = np.zeros((n_h, n_d))

    for j, dur in enumerate(DURATIONS):
        t_end = t0 + dur
        mask = times <= t_end
        n_samples = np.sum(mask)
        print(f"Duration {dur:2d} s  ({n_samples} samples)")
        for i in range(n_h):
            seg = ux_all[i][mask]
            lux, _ = compute_lux_first_crossing(seg, dt)
            lux_fs = lux * SCALE
            lux_table[i, j] = lux_fs

    # Print table
    print("\n" + "=" * 80)
    print(f"{'z/H':>6s}", end="")
    for dur in DURATIONS:
        print(f"  {dur:>6d}s", end="")
    print()
    print("-" * 80)
    for i in range(n_h):
        z_over_H = heights[i] / H
        print(f"{z_over_H:6.2f}", end="")
        for j in range(n_d):
            print(f"  {lux_table[i, j]:7.1f}", end="")
        print()
    print("=" * 80)

    # Plot: Lux profile for each duration
    fig, ax = plt.subplots(figsize=(8, 10))
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, n_d))
    for j, dur in enumerate(DURATIONS):
        z_over_H = heights / H
        ax.plot(lux_table[:, j], z_over_H, 's-', color=colors[j],
                ms=5, lw=1.5, label=f'{dur} s')

    ax.set_ylabel("z / H [-]")
    ax.set_xlabel("L$_{ux}$ [m] (full scale, 1:400)")
    ax.set_title("Integral Length Scale vs Signal Duration (first zero crossing)")
    ax.legend(title="Duration")
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, 2.0)
    fig.tight_layout()

    out_path = os.path.join(OUT_DIR, "lux_vs_duration.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\nSaved: {out_path}")


if __name__ == "__main__":
    main()
