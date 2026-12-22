#!/usr/bin/env python3
"""
Extract pressure coefficient (Cp) time series from OpenFOAM probe output.

Replicates the logic of Stage3.cpp:
  1. Read all time directories containing 'p' files.
  2. Parse header to get number of probes automatically.
  3. Filter out spike rows (|p[3]| > SPIKE_THRESHOLD).
  4. Resample at fixed OUTPUT_FREQ by averaging within each interval.
  5. Convert to Cp = p / (0.5 * RHO * UREF^2).
  6. Save full Cp matrix to TXT and plot selected probes.
"""
import os
import numpy as np
import matplotlib.pyplot as plt

# ============================================================================
# HARD-CODED INPUTS
# ============================================================================
PROBE_FILES = [
    "/home/potsis/links/scratch/LES-DT/postProcessing/probesTPU112/0/p",
    "/home/potsis/links/scratch/LES-DT/postProcessing/probesTPU112/4.000003216780859/p",
    "/home/potsis/links/scratch/LES-DT/postProcessing/probesTPU112/7.000004427686731/p",
]

OUTPUT_FREQ = 500.0          # Hz — target output frequency for resampled Cp
RHO = 1.225                  # kg/m³ — air density
UREF = 8.0                   # m/s — reference velocity for Cp normalization
SPIKE_THRESHOLD = 500.0      # Pa — discard rows where |p[3]| > this value

SELECTED_PROBES = [0, 10, 50, 100, 150, 199]  # Probe indices to plot

OUT_DIR = "/home/potsis/links/scratch/TPU112"
# ============================================================================


def parse_probe_file(filepath):
    """
    Parse an OpenFOAM probes 'p' file.
    Returns (times, data, n_probes).
    Number of probes is determined from header lines.
    """
    n_probes = 0
    rows_time = []
    rows_data = []

    with open(filepath, "r") as f:
        for line in f:
            if line.startswith("#"):
                if line.startswith("# Probe "):
                    n_probes += 1
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            rows_time.append(float(parts[0]))
            rows_data.append([float(v) for v in parts[1:]])

    times = np.array(rows_time)
    data = np.array(rows_data)
    print(f"  Parsed {filepath}")
    print(f"    {n_probes} probes, {len(times)} time steps, "
          f"t=[{times[0]:.6f}, {times[-1]:.6f}] s")
    return times, data, n_probes


def filter_spikes(times, data, threshold, ref_col=3):
    """Remove rows where |data[ref_col]| > threshold."""
    mask = np.abs(data[:, ref_col]) < threshold
    n_removed = np.sum(~mask)
    if n_removed > 0:
        print(f"    Removed {n_removed} spike rows (|p[{ref_col}]| >= {threshold})")
    return times[mask], data[mask]


def resample_fixed_freq(times, data, freq):
    """
    Resample to fixed output frequency by averaging within each interval.
    Mirrors the C++ logic: step through time in increments of 1/freq,
    average all samples falling within each interval.
    """
    dt_out = 1.0 / freq
    t0 = times[0]
    t_end = times[-1]

    n_out = int((t_end - t0) / dt_out)
    n_probes = data.shape[1]

    times_out = np.zeros(n_out)
    data_out = np.zeros((n_out, n_probes))

    idx = 0
    for i in range(n_out):
        t_upper = t0 + (i + 1) * dt_out
        count = 0
        sum_t = 0.0
        sum_p = np.zeros(n_probes)

        while idx < len(times) and times[idx] < t_upper:
            sum_t += times[idx]
            sum_p += data[idx]
            count += 1
            idx += 1

        if count > 0:
            times_out[i] = sum_t / count
            data_out[i] = sum_p / count
        else:
            times_out[i] = t0 + (i + 0.5) * dt_out
            if i > 0:
                data_out[i] = data_out[i - 1]

    return times_out, data_out


def main():
    print("=" * 60)
    print("  Cp Time Series Extraction")
    print("=" * 60)
    q = 0.5 * RHO * UREF**2
    print(f"  Output freq:  {OUTPUT_FREQ} Hz")
    print(f"  Rho:          {RHO} kg/m³")
    print(f"  Uref:         {UREF} m/s")
    print(f"  q = 0.5*rho*U²: {q:.2f} Pa")
    print()

    all_times = []
    all_data = []
    n_probes = None

    for pfile in PROBE_FILES:
        if not os.path.isfile(pfile):
            print(f"  WARNING: {pfile} not found, skipping.")
            continue
        t, d, np_ = parse_probe_file(pfile)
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

    times, data = filter_spikes(times, data, SPIKE_THRESHOLD)
    print(f"  After filtering: {len(times)} time steps")

    print(f"\n  Resampling at {OUTPUT_FREQ} Hz...")
    times_r, data_r = resample_fixed_freq(times, data, OUTPUT_FREQ)
    print(f"  Resampled: {len(times_r)} output steps")

    cp = data_r / q
    print(f"  Converted to Cp (divided by q = {q:.2f} Pa)")

    os.makedirs(OUT_DIR, exist_ok=True)
    out_txt = os.path.join(OUT_DIR, "cp_timeseries.txt")
    print(f"\n  Writing {out_txt} ...")
    header = (f"# Cp time series — {n_probes} probes, "
              f"freq={OUTPUT_FREQ} Hz, Uref={UREF} m/s\n")
    header += (f"# Columns: time  Cp_probe0  Cp_probe1  ...  "
               f"Cp_probe{n_probes-1}\n")
    with open(out_txt, "w") as f:
        f.write(header)
        for i in range(len(times_r)):
            row = (f"{times_r[i]:.7f} " +
                   " ".join(f"{cp[i, j]:.7f}" for j in range(n_probes)))
            f.write(row + "\n")
    print(f"  Done. File size: {os.path.getsize(out_txt)/1e6:.1f} MB")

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
    fig_path = os.path.join(OUT_DIR, "timeseries.png")
    fig.savefig(fig_path, dpi=150)
    plt.close(fig)
    print(f"  Saved: {fig_path}")
    print("\n  DONE.")


if __name__ == "__main__":
    main()
