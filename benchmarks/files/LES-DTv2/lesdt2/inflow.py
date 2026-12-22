"""
LES-DT v2 inflow generation.

Step 1  Source: wind-tunnel (WT) Cobra-probe series, 1000 Hz, played in REAL
        time (no temporal compression), so the energy-containing eddies and
        the integral length scale of the WT record are preserved.

Step 2  Spectral tuning. The inflow is written at f_in (default 5000 Hz).
        The DT target spectrum is the LES-DT v1 spectrum obtained by playing
        the WT record K times faster (K = dt_factor, v1: K = 5, "DT5000"):

            S_DT(f) = S_WT(f / K) / K

        method "v202"  : the WT samples are kept exactly at every stride-th
                         inflow step; the stride-1 values in between come from
                         a spectral-representation (SRM) series g(t) with
                         PSD S_DT (random phases, Shinozuka & Deodatis 1991),
                         shifted and tilted on each gap so that it passes
                         through the two measured values (sample conditioning,
                         LES-DT v2; not part of the SRM literature, which
                         generates fully synthetic series). Each height and
                         component has its own independent random phases: the
                         heights are not correlated with each other, unlike the
                         coherent SRM of Melaku & Bitsuamlak (2021), see
                         lesdt2.synthetic.
        method "hybrid": v202 plus an SRM "inflation" series h(t) that fills
                         the deficit between the target max(S_WT, S_DT) and the
                         spectrum of the v202 series, above the crossover
                         frequency f_x where S_DT first exceeds S_WT. Below f_x
                         the WT record is untouched (Lu preserved); above f_x
                         the inflow carries the DT energy that compensates LES
                         filtering and turbulence decay over the fetch.

Step 3  Profile modification (mean and rms multipliers per WT height), applied
        to the enriched series. Inflow -> incident calibration is handled by
        lesdt2.calibrate.

Control points. The inflow is written at the WT heights (the 22 control points
of LES-DT) on two lateral lines (default y = -1.9 and 1.9 m in the y = [-2.05, 2.05] domain,
uniform in y), as in LES-DT v1. OpenFOAM timeVaryingMappedFixedValue interpolates them onto the
inlet faces.
"""
import os
import numpy as np

from .spectra import psd, log_smooth, loglog_interp


# --------------------------------------------------------------------------- WT database
def read_wt_database(wt_dir, max_rows=None):
    """Read <z_mm>.txt files (u v w columns) -> heights_mm (nh,), data (nt, nh, 3)."""
    files = [f for f in os.listdir(wt_dir) if f.endswith(".txt") and f[:-4].replace(".", "", 1).isdigit()]
    files.sort(key=lambda f: float(f[:-4]))
    z = np.array([float(f[:-4]) for f in files])
    cols = [np.loadtxt(os.path.join(wt_dir, f), max_rows=max_rows, usecols=(0, 1, 2)) for f in files]
    n = min(len(c) for c in cols)
    data = np.stack([c[:n] for c in cols], axis=1)
    return z, data


# --------------------------------------------------------------------------- SRM
def srm(S_grid, N, fs, rng):
    """Zero-mean SRM series of length N at fs with one-sided PSD S_grid on rfftfreq(N, 1/fs).

    x(t) = sum_k sqrt(2 S(f_k) df) cos(2 pi f_k t + phi_k), phi_k ~ U(0, 2pi)
    evaluated with an inverse FFT.
    """
    nf = N // 2 + 1
    assert len(S_grid) == nf
    df = fs / N
    A = N * np.sqrt(np.maximum(S_grid, 0.0) * df / 2.0)
    A[0] = 0.0
    if N % 2 == 0:
        A[-1] = 0.0
    ph = rng.uniform(0.0, 2.0 * np.pi, nf)
    return np.fft.irfft(A * np.exp(1j * ph), n=N)


def condition_on_samples(g, x, stride):
    """Shift/tilt g on every gap so that g[k*stride] == x[k] (sample conditioning, LES-DT v2).

    The correction added to g is the linear interpolation of (x - g) between the anchors, so the
    WT samples are reproduced exactly and g supplies the variation between them."""
    anchor = np.arange(len(x)) * stride
    r = np.interp(np.arange(len(g)), anchor.astype(float), x - g[anchor])
    u = g + r
    u[anchor] = x
    return u


# --------------------------------------------------------------------------- spectra of one record
def wt_spectra(x_full, fs_wt, K, per_decade=24):
    """Smoothed WT PSD and the DT target PSD for one component at one height."""
    nper = int(min(8192, 2 ** np.floor(np.log2(len(x_full) / 8))))
    f1, S1 = psd(x_full, fs_wt, nperseg=nper)
    f1s, S1s = log_smooth(f1, S1, per_decade)
    fDT, SDT = f1s * K, S1s / K                     # S_DT(f) = S_WT(f/K)/K
    return (f1s, S1s), (fDT, SDT)


def crossover(f1s, S1s, fDT, SDT, fmin=1.0):
    """Lowest f > fmin where S_DT >= S_WT (both smoothed)."""
    fq = f1s[(f1s > fmin) & (f1s < f1s[-1])]
    a = loglog_interp(fq, f1s, S1s)
    b = loglog_interp(fq, fDT, SDT)
    hit = np.where(b >= a)[0]
    return float(fq[hit[0]]) if len(hit) else float(f1s[-1])


def enrich(x_full, x_used, fs_wt, f_in, K, method, rng, per_decade=24):
    """Enrich one WT component record from fs_wt to f_in.

    x_full : full WT record (used only for the spectra)
    x_used : the real-time samples that are played (len = T_end * fs_wt)
    Returns u (len(x_used)*stride,), info dict.
    """
    stride = int(round(f_in / fs_wt))
    if abs(stride * fs_wt - f_in) > 1e-6 or stride < 1:
        raise ValueError("f_in must be an integer multiple of fs_wt")
    N = len(x_used) * stride
    fgrid = np.fft.rfftfreq(N, 1.0 / f_in)
    info = dict(fx=np.nan, var_wt=float(np.var(x_used)))
    if method == "dtv2":
        return enrich_dtv2(x_full, x_used, fs_wt, f_in, K, rng, info)
    (f1s, S1s), (fDT, SDT) = wt_spectra(x_full, fs_wt, K, per_decade)

    if stride == 1:
        u = x_used.astype(float).copy()
    else:
        g = srm(loglog_interp(fgrid, fDT, SDT), N, f_in, rng)
        u = condition_on_samples(g, x_used.astype(float), stride)

    if method == "hybrid":
        fx = crossover(f1s, S1s, fDT, SDT)
        info["fx"] = fx
        # target: max(S_WT, S_DT), with S_WT = 0 above the WT Nyquist
        fb, Sb = log_smooth(*psd(u, f_in, nperseg=8192), per_decade)
        S_wt_b = loglog_interp(fb, f1s, S1s)
        S_dt_b = loglog_interp(fb, fDT, SDT)
        S_tar = np.maximum(S_wt_b, S_dt_b)
        dS = np.where(fb >= fx, np.maximum(S_tar - Sb, 0.0), 0.0)
        if np.any(dS > 0):
            h = srm(loglog_interp(fgrid, fb, np.maximum(dS, 1e-30)) * (fgrid >= fx), N, f_in, rng)
            u = u + h
            info["var_added"] = float(np.var(h))
    elif method != "v202":
        raise ValueError(f"unknown method {method}")
    info["var_out"] = float(np.var(u))
    return u, info


def enrich_dtv2(x_full, x_used, fs_wt, f_in, K, rng, info, f_blend=5.0, nperseg=4096):
    """Assumptions of DT_python/DT_v2 (DT_v2.py, compare_inlet.py):

      base    : cubic spline through the played WT samples, WT values kept exactly at every stride-th step
      target  : the actual DT5000 PSD, i.e. Welch PSD (nperseg 4096) of the first N WT samples
                played K times faster (fs_wt * K Hz; 5000 Hz for the real-time record and K = 5)
      enrich  : deficit max(0, S_DT - S_spline) for f >= f_blend (5 Hz), added with random phases

    DT_v2 adds one cosine per Welch bin (df = 1.22 Hz), which repeats every 1/df = 0.82 s. Here the
    same deficit is interpolated onto the frequency grid of the whole series (df = 1/T), so the added
    signal does not repeat; its spectrum is the same.
    """
    from scipy.interpolate import CubicSpline
    from scipy.signal import welch
    stride = int(round(f_in / fs_wt))
    N = len(x_used) * stride
    t = np.arange(N) / f_in
    u = CubicSpline(np.arange(len(x_used)) / fs_wt, x_used)(t)
    u[::stride] = x_used
    fs_dt = fs_wt * K
    if len(x_full) < N:
        raise ValueError("the WT record is shorter than the DT5000 series")
    f_dt, S_dt = welch(x_full[:N], fs=fs_dt, nperseg=nperseg, noverlap=nperseg // 2)
    f, S_sp = welch(u, fs=f_in, nperseg=nperseg, noverlap=nperseg // 2)
    S_dt = np.interp(f, f_dt, S_dt, right=0.0)
    d = np.where(f >= f_blend, np.maximum(S_dt - S_sp, 0.0), 0.0)
    h = srm(np.interp(np.fft.rfftfreq(N, 1.0 / f_in), f, d), N, f_in, rng)
    info.update(fx=f_blend, var_added=float(np.var(h)))
    u = u + h
    info["var_out"] = float(np.var(u))
    return u, info


# --------------------------------------------------------------------------- whole database
def generate(wt_dir, f_in=5000, fs_wt=1000.0, t_end=12.0, t_offset=0.0, K=5,
             method="hybrid", seed=42, components=(0, 1, 2), time_stretch=1.0,
             zero_mean_vw=True, log=print):
    """Enrich all heights/components. Returns z_mm, series (N, nh, 3), info list.

    time_stretch s >= 1: the WT record is played at fs_wt / s (Taylor-consistent
    stretch, integral time scale x s, Lu x s at the same U). f_in * s / fs_wt must
    be an integer. The DT target stays S_WT(f/K)/K of the real-time record
    (DT5000 for K = 5), i.e. K_play = K * s. t_offset is in WT record seconds.

    zero_mean_vw: subtract the mean of v and w at every height (fluctuations and
    u'w' unchanged). A mean w at the inlet drives a mean vertical flow that
    accelerates U along the fetch by continuity. False keeps the WT means (v1).
    """
    z, data = read_wt_database(wt_dir)
    fs_play = fs_wt / time_stretch
    K_play = K * time_stretch
    n_used = int(round(t_end * fs_play))
    i0 = int(round(t_offset * fs_wt))
    if i0 + n_used > len(data):
        raise ValueError("t_offset + t_end exceeds the WT record")
    stride = int(round(f_in / fs_play))
    out = np.zeros((n_used * stride, len(z), 3))
    infos = []
    for i in range(len(z)):
        for c in range(3):
            rng = np.random.default_rng([seed, i, c])
            x_full = data[:, i, c]
            x_used = data[i0:i0 + n_used, i, c]
            if c in components:
                u, inf = enrich(x_full, x_used, fs_play, f_in, K_play, method, rng)
            else:
                u, inf = np.zeros(n_used * stride), {}
            if zero_mean_vw and c > 0:
                u = u - u.mean()
            out[:, i, c] = u
            infos.append(dict(z_mm=z[i], comp="uvw"[c], **inf))
        log(f"  enriched z = {z[i]:5.0f} mm  ({i + 1}/{len(z)})"
            + (f"  f_x(u) = {infos[-3].get('fx', np.nan):.1f} Hz" if method == "hybrid" else ""))
    return z, out, infos


# --------------------------------------------------------------------------- step 3 + vertical mapping
def apply_modification(series, lmmu, lmmurms, lmmvrms=None, lmmwrms=None):
    """LES-DT step 3 on the enriched series at the WT heights (v1 convention).

    u' = (u - <u>) * lmmurms + <u> * lmmu ;  v' = (v - <v>) * lmmvrms + <v> ; same for w
    """
    s = series.copy()
    m = s.mean(axis=0)
    lmmvrms = lmmurms if lmmvrms is None else lmmvrms
    lmmwrms = lmmurms if lmmwrms is None else lmmwrms
    s[:, :, 0] = (s[:, :, 0] - m[:, 0]) * lmmurms + m[:, 0] * lmmu
    s[:, :, 1] = (s[:, :, 1] - m[:, 1]) * lmmvrms + m[:, 1]
    s[:, :, 2] = (s[:, :, 2] - m[:, 2]) * lmmwrms + m[:, 2]
    return s


# --------------------------------------------------------------------------- write boundaryData
def write_boundary_data(inlet_dir, y_lines, z_points, values, f_in, n_steps=None,
                        quasi_steady=True, eps=1e-8, log=print):
    """Write constant/boundaryData/<patch>/points and one U file per inflow step.

    values: (N, nz, 3) at the control heights z_points, identical for every lateral line (laterally uniform inflow).
    quasi_steady: each value is written at t_k and t_k + 1/f_in - eps (LES-DT v1),
    so the inlet is held constant over each inflow step.
    """
    os.makedirs(inlet_dir, exist_ok=True)
    nfz = len(z_points)
    with open(os.path.join(inlet_dir, "points"), "w") as f:
        f.write("(\n")
        for y in y_lines:
            for z in z_points:
                f.write(f"(0 {y:.6f} {z:.8f})\n")
        f.write(")\n")
    N = values.shape[0] if n_steps is None else n_steps
    dt = 1.0 / f_in
    nl = len(y_lines)
    for k in range(N):
        v = values[k]
        block = "\n".join(f"({v[j, 0]:.4f} {v[j, 1]:.4f} {v[j, 2]:.4f})" for j in range(nfz))
        txt = "(\n" + "\n".join([block] * nl) + "\n)\n"
        t = k * dt
        times = (t, t + dt - eps) if quasi_steady else (t,)
        for tt in times:
            d = os.path.join(inlet_dir, f"{tt:.8f}")
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "U"), "w") as f:
                f.write(txt)
        if k % 5000 == 0:
            log(f"  written {k}/{N}  t = {t:.4f} s")
    log(f"  written {N}/{N} inflow steps ({N * (2 if quasi_steady else 1)} time dirs)")


# --------------------------------------------------------------------------- vertical coherence
def impose_coherence(series, z_m, f_in, C=10.0, U_coh=10.8, ref=0):
    """Correlate the heights with the exponential coherence exp(-C f dz / U_coh) (Davenport form,
    C = 10 for u as in the DFSR coefficients), keeping every height's amplitude spectrum exactly.

    For each frequency, the unit phasors W_k = X_k/|X_k| of component `ref` are chained from the lowest
    height up:  Z_0 = W_0,  Z_k = g_k Z_{k-1}/|Z_{k-1}| + sqrt(1 - g_k^2) W_k,  g_k = exp(-C f (z_k - z_{k-1})/U_coh).
    The phase rotation Z_k/|Z_k| / W_k is applied to u, v and w at that height, so each height keeps
    its PSD (hence sigma, mean, integral scale) and its u-v-w cross-spectra (hence u'w'). Only the
    phases between heights change; the WT sample values are not kept exactly any more.
    series: (N, nz, 3), heights z_m ascending. Returns a new array.
    """
    N = series.shape[0]
    m = series.mean(0)
    X = np.fft.rfft(series - m, axis=0)
    f = np.fft.rfftfreq(N, 1.0 / f_in)
    A = np.abs(X[:, :, ref])
    W = np.where(A > 0, X[:, :, ref] / np.where(A > 0, A, 1.0), 1.0)
    # mixing weight w such that the unit phasor Z/|Z| has coherence g with its neighbour
    # (normalising after the mix lowers the coherence below w): lookup by Monte Carlo
    rng = np.random.default_rng(0)
    b = np.exp(2j * np.pi * rng.random(200000))
    wg = np.linspace(0.0, 1.0, 401)
    cg = np.array([np.mean(((w + np.sqrt(1 - w ** 2) * b) / np.abs(w + np.sqrt(1 - w ** 2) * b)).real) for w in wg])
    Zp = W[:, 0]
    rot = np.ones_like(W)
    for k in range(1, len(z_m)):
        g = np.interp(np.exp(-C * f * (z_m[k] - z_m[k - 1]) / U_coh), cg, wg)
        Z = g * Zp + np.sqrt(1.0 - g ** 2) * W[:, k]
        Zn = Z / np.maximum(np.abs(Z), 1e-300)
        rot[:, k] = Zn / W[:, k]
        Zp = Zn
    rot[0] = 1.0
    if N % 2 == 0:
        rot[-1] = 1.0
    out = np.fft.irfft(X * rot[:, :, None], n=N, axis=0) + m
    return out
