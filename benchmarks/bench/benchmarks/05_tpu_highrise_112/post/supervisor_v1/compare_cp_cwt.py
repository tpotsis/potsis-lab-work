#!/usr/bin/env python3
"""
compare_cp_cwt.py

Compare per-tap Cp statistics and integrated forces between
Concordia Wind Tunnel (CWT) at 90° and LES-DT at 0° for the 1:1:2 building.
Square building symmetry: 90° CWT ≡ 0° by face relabelling.

CWT 90° face roles → LES 0° face mapping:
  Side 1    (CWT cols 15-30) → Windward  (LES probes  0-15)
  Side 2    (CWT cols 47-62) → Right     (LES probes 16-31)
  Leeward   (CWT cols 31-46) → Leeward   (LES probes 32-47)
  Windward  (CWT cols  0-14) → Left      (LES probes 48-63)
"""
import os
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import welch

# ============================================================================
# HARD-CODED INPUTS
# ============================================================================
CWT_FILE = "/home/potsis/links/projects/def-statho/shared/CWT/112/CWT_112_90_0.txt"
LES_FILE = "/home/potsis/links/scratch/TPU112/cp_cwt_timeseries.txt"

CWT_NATIVE_FS = 300.0    # Hz
LES_NATIVE_FS = 300.0    # Hz (re-extracted at 300 Hz)

LES_TRIM_START = 1.0     # s - skip transient
CWT_START = 0.0          # s
DURATION = 9.0           # s - same duration for both

CWT_LABEL = "Concordia WT (90°)"
LES_LABEL = "LES-DT (0°)"

# Building geometry (LES model scale)
B = 0.1     # breadth (y)
D = 0.1     # depth (x, along-wind)
H = 0.2     # height

# EVA-I Gumbel parameters (same as TPU comparison)
N_SEGMENTS = 10
FRACTILE = 0.78

# CWT tap layout: 4 faces, 4 heights, 3-4 columns per row
TAP_Z = np.array([0.19067, 0.13733, 0.084, 0.03067])
N_ROWS = 4
N_COLS = 4

# Face column definitions using AERODYNAMIC ROLES at 90° wind direction.
# Keys match the force function: Fx = Windward - Leeward, Fy = Side1 - Side2.
# Values are CWT file column indices (0-based) grouped by height row
# (z=143, z=103, z=63, z=23 — top to bottom).
CWT_FACE_COLS = {
    "Windward": [[15, 16, 17, 18],   # CWT Side 1 (windward at 90°)
                 [19, 20, 21, 22],
                 [23, 24, 25, 26],
                 [27, 28, 29, 30]],
    "Side 1":   [[47, 48, 49, 50],   # CWT Side 2 (right at 90°)
                 [51, 52, 53, 54],
                 [55, 56, 57, 58],
                 [59, 60, 61, 62]],
    "Leeward":  [[31, 32, 33, 34],   # CWT Leeward (leeward at 90°)
                 [35, 36, 37, 38],
                 [39, 40, 41, 42],
                 [43, 44, 45, 46]],
    "Side 2":   [[0, 1, 2],          # CWT Windward (left at 90°, 3 taps at z=143)
                 [3, 4, 5, 6],
                 [7, 8, 9, 10],
                 [11, 12, 13, 14]],
}

# Mapping: CWT file column index → LES probe index (90° → 0° equivalence)
# Determined from adjacency analysis and verified with contour plots.
CWT_TO_LES = [
    # CWT Windward (cols 0-14) → LES Left (Face 4), x reversed
    60, 56, 52,        # taps 1,2,3 (z=143, 3 taps — tap4 missing)
    61, 57, 53, 49,    # taps 5-8 (z=103)
    62, 58, 54, 50,    # taps 9-12 (z=63)
    63, 59, 55, 51,    # taps 13-16 (z=23)
    # CWT Side 1 (cols 15-30) → LES Windward (Face 1), x same
    0, 4, 8, 12,       # taps 29-32 (z=143)
    1, 5, 9, 13,       # taps 33-36 (z=103)
    2, 6, 10, 14,      # taps 37-40 (z=63)
    3, 7, 11, 15,      # taps 41-44 (z=23)
    # CWT Leeward (cols 31-46) → LES Leeward (Face 3), x reversed
    32, 36, 40, 44,    # taps 65-68 (z=143)
    33, 37, 41, 45,    # taps 69-72 (z=103)
    34, 38, 42, 46,    # taps 73-76 (z=63)
    35, 39, 43, 47,    # taps 81-84 (z=23)
    # CWT Side 2 (cols 47-62) → LES Right (Face 2), x reversed
    16, 20, 24, 28,    # taps 93-96 (z=143)
    17, 21, 25, 29,    # taps 97-100 (z=103)
    18, 22, 26, 30,    # taps 101-104 (z=63)
    19, 23, 27, 31,    # taps 105-108 (z=23)
]

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison_cwt"
# ============================================================================


def load_cwt(filepath, start, duration):
    """Load CWT wind tunnel Cp data."""
    data = np.loadtxt(filepath, comments='#')
    times = data[:, 0]
    cp = data[:, 1:]

    mask = (times >= start) & (times <= start + duration)
    times = times[mask]
    cp = cp[mask]

    dt = np.median(np.diff(times))
    fs = 1.0 / dt
    print(f"  CWT: {cp.shape[1]} taps, {len(times)} samples "
          f"({times[0]:.3f}-{times[-1]:.3f} s), fs={fs:.0f} Hz")
    return times, cp, fs


def load_les(filepath, trim_start, duration):
    """Load LES Cp data (already at 300 Hz)."""
    data = np.loadtxt(filepath, comments='#')
    times = data[:, 0]
    cp = data[:, 1:]

    mask = (times >= trim_start) & (times <= trim_start + duration)
    times = times[mask]
    cp = cp[mask]

    dt = np.median(np.diff(times))
    fs = 1.0 / dt
    print(f"  LES: {cp.shape[1]} probes, {len(times)} samples "
          f"({times[0]:.3f}-{times[-1]:.3f} s), fs={fs:.0f} Hz")
    return times, cp, fs


def reorder_les_to_cwt(cp_les):
    """Reorder LES probes to match CWT tap order."""
    return cp_les[:, CWT_TO_LES]


# ============================================================================
# Statistics (same as TPU comparison)
# ============================================================================
def moments_1to4(x):
    mu = x.mean()
    xc = x - mu
    var = xc.var()
    if var < 1e-30:
        return mu, 0.0, 0.0, 0.0
    s = math.sqrt(var)
    sk = (xc**3).mean() / s**3
    ku = (xc**4).mean() / s**4 - 3.0
    return mu, s, sk, ku


def eva_peak_governing(cp_series, n_seg, fractile):
    """EVA-I Gumbel: returns governing peak (max absolute of pos/neg)."""
    n = len(cp_series)
    if n < n_seg:
        return np.nan
    chunk = n // n_seg
    maxi = np.array([cp_series[j*chunk:(j+1)*chunk].max() for j in range(n_seg)])
    mini = np.array([cp_series[j*chunk:(j+1)*chunk].min() for j in range(n_seg)])

    k = np.arange(1, n_seg + 1, dtype=np.float64)
    pgum = -np.log(-np.log(k / (n_seg + 1.0)))

    a_max, b_max = np.polyfit(np.sort(maxi)[::-1], pgum, 1)
    a_min, b_min = np.polyfit(np.sort(mini)[::-1], pgum, 1)

    pm = -b_max / a_max - np.log(-np.log(fractile)) / a_max
    pn = -b_min / a_min - np.log(-np.log(fractile)) / a_min
    return pm if abs(pm) > abs(pn) else pn


def compute_tap_stats(cp):
    """Compute [mean, std, skew, kurt, peak] for each tap."""
    n_taps = cp.shape[1]
    stats = np.zeros((n_taps, 5))
    for j in range(n_taps):
        mu, s, sk, ku = moments_1to4(cp[:, j])
        peak = eva_peak_governing(cp[:, j], N_SEGMENTS, FRACTILE)
        stats[j] = [mu, s, sk, ku, peak]
    return stats


# ============================================================================
# Plotting
# ============================================================================
def plot_tap_statistics(cwt_stats, les_stats, out_dir):
    """Scatter plots matching the TPU tap_statistics.png format."""
    labels = ["Mean Cp", "Std Cp", "Skewness", "Kurtosis", "Peak Cp (EVA)"]
    fig, axes = plt.subplots(1, 5, figsize=(22, 4.2))

    for i, (ax, lbl) in enumerate(zip(axes, labels)):
        x = cwt_stats[:, i]
        y = les_stats[:, i]
        ax.scatter(x, y, s=20, alpha=0.6, edgecolors='none', c='k')
        m = np.isfinite(x) & np.isfinite(y)
        if np.any(m):
            lo = min(x[m].min(), y[m].min())
            hi = max(x[m].max(), y[m].max())
            pad = 0.05 * (hi - lo) if hi > lo else 0.5
            ax.plot([lo-pad, hi+pad], [lo-pad, hi+pad], 'k--', lw=1, alpha=0.5)
            ax.set_xlim(lo-pad, hi+pad)
            ax.set_ylim(lo-pad, hi+pad)
            a, b = np.polyfit(x[m], y[m], 1)
            yh = a * x[m] + b
            ss_res = np.sum((y[m] - yh)**2)
            ss_tot = np.sum((y[m] - y[m].mean())**2) + 1e-12
            r2 = 1 - ss_res / ss_tot
            ax.text(0.05, 0.95, f"R\u00b2={r2:.3f}", transform=ax.transAxes, va='top', fontsize=9)
        ax.set_xlabel(f"{CWT_LABEL} (WT)")
        ax.set_ylabel(LES_LABEL)
        ax.set_title(lbl)
        ax.set_aspect('equal', adjustable='box')
        ax.grid(True, alpha=0.3)

    fig.tight_layout()
    out_path = os.path.join(out_dir, "cwt_tap_statistics.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {out_path}")


def compute_forces_per_height(cp, face_cols, trib_w, trib_h):
    """Compute Fx, Fy per height level using Cp (no q scaling)."""
    n_rows = len(TAP_Z)
    fx = np.zeros((cp.shape[0], n_rows))
    fy = np.zeros((cp.shape[0], n_rows))

    for row in range(n_rows):
        for col_idx in face_cols["Windward"][row]:
            fx[:, row] += cp[:, col_idx] * trib_w * trib_h
        for col_idx in face_cols["Leeward"][row]:
            fx[:, row] -= cp[:, col_idx] * trib_w * trib_h
        for col_idx in face_cols["Side 1"][row]:
            fy[:, row] += cp[:, col_idx] * trib_w * trib_h
        for col_idx in face_cols["Side 2"][row]:
            fy[:, row] -= cp[:, col_idx] * trib_w * trib_h

    return fx, fy


def plot_forces_per_height(cwt_fx, cwt_fy, les_fx, les_fy, cwt_fs, les_fs, out_dir):
    """Plot Fx and Fy time series per height."""
    fig, axes = plt.subplots(N_ROWS, 2, figsize=(14, 3 * N_ROWS), sharex=True)

    cwt_t = np.arange(cwt_fx.shape[0]) / cwt_fs
    les_t = np.arange(les_fx.shape[0]) / les_fs

    for row in range(N_ROWS):
        z = TAP_Z[row]
        z_H = z / H

        ax_fx = axes[row, 0]
        ax_fy = axes[row, 1]

        ax_fx.plot(cwt_t, cwt_fx[:, row], 'b-', lw=0.3, alpha=0.7, label=CWT_LABEL)
        ax_fx.plot(les_t, les_fx[:, row], 'r-', lw=0.3, alpha=0.7, label=LES_LABEL)
        ax_fx.set_ylabel(f"Cp·A [m²]\nz/H={z_H:.2f}")
        ax_fx.legend(fontsize=7, loc='upper right')
        ax_fx.grid(True, alpha=0.3)

        ax_fy.plot(cwt_t, cwt_fy[:, row], 'b-', lw=0.3, alpha=0.7, label=CWT_LABEL)
        ax_fy.plot(les_t, les_fy[:, row], 'r-', lw=0.3, alpha=0.7, label=LES_LABEL)
        ax_fy.set_ylabel(f"Cp·A [m²]\nz/H={z_H:.2f}")
        ax_fy.grid(True, alpha=0.3)

    axes[0, 0].set_title("Along-wind (Fx/q)")
    axes[0, 1].set_title("Cross-wind (Fy/q)")
    axes[-1, 0].set_xlabel("Time [s]")
    axes[-1, 1].set_xlabel("Time [s]")

    fig.tight_layout()
    out_path = os.path.join(out_dir, "cwt_forces_per_height.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {out_path}")


def plot_base_forces(cwt_fx, cwt_fy, les_fx, les_fy, cwt_fs, les_fs, out_dir):
    """Plot total base Fx, Fy time series and spectra."""
    cwt_fx_total = np.sum(cwt_fx, axis=1)
    cwt_fy_total = np.sum(cwt_fy, axis=1)
    les_fx_total = np.sum(les_fx, axis=1)
    les_fy_total = np.sum(les_fy, axis=1)

    cwt_t = np.arange(len(cwt_fx_total)) / cwt_fs
    les_t = np.arange(len(les_fx_total)) / les_fs

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 6), sharex=True)
    ax1.plot(cwt_t, cwt_fx_total, 'b-', lw=0.4, alpha=0.7, label=CWT_LABEL)
    ax1.plot(les_t, les_fx_total, 'r-', lw=0.4, alpha=0.7, label=LES_LABEL)
    ax1.set_ylabel("Base Fx/q [m²]")
    ax1.legend(fontsize=9)
    ax1.grid(True, alpha=0.3)

    ax2.plot(cwt_t, cwt_fy_total, 'b-', lw=0.4, alpha=0.7, label=CWT_LABEL)
    ax2.plot(les_t, les_fy_total, 'r-', lw=0.4, alpha=0.7, label=LES_LABEL)
    ax2.set_ylabel("Base Fy/q [m²]")
    ax2.set_xlabel("Time [s]")
    ax2.legend(fontsize=9)
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    out_path = os.path.join(out_dir, "cwt_base_timeseries.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {out_path}")

    nperseg = min(1024, len(cwt_fx_total) // 2, len(les_fx_total) // 2)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    f_cwt, psd_cwt = welch(cwt_fx_total, cwt_fs, nperseg=nperseg)
    f_les, psd_les = welch(les_fx_total, les_fs, nperseg=nperseg)
    ax1.loglog(f_cwt, f_cwt * psd_cwt, 'b-', lw=1.2, label=CWT_LABEL)
    ax1.loglog(f_les, f_les * psd_les, 'r-', lw=1.2, label=LES_LABEL)
    ax1.set_xlabel("Frequency [Hz]")
    ax1.set_ylabel("f · S$_{Fx}$(f)")
    ax1.set_title("Base Fx Spectrum")
    ax1.legend()
    ax1.grid(True, alpha=0.3, which='both')

    f_cwt, psd_cwt = welch(cwt_fy_total, cwt_fs, nperseg=nperseg)
    f_les, psd_les = welch(les_fy_total, les_fs, nperseg=nperseg)
    ax2.loglog(f_cwt, f_cwt * psd_cwt, 'b-', lw=1.2, label=CWT_LABEL)
    ax2.loglog(f_les, f_les * psd_les, 'r-', lw=1.2, label=LES_LABEL)
    ax2.set_xlabel("Frequency [Hz]")
    ax2.set_ylabel("f · S$_{Fy}$(f)")
    ax2.set_title("Base Fy Spectrum")
    ax2.legend()
    ax2.grid(True, alpha=0.3, which='both')

    fig.tight_layout()
    out_path = os.path.join(out_dir, "cwt_base_spectra.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {out_path}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Loading data ...")
    cwt_t, cp_cwt, cwt_fs = load_cwt(CWT_FILE, CWT_START, DURATION)
    les_t, cp_les_all, les_fs = load_les(LES_FILE, LES_TRIM_START, DURATION)

    cp_les = reorder_les_to_cwt(cp_les_all)
    print(f"  LES reordered: {cp_les.shape[1]} taps (matching CWT {cp_cwt.shape[1]})")

    print(f"\n  Common: CWT {cp_cwt.shape[0]} samples, LES {cp_les.shape[0]} samples")
    print(f"          CWT fs={cwt_fs:.0f} Hz, LES fs={les_fs:.0f} Hz")
    print(f"          Duration: {DURATION} s")

    print("\nComputing tap statistics (Mean, Std, Skew, Kurt, Peak-EVA) ...")
    cwt_stats = compute_tap_stats(cp_cwt)
    les_stats = compute_tap_stats(cp_les)

    print(f"\n  {'Tap':>4s}  {'CWT mean':>9s}  {'LES mean':>9s}  "
          f"{'CWT std':>8s}  {'LES std':>8s}  "
          f"{'CWT skew':>9s}  {'LES skew':>9s}  "
          f"{'CWT kurt':>9s}  {'LES kurt':>9s}  "
          f"{'CWT peak':>9s}  {'LES peak':>9s}")
    print(f"  {'-'*105}")
    for i in range(min(cp_cwt.shape[1], cp_les.shape[1])):
        print(f"  {i:4d}  {cwt_stats[i,0]:9.4f}  {les_stats[i,0]:9.4f}  "
              f"{cwt_stats[i,1]:8.4f}  {les_stats[i,1]:8.4f}  "
              f"{cwt_stats[i,2]:9.4f}  {les_stats[i,2]:9.4f}  "
              f"{cwt_stats[i,3]:9.4f}  {les_stats[i,3]:9.4f}  "
              f"{cwt_stats[i,4]:9.4f}  {les_stats[i,4]:9.4f}")

    plot_tap_statistics(cwt_stats, les_stats, OUT_DIR)

    print("\nComputing forces (Cp-based, no q scaling) ...")
    trib_w = B / N_COLS
    trib_h = H / N_ROWS

    cwt_fx, cwt_fy = compute_forces_per_height(
        cp_cwt, CWT_FACE_COLS, trib_w, trib_h)
    les_fx, les_fy = compute_forces_per_height(
        cp_les, CWT_FACE_COLS, trib_w, trib_h)

    plot_forces_per_height(cwt_fx, cwt_fy, les_fx, les_fy, cwt_fs, les_fs, OUT_DIR)
    plot_base_forces(cwt_fx, cwt_fy, les_fx, les_fy, cwt_fs, les_fs, OUT_DIR)

    print("\nDone.")


if __name__ == "__main__":
    main()
