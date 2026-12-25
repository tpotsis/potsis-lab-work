"""Figure 5: mean flow around a sharp-edged building (schematic).
The outer streamlines are contours of a Laplace stream function around the building plus its separated
regions, thus they do not cross and follow the dividing streamlines. The vortices are drawn by hand.
Lengths in building heights H: B = 1.5, D = 2.4 (long enough for reattachment on the roof and sides)."""
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from scipy.interpolate import PchipInterpolator as P
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
from bookstyle import *

D, HB, HW = 2.4, 1.0, 0.75                  # depth, height, half width
XA, XB = -2.6, 7.2


def stream(body, top, h=0.025):
    """Stream function above the curve body(x), uniform flow far away."""
    x, y = np.arange(XA - 1, XB + 1 + h / 2, h), np.arange(0, top + h / 2, h)
    nx, ny = len(x), len(y)
    b = body(x)
    A, r = lil_matrix((nx * ny, nx * ny)), np.zeros(nx * ny)
    for i in range(nx):
        for j in range(ny):
            k = i * ny + j
            if y[j] <= b[i] + 1e-9:
                A[k, k] = 1
            elif i in (0, nx - 1) or j == ny - 1:
                A[k, k] = 1
                r[k] = (y[j] - b[i]) * top / (top - b[i])
            else:
                A[k, k] = -4
                for q in (k - 1, k + 1, k - ny, k + ny):
                    A[k, q] = 1
    return x, y, spsolve(A.tocsr(), r).reshape(nx, ny).T


def arrow(ax, p, q, c, s=9):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=s, color=c, lw=0.5,
                                 shrinkA=0, shrinkB=0, zorder=6))


def curve(ax, x, y, c, lw=1.0, at=(), z=3):
    ax.plot(x, y, color=c, lw=lw, zorder=z, solid_capstyle="round")
    for f in at:
        k = min(max(int(f * (len(x) - 1)), 3), len(x) - 1)
        arrow(ax, (x[k - 3], y[k - 3]), (x[k], y[k]), c)


def outer(ax, x, y, psi, levels, sign=1):
    tmp = plt.figure()
    cs = tmp.add_subplot().contour(x, y, psi, levels)
    for segs in cs.allsegs:
        s = max(segs, key=len)
        s = s if s[0, 0] < s[-1, 0] else s[::-1]
        s = s[(s[:, 0] >= XA) & (s[:, 0] <= XB)]
        curve(ax, s[:, 0], sign * s[:, 1], BLUE, 1.0, at=(0.10, 0.95))
    plt.close(tmp)


def vortex(ax, x0, y0, a, b, cw=True, c=INK2, n=2):
    """Closed loops with arrows, clockwise or not."""
    for k in range(n):
        f = 1 - 0.5 * k
        t = np.linspace(0, 2 * np.pi, 121) * (-1 if cw else 1)
        curve(ax, x0 + a * f * np.cos(t), y0 + b * f * np.sin(t), c, 0.9, at=(0.27, 0.77))


def label(ax, text, xy, xt):
    ax.annotate(text, xy=xy, xytext=xt, ha="center", va="center", fontsize=9.5, linespacing=1.05, zorder=9,
                bbox=dict(fc="white", ec="none", pad=0.8, alpha=0.9),
                arrowprops=dict(arrowstyle="-", color=INK, lw=0.8, shrinkA=0, shrinkB=0))
    ax.plot(*xy, "o", ms=2.8, color=INK, zorder=9)


def note(ax, x, y, text, size=9.5):
    ax.text(x, y, text, ha="center", va="center", fontsize=size, zorder=9, bbox=dict(fc="white", ec="none", pad=0.6))


S = 6.5 / (XB - XA)                         # inches per H
ze, yp = 2.65, 2.45
h1, h2, gap = (ze + 0.27) * S, 2 * yp * S, 0.27
FH = h1 + h2 + 2 * gap
fig = plt.figure(figsize=(6.5, FH))

# (a) elevation ---------------------------------------------------------------------------------------
ax = fig.add_axes([0, (h2 + gap) / FH, 1, h1 / FH])
ax.set(xlim=(XA, XB), ylim=(-0.27, ze))
ax.axis("off")
ax.add_patch(Rectangle((XA, -0.27), XB - XA, 0.27, fc=LIGHT, ec="none"))
ax.plot([XA, XB], [0, 0], color=INK, lw=1.4, zorder=5)
ax.add_patch(Rectangle((0, 0), D, HB, fc="#d9d9d9", ec=INK, lw=1.4, zorder=4))
ax.text(D / 2, 0.45, "Building", ha="center", va="center", fontsize=10.5, zorder=5)
XR, ZS = 1.55, 0.72                         # roof reattachment, stagnation height
XW = D + 2.6                                # wake reattachment on the ground
front = P([XA - 1, -1.2, -0.45, 0], [0.50, 0.54, 0.62, ZS])
roof = P([0, 0.25, 0.7, 1.2, XR], [HB, 1.17, 1.24, 1.12, HB])
wake = P([D, D + 0.5, D + 1.3, D + 2.1, XW], [HB, 1.03, 0.86, 0.42, 0])
body = lambda x: np.where(x < -1e-9, front(np.clip(x, None, 0)), np.where(x <= XR, roof(np.clip(x, 0, XR)),
                 np.where(x <= D, HB, np.where(x <= XW, wake(np.clip(x, D, XW)), 0))))
outer(ax, *stream(body, 4.0), [0.25, 0.52, 0.84])
t = np.linspace(XA, 0, 200)
curve(ax, t, front(t), BLUE, 1.0, at=(0.30,))
for y0, xe, ye in ((0.36, -0.24, 0.40), (0.20, -0.62, 0.25)):   # flow under the stagnation streamline
    X = np.linspace(XA, xe, 120)
    curve(ax, X, P([XA, -1.4, xe], [y0, y0 + 0.01, ye])(X), BLUE, 1.0, at=(0.36,))
ax.plot([-0.07, -0.07], [0.62, 0.4], color=BLUE, lw=1)
arrow(ax, (-0.07, 0.5), (-0.07, 0.30), BLUE)                    # downwash on the front wall
vortex(ax, -0.31, 0.14, 0.20, 0.115, True, AQUA, 1)
X = np.linspace(0, XR, 100)
curve(ax, X, roof(X), ORANGE, 1.8)
X = np.linspace(D, XW, 100)
curve(ax, X, wake(X), ORANGE, 1.8)
vortex(ax, 0.72, 1.11, 0.42, 0.075, True, INK2, 1)
vortex(ax, D + 0.93, 0.45, 0.72, 0.30, True)
ax.plot(0, ZS, "o", ms=4.5, color=INK, zorder=8)
label(ax, "Stagnation point", (0, ZS), (-1.75, 1.95))
label(ax, "Separation", (0, HB), (-0.35, 1.95))
label(ax, "Separation bubble", (0.72, 1.13), (1.05, 1.95))
label(ax, "Reattachment", (XR, HB), (2.62, 1.95))
label(ax, "Shear layer", (D + 1.0, float(wake(D + 1.0))), (4.15, 1.95))
label(ax, "Reattachment", (XW, 0), (5.75, 1.95))
label(ax, "Horseshoe vortex", (-0.42, 0.13), (-0.85, -0.14))
ax.texts[-1].set_bbox(dict(fc="none", ec="none"))
note(ax, D + 0.93, 0.45, "Recirculation")
ax.text(6.3, 0.125, "Wake", ha="center", va="center", fontsize=10.5, zorder=9)
fig.text(0.012, 1 - 0.13 / FH, "(a) Elevation, centre line", ha="left", va="center", fontsize=10.5, weight="bold")

# (b) plan at mid-height ------------------------------------------------------------------------------
ax = fig.add_axes([0, 0, 1, h2 / FH])
ax.set(xlim=(XA, XB), ylim=(-yp, yp))
ax.axis("off")
ax.add_patch(Rectangle((0, -HW), D, 2 * HW, fc="#d9d9d9", ec=INK, lw=1.4, zorder=4))
ax.text(D / 2, 0, "Building", ha="center", va="center", fontsize=10.5, zorder=5)
XR, XW = 1.6, D + 2.2
side = P([0, 0.25, 0.7, 1.2, XR], [HW, 0.93, 1.01, 0.89, HW])
wakep = P([D, D + 0.5, D + 1.2, D + 1.8, XW], [HW, 0.76, 0.62, 0.34, 0])
body = lambda x: np.where(x < -1e-9, 0, np.where(x <= XR, side(np.clip(x, 0, XR)),
                 np.where(x <= D, HW, np.where(x <= XW, wakep(np.clip(x, D, XW)), 0))))
f = stream(body, 4.0)
for s in (1, -1):
    outer(ax, *f, [0.17, 0.42, 0.75], s)
    X = np.linspace(0, XR, 100)
    curve(ax, X, s * side(X), ORANGE, 1.8)
    X = np.linspace(D, XW, 100)
    curve(ax, X, s * wakep(X), ORANGE, 1.8)
    vortex(ax, 0.72, s * 0.875, 0.42, 0.075, s > 0, INK2, 1)
    vortex(ax, D + 0.85, s * 0.34, 0.62, 0.21, s > 0, INK2, 1)
curve(ax, np.linspace(XA, 0, 50), np.zeros(50), BLUE, 1.0, at=(0.30,))
# horseshoe vortex: trace near the ground, parabolic nose and nearly parallel legs
hy = np.sin(np.linspace(-np.pi / 2, np.pi / 2, 4001))
hx = -0.42 + 0.55 * hy**2 / (1.0001 - hy**2)**0.8
k = hx < 6.35
HX, HY = hx[k], 1.75 * hy[k]
ax.plot(HX, HY, color=AQUA, lw=2.2, ls=(0, (4, 1.6)), zorder=2.5)
for s in (1, -1):
    arrow(ax, (6.3, s * HY[-1]), (6.6, s * HY[-1]), AQUA, 13)
ax.plot(0, 0, "o", ms=4.5, color=INK, zorder=8)
label(ax, "Stagnation point", (0, 0), (-1.75, 2.02))
label(ax, "Separation", (0, HW), (-0.35, 2.02))
label(ax, "Reattachment", (XR, HW), (1.75, 2.02))
label(ax, "Separation bubble", (0.72, -0.86), (0.4, -2.05))
i = np.argmin(np.abs(HX - 3.4) + 10 * (HY > 0))
label(ax, "Horseshoe vortex (near the ground)", (HX[i], HY[i]), (3.9, -2.12))
label(ax, "Shear layer", (D + 1.0, float(wakep(D + 1.0))), (4.0, 2.02))
note(ax, D + 0.95, 0, "Recirculation")
note(ax, 6.3, 0, "Wake", 10.5)
fig.text(0.012, (h2 + 0.11) / FH, "(b) Plan, mid-height", ha="left", va="center", fontsize=10.5, weight="bold")
save(fig, "fig05_bluff_body_flow_v1")
