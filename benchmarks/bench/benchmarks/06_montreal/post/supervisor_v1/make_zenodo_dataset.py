#!/usr/bin/env python
"""
Assemble an open, TS-free Zenodo dataset for the Montreal urban-wind study.

Contents (two wind directions: SW and NE):
  geometry/                 city STL used in the wind tunnel / LES
  ABL_Wind_Tunnel_Data/
    Entropy_Based_Sensor_Placement/   WT probe locations + raw time series
    Profiles/                         empty-model approach-flow vertical profiles
    viewers/                          self-contained interactive 3D HTML viewers
  LES-DT/                   LES-DT probe time series (raw and Cobra-filtered)
                            plus the full 3D UMean/UPrime2Mean field zip
  README.md, LICENSE.txt, metadata.json

All published values are in PHYSICAL units (m/s and m^2/s^2). Reference velocities
used for normalisation in the paper are documented in the README but NOT applied here.
No turbulence-state information is included.
"""
import gzip
import json
import shutil
import time
from pathlib import Path

import numpy as np

# ──────────────────────────────────────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────────────────────────────────────
OUT_DIR = Path("/home/potsis/links/scratch/TS/zenodo_montreal_les_wt")

STL_SW = Path("/home/potsis/links/projects/def-statho/potsis/MeshBirthNewMontreal/"
              "constant/triSurface/Montreal_OSM_FIXED_500_Circle_MESH.stl")
STL_NE = Path("/home/potsis/links/projects/def-statho/potsis/MeshBirthNewMontreal/"
              "constant/triSurface/Montreal_OSM_FIXED_500_Circle_MESH_90.stl")

UNIFORM_DIR = Path("/home/potsis/links/scratch/DGXA/TS/Uniform")
SEC43 = Path("/home/potsis/links/scratch/TS/Section4.3")

FS_WT = 1000.0        # WT sampling rate [Hz]
WT_DURATION = None    # None = publish the full WT record; else seconds
COBRA_MIN_SPEED = 2.0     # m/s
COBRA_CONE_ANGLE = 45.0   # degrees, about the nominal wind direction +x

# Per-direction configuration
DIRECTIONS = {
    "SW": {
        "label": "SW",
        "stl": STL_SW,
        "les_dir": Path("/home/potsis/links/scratch/LES-DTA/postProcessing/probesEBSP0160"),
        "les_time_dirs": [("0", 1.0, 5.0),
                          ("5.000015878983524", 5.0 + 1e-8, 13.0)],
        "n_probes": 160,
        "wt_ts_dir": Path("/home/potsis/links/scratch/TS/WT/timeseries_txt"),
        "probe_file": SEC43 / "probes_0deg_rounded.txt",
        "coord_file": SEC43 / "probecoordinates_0deg.txt",
        "uref_wt": 7.1,
        "uref_les": 10.2,
        "uniform_sets": [
            ("set1.txt", "model_A_0deg_set_1_Trial_2_txt", 30),
            ("set2.txt", "model_A_0deg_set_2_Trial_1_txt", 56),
            ("set3.txt", "model_A_0deg_set_3_Trial_1_txt", 49),
        ],
    },
    "NE": {
        "label": "NE",
        "stl": STL_NE,
        "les_dir": Path("/home/potsis/links/scratch/LES-DTB/postProcessing/probesEBPS90128"),
        "les_time_dirs": [("0", 1.0, 9.0),
                          ("9.000004845619776", 9.0 + 1e-8, 13.0)],
        "n_probes": 128,
        "wt_ts_dir": Path("/home/potsis/links/scratch/TS/WT/timeseries_txt_90"),
        "probe_file": SEC43 / "probes_90deg_rounded.txt",
        "coord_file": SEC43 / "probecoordinates_90deg.txt",
        "uref_wt": 7.1,
        "uref_les": 10.2,
        "uniform_sets": [
            ("set1_90.txt", "model_A_90deg_set_1_Trial_1_txt", 56),
            ("set2_90.txt", "model_A_90deg_set_2_Trial_1_txt", 56),
        ],
    },
}

STAT_KEYS = ["U", "V", "W", "uu", "vv", "ww", "k", "TI"]


# ──────────────────────────────────────────────────────────────────────────────
# Readers / helpers
# ──────────────────────────────────────────────────────────────────────────────

def build_probe_to_theodore_map(probe_file, coord_file):
    """Map EBSP probe index -> line number (Theodore id) in the WT coord file."""
    unique_lines = [l.strip() for l in probe_file.read_text().splitlines()[1:] if l.strip()]
    coord_lines = [l.strip() for l in coord_file.read_text().splitlines()[1:] if l.strip()]
    coord_to_theo = {}
    for i, line in enumerate(coord_lines):
        if line not in coord_to_theo:
            coord_to_theo[line] = i + 1
    return unique_lines, [coord_to_theo.get(line) for line in unique_lines]


def parse_les_probe_file(fpath, n_probes, t_min, t_max):
    """Parse an OpenFOAM `probes` U file. Returns (times, U[n_times, n_probes, 3])."""
    times, U_all = [], []
    with open(fpath) as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith('#'):
                continue
            parts = s.replace('(', '').replace(')', '').split()
            t = float(parts[0])
            if t < t_min or t > t_max:
                continue
            times.append(t)
            U_all.append(np.array(parts[1:], dtype=float).reshape(n_probes, 3))
    return np.array(times), np.array(U_all)


def load_les_timeseries(cfg):
    """Concatenate the LES probe record across its time folders. Returns (times, U, fs)."""
    all_t, all_U = [], []
    for sub, tmin, tmax in cfg["les_time_dirs"]:
        fpath = cfg["les_dir"] / sub / "U"
        t, U = parse_les_probe_file(fpath, cfg["n_probes"], tmin, tmax)
        if len(t):
            all_t.append(t)
            all_U.append(U)
    times = np.concatenate(all_t)
    U = np.concatenate(all_U, axis=0)
    order = np.argsort(times)
    times, U = times[order], U[order]
    fs = 1.0 / np.median(np.diff(times))
    return times, U, fs


def load_wt_raw(wt_ts_dir, theo):
    """Load a raw WT time series (U,V,W) in m/s. Full record. Returns (N,3) or None."""
    fname = wt_ts_dir / f"{theo}.txt"
    if theo is None or not fname.exists():
        return None
    mr = int(WT_DURATION * FS_WT) if WT_DURATION else None
    ts = np.loadtxt(fname, skiprows=1, max_rows=mr)
    return ts if ts.ndim == 2 and ts.shape[0] > 100 else None


def apply_cobra_filter(U_ts):
    """Cobra constraints: |U| >= 2 m/s and angle to +x <= 45 deg. Returns (U_valid, mask)."""
    Umag = np.linalg.norm(U_ts, axis=1)
    speed_ok = Umag >= COBRA_MIN_SPEED
    cos_a = np.clip(U_ts[:, 0] / np.maximum(Umag, 1e-10), -1.0, 1.0)
    cone_ok = np.degrees(np.arccos(cos_a)) <= COBRA_CONE_ANGLE
    valid = speed_ok & cone_ok
    return U_ts[valid], valid


def compute_stats(U_ts, drop_zeros=False):
    """Physical turbulence statistics. TI = sqrt(uu)/|mean streamwise U| (paper Iu)."""
    if U_ts is None or len(U_ts) < 50:
        return None
    if drop_zeros:
        U_ts = U_ts[np.linalg.norm(U_ts, axis=1) > 0.01]
        if len(U_ts) < 50:
            return None
    u, v, w = U_ts[:, 0], U_ts[:, 1], U_ts[:, 2]
    Um, Vm, Wm = u.mean(), v.mean(), w.mean()
    uf, vf, wf = u - Um, v - Vm, w - Wm
    uu, vv, ww = np.mean(uf * uf), np.mean(vf * vf), np.mean(wf * wf)
    k = 0.5 * (uu + vv + ww)
    TI = np.sqrt(uu) / abs(Um) if abs(Um) > 0.3 else np.nan
    return {"U": Um, "V": Vm, "W": Wm, "uu": uu, "vv": vv, "ww": ww,
            "k": k, "TI": TI, "N": len(U_ts)}


def save_ts_gz(path, t, U):
    """Write a gzip CSV time series: columns t_s, U, V, W (m/s)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    arr = np.column_stack([t, U])
    with gzip.open(path, "wt") as f:
        f.write("t_s,U_mps,V_mps,W_mps\n")
        np.savetxt(f, arr, fmt=["%.5f", "%.5f", "%.5f", "%.5f"], delimiter=",")


# ──────────────────────────────────────────────────────────────────────────────
# City-probe products (WT + LES-DT) for one direction
# ──────────────────────────────────────────────────────────────────────────────

def build_city_probes(dkey, cfg):
    print(f"\n=== {dkey}: city probes ===")
    rounded_lines, theo_map = build_probe_to_theodore_map(cfg["probe_file"], cfg["coord_file"])
    n = cfg["n_probes"]
    rounded_lines = rounded_lines[:n]

    print("  loading LES probe record ...")
    t0 = time.time()
    les_t, les_U, les_fs = load_les_timeseries(cfg)
    les_t = les_t - les_t[0]  # start the published clock at 0 s
    print(f"    {les_U.shape[0]} steps, fs={les_fs:.0f} Hz, {time.time()-t0:.0f}s")

    wt_ts_root = OUT_DIR / "ABL_Wind_Tunnel_Data" / "Entropy_Based_Sensor_Placement" / dkey / "timeseries"
    les_raw_root = OUT_DIR / "LES-DT" / dkey / "timeseries_raw"
    les_flt_root = OUT_DIR / "LES-DT" / dkey / "timeseries_filtered"

    loc_rows = []
    for i in range(n):
        x, y, z = [float(v) for v in rounded_lines[i].split(",")]
        pid = f"{i:03d}"

        # LES raw + filtered
        les_i = les_U[:, i, :]
        les_filt, mask = apply_cobra_filter(les_i)
        save_ts_gz(les_raw_root / f"probe_{pid}.csv.gz", les_t, les_i)
        save_ts_gz(les_flt_root / f"probe_{pid}.csv.gz", les_t[mask], les_filt)

        # WT raw
        theo = theo_map[i]
        wt = load_wt_raw(cfg["wt_ts_dir"], theo)
        if wt is not None:
            twt = np.arange(wt.shape[0]) / FS_WT
            save_ts_gz(wt_ts_root / f"probe_{pid}.csv.gz", twt, wt)

        loc_rows.append({"probe_id": pid, "x_m": x, "y_m": y, "z_m": z, "wt_file_id": theo})

    _write_csv(OUT_DIR / "ABL_Wind_Tunnel_Data" / "Entropy_Based_Sensor_Placement" / dkey / "probe_locations.csv",
               ["probe_id", "x_m", "y_m", "z_m", "wt_file_id"], loc_rows)
    print(f"  wrote {n} probes (WT raw + LES raw/filtered)")


# ──────────────────────────────────────────────────────────────────────────────
# Uniform approach-flow profiles for one direction
# ──────────────────────────────────────────────────────────────────────────────

def build_uniform_profiles(dkey, cfg):
    print(f"\n=== {dkey}: uniform approach-flow profiles ===")
    ts_root = OUT_DIR / "ABL_Wind_Tunnel_Data" / "Profiles" / dkey / "timeseries"
    stat_rows, station_rows = [], []
    station_of = {}
    next_station = 1

    for coord_name, ts_dirname, n_probes in cfg["uniform_sets"]:
        coord_file = UNIFORM_DIR / coord_name
        ts_dir = UNIFORM_DIR / ts_dirname
        if not coord_file.exists() or not ts_dir.exists():
            print(f"  WARNING missing {coord_name} / {ts_dirname}, skipping")
            continue
        coords = np.loadtxt(coord_file, skiprows=1)[:n_probes]
        for j in range(len(coords)):
            x, y, z = (round(float(coords[j, 0]), 3),
                       round(float(coords[j, 1]), 3),
                       round(float(coords[j, 2]), 3))
            fname = ts_dir / f"{j+1}.000 (Ve).txt"
            if not fname.exists():
                continue
            ts = np.loadtxt(fname, skiprows=1)
            key = (x, y)
            if key not in station_of:
                station_of[key] = next_station
                station_rows.append({"station_id": station_of[key], "x_m": x, "y_m": y})
                next_station += 1
            sid = station_of[key]

            s = compute_stats(ts, drop_zeros=True)
            if s is not None:
                row = {"station_id": sid, "x_m": x, "y_m": y, "z_m": z}
                row.update({kkey: s[kkey] for kkey in STAT_KEYS})
                stat_rows.append(row)

            tt = np.arange(ts.shape[0]) / FS_WT
            save_ts_gz(ts_root / f"station{sid:02d}_z{int(round(z*1000)):04d}mm.csv.gz", tt, ts)

    prof = OUT_DIR / "ABL_Wind_Tunnel_Data" / "Profiles" / dkey
    _write_csv(prof / "profile_stations.csv",
               ["station_id", "x_m", "y_m"], station_rows)
    _write_csv(prof / "profiles_statistics.csv",
               ["station_id", "x_m", "y_m", "z_m"] + STAT_KEYS, stat_rows)
    print(f"  wrote {len(station_rows)} stations, {len(stat_rows)} profile points")


# ──────────────────────────────────────────────────────────────────────────────
# CSV writers
# ──────────────────────────────────────────────────────────────────────────────

def _fmt(v):
    if isinstance(v, float):
        return "" if np.isnan(v) else f"{v:.6g}"
    return "" if v is None else str(v)


def _write_csv(path, cols, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        f.write(",".join(cols) + "\n")
        for r in rows:
            f.write(",".join(_fmt(r.get(c)) for c in cols) + "\n")


# ──────────────────────────────────────────────────────────────────────────────
# Geometry
# ──────────────────────────────────────────────────────────────────────────────

def copy_geometry():
    gdir = OUT_DIR / "geometry"
    gdir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(STL_SW, gdir / "Montreal_city_SW.stl")
    shutil.copy2(STL_NE, gdir / "Montreal_city_NE.stl")
    (gdir / "geometry_info.txt").write_text(
        "City geometry used for the wind-tunnel model and the LES digital twin.\n\n"
        "Montreal_city_SW.stl   geometry orientation for the SW wind case\n"
        "Montreal_city_NE.stl   geometry orientation for the NE wind case\n\n"
        "Units: metres (model scale). In both cases the oncoming wind is aligned with +x.\n"
    )
    print("geometry copied")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    copy_geometry()
    for dkey, cfg in DIRECTIONS.items():
        build_city_probes(dkey, cfg)
        build_uniform_profiles(dkey, cfg)
    print(f"\nData products assembled under: {OUT_DIR}")
    print("Next: run make_viewers.py, make_readme.py, make_les_field_zip.py")


if __name__ == "__main__":
    main()
