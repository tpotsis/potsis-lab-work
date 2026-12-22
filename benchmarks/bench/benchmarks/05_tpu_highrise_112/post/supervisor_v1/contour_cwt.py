#!/usr/bin/env python3
"""
contour_cwt.py

Create side-by-side contour plots of CWT WT (90° data, mapped to 0° equivalent)
and LES-DT CWT (0° data) to verify the tap-to-probe mapping.

CWT 90° face roles (square building symmetry):
  Side 1    → Windward  → LES Face 1 (Windward)
  Side 2    → Right     → LES Face 2 (Right)
  Windward  → Left      → LES Face 4 (Left)
  Leeward   → Leeward   → LES Face 3 (Leeward)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CWT_FILE_90 = "/home/potsis/links/projects/def-statho/shared/CWT/112/CWT_112_90_0.txt"
LES_FILE    = "/home/potsis/links/scratch/TPU112/cp_cwt_timeseries.txt"
OUT_DIR     = "/home/potsis/links/scratch/TPU112/comparison_cwt"

B, D, H = 0.1, 0.1, 0.2
N_ROWS, N_COLS = 4, 4
SCALE = 100.0 / 75.0  # CWT model → LES model

# CWT tap order in the data file (column index)
TAP_ORDER = [1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,
             29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,
             65,66,67,68,69,70,71,72,73,74,75,76,81,82,83,84,
             93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108]
TAP_TO_COL = {t: i for i, t in enumerate(TAP_ORDER)}

# LES probe ordering: face-by-face, column-by-column, z-DESCENDING per column
# probe_idx = face_start + col*4 + (3 - z_idx)   where z_idx 0=bottom, 3=top
FACE_STARTS = {"Windward": 0, "Right": 16, "Leeward": 32, "Left": 48}

# CWT → LES face mapping for 90° ↔ 0° equivalence (determined by adjacency)
# "same"    = CWT x=7mm → LES col 0 (same direction)
# "reversed"= CWT x=68mm → LES col 0 (reversed direction)
CWT_FACE_MAP = {
    "Side 1":   {"les_face": "Windward", "x_dir": "same"},
    "Side 2":   {"les_face": "Right",    "x_dir": "reversed"},
    "Windward":  {"les_face": "Left",     "x_dir": "reversed"},
    "Leeward":  {"les_face": "Leeward",  "x_dir": "reversed"},
}

# CWT tap face assignments from tap_coordinates.txt
CWT_TAPS = {
    "Windward": [
        (1, 7, 143), (2, 27, 143), (3, 48, 143),
        (5, 7, 103), (6, 27, 103), (7, 48, 103), (8, 68, 103),
        (9, 7, 63), (10, 27, 63), (11, 48, 63), (12, 68, 63),
        (13, 7, 23), (14, 27, 23), (15, 48, 23), (16, 68, 23),
    ],
    "Side 1": [
        (29, 7, 143), (30, 27, 143), (31, 48, 143), (32, 68, 143),
        (33, 7, 103), (34, 27, 103), (35, 48, 103), (36, 68, 103),
        (37, 7, 63), (38, 27, 63), (39, 48, 63), (40, 68, 63),
        (41, 7, 23), (42, 27, 23), (43, 48, 23), (44, 68, 23),
    ],
    "Leeward": [
        (65, 68, 143), (66, 48, 143), (67, 27, 143), (68, 7, 143),
        (69, 68, 103), (70, 48, 103), (71, 27, 103), (72, 7, 103),
        (73, 68, 63), (74, 48, 63), (75, 27, 63), (76, 7, 63),
        (81, 68, 23), (82, 48, 23), (83, 27, 23), (84, 7, 23),
    ],
    "Side 2": [
        (93, 68, 143), (94, 48, 143), (95, 27, 143), (96, 7, 143),
        (97, 68, 103), (98, 48, 103), (99, 27, 103), (100, 7, 103),
        (101, 68, 63), (102, 48, 63), (103, 27, 63), (104, 7, 63),
        (105, 68, 23), (106, 48, 23), (107, 27, 23), (108, 7, 23),
    ],
}

H_VALS = np.array([7.0, 27.0, 48.0, 68.0])  # CWT model mm
Z_VALS = np.array([23.0, 63.0, 103.0, 143.0])  # CWT model mm, ascending
H_IDX = {v: i for i, v in enumerate(H_VALS)}
Z_IDX = {v: i for i, v in enumerate(Z_VALS)}


def build_cwt_90_to_les_mapping():
    """Build the full 63-element mapping: CWT file column → LES probe index."""
    mapping = [None] * 63
    for cwt_face, taps in CWT_TAPS.items():
        info = CWT_FACE_MAP[cwt_face]
        les_face = info["les_face"]
        x_dir = info["x_dir"]
        fs = FACE_STARTS[les_face]

        for (tap_num, x_cwt, z_cwt) in taps:
            cwt_col = TAP_TO_COL.get(tap_num)
            if cwt_col is None:
                continue

            h_idx = H_IDX.get(x_cwt)
            z_idx = Z_IDX.get(z_cwt)
            if h_idx is None or z_idx is None:
                continue

            if x_dir == "reversed":
                les_col = (N_COLS - 1) - h_idx
            else:
                les_col = h_idx

            les_probe = fs + les_col * N_ROWS + (N_ROWS - 1 - z_idx)
            mapping[cwt_col] = les_probe

    return mapping


def make_les_grid(mean_cp, face_start):
    """4x4 grid from LES probes: col-by-col, z-descending."""
    grid = np.zeros((N_ROWS, N_COLS))
    for col in range(N_COLS):
        for z_idx in range(N_ROWS):
            pidx = face_start + col * N_ROWS + (N_ROWS - 1 - z_idx)
            grid[z_idx, col] = mean_cp[pidx]
    return grid


def make_cwt_mapped_grid(cwt_mean, mapping, face_start):
    """Place CWT data at LES probe positions for one face."""
    grid = np.full((N_ROWS, N_COLS), np.nan)
    for cwt_col, les_probe in enumerate(mapping):
        if les_probe is None:
            continue
        if face_start <= les_probe < face_start + N_ROWS * N_COLS:
            local = les_probe - face_start
            col = local // N_ROWS
            z_idx = N_ROWS - 1 - (local % N_ROWS)
            grid[z_idx, col] = cwt_mean[cwt_col]
    return grid


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    mapping = build_cwt_90_to_les_mapping()

    # Print mapping for verification
    print("CWT 90° → LES 0° mapping:")
    for cwt_face, taps in CWT_TAPS.items():
        info = CWT_FACE_MAP[cwt_face]
        print(f"  CWT {cwt_face:10s} → LES {info['les_face']:10s} (x {info['x_dir']})")
        for tap_num, x, z in taps:
            cwt_col = TAP_TO_COL.get(tap_num)
            if cwt_col is not None and mapping[cwt_col] is not None:
                print(f"    tap{tap_num:3d} (x={x:2.0f}, z={z:3.0f}) "
                      f"→ probe {mapping[cwt_col]:2d}")

    # Load data
    print("\nLoading data ...")
    data90 = np.loadtxt(CWT_FILE_90, comments='#')
    cwt_mean = np.mean(data90[:, 1:], axis=0)

    les_data = np.loadtxt(LES_FILE, comments='#')
    les_mask = les_data[:, 0] >= 1.0
    les_mean = np.mean(les_data[les_mask, 1:], axis=0)

    # Build grids
    les_faces = ["Windward", "Right", "Leeward", "Left"]
    les_grids, cwt_grids = [], []
    for face in les_faces:
        fs = FACE_STARTS[face]
        les_grids.append(make_les_grid(les_mean, fs))
        cwt_grids.append(make_cwt_mapped_grid(cwt_mean, mapping, fs))

    # Common color scale
    all_vals = np.concatenate([g.ravel() for g in les_grids] +
                              [g[np.isfinite(g)].ravel() for g in cwt_grids])
    vmin, vmax = all_vals.min(), all_vals.max()

    # LES probe positions in mm (along-face, height)
    H_LES = np.array([9.33, 36.0, 64.0, 90.67])  # CWT_H_POS * 1000
    Z_LES = np.array([30.67, 84.0, 137.33, 190.67])  # CWT_Z_POS * 1000, ascending

    # CWT face → LES face, used for labelling the CWT taps on the contour
    CWT_FACE_ORIGIN = {
        "Windward": "Side 1",
        "Right":    "Side 2",
        "Leeward":  "Leeward",
        "Left":     "Windward",
    }

    # Create 2×4 figure: top row = CWT 90°, bottom row = LES-DT 0°
    fig, axes = plt.subplots(2, 4, figsize=(22, 10))
    fig.suptitle("Mean Cp — CWT WT 90° (top) vs LES-DT 0° (bottom)\n"
                 "Both mapped to LES probe coordinates", fontsize=13, fontweight='bold')

    for col_idx, face in enumerate(les_faces):
        fs = FACE_STARTS[face]

        # CWT (top row)
        ax_cwt = axes[0, col_idx]
        im = ax_cwt.imshow(cwt_grids[col_idx], origin='lower', aspect='auto',
                          extent=[0, B*1000, 0, H*1000],
                          cmap='RdBu_r', vmin=vmin, vmax=vmax,
                          interpolation='nearest')
        origin_face = CWT_FACE_ORIGIN[face]
        ax_cwt.set_title(f"CWT 90° {origin_face} → {face}", fontsize=10)
        if col_idx == 0:
            ax_cwt.set_ylabel("Height [mm]")

        # mark CWT taps with their Cp value
        grid_cwt = cwt_grids[col_idx]
        for ci in range(N_COLS):
            for zi in range(N_ROWS):
                val = grid_cwt[zi, ci]
                if np.isfinite(val):
                    ax_cwt.plot(H_LES[ci], Z_LES[zi], 'k.', ms=4)
                    ax_cwt.text(H_LES[ci], Z_LES[zi]+3, f"{val:+.2f}",
                               fontsize=5.5, ha='center', va='bottom', color='k')

        fig.colorbar(im, ax=ax_cwt, fraction=0.046, pad=0.04)

        # LES (bottom row)
        ax_les = axes[1, col_idx]
        im = ax_les.imshow(les_grids[col_idx], origin='lower', aspect='auto',
                          extent=[0, B*1000, 0, H*1000],
                          cmap='RdBu_r', vmin=vmin, vmax=vmax,
                          interpolation='nearest')
        ax_les.set_title(f"LES-DT 0° — {face}", fontsize=10)
        ax_les.set_xlabel("Along-face [mm]")
        if col_idx == 0:
            ax_les.set_ylabel("Height [mm]")

        # mark LES probes with Cp value
        grid_les = les_grids[col_idx]
        for ci in range(N_COLS):
            for zi in range(N_ROWS):
                val = grid_les[zi, ci]
                pidx = fs + ci * N_ROWS + (N_ROWS - 1 - zi)
                ax_les.plot(H_LES[ci], Z_LES[zi], 'k.', ms=4)
                ax_les.text(H_LES[ci], Z_LES[zi]+3, f"{val:+.2f}",
                           fontsize=5.5, ha='center', va='bottom', color='k')

        fig.colorbar(im, ax=ax_les, fraction=0.046, pad=0.04)

    fig.tight_layout()
    out_path = os.path.join(OUT_DIR, "contour_CWT90_vs_LES0.png")
    fig.savefig(out_path, dpi=180)
    plt.close(fig)
    print(f"\n  Saved: {out_path}")

    # Print per-face comparison
    print("\n=== Per-face mean Cp ===")
    print(f"  {'Face':12s}  {'CWT 90°':>8s}  {'LES 0°':>8s}")
    for face, cg, lg in zip(les_faces, cwt_grids, les_grids):
        cv = cg[np.isfinite(cg)]
        lv = lg.ravel()
        print(f"  {face:12s}  {cv.mean():+8.3f}  {lv.mean():+8.3f}")


if __name__ == "__main__":
    main()
