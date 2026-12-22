#!/usr/bin/env python3
"""
compare_profiles.py

Compare mean velocity and turbulence intensity profiles:
  - LES-DT (empty domain, probesIncident time series)
  - TPU suburban exposure (α = 1/4)

LES probes are at x=1.2, y=0 at 22 heights.
TPU profiles are digitized from the TPU database for α=1/4.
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

# LES probe data
PROBE_FILE = "/home/potsis/links/scratch/LES-DTB/postProcessingNewMeshEmpty/probesIncident/0/U"
LES_TRIM_START = 1.0   # seconds to discard from start

# Building / normalization
H = 0.2   # m - building height (for z/H normalization)

# TPU suburban (α = 1/4) profiles — digitized from profile.pdf (right panel)
# Black squares = U(z)/UH (top x-axis: 0.0 to 1.2)
# White circles = Iu (%)   (bottom x-axis: 0 to 30)
# y-axis = Height in cm (H = 20 cm)

# U/UH — black squares (right panel)
TPU_U_Z_CM   = np.array([  1,   2,   3,   4,   5,   6,   7,   8,  10,  12,  15,  18,  20,  25,  30,  35,  40,  50,  60,  70,  80,  90, 100])
TPU_U_OVER_UH = np.array([0.38, 0.44, 0.48, 0.52, 0.55, 0.57, 0.59, 0.61, 0.65, 0.68, 0.73, 0.77, 0.80, 0.85, 0.90, 0.94, 0.97, 1.02, 1.06, 1.09, 1.12, 1.15, 1.18])

# Iu — white circles (right panel)
TPU_IU_Z_CM    = np.array([  1,   2,   3,   5,   7,  10,  15,  20,  30,  40,  50,  60,  70,  80,  90, 100])
TPU_IU_PERCENT = np.array([27.0, 25.0, 24.0, 22.5, 21.5, 20.0, 18.0, 16.5, 14.0, 12.5, 11.0, 10.0, 9.0, 8.5, 8.0, 7.5])

TPU_U_Z_OVER_H  = TPU_U_Z_CM / 20.0    # H = 20 cm
TPU_IU_Z_OVER_H = TPU_IU_Z_CM / 20.0

# Renormalize U/UH so that it equals 1.0 at z/H = 1 (z = 20 cm)
_u_at_H = np.interp(20.0, TPU_U_Z_CM, TPU_U_OVER_UH)
TPU_U_OVER_UH = TPU_U_OVER_UH / _u_at_H

# Concordia Wind Tunnel data
WT_DIR = "/home/potsis/links/projects/def-statho/potsis/Urban_PO"
WT_FS = 1000.0  # Hz

# Output
OUT_DIR = "/home/potsis/links/scratch/TPU112/comparison"

# ============================================================================


def parse_probes(filepath, trim_start):
    """Parse OpenFOAM probes U file, return probe heights, Umean, Iu."""
    heights = []
    with open(filepath) as f:
        for line in f:
            m = re.match(r'# Probe \d+ \(([\d.e+-]+) ([\d.e+-]+) ([\d.e+-]+)\)', line)
            if m:
                heights.append(float(m.group(3)))
            if line.startswith('#') and 'Time' in line:
                break

    n_probes = len(heights)
    times = []
    ux_all = [[] for _ in range(n_probes)]

    with open(filepath) as f:
        for line in f:
            if line.startswith('#'):
                continue
            parts = line.strip()
            t_match = re.match(r'\s*([\d.e+-]+)', parts)
            if not t_match:
                continue
            t = float(t_match.group(1))
            if t < trim_start:
                continue

            vectors = re.findall(r'\(([\d.e+-]+)\s+([\d.e+-]+)\s+([\d.e+-]+)\)', parts)
            if len(vectors) != n_probes:
                continue

            times.append(t)
            for i, (ux, uy, uz) in enumerate(vectors):
                ux_all[i].append(float(ux))

    heights = np.array(heights)
    u_mean = np.array([np.mean(ux) for ux in ux_all])
    u_std = np.array([np.std(ux) for ux in ux_all])
    iu = u_std / u_mean * 100.0  # turbulence intensity in %

    print(f"  Parsed {len(times)} timesteps ({times[0]:.3f} - {times[-1]:.3f} s)")
    print(f"  {n_probes} probes, heights: {heights[0]:.3f} - {heights[-1]:.3f} m")

    return heights, u_mean, iu


def parse_wt_profiles(wt_dir):
    """Parse all Concordia WT files, return heights, Umean, Iu."""
    import glob
    files = glob.glob(os.path.join(wt_dir, "*.txt"))
    results = []
    for fpath in sorted(files):
        h_mm = int(os.path.basename(fpath).replace(".txt", ""))
        h_m = h_mm / 1000.0
        data = np.loadtxt(fpath)
        ux = data[:, 0]
        u_mean = np.mean(ux)
        u_std = np.std(ux)
        iu = u_std / u_mean * 100.0
        results.append((h_m, u_mean, iu))

    results.sort(key=lambda x: x[0])
    wt_z = np.array([r[0] for r in results])
    wt_umean = np.array([r[1] for r in results])
    wt_iu = np.array([r[2] for r in results])
    return wt_z, wt_umean, wt_iu


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Parsing LES probes ...")
    z_les, u_les, iu_les = parse_probes(PROBE_FILE, LES_TRIM_START)

    # Normalize LES: U/UH where UH is interpolated at z = H
    u_at_H = np.interp(H, z_les, u_les)
    u_les_norm = u_les / u_at_H
    z_les_over_H = z_les / H
    print(f"  UH (at z={H}m) = {u_at_H:.2f} m/s")

    print("\nParsing Concordia WT profiles ...")
    wt_z, wt_umean, wt_iu = parse_wt_profiles(WT_DIR)
    wt_u_at_H = np.interp(H, wt_z, wt_umean)
    wt_u_norm = wt_umean / wt_u_at_H
    wt_z_over_H = wt_z / H
    print(f"  {len(wt_z)} heights, UH (at z={H}m) = {wt_u_at_H:.2f} m/s")

    # Plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 8), sharey=True)

    # Filter to z/H <= 1.5
    les_mask = z_les_over_H <= 1.5
    wt_mask = wt_z_over_H <= 1.5

    # U/UH profile
    ax1.plot(TPU_U_OVER_UH, TPU_U_Z_OVER_H, 'ks', markersize=5, label='TPU (α=1/4)')
    ax1.plot(wt_u_norm[wt_mask], wt_z_over_H[wt_mask], 'b-o', markersize=5, label='Concordia WT')
    ax1.plot(u_les_norm[les_mask], z_les_over_H[les_mask], 'r-s', markersize=5, label='LES-DT')
    ax1.set_xlabel("U(z) / U$_H$ [-]")
    ax1.set_ylabel("z / H [-]")
    ax1.set_title("Mean Velocity Profile")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0, 1.4)
    ax1.set_ylim(0, 2.0)

    # Iu profile
    ax2.plot(TPU_IU_PERCENT, TPU_IU_Z_OVER_H, 'ko', markersize=5, markerfacecolor='white', label='TPU (α=1/4)')
    ax2.plot(wt_iu[wt_mask], wt_z_over_H[wt_mask], 'b-o', markersize=5, label='Concordia WT')
    ax2.plot(iu_les[les_mask], z_les_over_H[les_mask], 'r-s', markersize=5, label='LES-DT')
    ax2.set_xlabel("I$_u$ [%]")
    ax2.set_title("Turbulence Intensity Profile")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim(0, 35)

    fig.suptitle("Incident Flow Profiles: LES-DT vs TPU vs Concordia WT", fontsize=13)
    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "profiles_comparison.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")


if __name__ == "__main__":
    main()
