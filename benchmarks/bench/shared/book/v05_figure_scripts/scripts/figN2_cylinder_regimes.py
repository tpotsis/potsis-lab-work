"""Fig N2 (Ch2 v0.4, Section 2.1.2): regimes of flow past a circular cylinder with
increasing Reynolds number, redrawn as a schematic after Reynolds (1974), Fig. 1.3
(itself after Lienhard 1966). Black line art.
(a) Re < 5 unseparated; (b) 5-15 < Re < 40 fixed pair of vortices;
(c) 40 < Re < 150 laminar vortex street; (d) 150 < Re < 3e5 turbulent vortex street,
laminar boundary layer; (e) 3e5 < Re < 3.5e6 turbulent boundary layer, narrow
turbulent wake, no regular street; (f) Re > 3.5e6 re-established turbulent street."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK

R = 0.5
rng = np.random.default_rng(7)


def cylinder(ax):
    t = np.linspace(0, 2 * np.pi, 200)
    ax.fill(R * np.cos(t), R * np.sin(t), color="white", zorder=5)
    ax.plot(R * np.cos(t), R * np.sin(t), color=INK, lw=1.2, zorder=6)


def potential(ax, xmax=6.0, wake_free=True):
    """streamlines of potential flow, psi = y (1 - R^2/r^2)"""
    x = np.linspace(-2.2, xmax, 400)
    y = np.linspace(-1.3, 1.3, 200)
    X, Y = np.meshgrid(x, y)
    r2 = X ** 2 + Y ** 2
    psi = Y * (1 - R ** 2 / np.maximum(r2, 1e-9))
    psi[r2 < R ** 2] = np.nan
    ax.contour(X, Y, psi, levels=[-1.0, -0.62, -0.3, -0.08, 0.08, 0.3, 0.62, 1.0],
               colors=INK, linewidths=0.7, linestyles="solid")


def eddy_pair(ax, length=1.6):
    """closed recirculation loops behind the cylinder (Foppl vortices)"""
    for s in (1, -1):
        for f in (1.0, 0.65, 0.35):
            t = np.linspace(0, 2 * np.pi, 200)
            cx, cy = R + 0.5 * length, s * 0.28
            ax.plot(cx + f * 0.5 * length * np.cos(t), cy + f * 0.26 * np.sin(t),
                    color=INK, lw=0.7)
        ax.annotate("", xy=(R + 0.5 * length, s * 0.54), xytext=(R + 0.5 * length + 0.1, s * 0.54),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.6, mutation_scale=7))


def spiral(ax, cx, cy, size, sense, turns=2.2, noise=0.0, lw=0.8):
    t = np.linspace(0, turns * 2 * np.pi, 400)
    r = size * (1 - t / t[-1]) + 0.02
    if noise > 0:
        r = r * (1 + noise * np.convolve(rng.standard_normal(t.size), np.ones(15) / 15, "same") * 3)
    ax.plot(cx + r * np.cos(sense * t), cy + r * np.sin(sense * t), color=INK, lw=lw)


def street(ax, x0, spacing, h, size, n, noise=0.0, grow=0.06):
    for i in range(n):
        s = 1 if i % 2 == 0 else -1
        sz = size * (1 + grow * i)
        spiral(ax, x0 + i * spacing / 2, s * h / 2, sz, -s, noise=noise)
    # wake envelope
    x = np.linspace(R * 0.6, x0 + (n - 0.5) * spacing / 2, 300)
    w = h / 2 + size * 0.9 * np.clip((x - R) / (x0 - R), 0, 1)
    for s in (1, -1):
        yy = s * w + 0.18 * np.sin(2 * np.pi * (x - x0) / spacing + (0 if s > 0 else np.pi)) * np.clip((x - R) / (x0 - R), 0, 1)
        yy[0] = s * R * 0.95
        if noise > 0:
            yy = yy + noise * 0.6 * np.convolve(rng.standard_normal(x.size), np.ones(9) / 9, "same")
        ax.plot(x, yy, color=INK, lw=0.7)


def turbulent_texture(ax, x0, x1, half_width, n=55, scale=0.09):
    for _ in range(n):
        cx = rng.uniform(x0, x1)
        w = half_width(cx)
        cy = rng.uniform(-w, w)
        spiral(ax, cx, cy, scale * rng.uniform(0.5, 1.2), rng.choice([-1, 1]), turns=1.3, lw=0.5)


def separation_mark(ax, ang_deg):
    for s in (1, -1):
        a = np.deg2rad(180 - ang_deg)
        ax.plot([R * np.cos(a)], [s * R * np.sin(a)], marker="o", ms=2.5, color=INK, zorder=7)


def frame(ax, letter, txt):
    ax.set_xlim(-2.2, 6.0)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(-2.15, 1.28, f"({letter})", va="top", fontsize=10, fontweight="bold")
    ax.text(1.9, -1.4, txt, ha="center", va="top", fontsize=8.8)


def upstream_arrows(ax):
    for y in (-0.8, 0.0, 0.8):
        ax.annotate("", xy=(-1.35, y), xytext=(-2.0, y),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8, mutation_scale=8))


fig, axs = plt.subplots(3, 2, figsize=(6.5, 4.9))
axs = axs.ravel()

# (a) unseparated
ax = axs[0]; potential(ax); upstream_arrows(ax); cylinder(ax)
frame(ax, "a", r"$Re < 5$: unseparated (creeping) flow")

# (b) fixed pair of vortices: outer flow = Rankine oval enclosing cylinder + bubble
ax = axs[1]
x = np.linspace(-2.2, 6.0, 500); y = np.linspace(-1.8, 1.8, 360)
X, Y = np.meshgrid(x, y)
XS, XK, M = -0.35, 1.6, 1.5
psi = Y + M / (2 * np.pi) * (np.arctan2(Y, X - XS) - np.arctan2(Y, X - XK))
psi[psi * Y < 0] = np.nan      # inside the oval (cylinder + bubble)
ax.contour(X, Y, psi, levels=[-1.0, -0.62, -0.3, -0.1, 0.0, 0.1, 0.3, 0.62, 1.0], colors=INK,
           linewidths=0.7, linestyles="solid")
eddy_pair(ax, length=1.25); upstream_arrows(ax); cylinder(ax)
frame(ax, "b", r"$5$ to $15 < Re < 40$: fixed pair of vortices in the wake")

# (c) laminar vortex street
ax = axs[2]; upstream_arrows(ax)
street(ax, x0=1.4, spacing=1.9, h=0.75, size=0.32, n=5)
cylinder(ax)
frame(ax, "c", r"$40 < Re < 150$: periodic laminar vortex street")

# (d) turbulent vortex street, laminar boundary layer
ax = axs[3]; upstream_arrows(ax)
street(ax, x0=1.4, spacing=1.9, h=0.85, size=0.34, n=5, noise=0.06)
turbulent_texture(ax, 1.0, 5.8, lambda cx: 0.45 + 0.08 * cx, n=45)
separation_mark(ax, 80)
cylinder(ax)
frame(ax, "d", r"$150 < Re < 3\times10^5$: laminar boundary layer," "\n" "turbulent vortex street")

# (e) narrow turbulent wake, no street
ax = axs[4]; upstream_arrows(ax)
xw = np.linspace(0.30, 5.8, 300)
hw = lambda cx: 0.36 + 0.07 * (cx - 0.3)
for s in (1, -1):
    yy = s * hw(xw) + 0.05 * np.convolve(rng.standard_normal(xw.size), np.ones(7) / 7, "same") * 3
    yy[0] = s * 0.40
    ax.plot(xw, yy, color=INK, lw=0.7)
turbulent_texture(ax, 0.6, 5.8, lambda cx: hw(cx) * 0.85, n=70, scale=0.07)
separation_mark(ax, 125)
cylinder(ax)
frame(ax, "e", r"$3\times10^5 < Re < 3.5\times10^6$: turbulent boundary layer," "\n" "narrow turbulent wake, no regular street")

# (f) re-established turbulent street
ax = axs[5]; upstream_arrows(ax)
street(ax, x0=1.35, spacing=1.8, h=0.7, size=0.30, n=5, noise=0.08)
turbulent_texture(ax, 0.8, 5.8, lambda cx: 0.4 + 0.07 * cx, n=55)
separation_mark(ax, 110)
cylinder(ax)
frame(ax, "f", r"$Re > 3.5\times10^6$: turbulent vortex street re-established")

fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.07, wspace=0.05, hspace=0.30)
save(fig, "figN2_cylinder_regimes_v1")
