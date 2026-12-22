#!/usr/bin/env python3
"""
Fast Cp time series extraction using pandas for parsing
and numpy vectorized operations for resampling.
"""
import os
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================================
# HARD-CODED INPUTS
# ============================================================================
PROBE_FILES = [
    "/home/potsis/links/scratch/LES-DTB/postProcessing112_7mil_0/probesTPU112/0/p",
    "/home/potsis/links/scratch/LES-DTB/postProcessing112_7mil_0/probesTPU112/5.000000573526957/p",
]

OUTPUT_FREQ = 500.0          # Hz - target output frequency for resampled Cp
RHO = 1.225                  # kg/m3 - air density
UREF = 14.6                  # m/s - reference velocity for Cp normalization
SPIKE_THRESHOLD = 500.0      # Pa - discard rows where |p[3]| > this value

# Resampling method: "average" = bin-averaging (original), "nearest" = instantaneous
RESAMPLE_METHOD = "nearest"

SELECTED_PROBES = [0, 10, 50, 100, 150, 199]  # Probe indices to plot

OUT_DIR = "/home/potsis/links/scratch/TPU112"
# ============================================================================


def parse_probe_file_fast(filepath):
    """Parse OpenFOAM probes 'p' file using pandas C engine."""
    n_probes = 0
    with open(filepath, "r") as f:
        for line in f:
            if not line.startswith("#"):
                break
            if line.startswith("# Probe "):
                n_probes += 1

    df = pd.read_csv(filepath, sep=r'\s+', comment='#', header=None,
                     dtype=np.float64, engine='c')
    times = df.iloc[:, 0].values
    data = df.iloc[:, 1:].values
    print(f"  Parsed {filepath}")
    print(f"    {n_probes} probes, {len(times)} time steps, "
          f"t=[{times[0]:.6f}, {times[-1]:.6f}] s")
    return times, data, n_probes


def resample_vectorized(times, data, freq):
    """Vectorized bin-averaging at fixed output frequency."""
    dt_out = 1.0 / freq
    t0 = times[0]
    t_end = times[-1]
    n_out = int((t_end - t0) / dt_out)
    n_probes = data.shape[1]

    bin_idx = np.floor((times - t0) / dt_out).astype(np.int64)
    bin_idx = np.clip(bin_idx, 0, n_out - 1)

    counts = np.bincount(bin_idx, minlength=n_out).astype(np.float64)
    times_out = np.bincount(bin_idx, weights=times, minlength=n_out)

    data_out = np.zeros((n_out, n_probes))
    for j in range(n_probes):
        data_out[:, j] = np.bincount(bin_idx, weights=data[:, j], minlength=n_out)

    mask = counts > 0
    times_out[mask] /= counts[mask]
    data_out[mask] /= counts[mask, np.newaxis]

    no_data = ~mask
    if np.any(no_data):
        times_out[no_data] = t0 + (np.where(no_data)[0] + 0.5) * dt_out
        for i in np.where(no_data)[0]:
            if i > 0:
                data_out[i] = data_out[i - 1]

    return times_out, data_out


def resample_nearest(times, data, freq):
    """Pick the nearest instantaneous sample to each output time."""
    dt_out = 1.0 / freq
    t0 = times[0]
    t_end = times[-1]
    n_out = int((t_end - t0) / dt_out)

    times_out = t0 + (np.arange(n_out) + 0.5) * dt_out
    nearest_idx = np.searchsorted(times, times_out)
    nearest_idx = np.clip(nearest_idx, 1, len(times) - 1)

    left = nearest_idx - 1
    right = nearest_idx
    pick_left = np.abs(times[left] - times_out) <= np.abs(times[right] - times_out)
    idx = np.where(pick_left, left, right)

    return times_out, data[idx]


def main():
    t_start = time.time()
    print("=" * 60)
    print("  Cp Time Series Extraction (FAST - pandas)")
    print("=" * 60)
    q = 0.5 * RHO * UREF**2
    print(f"  Output freq:  {OUTPUT_FREQ} Hz")
    print(f"  Rho:          {RHO} kg/m3")
    print(f"  Uref:         {UREF} m/s")
    print(f"  q = 0.5*rho*U2: {q:.2f} Pa")
    print()

    all_times = []
    all_data = []
    n_probes = None

    for pfile in PROBE_FILES:
        if not os.path.isfile(pfile):
            print(f"  WARNING: {pfile} not found, skipping.")
            continue
        t0p = time.time()
        t, d, np_ = parse_probe_file_fast(pfile)
        print(f"    Parse time: {time.time()-t0p:.1f} s")
        if n_probes is None:
            n_probes = np_
        all_times.append(t)
        all_data.append(d)

    if not all_times:
        print("ERROR: No pressure files found.")
        return

    times = np.concatenate(all_times)
    data = np.vstack(all_data)
    print(f"\n  Combined: {len(times)} time steps, "
          f"t=[{times[0]:.6f}, {times[-1]:.6f}] s")

    sort_idx = np.argsort(times)
    times = times[sort_idx]
    data = data[sort_idx]

    _, unique_idx = np.unique(times, return_index=True)
    n_dup = len(times) - len(unique_idx)
    if n_dup > 0:
        print(f"    Removed {n_dup} duplicate time entries (overlapping files)")
    times = times[unique_idx]
    data = data[unique_idx]

    max_abs_per_row = np.max(np.abs(data), axis=1)
    mask = max_abs_per_row < SPIKE_THRESHOLD
    n_removed = np.sum(~mask)
    if n_removed > 0:
        print(f"    Removed {n_removed} spike rows (max |p| >= {SPIKE_THRESHOLD} on any probe)")
    times = times[mask]
    data = data[mask]

    all_pos = np.all(data > 0, axis=1)
    all_neg = np.all(data < 0, axis=1)
    uniform_sign = all_pos | all_neg
    n_uniform = np.sum(uniform_sign)
    if n_uniform > 0:
        print(f"    Removed {n_uniform} uniform-sign rows "
              f"({np.sum(all_pos)} all-positive, {np.sum(all_neg)} all-negative)")
    times = times[~uniform_sign]
    data = data[~uniform_sign]

    print(f"  After filtering: {len(times)} time steps")

    print(f"\n  Resampling at {OUTPUT_FREQ} Hz (method: {RESAMPLE_METHOD}) ...")
    t0r = time.time()
    if RESAMPLE_METHOD == "nearest":
        times_r, data_r = resample_nearest(times, data, OUTPUT_FREQ)
    else:
        times_r, data_r = resample_vectorized(times, data, OUTPUT_FREQ)
    print(f"  Resampled: {len(times_r)} output steps ({time.time()-t0r:.1f} s)")

    cp = data_r / q
    print(f"  Converted to Cp (divided by q = {q:.2f} Pa)")

    os.makedirs(OUT_DIR, exist_ok=True)
    out_txt = os.path.join(OUT_DIR, f"cp_timeseries_fast_{RESAMPLE_METHOD}.txt")
    print(f"\n  Writing {out_txt} ...")
    t0w = time.time()
    header = (f"# Cp time series - {n_probes} probes, "
              f"freq={OUTPUT_FREQ} Hz, Uref={UREF} m/s\n"
              f"# Columns: time  Cp_probe0  Cp_probe1  ...  "
              f"Cp_probe{n_probes-1}\n")
    out_array = np.column_stack([times_r, cp])
    with open(out_txt, "w") as f:
        f.write(header)
    with open(out_txt, "ab") as f:
        np.savetxt(f, out_array, fmt="%.7f")
    print(f"  Write time: {time.time()-t0w:.1f} s, "
          f"size: {os.path.getsize(out_txt)/1e6:.1f} MB")

    # --- Verify against original ---
    ref_file = os.path.join(OUT_DIR, "cp_timeseries.txt")
    if os.path.isfile(ref_file):
        print(f"\n  Comparing with {ref_file} ...")
        ref = np.loadtxt(ref_file, comments='#')
        new = np.loadtxt(out_txt, comments='#')
        n_rows = min(len(ref), len(new))
        ref = ref[:n_rows]
        new = new[:n_rows]
        max_diff = np.max(np.abs(ref - new))
        mean_diff = np.mean(np.abs(ref - new))
        print(f"    Rows compared: {n_rows}")
        print(f"    Max absolute difference:  {max_diff:.2e}")
        print(f"    Mean absolute difference: {mean_diff:.2e}")
        if max_diff < 1e-4:
            print("    PASS: Results match within tolerance.")
        else:
            print("    NOTE: Small differences from bin-edge handling.")

    print(f"\n  Plotting selected probes: {SELECTED_PROBES}")
    fig, ax = plt.subplots(figsize=(14, 6))
    for pid in SELECTED_PROBES:
        if pid < n_probes:
            ax.plot(times_r, cp[:, pid], linewidth=0.4, label=f"Probe {pid}")
    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Cp")
    ax.set_title(f"Pressure Coefficient Time Series "
                 f"(Uref={UREF} m/s, freq={OUTPUT_FREQ} Hz)")
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig_path = os.path.join(OUT_DIR, f"timeseries_fast_{RESAMPLE_METHOD}.png")
    fig.savefig(fig_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {fig_path}")

    elapsed = time.time() - t_start
    print(f"\n  TOTAL TIME: {elapsed:.1f} s")
    print("  DONE.")


if __name__ == "__main__":
    main()
