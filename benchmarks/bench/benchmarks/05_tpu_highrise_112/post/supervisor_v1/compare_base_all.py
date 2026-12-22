#!/usr/bin/env python3
"""
compare_base_all.py

Combined base force time series and spectra for TPU, LES-DT, and CWT
on the same figure.  All datasets resampled to a common OUTPUT_FS for
a fair spectral comparison.

TPU:    200 taps (10×5 per face), native 1000 Hz
LES-DT: 200 probes (TPU layout), native 500 Hz
CWT:    63 taps (4×4 per face, tap4 missing), native 300 Hz, 90° data
        mapped to 0° equivalent via square-building symmetry
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import welch, resample_poly

# ============================================================================
# HARD-CODED INPUTS
# ============================================================================
TPU_FILE = "/home/potsis/links/scratch/TPU112/TPU_Pressures_112_025_0.txt"
LES_FILE = "/home/potsis/links/scratch/TPU112/cp_timeseries_fast.txt"
CWT_FILE = "/home/potsis/links/projects/def-statho/shared/CWT/112/CWT_112_90_0.txt"
LES_CWT_FILE = "/home/potsis/links/scratch/TPU112/cp_cwt_timeseries.txt"

TPU_NATIVE_FS = 1000.0
LES_NATIVE_FS = 500.0
CWT_NATIVE_FS = 300.0
LES_CWT_NATIVE_FS = 300.0

OUTPUT_FS = 300.0   # Hz — common output frequency for all datasets

TPU_START = 10.0
LES_TRIM_START = 1.0
CWT_START = 0.0
DURATION = 9.0

# Reference velocities at roof height (z = H)
U_TPU = 10.96    # m/s — TPU wind tunnel
U_LES = 14.6     # m/s — LES-DT
U_CWT = 9.609    # m/s — Concordia wind tunnel

# Building geometry (LES/TPU model scale)
B = 0.1
D = 0.1
H = 0.2

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison_all"

# ============================================================================
# TPU layout: 4 faces × 5 cols × 10 rows = 200 taps
# ============================================================================
N_ROWS_TPU = 10
N_COLS_TPU = 5
TRIB_AREA_TPU = (B / N_COLS_TPU) * (H / N_ROWS_TPU)


def build_tpu_to_les_mapping():
    mapping = np.zeros(200, dtype=int)
    for les_idx in range(200):
        face = les_idx // 50
        col = (les_idx % 50) // 10
        z_idx = les_idx % 10
        row = 9 - z_idx
        tpu_idx = row * 20 + face * 5 + col
        mapping[les_idx] = tpu_idx
    return mapping


def compute_base_tpu(cp):
    """Base Fx, Fy from 200-tap LES-ordered data (all 4 faces)."""
    n = cp.shape[0]
    Fx = np.zeros(n)
    Fy = np.zeros(n)
    for z_idx in range(N_ROWS_TPU):
        for col in range(N_COLS_TPU):
            i1 = 0 * 50 + col * 10 + z_idx   # Windward
            i3 = 2 * 50 + col * 10 + z_idx   # Leeward
            i2 = 1 * 50 + col * 10 + z_idx   # Right
            i4 = 3 * 50 + col * 10 + z_idx   # Left
            Fx += (cp[:, i1] - cp[:, i3]) * TRIB_AREA_TPU
            Fy += (cp[:, i4] - cp[:, i2]) * TRIB_AREA_TPU
    return Fx, Fy


# ============================================================================
# CWT layout: 63 taps, 4×4 per face (tap4 missing on left face)
# Face roles at 90°: Side1→Windward, Side2→Right, Leeward→Leeward, Windward→Left
# ============================================================================
N_ROWS_CWT = 4
N_COLS_CWT = 4
TRIB_W_CWT = B / N_COLS_CWT
TRIB_H_CWT = H / N_ROWS_CWT

CWT_FACE_COLS = {
    "Windward": [[15, 16, 17, 18], [19, 20, 21, 22],
                 [23, 24, 25, 26], [27, 28, 29, 30]],
    "Right":    [[47, 48, 49, 50], [51, 52, 53, 54],
                 [55, 56, 57, 58], [59, 60, 61, 62]],
    "Leeward":  [[31, 32, 33, 34], [35, 36, 37, 38],
                 [39, 40, 41, 42], [43, 44, 45, 46]],
    "Left":     [[0, 1, 2],        [3, 4, 5, 6],
                 [7, 8, 9, 10],    [11, 12, 13, 14]],
}

CWT_TO_LES = [
    60, 56, 52,  61, 57, 53, 49,  62, 58, 54, 50,  63, 59, 55, 51,
    0, 4, 8, 12,  1, 5, 9, 13,  2, 6, 10, 14,  3, 7, 11, 15,
    32, 36, 40, 44,  33, 37, 41, 45,  34, 38, 42, 46,  35, 39, 43, 47,
    16, 20, 24, 28,  17, 21, 25, 29,  18, 22, 26, 30,  19, 23, 27, 31,
]


def compute_base_cwt(cp, skip_leeward_bottom=False):
    """Base Fx, Fy from 63-tap CWT data (CWT file column order).
    If skip_leeward_bottom=True, exclude the bottom row (row 3, z=23mm)
    of the leeward face from Fx — those taps show poor spectral agreement.
    """
    n = cp.shape[0]
    fx = np.zeros(n)
    fy = np.zeros(n)
    for row in range(N_ROWS_CWT):
        for c in CWT_FACE_COLS["Windward"][row]:
            fx += cp[:, c] * TRIB_W_CWT * TRIB_H_CWT
        if skip_leeward_bottom and row == 3:
            pass  # skip bottom leeward row
        else:
            for c in CWT_FACE_COLS["Leeward"][row]:
                fx -= cp[:, c] * TRIB_W_CWT * TRIB_H_CWT
        for c in CWT_FACE_COLS["Left"][row]:
            fy += cp[:, c] * TRIB_W_CWT * TRIB_H_CWT
        for c in CWT_FACE_COLS["Right"][row]:
            fy -= cp[:, c] * TRIB_W_CWT * TRIB_H_CWT
    return fx, fy


# ============================================================================
# Data loading — all resampled to OUTPUT_FS
# ============================================================================
def _resample_to_output(cp, native_fs, target_fs):
    """Resample cp array (N_samples × N_taps) from native_fs to target_fs."""
    if abs(native_fs - target_fs) < 0.1:
        return cp, target_fs
    from fractions import Fraction
    frac = Fraction(int(target_fs), int(native_fs))
    up, down = frac.numerator, frac.denominator
    cp_rs = resample_poly(cp, up, down, axis=0)
    return cp_rs, target_fs


def load_tpu(path, native_fs, start, duration):
    arr = np.loadtxt(path, skiprows=1)
    cp = arr[:, 1:]
    n_skip = int(round(start * native_fs))
    cp = cp[n_skip:]
    n_use = int(round(duration * native_fs))
    cp = cp[:n_use]
    cp, fs = _resample_to_output(cp, native_fs, OUTPUT_FS)
    print(f"  TPU:     {cp.shape[0]} samples, {cp.shape[1]} taps, fs={fs:.0f} Hz")
    return cp, fs


def load_les(path, native_fs, trim_start, duration):
    arr = np.loadtxt(path, comments='#')
    cp = arr[:, 1:]
    times = arr[:, 0]
    mask = (times >= trim_start) & (times <= trim_start + duration)
    cp = cp[mask]
    cp, fs = _resample_to_output(cp, native_fs, OUTPUT_FS)
    print(f"  LES-DT:  {cp.shape[0]} samples, {cp.shape[1]} probes, fs={fs:.0f} Hz")
    return cp, fs


def load_cwt(path, start, duration):
    data = np.loadtxt(path, comments='#')
    times = data[:, 0]
    cp = data[:, 1:]
    mask = (times >= start) & (times <= start + duration)
    cp = cp[mask]
    dt = np.median(np.diff(times[mask]))
    native_fs = 1.0 / dt
    cp, fs = _resample_to_output(cp, native_fs, OUTPUT_FS)
    print(f"  CWT:     {cp.shape[0]} samples, {cp.shape[1]} taps, fs={fs:.0f} Hz")
    return cp, fs


# ============================================================================
# Main
# ============================================================================
def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Loading data ...")
    cp_tpu_native, tpu_fs = load_tpu(TPU_FILE, TPU_NATIVE_FS, TPU_START, DURATION)
    cp_les_tpu, les_fs = load_les(LES_FILE, LES_NATIVE_FS, LES_TRIM_START, DURATION)
    cp_cwt, cwt_fs = load_cwt(CWT_FILE, CWT_START, DURATION)
    cp_les_cwt, les_cwt_fs = load_les(LES_CWT_FILE, LES_CWT_NATIVE_FS,
                                       LES_TRIM_START, DURATION)

    tpu_map = build_tpu_to_les_mapping()
    cp_tpu = cp_tpu_native[:, tpu_map]
    cp_les_cwt_reord = cp_les_cwt[:, CWT_TO_LES]

    print("\nComputing base forces ...")
    tpu_fx, tpu_fy = compute_base_tpu(cp_tpu)
    les_fx, les_fy = compute_base_tpu(cp_les_tpu)
    cwt_fx, cwt_fy = compute_base_cwt(cp_cwt, skip_leeward_bottom=True)
    les_cwt_fx, les_cwt_fy = compute_base_cwt(cp_les_cwt_reord, skip_leeward_bottom=True)

    for lbl, fx, fy in [("TPU", tpu_fx, tpu_fy),
                         ("LES(TPU)", les_fx, les_fy),
                         ("CWT", cwt_fx, cwt_fy),
                         ("LES(CWT)", les_cwt_fx, les_cwt_fy)]:
        print(f"  {lbl:10s}  Fx: mean={fx.mean():+.5f}, std={fx.std():.5f}"
              f"   Fy: mean={fy.mean():+.5f}, std={fy.std():.5f}")

    # ------------------------------------------------------------------
    # Diagnostic: windward-only Fx to verify tap mapping
    # ------------------------------------------------------------------
    n_cwt = cp_cwt.shape[0]
    n_les = cp_les_cwt_reord.shape[0]
    ww_fx_cwt = np.zeros(n_cwt)
    ww_fx_les = np.zeros(n_les)
    for row in range(N_ROWS_CWT):
        for c in CWT_FACE_COLS["Windward"][row]:
            ww_fx_cwt += cp_cwt[:, c] * TRIB_W_CWT * TRIB_H_CWT
            ww_fx_les += cp_les_cwt_reord[:, c] * TRIB_W_CWT * TRIB_H_CWT

    print(f"\n  Windward-only Fx:")
    print(f"    CWT:      mean={ww_fx_cwt.mean():.5f}, std={ww_fx_cwt.std():.5f}")
    print(f"    LES(CWT): mean={ww_fx_les.mean():.5f}, std={ww_fx_les.std():.5f}")

    # Also verify single tap match
    print(f"\n  Single tap check (CWT col 15 vs LES reord col 15):")
    print(f"    CWT tap 15:  mean={cp_cwt[:, 15].mean():.4f}, std={cp_cwt[:, 15].std():.4f}")
    print(f"    LES reord 15: mean={cp_les_cwt_reord[:, 15].mean():.4f}, std={cp_les_cwt_reord[:, 15].std():.4f}")

    # ------------------------------------------------------------------
    # Figure: 2×2  (time series top, spectra bottom)
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))

    # Time series — LES-DT uses CWT probes for apples-to-apples comparison
    t_tpu = np.arange(len(tpu_fx)) / tpu_fs
    t_les_cwt = np.arange(len(les_cwt_fx)) / les_cwt_fs
    t_cwt = np.arange(len(cwt_fx)) / cwt_fs

    ax_fx = axes[0, 0]
    ax_fy = axes[0, 1]

    ax_fx.plot(t_tpu, tpu_fx, 'b-', lw=0.3, alpha=0.6, label='TPU')
    ax_fx.plot(t_les_cwt, les_cwt_fx, 'r-', lw=0.3, alpha=0.6, label='LES-DT (CWT probes)')
    ax_fx.plot(t_cwt, cwt_fx, 'g-', lw=0.3, alpha=0.6, label='CWT (90°)')
    ax_fx.set_ylabel("Base Fx/q [m²]")
    ax_fx.set_title("Along-wind base force")
    ax_fx.legend(fontsize=9, loc='upper right')
    ax_fx.grid(True, alpha=0.3)
    ax_fx.set_xlabel("Time [s]")

    ax_fy.plot(t_tpu, tpu_fy, 'b-', lw=0.3, alpha=0.6, label='TPU')
    ax_fy.plot(t_les_cwt, les_cwt_fy, 'r-', lw=0.3, alpha=0.6, label='LES-DT (CWT probes)')
    ax_fy.plot(t_cwt, cwt_fy, 'g-', lw=0.3, alpha=0.6, label='CWT (90°)')
    ax_fy.set_ylabel("Base Fy/q [m²]")
    ax_fy.set_title("Cross-wind base force")
    ax_fy.legend(fontsize=9, loc='upper right')
    ax_fy.grid(True, alpha=0.3)
    ax_fy.set_xlabel("Time [s]")

    # Spectra (reduced frequency fB/U, normalized by variance)
    datasets = [
        ("TPU",              tpu_fx,     tpu_fy,     tpu_fs,     U_TPU, 'b'),
        ("LES-DT (CWT)",    les_cwt_fx, les_cwt_fy, les_cwt_fs, U_LES, 'r'),
        ("CWT (90°)",       cwt_fx,     cwt_fy,     cwt_fs,     U_CWT, 'g'),
    ]

    ax_sfx = axes[1, 0]
    ax_sfy = axes[1, 1]

    for lbl, fx, fy, fs, U, clr in datasets:
        nperseg = min(1024, len(fx) // 4)

        f, psd_fx = welch(fx, fs=fs, nperseg=nperseg)
        var_fx = np.var(fx) + 1e-30
        fr = f[1:] * B / U
        ax_sfx.loglog(fr, f[1:] * psd_fx[1:] / var_fx,
                       f'{clr}-', lw=1.2, alpha=0.8, label=lbl)

        f, psd_fy = welch(fy, fs=fs, nperseg=nperseg)
        var_fy = np.var(fy) + 1e-30
        fr = f[1:] * B / U
        ax_sfy.loglog(fr, f[1:] * psd_fy[1:] / var_fy,
                       f'{clr}-', lw=1.2, alpha=0.8, label=lbl)

    # Windward-only spectra overlay (dashed)
    nperseg_ww = min(1024, len(ww_fx_cwt) // 4)
    f, psd = welch(ww_fx_cwt, fs=cwt_fs, nperseg=nperseg_ww)
    var_ww = np.var(ww_fx_cwt) + 1e-30
    ax_sfx.loglog(f[1:] * B / U_CWT, f[1:] * psd[1:] / var_ww,
                   'g--', lw=1.2, alpha=0.6, label='CWT WW only')

    f, psd = welch(ww_fx_les, fs=les_cwt_fs, nperseg=nperseg_ww)
    var_ww = np.var(ww_fx_les) + 1e-30
    ax_sfx.loglog(f[1:] * B / U_LES, f[1:] * psd[1:] / var_ww,
                   'r--', lw=1.2, alpha=0.6, label='LES WW only')

    for ax, title in [(ax_sfx, "Along-wind base force spectrum"),
                       (ax_sfy, "Cross-wind base force spectrum")]:
        ax.set_xlabel("fB/U [-]")
        ax.set_ylabel("f·S(f) / σ²")
        ax.set_title(title)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3, which='both')
        ax.set_ylim(1e-4, 10)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "base_forces_all.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")
    print("Done.")


if __name__ == "__main__":
    main()
