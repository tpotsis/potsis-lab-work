"""Spectral and turbulence-statistics utilities for LES-DT v2."""
import numpy as np
from scipy.signal import welch


def psd(x, fs, nperseg=None):
    """One-sided Welch PSD (variance = integral over f)."""
    x = np.asarray(x, float)
    if nperseg is None:
        nperseg = min(len(x) // 8, int(2 ** np.floor(np.log2(fs * 8))))
    f, S = welch(x - x.mean(), fs=fs, nperseg=nperseg, noverlap=nperseg // 2)
    return f, S


def log_smooth(f, S, per_decade=24, fmin=None):
    """Average a PSD in log-spaced bins. Returns (fc, Sc) with fc > 0."""
    m = f > 0
    f, S = f[m], S[m]
    fmin = fmin or f[0]
    edges = np.logspace(np.log10(fmin), np.log10(f[-1]) + 1e-9,
                        int(np.ceil(per_decade * np.log10(f[-1] / fmin))) + 1)
    idx = np.digitize(f, edges)
    fc, Sc = [], []
    for k in np.unique(idx):
        sel = idx == k
        fc.append(np.exp(np.mean(np.log(f[sel]))))
        Sc.append(np.mean(S[sel]))
    return np.array(fc), np.array(Sc)


def loglog_interp(fq, f, S, floor=1e-30):
    """Interpolate a positive spectrum in log-log space; 0 outside [f0, f-1]."""
    out = np.zeros_like(fq, dtype=float)
    m = (fq >= f[0]) & (fq <= f[-1])
    out[m] = np.exp(np.interp(np.log(fq[m]), np.log(f), np.log(np.maximum(S, floor))))
    return out


def autocorr(x, max_lag):
    x = np.asarray(x, float) - np.mean(x)
    n = len(x)
    X = np.fft.rfft(x, 2 * n)
    r = np.fft.irfft(X * np.conj(X))[:max_lag]
    return r / r[0]


def lux(u, dt, max_tau=0.1, mode="abs"):
    """Streamwise integral length scale, Taylor hypothesis.

    mode="abs"  : U * int_0^max_tau |R(tau)| dtau   (definition used for the
                  Montreal CWT incident-flow statistics, make_incident_cwt.py)
    mode="zero" : U * int_0^{first zero crossing} R(tau) dtau
    """
    u = np.asarray(u, float)
    if mode == "abs":
        r = autocorr(u, int(round(max_tau / dt)) + 1)
        return u.mean() * np.trapezoid(np.abs(r), dx=dt)
    r = autocorr(u, min(len(u) // 2, int(2.0 / dt)))
    iz = np.where(r < 0)[0]
    n = iz[0] if len(iz) else len(r)
    return u.mean() * np.trapezoid(r[:n], dx=dt)


def von_karman(f, U, Lu):
    """Normalised von Karman spectrum f*S/sigma^2."""
    n = f * Lu / U
    return 4.0 * n / (1.0 + 70.8 * n ** 2) ** (5.0 / 6.0)


def stats(u, dt):
    u = np.asarray(u, float)
    m = u.mean()
    s = u.std()
    return dict(U=m, sigma=s, TI=s / m, Lux=lux(u, dt, mode="abs"),
                Lux_zero=lux(u, dt, mode="zero"))
