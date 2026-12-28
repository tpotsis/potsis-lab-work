"""Figure 1.5 v2 (v0.8, supervisor 2026-12-28 00:10Z): longitudinal velocity time series at z = 10 m full scale,
from the Concordia boundary layer wind tunnel (replaces the Van der Hoven 1957 redraw of v0.7).
Data: Urban_PO Cobra-probe records (Potsis and Stathopoulos 2026), file 20.txt = z = 20 mm, u v w [m/s], 1000 Hz,
92480 samples (/media/leonwang/WD5/Theodore/CityScaLES/LES-DT/data/Urban_PO/).
Scaling: length 1:500 (z = 20 mm -> 10 m); velocity scale set by a full-scale hourly mean U10 = 20 m/s at z = 10 m
(assumption, stated on the figure). Time scale lambda_t = lambda_L / lambda_U.
(a) whole record with 10 min and 1 h means; (b) first 10 min with mean, +-sigma and the peak 3 s gust."""
import numpy as np
from bookstyle import *

SER = "/media/leonwang/WD5/Theodore/CityScaLES/LES-DT/data/Urban_PO/20.txt"
FS, LSCALE, U10 = 1000.0, 500.0, 20.0
u_m = np.loadtxt(SER, usecols=0)
Um = u_m.mean()
vs = U10 / Um                       # velocity ratio full / model
ts = LSCALE / vs                    # time ratio full / model
u = u_m * vs
t = np.arange(u.size) / FS * ts     # full-scale seconds
dt = ts / FS
T = t[-1] + dt
U, sig = u.mean(), u.std()


def block_means(win):
    n = int(round(win / dt))
    nb = u.size // n
    return np.arange(nb) * n * dt, u[:nb * n].reshape(nb, n).mean(axis=1), n * dt


t10, m10, w10 = block_means(600.0)
t60, m60, w60 = block_means(3600.0)
n3 = max(1, int(round(3.0 / dt)))
g3 = np.convolve(u, np.ones(n3) / n3, mode="valid")

print(f"model U = {Um:.3f} m/s, Iu = {u_m.std() / Um:.3f}; velocity ratio {vs:.3f}, time ratio {ts:.1f}; "
      f"full-scale dt = {dt:.3f} s, record {T:.0f} s = {T / 3600:.2f} h; 3 s gust window {n3} samples")
print("10 min means:", np.round(m10, 2), " spread", round(m10.std() / U * 100, 1), "%")
print("1 h means:", np.round(m60, 2))

fig, (a, b) = plt.subplots(2, 1, figsize=(6.5, 5.0))
fig.subplots_adjust(left=0.10, right=0.97, bottom=0.10, top=0.97, hspace=0.42)

# (a) whole record
a.plot(t / 3600, u, color=LIGHT, lw=0.3, rasterized=True)
for x0, m in zip(t10, m10):
    a.plot([x0 / 3600, (x0 + w10) / 3600], [m, m], color=BLUE, lw=1.3)
for x0, m in zip(t60, m60):
    a.plot([x0 / 3600, (x0 + w60) / 3600], [m, m], color=ORANGE, lw=1.8)
a.plot([], [], color=BLUE, lw=1.3, label="10 min means")
a.plot([], [], color=ORANGE, lw=1.8, label="1 h means")
a.plot([], [], color=LIGHT, lw=1.0, label="instantaneous $u(t)$")
a.set_xlim(0, T / 3600)
a.set_ylim(-9, U * 2.3)
a.set_xlabel("Time, full scale (h)")
a.set_ylabel("$u$ (m/s)")
a.legend(loc="lower center", bbox_to_anchor=(0.5, -0.02), ncol=3, frameon=False, fontsize=8.5)
a.text(0.01, 0.95, "(a)  $z$ = 10 m full scale, whole record", transform=a.transAxes, va="top", fontsize=10)

# (b) first 10 min
m = t <= 600.0
i3 = np.argmax(g3[:m.sum() - n3 + 1])
b.fill_between([0, 10], U - sig, U + sig, color=BLUE, alpha=0.10, lw=0, label=r"$U \pm \sigma_u$")
b.plot(t[m] / 60, u[m], color=INK, lw=0.5)
b.axhline(U, color=BLUE, lw=1.2, label="10 min mean $U$")
b.plot(t[i3:i3 + n3].mean() / 60, g3[i3], "o", ms=5, mfc="none", mec=ORANGE, mew=1.4)
b.annotate(f"peak 3 s gust {g3[i3]:.1f} m/s", (t[i3:i3 + n3].mean() / 60, g3[i3]),
           xytext=(-10, 14), textcoords="offset points", ha="right", fontsize=8.5, color=ORANGE)
b.legend(loc="upper center", ncol=2, frameon=False, fontsize=8.5)
b.set_xlim(0, 10)
b.set_ylim(0, U * 2.3)
b.set_xlabel("Time, full scale (min)")
b.set_ylabel("$u$ (m/s)")
b.text(0.01, 0.95, "(b)", transform=b.transAxes, va="top", fontsize=10)
b.text(0.99, 0.04, rf"Wind tunnel, urban exposure, $z$ = 20 mm at 1:500 = 10 m full scale;"
       rf" $U$ = {U:.0f} m/s, $I_u$ = {sig / U:.2f}", transform=b.transAxes, ha="right", fontsize=8.5, color=INK2)
for ax in (a, b):
    ax.spines[["top", "right"]].set_visible(False)
save(fig, "fig1_05_wt_time_series_z10m_v2")
