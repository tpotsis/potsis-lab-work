"""Figure 4 v2: spectrum of the longitudinal velocity at z = 10 m (full scale), von Karman (1948) against the
Concordia boundary layer wind tunnel (supervisor, 2026-12-22: von Karman plus a measured spectrum, normalised axes).
Measured: Cobra probe, empty tunnel, 900 mm from the turntable centre, z = 20 mm at 1:500 (= 10 m), 1000 Hz
(Montreal data set, IncidentFlow/Model_A_emptyWT_900mm_from_centre_txt/20.000 (Ve).txt).
Welch, segments of 2 s (0.5 Hz), 50 % overlap, Hann; log-binned for plotting (20 bins per decade); f <= 300 Hz shown (aliasing near the 500 Hz Nyquist above).
von Karman: f S/sigma^2 = 4 x / (1 + 70.8 x^2)^(5/6), x = f Lu/U, with U and Lu of the same record
(Lu from IncidentFlow/statistics.csv, 0.252 m at z = 20 mm)."""
import numpy as np
from scipy.signal import welch
from bookstyle import *

SER = "/scratch/potsis/TS1/zenodo_montreal_les_wt/IncidentFlow/Model_A_emptyWT_900mm_from_centre_txt/20.000 (Ve).txt"
FS, LU = 1000.0, 0.251644
u = np.loadtxt(SER, skiprows=1)[:, 0]
U, sig = u.mean(), u.std()
f, S = welch(u - U, fs=FS, nperseg=int(2 * FS), noverlap=int(FS))
keep = (f > 0) & (f <= 300.0)          # above 300 Hz the record folds near Nyquist (500 Hz)
f, S = f[keep], S[keep]
x, y = f * LU / U, f * S / sig**2
print(f"N = {u.size} ({u.size / FS:.0f} s), U = {U:.3f} m/s, Iu = {sig / U:.3f}, Lu = {LU} m, "
      f"x range {x[0]:.4f} to {x[-1]:.1f}, variance check {np.trapezoid(S, f) / sig**2:.3f}")
edges = np.logspace(np.log10(x[0]), np.log10(x[-1]) + 1e-9, int(20 * np.log10(x[-1] / x[0])) + 2)
idx = np.digitize(x, edges)
xb = np.array([np.exp(np.log(x[idx == i]).mean()) for i in np.unique(idx)])
yb = np.array([y[idx == i].mean() for i in np.unique(idx)])

vk = lambda x: 4 * x / (1 + 70.8 * x**2)**(5 / 6)
xx = np.logspace(-3, 2, 600)
fig, ax = plt.subplots(figsize=(6.5, 3.9))
fig.subplots_adjust(left=0.115, right=0.97, bottom=0.14, top=0.97)
ax.set(xscale="log", yscale="log", xlim=(1e-2, 20), ylim=(1.5e-2, 0.6))
ax.plot(xx, vk(xx), color=INK, lw=1.6, label="von Kármán (1948)")
ax.plot(xb, yb, "o", ms=3.6, mfc="none", mec=BLUE, mew=0.9,
        label="Wind tunnel, Concordia BLWT ($z$ = 20 mm at 1:500)")
s = np.array([1.5, 15.])
ax.plot(s, 0.30 * s**(-2 / 3) * 0.55, color=INK2, lw=0.9, ls=(0, (4, 2)))
ax.text(4.5, 0.075, r"$-2/3$", fontsize=10, color=INK2)
ax.set_xlabel(r"Reduced frequency, $fL_u^x/U$")
ax.set_ylabel(r"$f\,S_u(f)/\sigma_u^2$")
ax.text(0.012, 0.018, rf"$z$ = 10 m full scale; $U$ = {U:.2f} m/s, $I_u$ = {sig / U:.2f}, "
        rf"$L_u^x$ = {LU * 500:.0f} m (full scale)", fontsize=9, color=INK2)
ax.legend(loc="upper left", frameon=False)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "fig04_power_spectral_density_v2")
