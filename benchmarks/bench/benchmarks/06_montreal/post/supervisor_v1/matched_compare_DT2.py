#!/usr/bin/env python
"""
Section 4.3 — TEMPORALLY-MATCHED LES vs WT comparison (SW, LES-DT2 inflow).

Same methodology as the paper's authoritative matched_compare.py but using
the new LES-DT2 results at:
    /home/potsis/links/scratch/LES-DT2/postProcessing/probesEBSP0160

LES-DT2 has a single time directory (no split), 160 probes (SW), t ~ 0 to 10.1 s.

Outputs (this directory)
------------------------
  correlation_U_Iu_matched.png    : 1:1 correlation of U, Iu, uu
  violins_AE_vs_NMAE_matched.png  : AE / NMAE / NRMSE violins per TS
  summary.txt                     : per-sensor f_eff + baseline-vs-matched metrics
"""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ══════════════════════════════════════════════════════════════════════════════
# Configuration (SW — LES-DT2)
# ══════════════════════════════════════════════════════════════════════════════
OUT_DIR = Path("/home/potsis/links/scratch/TS1/Section4.3/timeseries_DT2")

LES_FILE = Path("/home/potsis/links/scratch/LES-DT2/postProcessing_Montreal_0_DTv2_it7/probesEBSP0160/0/U")

WT_TS_DIR = Path("/home/potsis/links/scratch/TS1/WT/timeseries_txt")
PROBE_FILE = Path("/home/potsis/links/scratch/TS1/Section4.3/probes_0deg_rounded.txt")
PROBE_COORD_FILE = Path("/home/potsis/links/scratch/TS1/Section4.3/probecoordinates_0deg.txt")

# WT reference given by the user. LES reference from the it7 empty-domain incident
# profile (post_DTv2_hyb_zm_s16_D23_it7/incident_probesIncident.csv) at the height
# where the CWT profile equals 8.4 m/s (z ~ 26 mm, interpolated between 20 and 30 mm).
UREF_WT = 8.4
UREF_LES = 8.41
FS_WT = 1000
T_LES_START = 1.0

COBRA_MIN_SPEED = 2.0
COBRA_CONE_ANGLE = 45.0

N_PROBES = 160
N_PER_STATE = 40
STATE_NAMES = ["1C-O", "1C-A", "2C-O", "2C-A"]
STATE_COLORS = [
    np.array([0.85, 0.15, 0.15]),
    np.array([0.85, 0.45, 0.15]),
    np.array([0.15, 0.70, 0.15]),
    np.array([0.15, 0.35, 0.85]),
]

plt.rcParams.update({'font.family': 'serif', 'font.size': 10,
                     'figure.dpi': 150, 'savefig.dpi': 150,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': 0.05,
                     'axes.spines.top': False, 'axes.spines.right': False})


# ══════════════════════════════════════════════════════════════════════════════
# Probe -> (state, rank)
# ══════════════════════════════════════════════════════════════════════════════

def state_rank(pi):
    si = pi // N_PER_STATE
    rank = pi % N_PER_STATE + 1
    return si, rank


# ══════════════════════════════════════════════════════════════════════════════
# Data loading
# ══════════════════════════════════════════════════════════════════════════════

def build_probe_to_theodore_map():
    unique_lines = [l.strip() for l in PROBE_FILE.read_text().splitlines()[1:] if l.strip()]
    coord_lines = [l.strip() for l in PROBE_COORD_FILE.read_text().splitlines()[1:] if l.strip()]
    coord_to_theo = {}
    for i, line in enumerate(coord_lines):
        if line not in coord_to_theo:
            coord_to_theo[line] = i + 1
    return [coord_to_theo.get(line) for line in unique_lines]


def parse_les_probe_file(fpath, t_min, t_max):
    lines = fpath.read_text().splitlines()
    times, U_all = [], []
    for line in lines:
        if line.strip().startswith('#') or not line.strip():
            continue
        parts = line.replace('(', '').replace(')', '').split()
        t = float(parts[0])
        if t < t_min or t > t_max:
            continue
        times.append(t)
        vels = np.array([float(x) for x in parts[1:]]).reshape(N_PROBES, 3)
        U_all.append(vels)
    return np.array(times), np.array(U_all)


def load_les_timeseries():
    print("  Loading LES-DT2 (single directory)...")
    t_max_les = 100.0
    times, U = parse_les_probe_file(LES_FILE, t_min=T_LES_START, t_max=t_max_les)
    print(f"    {len(times)} steps, t=[{times[0]:.3f}, {times[-1]:.3f}] s")
    return times, U


def load_wt_timeseries_raw(theo_num, n_max):
    fname = WT_TS_DIR / f"{theo_num}.txt"
    if not fname.exists():
        return None
    ts = np.loadtxt(fname, skiprows=1, max_rows=n_max)
    if ts.shape[0] < 100:
        return None
    return ts


def remove_wt_zeros(wt_raw):
    Umag = np.sqrt(wt_raw[:, 0]**2 + wt_raw[:, 1]**2 + wt_raw[:, 2]**2)
    valid = Umag > 0.01
    return valid


def cobra_mask(U_ts):
    Umag = np.sqrt(U_ts[:, 0]**2 + U_ts[:, 1]**2 + U_ts[:, 2]**2)
    speed_ok = Umag >= COBRA_MIN_SPEED
    probe_axis = np.array([1.0, 0.0, 0.0])
    cos_angle = np.clip((U_ts @ probe_axis) / np.maximum(Umag, 1e-10), -1.0, 1.0)
    angle_deg = np.degrees(np.arccos(cos_angle))
    cone_ok = angle_deg <= COBRA_CONE_ANGLE
    return speed_ok & cone_ok


def nearest_indices(t_query, t_ref):
    idx = np.searchsorted(t_ref, t_query)
    idx = np.clip(idx, 1, len(t_ref) - 1)
    left = t_ref[idx - 1]
    right = t_ref[idx]
    choose_left = (t_query - left) <= (right - t_query)
    idx = idx - choose_left.astype(int)
    return np.clip(idx, 0, len(t_ref) - 1)


# ══════════════════════════════════════════════════════════════════════════════
# Statistics
# ══════════════════════════════════════════════════════════════════════════════

def compute_stats(U_ts, Uref):
    if len(U_ts) < 50:
        return None
    u, v, w = U_ts[:, 0], U_ts[:, 1], U_ts[:, 2]
    U_mean, V_mean, W_mean = np.mean(u), np.mean(v), np.mean(w)
    u_f, v_f, w_f = u - U_mean, v - V_mean, w - W_mean
    uu = np.mean(u_f**2); vv = np.mean(v_f**2); ww = np.mean(w_f**2)
    uv = np.mean(u_f * v_f); uw = np.mean(u_f * w_f)
    k = 0.5 * (uu + vv + ww)
    Iu = np.sqrt(uu) / abs(U_mean) if abs(U_mean) > 0.5 else np.nan
    return {
        'U': U_mean / Uref, 'V': V_mean / Uref, 'W': W_mean / Uref,
        'uu': uu / Uref**2, 'vv': vv / Uref**2, 'ww': ww / Uref**2,
        'uv': uv / Uref**2, 'uw': uw / Uref**2, 'k': k / Uref**2,
        'Iu': Iu,
    }


def compute_r2(x, y):
    if len(x) < 3:
        return np.nan
    ss_res = np.sum((y - x)**2)
    ss_tot = np.sum((x - x.mean())**2)
    return 1 - ss_res / max(ss_tot, 1e-30)


def compute_nrmse_pct(x, y):
    if len(x) < 3:
        return np.nan
    rmse = np.sqrt(np.mean((y - x)**2))
    return rmse / max(x.max() - x.min(), 1e-30) * 100


def compute_mae(x, y):
    if len(x) < 3:
        return np.nan
    return np.mean(np.abs(y - x))


# ══════════════════════════════════════════════════════════════════════════════
# Plots
# ══════════════════════════════════════════════════════════════════════════════

def _draw_hist_violin(ax, si, values, color, max_hw=0.4, nbins=50):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if len(values) == 0:
        return
    vmin, vmax = float(values.min()), float(values.max())
    if vmax <= vmin:
        ax.plot([si - 0.05, si + 0.05], [vmin, vmin], color=color, lw=2, zorder=4)
        return
    edges = np.linspace(vmin, vmax, nbins + 1)
    counts, _ = np.histogram(values, bins=edges)
    centers = 0.5 * (edges[:-1] + edges[1:])
    cmax = counts.max()
    if cmax == 0:
        return
    hw = max_hw * counts / cmax
    y = np.concatenate([[vmin], centers, [vmax]])
    wv = np.concatenate([[0.0], hw, [0.0]])
    ax.fill_betweenx(y, si - wv, si + wv, color=color, alpha=0.55,
                     linewidth=0.8, edgecolor=color, zorder=3)
    m, s = values.mean(), values.std()
    ax.errorbar(si, m, yerr=s, fmt='o', color='k', ms=4, capsize=4, capthick=1.2, zorder=6)


def plot_violins(results):
    params = ['U', 'Iu', 'uu']
    fig, axes = plt.subplots(3, 3, figsize=(14, 11))
    for col, param in enumerate(params):
        for row, (metric_name, ylabel) in enumerate([
                ('AE', '|LES − WT|'),
                ('NMAE', '|LES − WT| / |WT|'),
                ('NRMSE', 'RMSE / (max−min)')]):
            ax = axes[row, col]
            for si in range(4):
                sr = [r for r in results if r['state_idx'] == si
                      and r['wt'] is not None and r['les'] is not None
                      and r['wt'].get(param) is not None
                      and r['les'].get(param) is not None
                      and not np.isnan(r['wt'][param])
                      and not np.isnan(r['les'][param])]
                if metric_name in ('NMAE', 'NRMSE'):
                    sr = [r for r in sr if abs(r['wt'][param]) > 1e-6]
                if not sr:
                    continue
                if metric_name == 'AE':
                    errors = np.array([abs(r['les'][param] - r['wt'][param]) for r in sr])
                elif metric_name == 'NMAE':
                    errors = np.array([abs(r['les'][param] - r['wt'][param]) / abs(r['wt'][param])
                                       for r in sr])
                else:
                    wt_vals = np.array([r['wt'][param] for r in sr])
                    les_vals = np.array([r['les'][param] for r in sr])
                    val_range = max(wt_vals.max() - wt_vals.min(), 1e-30)
                    errors = np.abs(les_vals - wt_vals) / val_range
                _draw_hist_violin(ax, si, errors, STATE_COLORS[si])
            ax.set_xticks(range(4))
            ax.set_xticklabels(STATE_NAMES)
            ax.set_xlim(-0.6, 3.6)
            ax.set_ylabel(ylabel)
            ax.set_title(f"{param} — {metric_name} (LES-DT2 matched)", fontsize=11, fontweight='bold')
            if metric_name == 'NMAE' and param in ('U', 'Iu'):
                ax.set_ylim(0, 1.75)
                ax.set_yticks(np.arange(0, 1.76, 0.25))
            elif metric_name == 'NRMSE' and param in ('U', 'Iu'):
                ax.set_ylim(0, 0.5)
            else:
                ax.set_ylim(bottom=0)
            ax.grid(axis='y', alpha=0.3)
    plt.suptitle("Temporally-matched LES-DT2 vs WT (SW, equal sample count per sensor)",
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    fig.savefig(OUT_DIR / "violins_AE_vs_NMAE_matched.png")
    plt.close(fig)
    print("  Saved: violins_AE_vs_NMAE_matched.png")


def plot_correlation(results):
    params = ['U', 'Iu', 'uu']
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5))
    for ax, param in zip(axes, params):
        for si in range(4):
            sr = [r for r in results if r['state_idx'] == si
                  and r['wt'] is not None and r['les'] is not None
                  and r['wt'].get(param) is not None
                  and r['les'].get(param) is not None
                  and not np.isnan(r['wt'][param])
                  and not np.isnan(r['les'][param])]
            if not sr:
                continue
            wt_v = np.array([r['wt'][param] for r in sr])
            les_v = np.array([r['les'][param] for r in sr])
            ax.scatter(wt_v, les_v, c=[STATE_COLORS[si]], s=35,
                       edgecolors='k', linewidths=0.3, alpha=0.7,
                       label=STATE_NAMES[si], zorder=5)

        all_pairs = [(r['wt'][param], r['les'][param]) for r in results
                     if r['wt'] is not None and r['les'] is not None
                     and r['wt'].get(param) is not None
                     and r['les'].get(param) is not None
                     and not np.isnan(r['wt'][param])
                     and not np.isnan(r['les'][param])]
        if all_pairs:
            wt_a = np.array([p[0] for p in all_pairs])
            les_a = np.array([p[1] for p in all_pairs])
            vmin, vmax = min(wt_a.min(), les_a.min()), max(wt_a.max(), les_a.max())
            margin = (vmax - vmin) * 0.05
            ax.plot([vmin - margin, vmax + margin], [vmin - margin, vmax + margin],
                    'k--', lw=1, alpha=0.5)
            ax.set_xlim(vmin - margin, vmax + margin)
            ax.set_ylim(vmin - margin, vmax + margin)
            ax.set_aspect('equal')

            r2 = compute_r2(wt_a, les_a)
            nrmse = compute_nrmse_pct(wt_a, les_a)
            mae = compute_mae(wt_a, les_a)
            metrics_text = f"ALL:  R²={r2:.3f}  NRMSE={nrmse:.1f}%  MAE={mae:.4f}\n"
            for si in range(4):
                sr = [r for r in results if r['state_idx'] == si
                      and r['wt'] is not None and r['les'] is not None
                      and r['wt'].get(param) is not None
                      and r['les'].get(param) is not None
                      and not np.isnan(r['wt'][param])
                      and not np.isnan(r['les'][param])]
                if len(sr) < 2:
                    continue
                wt_s = np.array([r['wt'][param] for r in sr])
                les_s = np.array([r['les'][param] for r in sr])
                metrics_text += (f"{STATE_NAMES[si]}:  R²={compute_r2(wt_s, les_s):.3f}  "
                                 f"NRMSE={compute_nrmse_pct(wt_s, les_s):.1f}%  "
                                 f"MAE={compute_mae(wt_s, les_s):.4f}\n")
            ax.text(0.03, 0.97, metrics_text.strip(), transform=ax.transAxes,
                    fontsize=7, verticalalignment='top', fontfamily='monospace',
                    bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

        ax.set_xlabel(f"WT {param}", fontsize=11)
        ax.set_ylabel(f"LES-DT2 matched {param}", fontsize=11)
        ax.set_title(f"{param}", fontsize=13, fontweight="bold")
        ax.legend(fontsize=8, loc='lower right')

    plt.suptitle("1:1 Correlation — U, Iu and uu — LES-DT2 vs WT (SW, temporally matched)",
                 fontsize=14, fontweight="bold")
    plt.tight_layout()
    fig.savefig(OUT_DIR / "correlation_U_Iu_matched.png")
    plt.close(fig)
    print("  Saved: correlation_U_Iu_matched.png")


# ══════════════════════════════════════════════════════════════════════════════
# Summary
# ══════════════════════════════════════════════════════════════════════════════

def _metrics(results, key, param):
    sr = [r for r in results if r['wt'] is not None and r[key] is not None
          and r['wt'].get(param) is not None and r[key].get(param) is not None
          and not np.isnan(r['wt'][param]) and not np.isnan(r[key][param])]
    if len(sr) < 3:
        return (np.nan, np.nan, np.nan, len(sr))
    x = np.array([r['wt'][param] for r in sr])
    y = np.array([r[key][param] for r in sr])
    return (compute_r2(x, y), compute_nrmse_pct(x, y), compute_mae(x, y), len(sr))


def write_summary(results, duration):
    params = ['U', 'V', 'W', 'uu', 'uv', 'uw', 'k', 'Iu']
    with open(OUT_DIR / "summary.txt", 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("  TEMPORALLY-MATCHED LES-DT2 vs WT COMPARISON (SW)\n")
        f.write("  LES-DT2 resampled onto WT valid-time stamps (nearest neighbour) -> equal N\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"  LES source: {LES_FILE}\n")
        f.write(f"  Uref_WT = {UREF_WT} m/s   Uref_LES = {UREF_LES} m/s\n")
        f.write(f"  Matched duration: {duration:.4f} s\n")
        f.write("  Cobra constraints on LES: |U| >= "
                f"{COBRA_MIN_SPEED} m/s, cone <= {COBRA_CONE_ANGLE} deg, axis [1,0,0]\n")
        f.write("  WT filtering: dropout removal (|U| < 0.01 m/s)\n\n")

        f.write("-" * 80 + "\n")
        f.write("  PER-SENSOR EFFECTIVE SAMPLING FREQUENCY (f_eff = N_matched / duration)\n")
        f.write("-" * 80 + "\n")
        f.write(f"{'Probe':>5} {'State':<6} {'rank':>4} {'N_WT':>6} {'N_LESfilt':>9} "
                f"{'N_match':>8} {'f_eff[Hz]':>10} {'LES_keep':>9} {'WT_drop':>8}\n")
        for r in results:
            f.write(f"{r['probe']:5d} {STATE_NAMES[r['state_idx']]:<6} {r['rank']:4d} "
                    f"{r['n_wt']:6d} {r['n_les_filt']:9d} {r['n_match']:8d} "
                    f"{r['f_eff']:10.2f} {r['les_keep_frac']:8.1%} {r['wt_dropout']:7.1%}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("  f_eff per state (mean +/- std)\n")
        f.write("-" * 80 + "\n")
        for si in range(4):
            fe = [r['f_eff'] for r in results if r['state_idx'] == si]
            if fe:
                f.write(f"  {STATE_NAMES[si]:<6}: {np.mean(fe):7.2f} +/- {np.std(fe):6.2f} Hz "
                        f"(n={len(fe)})\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("  FILTERING IMPACT\n")
        f.write("-" * 80 + "\n")
        f.write(f"{'State':<8} {'N':>3} {'LES_keep':>10} {'LES_keep_min':>13} {'WT_dropout':>11}\n")
        for si in range(4):
            sr = [r for r in results if r['state_idx'] == si]
            if not sr:
                continue
            kf = [r['les_keep_frac'] for r in sr]
            wd = [r['wt_dropout'] for r in sr]
            f.write(f"{STATE_NAMES[si]:<8} {len(sr):3d} {np.mean(kf):10.1%} "
                    f"{np.min(kf):13.1%} {np.mean(wd):10.1%}\n")

        f.write("\n" + "-" * 80 + "\n")
        f.write("  METRICS: BASELINE (all filtered LES samples) vs MATCHED (equal N)\n")
        f.write("  Per state and overall, for U / Iu / uu\n")
        f.write("-" * 80 + "\n")
        for param in ['U', 'Iu', 'uu']:
            f.write(f"\n  == {param} ==\n")
            f.write(f"  {'Group':<8} {'method':<9} {'R2':>8} {'NRMSE%':>9} {'MAE':>10} {'n':>4}\n")
            for si in range(4):
                sub = [r for r in results if r['state_idx'] == si]
                r2b, nrb, mab, nb = _metrics(sub, 'baseline', param)
                r2m, nrm, mam, nm = _metrics(sub, 'les', param)
                f.write(f"  {STATE_NAMES[si]:<8} {'baseline':<9} {r2b:8.3f} {nrb:9.1f} {mab:10.4f} {nb:4d}\n")
                f.write(f"  {STATE_NAMES[si]:<8} {'matched':<9} {r2m:8.3f} {nrm:9.1f} {mam:10.4f} {nm:4d}\n")
            r2b, nrb, mab, nb = _metrics(results, 'baseline', param)
            r2m, nrm, mam, nm = _metrics(results, 'les', param)
            f.write(f"  {'ALL':<8} {'baseline':<9} {r2b:8.3f} {nrb:9.1f} {mab:10.4f} {nb:4d}\n")
            f.write(f"  {'ALL':<8} {'matched':<9} {r2m:8.3f} {nrm:9.1f} {mam:10.4f} {nm:4d}\n")
    print("  Saved: summary.txt")


# ══════════════════════════════════════════════════════════════════════════════
# Main
# ══════════════════════════════════════════════════════════════════════════════

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 60)
    print("  Temporally-matched LES-DT2 vs WT (SW)")
    print("=" * 60)

    les_times, les_U = load_les_timeseries()
    duration = les_times[-1] - les_times[0]
    n_wt_max = int(duration * FS_WT)
    t_les0 = les_times - les_times[0]
    t_wt_full = np.arange(n_wt_max) / FS_WT

    theo_map = build_probe_to_theodore_map()
    results = []

    print(f"  Processing {N_PROBES} probes...")
    for pi in range(N_PROBES):
        si, rank = state_rank(pi)
        theo_num = theo_map[pi]
        if theo_num is None:
            continue

        wt_raw = load_wt_timeseries_raw(theo_num, n_wt_max)
        if wt_raw is None:
            continue
        wt_raw = wt_raw[:n_wt_max]
        t_wt = t_wt_full[:len(wt_raw)]

        wt_valid = remove_wt_zeros(wt_raw)
        wt_clean = wt_raw[wt_valid]
        t_wt_valid = t_wt[wt_valid]
        wt_dropout = 1.0 - wt_valid.sum() / len(wt_valid)
        if len(wt_clean) < 100:
            continue

        les_ts = les_U[:, pi, :]
        les_valid = cobra_mask(les_ts)
        les_keep_frac = les_valid.sum() / len(les_valid)
        les_filt = les_ts[les_valid]
        t_les_valid = t_les0[les_valid]
        if len(les_filt) < 50:
            continue

        nn = nearest_indices(t_wt_valid, t_les_valid)
        les_matched = les_filt[nn]

        n_match = len(wt_clean)
        f_eff = n_match / duration

        stats_wt = compute_stats(wt_clean, UREF_WT)
        stats_les_matched = compute_stats(les_matched, UREF_LES)
        stats_les_baseline = compute_stats(les_filt, UREF_LES)

        results.append({
            'probe': pi + 1,
            'state_idx': si,
            'rank': rank,
            'wt': stats_wt,
            'les': stats_les_matched,
            'baseline': stats_les_baseline,
            'n_wt': len(wt_clean),
            'n_les_filt': len(les_filt),
            'n_match': n_match,
            'f_eff': f_eff,
            'les_keep_frac': les_keep_frac,
            'wt_dropout': wt_dropout,
        })

    print(f"  Valid probes: {len(results)}")

    plot_correlation(results)
    plot_violins(results)
    write_summary(results, duration)

    print("\n  Done.")
    print(f"  Output directory: {OUT_DIR}")


if __name__ == '__main__':
    main()
