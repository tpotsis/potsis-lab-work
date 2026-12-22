"""Fig N1 (Ch2 v0.4, Section 2.1.1): the turbulent / non-turbulent interface at the edge
of a turbulent boundary layer, schematic after Corrsin and Kistler (1954), NACA Report 1244.
(a) instantaneous interface: sharp and highly contorted, turbulent fluid below,
    irrotational (non-turbulent) fluid above; mean position and +- one std band.
(b) intermittency factor gamma(y) = fraction of time the point is in turbulent fluid.
The interface is synthetic: a folded multiscale random curve (x(s), y(s)) with mean 0.78 delta and
std 0.14 delta, the values measured by Klebanoff (1955, NACA Report 1247) for a flat-plate
boundary layer. gamma is computed from the synthetic interface and compared with the
error-function fit gamma = 0.5 [1 - erf((y/delta - 0.78) / (0.14 sqrt 2))]."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erf
from scipy.optimize import curve_fit
from matplotlib.path import Path
from bookstyle import save, INK, INK2, BLUE, ORANGE

rng = np.random.default_rng(1954)
MEAN, STD = 0.78, 0.14


def noise(n, xlen, k0, kmax, slope):
    k = np.fft.rfftfreq(n, d=xlen / n)
    amp = np.zeros_like(k)
    m = k > 0
    amp[m] = (1 + (k[m] / k0) ** 2) ** (-slope / 2) * np.exp(-(k[m] / kmax) ** 2)
    y = np.fft.irfft(amp * np.exp(2j * np.pi * rng.random(k.size)), n)
    return (y - y.mean()) / y.std()


def interface(n=8192, xlen=4.0):
    """parametric multiscale curve (x(s), y(s)): the x-perturbation folds the
    interface back on itself (overhangs), as in the photographs of the front"""
    s_ = np.linspace(0, xlen, n, endpoint=False)
    xs = s_ + 0.035 * noise(n, xlen, 4.0, 60.0, 1.2)
    ys = MEAN + STD * noise(n, xlen, 0.8, 90.0, 1.4)
    return xs, ys


def turbulent_mask(xs, ys, X, Y):
    poly = np.column_stack([np.r_[xs[0], xs, xs[-1]], np.r_[-1.0, ys, -1.0]])
    return Path(poly).contains_points(np.column_stack([X.ravel(), Y.ravel()])).reshape(X.shape)


fig, (ax, bx) = plt.subplots(1, 2, figsize=(6.5, 2.9), gridspec_kw=dict(width_ratios=[3.2, 1]),
                             sharey=True)

# (a) one realisation, shown over 4 delta
x, yi = interface()
ax.fill(np.r_[x[0], x, x[-1]], np.r_[0, yi, 0], color=BLUE, alpha=0.25, lw=0)
ax.plot(x, yi, color=INK, lw=0.8)
ax.axhline(MEAN, color=ORANGE, lw=1.0, ls="--")
ax.plot([0, 3.9], [0, 0], color=INK, lw=2.0)
ax.text(0.08, 0.12, "turbulent fluid (rotational)", fontsize=9)
ax.text(0.08, 1.18, "non-turbulent fluid (irrotational)", fontsize=9)
ax.text(0.08, MEAN - 0.03, "mean position, 0.78$\\delta$", fontsize=8.5, ha="left", va="top",
        color=INK, bbox=dict(fc="white", ec="none", alpha=0.8, pad=1))
ax.annotate("", xy=(0.55, 1.36), xytext=(0.05, 1.36),
            arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9))
ax.text(0.6, 1.36, r"$U_\infty$", va="center", fontsize=9)
ax.set_xlim(0, 3.9)
ax.set_ylim(0, 1.45)
ax.set_xlabel(r"$x/\delta$")
ax.set_ylabel(r"$y/\delta$")
ax.text(-0.02, 1.02, "(a)", transform=ax.transAxes, fontweight="bold", ha="right")

# (b) intermittency factor from many realisations vs erf fit
yy = np.linspace(0, 1.45, 59)
xg = np.linspace(0.2, 3.8, 1500)
X, Y = np.meshgrid(xg, yy)
gam = np.mean([turbulent_mask(*interface(), X, Y).mean(axis=1) for _ in range(30)], axis=0)
fitf = lambda y, m, sd: 0.5 * (1 - erf((y - m) / (sd * np.sqrt(2))))
(m_fit, s_fit), _ = curve_fit(fitf, yy, gam, p0=(MEAN, STD))
print(f"erf fit to gamma of the synthetic fronts: mean {m_fit:.3f} delta, std {s_fit:.3f} delta")
yf = np.linspace(0, 1.45, 300)
fit = fitf(yf, MEAN, STD)
bx.plot(fit, yf, color=INK, lw=1.4, label="erf, 0.78, 0.14")
bx.plot(gam[::2], yy[::2], "o", ms=3.2, mfc="white", mec=BLUE, mew=0.9, label="from (a)")
bx.axhline(MEAN, color=ORANGE, lw=1.0, ls="--")
bx.set_xlim(-0.05, 1.05)
bx.set_xlabel(r"$\gamma$")
bx.legend(loc="upper right", frameon=False, fontsize=8, handlelength=1.2)
bx.text(-0.04, 1.02, "(b)", transform=bx.transAxes, fontweight="bold", ha="right")

fig.tight_layout()
save(fig, "figN1_turbulent_interface_v1")
