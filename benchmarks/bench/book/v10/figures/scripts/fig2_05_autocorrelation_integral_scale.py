"""Figure 2.5 (v0.10, supervisor 2026-12-28 00:50Z: draw it from Jimi's time series).
Autocorrelation and integral scale of the wind tunnel velocity records of the Concordia boundary layer wind tunnel.
Data: Urban_PO Cobra-probe records (Potsis and Stathopoulos 2026), one file per height, file name = z in mm,
columns u v w [m/s], 1000 Hz, 92480 samples (92.5 s): /media/leonwang/WD5/Theodore/CityScaLES/LES-DT/data/Urban_PO/
Method (Pope 2000, Ch. 3): R(tau) = <u'(t) u'(t+tau)> / sigma_u^2 (FFT, zero padded, biased estimator);
integral time scale T_u = integral of R from 0 to its first zero; Taylor's hypothesis L_u = U T_u.
(a) 250 ms of u'/sigma_u at z = 20 mm (10 m full scale at 1:500) with the length T_u shown;
(b) R(tau) at z = 20 mm, area = T_u, with exp(-tau/T_u) for reference;
(c) L_u at all heights, model scale and full scale (1:500). z = 3 mm left out: Iu = 0.34 is above the range
    of the Cobra probe (about 0.30)."""
import glob
import os
import numpy as np
from bookstyle import *

D = "/media/leonwang/WD5/Theodore/CityScaLES/LES-DT/data/Urban_PO/"
FS, LSCALE, ZREF = 1000.0, 500.0, 20


def acf(u):
    up = u - u.mean()
    n = up.size
    F = np.fft.rfft(up, 2 * n)
    R = np.fft.irfft(F * np.conj(F))[:n]
    return R / R[0]


rows = []
for f in glob.glob(D + "*.txt"):
    z = float(os.path.basename(f)[:-4])
    u = np.loadtxt(f, usecols=0)
    R = acf(u)
    i0 = int(np.argmax(R <= 0))
    T = (R[:i0].sum() - 0.5 * R[0]) / FS          # trapezoid from 0 to the first zero
    rows.append((z, u.mean(), u.std() / u.mean(), T, u.mean() * T))
    if z == ZREF:
        u20, R20, i20, T20, U20 = u, R, i0, T, u.mean()
rows = np.array(sorted(rows))
CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "fig2_05_integral_scales_urban_po.csv")
np.savetxt(CSV, rows, delimiter=",", fmt="%.5f", header="z_mm,U_m_s,Iu,Tu_s,Lu_m (model scale; Urban_PO, 1000 Hz)")
for r in rows:
    print(f"z = {r[0]:5.0f} mm  U = {r[1]:5.2f}  Iu = {r[2]:.3f}  Tu = {r[3] * 1e3:5.1f} ms  Lu = {r[4]:.3f} m "
          f"({r[4] * LSCALE:5.0f} m full scale)")
print(f"z = 20 mm: Tu = {T20 * 1e3:.1f} ms, Lu = {U20 * T20:.3f} m = {U20 * T20 * LSCALE:.0f} m full scale")

fig = plt.figure(figsize=(6.5, 5.0))
gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1], height_ratios=[1, 1.25], left=0.09, right=0.90,
                      bottom=0.10, top=0.94, hspace=0.55, wspace=0.42)
a = fig.add_subplot(gs[0, :])
b = fig.add_subplot(gs[1, 0])
c = fig.add_subplot(gs[1, 1])

# (a) time series excerpt
t0 = 10.0
m = slice(int(t0 * FS), int((t0 + 0.25) * FS))
up = (u20 - U20) / u20.std()
t = np.arange(u20.size) / FS
a.plot((t[m] - t0) * 1e3, up[m], color=BLUE, lw=0.9)
a.axhline(0, color=INK2, lw=0.6)
a.annotate("", xy=(20, 3.3), xytext=(20 + T20 * 1e3, 3.3), arrowprops=dict(arrowstyle="|-|", color=ORANGE, lw=1.0,
                                                                             mutation_scale=3))
a.text(20 + T20 * 1e3 + 4, 3.3, f"$T_u$ = {T20 * 1e3:.1f} ms", color=ORANGE, va="center", fontsize=9)
a.set_xlim(0, 250)
a.set_ylim(-4, 4.2)
a.set_xlabel(r"Time $t$ (ms)")
a.set_ylabel(r"$u'/\sigma_u$")
a.set_title(f"(a) Longitudinal velocity fluctuation, $z$ = {ZREF} mm (10 m full scale), "
            f"$U$ = {U20:.2f} m/s, $I_u$ = {u20.std() / U20:.2f}", fontsize=10, loc="left")

# (b) autocorrelation
tau = np.arange(R20.size) / FS * 1e3
k = tau <= 200
b.fill_between(tau[:i20 + 1], 0, R20[:i20 + 1], color=ORANGE, alpha=0.25, lw=0)
b.plot(tau[k], R20[k], color=BLUE, lw=1.4, label=r"$R(\tau)$, measured")
b.plot(tau[k], np.exp(-tau[k] / (T20 * 1e3)), color=INK2, lw=1.0, ls="--", label=r"$e^{-\tau/T_u}$")
b.axhline(0, color=INK2, lw=0.6)
b.text(70, 0.36, r"area $= T_u = \int_0^{\tau_0} R\,d\tau$" + f"\n= {T20 * 1e3:.1f} ms ($\\tau_0$ = {i20:.0f} ms, first zero)", color=ORANGE, fontsize=8.5)
b.text(0.97, 0.62, r"$L_u = U\,T_u$" + f" = {U20 * T20:.3f} m\n= {U20 * T20 * LSCALE:.0f} m full scale",
       transform=b.transAxes, ha="right", fontsize=8.5)
b.set_xlim(0, 200)
b.set_ylim(-0.15, 1.02)
b.set_xlabel(r"Time lag $\tau$ (ms)")
b.set_ylabel(r"Autocorrelation $R(\tau)$")
b.legend(loc="upper right", frameon=False, fontsize=8)
b.set_title("(b) Autocorrelation", fontsize=10, loc="left")

# (c) integral length scale against height
sel = rows[:, 0] >= 5
r20 = rows[rows[:, 0] == ZREF][0]
c.plot(rows[sel, 4], rows[sel, 0], "o", ms=4, mfc="white", mec=BLUE, mew=1.1)
c.plot(r20[4], r20[0], "o", ms=4.5, mfc=ORANGE, mec=ORANGE)
c.set_yscale("log")
c.set_xlim(0, 0.42)
c.set_ylim(4, 600)
c.set_xlabel(r"$L_u$, model scale (m)")
c.set_ylabel(r"$z$, model scale (mm)")
c.text(0.04, 0.96, "(c) Integral length\nscale", transform=c.transAxes, va="top", fontsize=10)
c.text(r20[4] + 0.02, r20[0], "$z$ = 20 mm\n(a), (b)", color=ORANGE, fontsize=8, va="center")
ct = c.twiny()
ct.set_xlim(np.array(c.get_xlim()) * LSCALE)
ct.set_xlabel(r"$L_u$, full scale 1:500 (m)", fontsize=9)
cr = c.twinx()
cr.set_yscale("log")
cr.set_ylim(np.array(c.get_ylim()) * LSCALE / 1000)
cr.set_ylabel(r"$z$, full scale (m)")

save(fig, "fig2_05_autocorrelation_integral_scale_v1")
