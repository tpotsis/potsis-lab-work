"""
Synthetic inflow for LES-DT v2: spectral representation of Melaku & Bitsuamlak (2021, JWEIA 212, 104580).
Formulas from the authors' public code (github.com/abiyfantaye/DFSR):

  spectra     von Karman, u, v, w, from U, I, L(z)                       (functions.H, vonK)
  coherence   exp(-f |C o dp| / U_coh), constant U_coh                   (functions.H, Coh)
              C (x y z): u (3 10 10)   v (3 5 5.5)   w (3 5.5 5)         (example DFSRTurbDict)
  CPSD        S^1/2 Coh S^1/2, Cholesky of Coh only                      (decomposeMatrix.H)
  series      double-indexed frequencies f_ml = (l + (m+1)/n) df, FFT    (generateInflow.H)
  u, v, w are generated independently (u'w' = 0 in the generated series).

LES-DT on top:
  step 2  target spectrum   "max": max(S, S_DT) ; "dt": S_DT ; "none": S ,   S_DT(f) = S(f/K)/K
  step 3  mean and rms of every control point (lesdt2.inflow.apply_modification)

Two layouts:
  lines(): the 22 heights, uniform in y (DFSR algorithm as published, exact Cholesky at every frequency).
  plane(): all inlet faces. The coherence depends on |dy|, so the lateral direction is diagonalised by FFT
           (circulant embedding) and a Cholesky in z is made per lateral wavenumber. Same coherence function.
"""
import os

import numpy as np

C_DFSR = np.array([[3.0, 10.0, 10.0], [3.0, 5.0, 5.5], [3.0, 5.5, 5.0]])


def vonk(f, U, sig, L, c):
    """von Karman PSD (one-sided) of component c (0 u, 1 v, 2 w), as DFSR functions.H."""
    if c == 0:
        return 4 * sig ** 2 * (L / U) / (1 + 70.8 * (f * L / U) ** 2) ** (5 / 6)
    n = 2 * f * L / U
    return 4 * sig ** 2 * (L / U) * (1 + 188.4 * n ** 2) / (1 + 70.8 * n ** 2) ** (11 / 6)


def target_psd(f, U, sig, L, c, K=5.0, step2="max"):
    S = vonk(f, U, sig, L, c)
    if step2 == "none":
        return S
    D = vonk(f / K, U, sig, L, c) / K
    return D if step2 == "dt" else np.maximum(S, D)


def read_target(d, fs=1000.0, max_tau=0.1):
    """U, sigma(3), L(3) at the heights of the CWT target series (<z> (Ve).txt, columns U V W).
    L = U int_0^0.1s |R| dtau, the definition of the target Lux."""
    from .spectra import lux
    z, rows = [], []
    for fn in os.listdir(d):
        if fn.endswith("(Ve).txt"):
            a = np.loadtxt(os.path.join(d, fn), skiprows=1)
            U = a[:, 0].mean()
            Ls = [U * lux(a[:, c] - a[:, c].mean() + 1.0, 1 / fs, max_tau, "abs") for c in range(3)]
            z.append(float(fn.split()[0]) / 1000.0)
            rows.append([U, *a.std(0), *Ls])
    o = np.argsort(z)
    return np.array(z)[o], np.array(rows)[o]


def profile(z, zt, T):
    """U, su, sv, sw, Lu, Lv, Lw at heights z. Inside the target range: linear interpolation.
    Above: values at the top target height. Below: log law through the two lowest-decade heights
    (3 and 10 mm) for U, constant turbulence intensity and length scales at the lowest height."""
    z = np.asarray(z, float)
    P = np.stack([np.interp(z, zt, T[:, k]) for k in range(7)], axis=1)
    b = z < zt[0]
    if b.any():
        i = int(np.argmin(abs(zt - 0.010)))
        s = (T[i, 0] - T[0, 0]) / np.log(zt[i] / zt[0])
        U = np.maximum(T[0, 0] + s * np.log(z[b] / zt[0]), 0.05 * T[0, 0])
        P[b, 1:4] *= (U / P[b, 0])[:, None]
        P[b, 0] = U
    return P


def lines(z, P, f_in, t_end, U_coh, step2="max", K=5.0, C=C_DFSR, seed=42, mask_scale=1.0):
    """DFSR series (zero mean) at the heights z: (N, nz, 3)."""
    N, n = int(round(t_end * f_in)), len(z)
    nf = N // 2
    df = f_in / N
    dz = np.abs(z[:, None] - z[None, :])
    t = np.arange(N) / f_in
    out = np.zeros((N, n, 3))
    for c in range(3):
        rng = np.random.default_rng([seed, c])
        for m in range(n):
            f = (np.arange(nf) + (m + 1.0) / n) * df
            G = np.exp(-f[:, None, None] * C[c, 2] * mask_scale * dz[None] / U_coh)
            Lc = np.linalg.cholesky(G)[:, :, m]                              # (nf, n)
            S = np.stack([target_psd(f, P[j, 0], P[j, 1 + c], P[j, 4 + c], c, K, step2) for j in range(n)], 1)
            ph = np.exp(2j * np.pi * rng.random(nf))
            B = np.zeros((N, n), complex)
            B[:nf] = np.sqrt(2 * df * S) * Lc * ph[:, None]
            x = np.fft.ifft(B, axis=0) * N                                   # sum_l B_l exp(+i 2 pi l k / N)
            out[:, :, c] += (x * np.exp(2j * np.pi * t * (m + 1.0) / n * df)[:, None]).real
    return out


def plane_component(y, z, P, f_in, t_end, U_coh, c, step2="max", K=5.0, C=C_DFSR, seed=42, dy=0.023,
                    log=lambda s: None):
    """DFSR-coherent series of one component on the (y, z) face grid: float32 (N, ny, nz), zero mean.
    y: face centres (taken at the nearest node of a uniform dy grid)."""
    N = int(round(t_end * f_in))
    nf, df, nz = N // 2, f_in / N, len(z)
    y0 = y[np.argmin(abs(y))]
    iy = np.round((y - y0) / dy).astype(int)
    iy = iy - iy.min()
    assert len(np.unique(iy)) == len(y)
    rng = np.random.default_rng([seed, 100 + c])
    dz2 = (C[c, 2] * (z[:, None] - z[None, :])) ** 2
    X = np.zeros((nf + 1, len(y), nz), np.complex64)
    f_all = np.arange(nf + 1) * df
    f_ind = 8.0 * U_coh / (C[c, 1] * dy)                # above: lateral coherence < exp(-8)
    k = 1
    while k <= nf and f_all[k] <= f_ind:
        Ny = 2048 if f_all[k] < 2.0 else 512
        nb = 16 if Ny == 2048 else 64
        ks = np.arange(k, min(k + nb, nf + 1))
        ks = ks[f_all[ks] <= f_ind]
        if Ny == 2048:
            ks = ks[f_all[ks] < 2.0]
        h = np.arange(Ny // 2 + 1) * dy
        r = np.sqrt((C[c, 1] * h[:, None, None]) ** 2 + dz2[None])           # (Ny/2+1, nz, nz)
        G = np.exp(-f_all[ks][:, None, None, None] * r[None] / U_coh)
        Gk = np.fft.irfft(G, n=Ny, axis=1)[:, : Ny // 2 + 1] * Ny            # DCT of an even sequence
        Gk = 0.5 * (Gk + Gk.transpose(0, 1, 3, 2))
        tr = np.trace(Gk, axis1=2, axis2=3)[:, :, None, None] / nz
        try:
            A = np.linalg.cholesky(Gk + 1e-6 * tr * np.eye(nz))
        except np.linalg.LinAlgError:                                        # clip the embedding negatives
            w, V = np.linalg.eigh(Gk)
            A = V * np.sqrt(np.maximum(w, 0.0))[:, :, None, :]               # A A^T = Gk
        kk = np.r_[0:Ny // 2 + 1, Ny // 2 - 1:0:-1]
        xi = (rng.standard_normal((len(ks), Ny, nz)) + 1j * rng.standard_normal((len(ks), Ny, nz))) / np.sqrt(2)
        W = np.einsum("akij,akj->aki", A[:, kk], xi, optimize=True) / np.sqrt(Ny)
        X[ks] = np.fft.fft(W, axis=1)[:, iy].astype(np.complex64)
        k = ks[-1] + 1
    log(f"   component {'uvw'[c]}: laterally coherent up to {min(f_ind, f_in / 2):.0f} Hz ({k - 1} frequencies)")
    while k <= nf:
        ks = np.arange(k, min(k + 1024, nf + 1))
        G = np.exp(-f_all[ks][:, None, None] * np.sqrt(dz2)[None] / U_coh)
        A = np.linalg.cholesky(G + 1e-12 * np.eye(nz))
        xi = (rng.standard_normal((len(ks), len(y), nz)) + 1j * rng.standard_normal((len(ks), len(y), nz))) / np.sqrt(2)
        X[ks] = np.einsum("aij,ayj->ayi", A, xi, optimize=True).astype(np.complex64)
        k = ks[-1] + 1
    out = np.empty((N, len(y), nz), np.float32)
    for j in range(nz):
        S = target_psd(f_all[1:], P[j, 0], P[j, 1 + c], P[j, 4 + c], c, K, step2)
        amp = np.zeros(nf + 1)
        amp[1:] = N * np.sqrt(S * df / 2)
        amp[-1] = 0.0
        out[:, :, j] = np.fft.irfft(X[:, :, j] * amp[:, None], n=N, axis=0)
    return out


def sections(L0, secs):
    """Face centres and sizes of a blockMesh multi-section grading: secs = [(length, n, last/first)]."""
    e, x = [], L0
    for L, n, r in secs:
        q = r ** (1.0 / (n - 1)) if n > 1 else 1.0
        d = L / n * np.ones(n) if abs(q - 1) < 1e-12 else L * (q - 1) / (q ** n - 1) * q ** np.arange(n)
        for s in d:
            e.append((x + 0.5 * s, s))
            x += s
    e = np.array(e)
    return e[:, 0], e[:, 1], x


def face_grid(blockmesh, LY=4.1, LZ=1.6, YMIN=-2.05):
    """Inlet face centres (y, z) and sizes from the simpleGrading lines of gen_blockMesh.py."""
    import re
    t = open(blockmesh).read()
    nx, ny, nz = map(int, re.search(r"\(0 1 2 3 4 5 6 7\) \((\d+) (\d+) (\d+)\)", t).groups())
    g = re.search(r"simpleGrading\s*\((.*?)\n\s*\)\s*\n\)", t, re.S).group(1).strip().splitlines()

    def sec(line, L, n):
        a = np.array([float(v) for v in re.findall(r"[-\d.eE+]+", line)]).reshape(-1, 3)
        return [(L * p / a[:, 0].sum(), int(round(n * q / a[:, 1].sum())), r) for p, q, r in a]
    y, dy, ye = sections(YMIN, sec(g[1], LY, ny))
    z, dz, ze = sections(0.0, sec(g[2], LZ, nz))
    assert len(y) == ny and len(z) == nz and abs(ye - YMIN - LY) < 1e-6 and abs(ze - LZ) < 1e-6
    return y, dy, z, dz
