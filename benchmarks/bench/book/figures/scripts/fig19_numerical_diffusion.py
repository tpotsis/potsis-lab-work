"""Figure 19: numerical diffusion, computed. Linear advection d(phi)/dt + u d(phi)/dx = 0 of a top-hat on a
periodic domain of length 1, u = 1, Courant number 0.5, after one pass (t = 1).
Schemes: first-order upwind; second-order Lax-Wendroff (unlimited, oscillates); second-order TVD with the
van Leer limiter (as limitedLinear / vanLeer in OpenFOAM).
(a) N = 100 cells, the three schemes against the exact solution. (b) upwind on N = 50, 100, 400 and 1600 cells."""
import numpy as np
from bookstyle import *


def run(N, scheme, Co=0.5, T=1.0):
    dx = 1.0 / N
    x = (np.arange(N) + 0.5) * dx
    phi = ((x > 0.2) & (x < 0.45)).astype(float)
    nt = int(round(T / (Co * dx)))
    for _ in range(nt):
        d = np.roll(phi, -1) - phi                       # phi_{i+1} - phi_i
        if scheme == "upwind":
            flux = phi                                    # face i+1/2 value
        elif scheme == "lw":
            flux = phi + 0.5 * (1 - Co) * d
        else:                                             # van Leer TVD
            dm = phi - np.roll(phi, 1)
            r = np.where(np.abs(d) > 1e-12, dm / np.where(np.abs(d) > 1e-12, d, 1), 0.0)
            lim = (r + np.abs(r)) / (1 + np.abs(r))
            flux = phi + 0.5 * (1 - Co) * lim * d
        phi = phi - Co * (flux - np.roll(flux, 1))
    return x, phi


fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.0), sharey=True)
fig.subplots_adjust(left=0.08, right=0.99, bottom=0.17, top=0.93, wspace=0.08)
xe = np.linspace(0, 1, 2001)
ex = ((xe > 0.2) & (xe < 0.45)).astype(float)
for ax in (a, b):
    ax.plot(xe, ex, color=INK, lw=1.0, label="Exact")
x, p = run(100, "upwind"); a.plot(x, p, color=ORANGE, lw=1.5, label="1st-order upwind")
x, p = run(100, "lw"); a.plot(x, p, color=INK2, lw=1.0, ls=(0, (3, 1.5)), label="2nd-order, unlimited")
x, p = run(100, "tvd"); a.plot(x, p, color=BLUE, lw=1.5, label="2nd-order TVD (van Leer)")
a.set_title("(a)  $N$ = 100 cells, Co = 0.5, after one pass", fontsize=9, loc="left")
for N, c in ((50, "#f9b48f"), (100, ORANGE), (400, "#b8501e"), (1600, "#6b2a0c")):
    x, p = run(N, "upwind"); b.plot(x, p, color=c, lw=1.3, label=f"upwind, $N$ = {N}")
b.set_title("(b)  First-order upwind, mesh refinement", fontsize=9, loc="left")
for ax, l in ((a, "(a)"), (b, "(b)")):
    ax.set_xlim(0.05, 0.6); ax.set_ylim(-0.25, 1.75)
    ax.set_xlabel("$x/L$")
    ax.legend(loc="upper center", frameon=False, fontsize=7.5, ncol=2, columnspacing=0.8, handlelength=1.6)
    ax.spines[["top", "right"]].set_visible(False)
a.set_ylabel(r"$\phi$")
save(fig, "fig19_numerical_diffusion_v1")
