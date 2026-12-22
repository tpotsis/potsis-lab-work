#!/usr/bin/env python3
"""
compare_tap_spectra_windward.py

Compare normalized Cp spectra (f·S(f)/σ² vs fB/U) for each windward-face
tap between CWT WT (90°) and LES-DT (0°).

CWT 90° Side 1 (taps 29-44, 16 taps) → LES Windward (probes 0-15).
All data at 300 Hz, 9 s duration.
"""
import os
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

OUTPUT_FS = 300.0     # Hz — common frequency
LES_TRIM_START = 1.0  # s
CWT_START = 0.0       # s
DURATION = 9.0        # s

U_CWT = 9.609   # m/s — Concordia WT at roof height
U_LES = 14.6    # m/s — LES-DT at roof height
B = 0.1          # m — building breadth

# CWT 90° windward = Side 1 taps (CWT file columns 15-30)
# Ordered row-by-row: z=143(top), z=103, z=63, z=23(bottom), 4 cols each
CWT_WINDWARD_COLS = list(range(15, 31))  # 16 taps

# Corresponding LES probes (Face 1, Windward), same x-direction
# col-by-col, z descending: col0(z_top,z2,z3,z_bot), col1(...), ...
CWT_TO_LES_WINDWARD = [
    0, 4, 8, 12,    # z=143: tap29→p0, tap30→p4, tap31→p8, tap32→p12
    1, 5, 9, 13,    # z=103
    2, 6, 10, 14,   # z=63
    3, 7, 11, 15,   # z=23
]

# Grid labels for each of the 16 taps (row-by-row, top to bottom)
H_MM = [9.3, 36.0, 64.0, 90.7]   # along-face positions in LES mm
Z_MM = [190.7, 137.3, 84.0, 30.7] # heights in LES mm

TAP_LABELS = []
for z in Z_MM:
    for h in H_MM:
        TAP_LABELS.append(f"h={h:.0f}, z={z:.0f} mm")

OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison_all"
# ============================================================================


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # Load CWT 90°
    data = np.loadtxt(CWT_FILE, comments='#')
    t_cwt = data[:, 0]
    cp_cwt_all = data[:, 1:]
    mask = (t_cwt >= CWT_START) & (t_cwt <= CWT_START + DURATION)
    cp_cwt_all = cp_cwt_all[mask]
    cwt_fs = OUTPUT_FS
    print(f"CWT: {cp_cwt_all.shape[0]} samples, fs={cwt_fs:.0f} Hz")

    # Load LES CWT probes
    data = np.loadtxt(LES_FILE, comments='#')
    t_les = data[:, 0]
    cp_les_all = data[:, 1:]
    mask = (t_les >= LES_TRIM_START) & (t_les <= LES_TRIM_START + DURATION)
    cp_les_all = cp_les_all[mask]
    les_fs = OUTPUT_FS
    print(f"LES: {cp_les_all.shape[0]} samples, fs={les_fs:.0f} Hz")

    # Extract windward taps
    cp_cwt = cp_cwt_all[:, CWT_WINDWARD_COLS]
    cp_les = cp_les_all[:, CWT_TO_LES_WINDWARD]
    n_taps = cp_cwt.shape[1]
    print(f"Windward taps: {n_taps}")

    # Plot: 4 rows (heights) × 4 cols (along-face positions)
    fig, axes = plt.subplots(4, 4, figsize=(18, 14))
    fig.suptitle("Windward face — Normalized Cp spectrum: CWT 90° vs LES-DT 0°\n"
                 "f·S(f)/σ² vs fB/U", fontsize=13, fontweight='bold')

    for i in range(n_taps):
        row = i // 4
        col = i % 4
        ax = axes[row, col]

        cwt_sig = cp_cwt[:, i]
        les_sig = cp_les[:, i]

        nperseg = min(512, len(cwt_sig) // 4)

        f_c, psd_c = welch(cwt_sig, fs=cwt_fs, nperseg=nperseg)
        var_c = np.var(cwt_sig) + 1e-30
        fr_c = f_c[1:] * B / U_CWT

        f_l, psd_l = welch(les_sig, fs=les_fs, nperseg=nperseg)
        var_l = np.var(les_sig) + 1e-30
        fr_l = f_l[1:] * B / U_LES

        ax.loglog(fr_c, f_c[1:] * psd_c[1:] / var_c,
                  'g-', lw=1.0, alpha=0.8, label='CWT')
        ax.loglog(fr_l, f_l[1:] * psd_l[1:] / var_l,
                  'r-', lw=1.0, alpha=0.8, label='LES-DT')

        ax.set_title(TAP_LABELS[i], fontsize=8)
        ax.set_ylim(1e-4, 10)
        ax.grid(True, alpha=0.3, which='both')

        if row == 3:
            ax.set_xlabel("fB/U", fontsize=8)
        if col == 0:
            ax.set_ylabel("f·S/σ²", fontsize=8)
        if i == 0:
            ax.legend(fontsize=7, loc='upper right')

        ax.tick_params(labelsize=7)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "windward_tap_spectra_CWT_vs_LES.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\nSaved: {out_path}")


if __name__ == "__main__":
    main()
