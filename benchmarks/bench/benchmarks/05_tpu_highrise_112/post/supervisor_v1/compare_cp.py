#!/usr/bin/env python3
"""
compare_cp.py

Compare per-tap statistics and integrated loads between TPU (experimental)
and LES for the 1:1:2 building (112), 0-degree wind direction.

Includes tap-order verification via contour plots of mean Cp on each face.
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
TPU_FILE = "/home/potsis/links/scratch/TPU112/TPU_Pressures_112_025_0.txt"
TPU2_FILE = "/home/potsis/links/scratch/TPU112/TPU_112_016_0.txt"
LES_FILE = "/home/potsis/links/scratch/TPU112/cp_timeseries_fast.txt"

TPU_NATIVE_FS = 1000.0   # Hz - TPU native sampling frequency
TPU2_NATIVE_FS = 1000.0  # Hz - TPU2 native sampling frequency
LES_NATIVE_FS = 500.0    # Hz - LES output frequency (from extract_cp_fast.py)

TPU_OUTPUT_FS = 500.0    # Hz - desired TPU output frequency (downsample)
TPU2_OUTPUT_FS = 500.0   # Hz - desired TPU2 output frequency (downsample)
LES_OUTPUT_FS = 500.0    # Hz - desired LES output frequency

# Time trimming
LES_TRIM_START = 1    # seconds to remove from LES start
TPU_START = 10.0         # seconds - start time for TPU data
TPU2_START = 10.0        # seconds - start time for TPU2 data
TPU_DURATION = 9.0      # seconds to use from TPU (after TPU_START)
TPU2_DURATION = 9.0     # seconds to use from TPU2 (after TPU2_START)
LES_DURATION = None      # None = use all remaining after trim

# Labels
TPU_LABEL = "TPU - Suburban"
TPU2_LABEL = "TPU - Open"
LES_LABEL = "LES"

# Building geometry (model scale, meters)
B = 0.1              # breadth (y-direction)
D = 0.1              # depth (x-direction, along-wind)
H = 0.2              # height

# Tap layout: 4 faces x 5 columns x 10 rows = 200 taps
N_ROWS = 10
N_COLS = 5
N_TAPS = 200
N_FACES = 4

# Vertical tap heights (bottom to top)
TAP_HEIGHTS = np.linspace(0.01, 0.19, N_ROWS)

# Horizontal tap positions within each face
TAP_H_POS = np.array([0.01, 0.03, 0.05, 0.07, 0.09])

# Tributary area per tap
TRIB_WIDTH = B / N_COLS
TRIB_HEIGHT = H / N_ROWS
TRIB_AREA = TRIB_WIDTH * TRIB_HEIGHT

# Building center (for torsion)
CX = 1.05
CY = 1.05

# EVA-I Gumbel parameters
N_SEGMENTS = 10
FRACTILE = 0.78

# Force computation options
FX_WINDWARD_ONLY = True  # If True, Fx uses only windward face; if False, windward + leeward
MZ_EXCLUDE_LEEWARD = True  # If True, Mz excludes leeward face contribution
SPECTRA_NORM_BY_TPU =  False  # If True, normalize both spectra by TPU variance; if False, each by its own
SPECTRA_ASPECT = 0.85         # Width:Height aspect ratio for each spectrum subplot
SPECTRA_YLIM = (1e-4, 10)  # (ymin, ymax) for all spectrum subplots
INCLUDE_TPU2 = True      # If True, include second TPU dataset in all plots
U_TPU = 10.96            # m/s - TPU wind tunnel reference velocity
U_TPU2 = 10.96           # m/s - TPU2 wind tunnel reference velocity
U_LES = 14.6            # m/s - LES reference velocity

# Output
OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"

# Face names
FACE_NAMES = ["Face 1 (Windward)", "Face 2 (Right)",
              "Face 3 (Leeward)", "Face 4 (Left)"]
# ============================================================================


def build_tpu_to_les_mapping():
    """
    Build index mapping to reorder TPU data (200 columns) into LES probe order.

    TPU order: row-major, top-to-bottom, across all 4 faces per row.
      TPU_0idx = row * 20 + face * 5 + col
      where row=0 is top (z=0.19), row=9 is bottom (z=0.01)

    LES order: face-by-face, column-by-column, z ascending within each column.
      LES_0idx = face * 50 + col * 10 + z_idx
      where z_idx=0 is bottom (z=0.01), z_idx=9 is top (z=0.19)

    Returns: array of length 200 where mapping[les_idx] = tpu_idx
    """
    mapping = np.zeros(N_TAPS, dtype=int)
    for les_idx in range(N_TAPS):
        face = les_idx // 50
        col = (les_idx % 50) // 10
        z_idx = les_idx % 10
        row = 9 - z_idx  # row 0 = top, row 9 = bottom
        tpu_idx = row * 20 + face * 5 + col
        mapping[les_idx] = tpu_idx
    return mapping


def load_tpu(path, native_fs, output_fs, start_time, duration):
    """Load TPU data, downsample, trim start and duration."""
    arr = np.loadtxt(path, skiprows=1)
    cp = arr[:, 1:]  # skip time column (already in Cp)

    # Downsample
    if output_fs < native_fs:
        skip = int(round(native_fs / output_fs))
        cp = cp[::skip]
        fs = native_fs / skip
    else:
        fs = native_fs

    # Trim start
    if start_time is not None and start_time > 0:
        n_skip = int(round(start_time * fs))
        cp = cp[n_skip:]
        print(f"  TPU: skipped first {start_time} s ({n_skip} samples)")

    # Trim duration
    if duration is not None:
        n_use = min(int(round(duration * fs)), cp.shape[0])
        cp = cp[:n_use]

    print(f"  TPU: {cp.shape[0]} samples x {cp.shape[1]} taps, "
          f"fs={fs:.0f} Hz, duration={cp.shape[0]/fs:.2f} s")
    return cp, fs


def load_les(path, native_fs, output_fs, trim_start, duration):
    """Load LES Cp data, trim start, and optionally limit duration."""
    arr = np.loadtxt(path, comments='#')
    cp = arr[:, 1:]  # skip time column
    fs = native_fs

    # Trim start
    if trim_start is not None and trim_start > 0:
        n_skip = int(round(trim_start * fs))
        cp = cp[n_skip:]
        print(f"  LES: trimmed first {trim_start} s ({n_skip} samples)")

    # Limit duration
    if duration is not None:
        n_use = min(int(round(duration * fs)), cp.shape[0])
        cp = cp[:n_use]

    print(f"  LES: {cp.shape[0]} samples x {cp.shape[1]} taps, "
          f"fs={fs:.0f} Hz, duration={cp.shape[0]/fs:.2f} s")
    return cp, fs


# ============================================================================
# Per-tap statistics
# ============================================================================
def moments_1to4(x):
    mu = x.mean()
    xc = x - mu
    var = (xc**2).mean()
    if var <= 0:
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
# Contour verification plots
# ============================================================================
def plot_face_contours(mean_cp, title, out_path, tap_order_label):
    """
    Plot mean Cp contours on 4 faces (each as a separate subplot).
    Data is assumed in LES order: face-by-face, col-by-col, z ascending.
    """
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    fig.suptitle(f"{title} [{tap_order_label}]", fontsize=13, fontweight='bold')

    for f in range(N_FACES):
        ax = axes[f]
        face_data = np.zeros((N_ROWS, N_COLS))
        for c in range(N_COLS):
            for z in range(N_ROWS):
                idx = f * 50 + c * 10 + z
                face_data[z, c] = mean_cp[idx]

        # face_data[z,c]: z=0 is bottom, z=9 is top
        im = ax.imshow(face_data, origin='lower', aspect='auto',
                       extent=[0, B*1000, 0, H*1000],
                       cmap='RdBu_r',
                       vmin=mean_cp.min(), vmax=mean_cp.max())
        ax.set_title(FACE_NAMES[f], fontsize=10)
        ax.set_xlabel("Along-face [mm]")
        if f == 0:
            ax.set_ylabel("Height [mm]")
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {os.path.basename(out_path)}")


def plot_face_contours_tpu_native(mean_cp_tpu_order, title, out_path):
    """
    Plot mean Cp contours for TPU data in its NATIVE order.
    TPU order: row-major across all faces, top to bottom.
    TPU_0idx = row * 20 + face * 5 + col
    """
    fig, axes = plt.subplots(1, 4, figsize=(16, 5))
    fig.suptitle(f"{title} [TPU native order]", fontsize=13, fontweight='bold')

    for f in range(N_FACES):
        ax = axes[f]
        face_data = np.zeros((N_ROWS, N_COLS))
        for row in range(N_ROWS):
            for col in range(N_COLS):
                tpu_idx = row * 20 + f * 5 + col
                z_idx = 9 - row  # row 0 = top = z_idx 9
                face_data[z_idx, col] = mean_cp_tpu_order[tpu_idx]

        im = ax.imshow(face_data, origin='lower', aspect='auto',
                       extent=[0, B*1000, 0, H*1000],
                       cmap='RdBu_r',
                       vmin=mean_cp_tpu_order.min(), vmax=mean_cp_tpu_order.max())
        ax.set_title(FACE_NAMES[f], fontsize=10)
        ax.set_xlabel("Along-face [mm]")
        if f == 0:
            ax.set_ylabel("Height [mm]")
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {os.path.basename(out_path)}")


# ============================================================================
# Integrated loads
# ============================================================================
def compute_forces_per_height(cp):
    """
    Compute Fx, Fy, Mz per height level.
    Input cp is in LES order: face-by-face, col-by-col, z ascending.
    """
    n_samples = cp.shape[0]
    Fx = np.zeros((n_samples, N_ROWS))
    Fy = np.zeros((n_samples, N_ROWS))
    Mz = np.zeros((n_samples, N_ROWS))

    half_B = B / 2.0  # 0.05 m

    for z_idx in range(N_ROWS):
        for col in range(N_COLS):
            # Face 1 (Windward, x=1.0): pushes in +x
            idx_f1 = 0 * 50 + col * 10 + z_idx
            Fx[:, z_idx] += cp[:, idx_f1] * TRIB_AREA
            arm_y_f1 = TAP_H_POS[col] - half_B  # y offset from center
            Mz[:, z_idx] += cp[:, idx_f1] * TRIB_AREA * (-arm_y_f1)

            # Face 3 (Leeward, x=1.1): pushes in -x
            if not FX_WINDWARD_ONLY:
                idx_f3 = 2 * 50 + col * 10 + z_idx
                Fx[:, z_idx] -= cp[:, idx_f3] * TRIB_AREA
            if not MZ_EXCLUDE_LEEWARD:
                idx_f3 = 2 * 50 + col * 10 + z_idx
                arm_y_f3 = TAP_H_POS[col] - half_B
                Mz[:, z_idx] -= cp[:, idx_f3] * TRIB_AREA * (-arm_y_f3)

            # Face 2 (Right, y=1.1): pushes in -y
            idx_f2 = 1 * 50 + col * 10 + z_idx
            Fy[:, z_idx] -= cp[:, idx_f2] * TRIB_AREA
            Mz[:, z_idx] -= cp[:, idx_f2] * TRIB_AREA * half_B

            # Face 4 (Left, y=1.0): pushes in +y
            idx_f4 = 3 * 50 + col * 10 + z_idx
            Fy[:, z_idx] += cp[:, idx_f4] * TRIB_AREA
            Mz[:, z_idx] += cp[:, idx_f4] * TRIB_AREA * half_B

    return Fx, Fy, Mz


def compute_base_forces(Fx_h, Fy_h, Mz_h):
    return Fx_h.sum(axis=1), Fy_h.sum(axis=1), Mz_h.sum(axis=1)


# ============================================================================
# Plotting
# ============================================================================
def plot_tap_statistics(tpu_stats, les_stats, out_dir, tpu2_stats=None):
    labels = ["Mean Cp", "Std Cp", "Skewness", "Kurtosis", "Peak Cp (EVA)"]
    n_rows = 2 if (INCLUDE_TPU2 and tpu2_stats is not None) else 1
    fig, axes = plt.subplots(n_rows, 5, figsize=(22, 4.2 * n_rows))
    if n_rows == 1:
        axes = axes[np.newaxis, :]

    datasets = [("TPU", tpu_stats, 'k')]
    if n_rows == 2:
        datasets.append((TPU2_LABEL, tpu2_stats, 'g'))

    for row, (ds_label, ds_stats, color) in enumerate(datasets):
        for i, (ax, lbl) in enumerate(zip(axes[row], labels)):
            x = ds_stats[:, i]
            y = les_stats[:, i]
            ax.scatter(x, y, s=20, alpha=0.6, edgecolors='none', c=color)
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
                ax.text(0.05, 0.95, f"R²={r2:.3f}", transform=ax.transAxes, va='top', fontsize=9)
            ax.set_xlabel(f"{ds_label} (WT)")
            ax.set_ylabel("LES")
            ax.set_title(lbl if row == 0 else "")
            ax.set_aspect('equal', adjustable='box')
            ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "tap_statistics.png"), dpi=150)
    plt.close(fig)
    print(f"  Saved: tap_statistics.png")


def plot_forces_per_height(tpu_Fx, tpu_Fy, tpu_Mz, les_Fx, les_Fy, les_Mz,
                           out_dir, tpu2_forces=None):
    z = TAP_HEIGHTS
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    for ax, tpu_v, les_v, title in zip(
        axes,
        [tpu_Fx.mean(axis=0), tpu_Fy.mean(axis=0), tpu_Mz.mean(axis=0)],
        [les_Fx.mean(axis=0), les_Fy.mean(axis=0), les_Mz.mean(axis=0)],
        ["Fx (along-wind)", "Fy (cross-wind)", "Mz (torsion)"]
    ):
        ax.plot(tpu_v, z, 'b-o', markersize=5, label='TPU')
        ax.plot(les_v, z, 'r-s', markersize=5, label='LES')
        ax.set_ylabel("Height [m]")
        ax.set_xlabel("Mean force coefficient")
        ax.set_title(title)
        ax.legend()
        ax.grid(True, alpha=0.3)
    if INCLUDE_TPU2 and tpu2_forces is not None:
        tpu2_Fx, tpu2_Fy, tpu2_Mz = tpu2_forces
        for ax, tpu2_v in zip(axes,
            [tpu2_Fx.mean(axis=0), tpu2_Fy.mean(axis=0), tpu2_Mz.mean(axis=0)]):
            ax.plot(tpu2_v, z, 'g-^', markersize=5, label=TPU2_LABEL)
            ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "forces_per_height.png"), dpi=150)
    plt.close(fig)
    print(f"  Saved: forces_per_height.png")


def plot_base_spectra(tpu_base, les_base, tpu_fs, les_fs, out_dir,
                      tpu2_base=None, tpu2_fs=None):
    labels = ["Base Fx", "Base Fy", "Base Mz"]
    subplot_h = 4.5
    subplot_w = subplot_h * SPECTRA_ASPECT
    fig, axes = plt.subplots(1, 3, figsize=(subplot_w * 3 + 2, subplot_h))
    for idx, (ax, (tpu_sig, les_sig, lbl)) in enumerate(zip(axes, zip(tpu_base, les_base, labels))):
        nperseg_tpu = min(1024, len(tpu_sig) // 4)
        f_tpu, psd_tpu = welch(tpu_sig, fs=tpu_fs, nperseg=nperseg_tpu)
        nperseg_les = min(1024, len(les_sig) // 4)
        f_les, psd_les = welch(les_sig, fs=les_fs, nperseg=nperseg_les)
        var_tpu = np.var(tpu_sig)
        var_les = np.var(les_sig)
        norm_tpu = var_tpu + 1e-30
        norm_les = var_tpu + 1e-30 if SPECTRA_NORM_BY_TPU else var_les + 1e-30
        fr_tpu = f_tpu[1:] * B / U_TPU
        fr_les = f_les[1:] * B / U_LES
        ax.loglog(fr_tpu, f_tpu[1:] * psd_tpu[1:] / norm_tpu,
                  'b-', lw=1.2, alpha=0.8, label='TPU')
        ax.loglog(fr_les, f_les[1:] * psd_les[1:] / norm_les,
                  'r-', lw=1.2, alpha=0.8, label='LES')
        if INCLUDE_TPU2 and tpu2_base is not None:
            tpu2_sig = tpu2_base[idx]
            nperseg_tpu2 = min(1024, len(tpu2_sig) // 4)
            f_tpu2, psd_tpu2 = welch(tpu2_sig, fs=tpu2_fs, nperseg=nperseg_tpu2)
            var_tpu2 = np.var(tpu2_sig)
            norm_tpu2 = var_tpu + 1e-30 if SPECTRA_NORM_BY_TPU else var_tpu2 + 1e-30
            fr_tpu2 = f_tpu2[1:] * B / U_TPU2
            ax.loglog(fr_tpu2, f_tpu2[1:] * psd_tpu2[1:] / norm_tpu2,
                      'g-', lw=1.2, alpha=0.8, label=TPU2_LABEL)
        ax.set_xlabel("fB/U [-]")
        ylabel = "f·S(f) / σ²_TPU" if SPECTRA_NORM_BY_TPU else "f·S(f) / σ²"
        ax.set_ylabel(ylabel)
        ax.set_title(lbl)
        ax.legend()
        ax.grid(True, alpha=0.3, which='both')
        ax.set_ylim(SPECTRA_YLIM)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "base_force_spectra.png"), dpi=150)
    plt.close(fig)
    print(f"  Saved: base_force_spectra.png")


def plot_base_timeseries(tpu_base, les_base, tpu_fs, les_fs, out_dir,
                         tpu2_base=None, tpu2_fs=None):
    labels = ["Base Fx", "Base Fy", "Base Mz"]
    fig, axes = plt.subplots(3, 1, figsize=(14, 8), sharex=False)
    for idx, (ax, (tpu_sig, les_sig, lbl)) in enumerate(zip(axes, zip(tpu_base, les_base, labels))):
        t_tpu = np.arange(len(tpu_sig)) / tpu_fs
        t_les = np.arange(len(les_sig)) / les_fs
        ax.plot(t_tpu, tpu_sig, 'b-', lw=0.4, alpha=0.7, label='TPU')
        ax.plot(t_les, les_sig, 'r-', lw=0.4, alpha=0.7, label='LES')
        if INCLUDE_TPU2 and tpu2_base is not None:
            tpu2_sig = tpu2_base[idx]
            t_tpu2 = np.arange(len(tpu2_sig)) / tpu2_fs
            ax.plot(t_tpu2, tpu2_sig, 'g-', lw=0.4, alpha=0.7, label=TPU2_LABEL)
        ax.set_ylabel(lbl)
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)
    axes[-1].set_xlabel("Time [s]")
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "base_force_timeseries.png"), dpi=150)
    plt.close(fig)
    print(f"  Saved: base_force_timeseries.png")


# ============================================================================
# Main
# ============================================================================
def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # Build reordering map
    tpu_to_les_map = build_tpu_to_les_mapping()

    # Load data
    print("Loading data ...")
    cp_tpu_native, tpu_fs = load_tpu(TPU_FILE, TPU_NATIVE_FS, TPU_OUTPUT_FS,
                                      TPU_START, TPU_DURATION)
    cp_les, les_fs = load_les(LES_FILE, LES_NATIVE_FS, LES_OUTPUT_FS,
                              LES_TRIM_START, LES_DURATION)

    cp_tpu2_reordered = None
    tpu2_fs = None
    if INCLUDE_TPU2:
        cp_tpu2_native, tpu2_fs = load_tpu(TPU2_FILE, TPU2_NATIVE_FS, TPU2_OUTPUT_FS,
                                            TPU2_START, TPU2_DURATION)
        cp_tpu2_reordered = cp_tpu2_native[:, tpu_to_les_map]

    # --- Contour verification ---
    print("\nContour verification (mean Cp) ...")

    # 1) LES contours (already in LES order)
    les_mean = cp_les.mean(axis=0)
    plot_face_contours(les_mean, "LES Mean Cp",
                       os.path.join(OUT_DIR, "contour_LES.png"), "LES order")

    # 2) TPU contours in native TPU order
    tpu_mean_native = cp_tpu_native.mean(axis=0)
    plot_face_contours_tpu_native(tpu_mean_native, "TPU Mean Cp",
                                  os.path.join(OUT_DIR, "contour_TPU_native.png"))

    # 3) TPU reordered to LES order
    cp_tpu_reordered = cp_tpu_native[:, tpu_to_les_map]
    tpu_mean_reordered = cp_tpu_reordered.mean(axis=0)
    plot_face_contours(tpu_mean_reordered, "TPU Mean Cp (reordered to LES)",
                       os.path.join(OUT_DIR, "contour_TPU_reordered.png"), "LES order")

    # --- Per-tap statistics ---
    print("\nComputing per-tap statistics ...")
    tpu_stats = compute_tap_stats(cp_tpu_reordered)
    les_stats = compute_tap_stats(cp_les)
    tpu2_stats = compute_tap_stats(cp_tpu2_reordered) if INCLUDE_TPU2 else None

    txt_path = os.path.join(OUT_DIR, "statistics_summary.txt")
    with open(txt_path, "w") as f:
        f.write(f"# Per-tap statistics: TPU vs LES (112 building, 0 deg)\n")
        f.write(f"# TPU: {cp_tpu_reordered.shape[0]} samples @ {tpu_fs:.0f} Hz = "
                f"{cp_tpu_reordered.shape[0]/tpu_fs:.2f} s\n")
        f.write(f"# LES: {cp_les.shape[0]} samples @ {les_fs:.0f} Hz = "
                f"{cp_les.shape[0]/les_fs:.2f} s\n")
        if INCLUDE_TPU2:
            f.write(f"# TPU2: {cp_tpu2_reordered.shape[0]} samples @ {tpu2_fs:.0f} Hz = "
                    f"{cp_tpu2_reordered.shape[0]/tpu2_fs:.2f} s\n")
        f.write(f"# EVA-I: N_seg={N_SEGMENTS}, fractile={FRACTILE}\n")
        f.write(f"# Data in LES probe order (face-by-face, col-by-col, z asc)\n#\n")
        f.write(f"{'Tap':>4} {'TPU_mean':>9} {'LES_mean':>9} "
                f"{'TPU_std':>9} {'LES_std':>9} "
                f"{'TPU_skew':>9} {'LES_skew':>9} "
                f"{'TPU_kurt':>9} {'LES_kurt':>9} "
                f"{'TPU_peak':>9} {'LES_peak':>9}\n")
        for j in range(N_TAPS):
            f.write(f"{j+1:4d} {tpu_stats[j,0]:9.4f} {les_stats[j,0]:9.4f} "
                    f"{tpu_stats[j,1]:9.4f} {les_stats[j,1]:9.4f} "
                    f"{tpu_stats[j,2]:9.4f} {les_stats[j,2]:9.4f} "
                    f"{tpu_stats[j,3]:9.4f} {les_stats[j,3]:9.4f} "
                    f"{tpu_stats[j,4]:9.4f} {les_stats[j,4]:9.4f}\n")
    print(f"  Written: {txt_path}")

    plot_tap_statistics(tpu_stats, les_stats, OUT_DIR, tpu2_stats)

    # --- Integrated loads ---
    print("\nComputing integrated loads ...")
    tpu_Fx, tpu_Fy, tpu_Mz = compute_forces_per_height(cp_tpu_reordered)
    les_Fx, les_Fy, les_Mz = compute_forces_per_height(cp_les)
    tpu2_forces = None
    if INCLUDE_TPU2:
        tpu2_Fx, tpu2_Fy, tpu2_Mz = compute_forces_per_height(cp_tpu2_reordered)
        tpu2_forces = (tpu2_Fx, tpu2_Fy, tpu2_Mz)

    plot_forces_per_height(tpu_Fx, tpu_Fy, tpu_Mz, les_Fx, les_Fy, les_Mz,
                           OUT_DIR, tpu2_forces)

    # --- Base forces ---
    print("\nComputing base forces and spectra ...")
    tpu_bFx, tpu_bFy, tpu_bMz = compute_base_forces(tpu_Fx, tpu_Fy, tpu_Mz)
    les_bFx, les_bFy, les_bMz = compute_base_forces(les_Fx, les_Fy, les_Mz)
    tpu2_base = None
    if INCLUDE_TPU2:
        tpu2_bFx, tpu2_bFy, tpu2_bMz = compute_base_forces(tpu2_Fx, tpu2_Fy, tpu2_Mz)
        tpu2_base = (tpu2_bFx, tpu2_bFy, tpu2_bMz)

    plot_base_timeseries(
        (tpu_bFx, tpu_bFy, tpu_bMz),
        (les_bFx, les_bFy, les_bMz),
        tpu_fs, les_fs, OUT_DIR, tpu2_base, tpu2_fs)

    plot_base_spectra(
        (tpu_bFx, tpu_bFy, tpu_bMz),
        (les_bFx, les_bFy, les_bMz),
        tpu_fs, les_fs, OUT_DIR, tpu2_base, tpu2_fs)

    print(f"\nDONE. Outputs in: {OUT_DIR}")


if __name__ == "__main__":
    main()
