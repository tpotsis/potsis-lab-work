"""Fig N10 (Ch2 v0.4, Section 2.3.8): anisotropic filters.
(a) Kernel of the anisotropic elliptic (differential) filter of Germano (1986):
    phi = phi_bar - d/dx_l (D_lm d(phi_bar)/dx_m), D_lm = diag(Dx^2, Dy^2, Dz^2),
    3D Green's function G = exp(-r)/(4 pi r Dx Dy Dz), r = sqrt((x/Dx)^2 + (y/Dy)^2 + (z/Dz)^2),
    shown as G 4 pi Dx Dy Dz = exp(-r)/r on the plane y = 0 (contours = constant r) for a pancake cell Dx = Dy = 4 Dz (typical ABL grid).
(b) Equivalent filter width Delta / Delta_max against the aspect ratio a = Delta_min/Delta_max
    for Deardorff (1970) (cube root of the cell volume), the maximum length, and the
    correction of Scotti, Meneveau and Lilly (1993):
    Delta = (D1 D2 D3)^(1/3) cosh( sqrt( 4/27 [ (ln a1)^2 - ln a1 ln a2 + (ln a2)^2 ] ) ).
    Pancake cell (one small side): a1 = 1, a2 = a. Cigar cell (two small sides): a1 = a2 = a."""
import numpy as np
import matplotlib.pyplot as plt
from bookstyle import save, INK, INK2, BLUE, ORANGE, AQUA

DX, DZ = 4.0, 1.0
x = np.linspace(-14, 14, 701)
z = np.linspace(-4, 4, 401)
X, Z = np.meshgrid(x, z)
R = np.maximum(np.sqrt((X / DX) ** 2 + (Z / DZ) ** 2), 1e-3)
GN = np.exp(-R) / R                  # G * 4 pi Dx Dy Dz

a = np.logspace(-2, 0, 300)
la = np.log(a)
f = np.cosh(np.sqrt(4.0 / 27.0 * la ** 2))
dear_pan, dear_cig = a ** (1 / 3), a ** (2 / 3)

fig = plt.figure(figsize=(6.5, 4.6))
a1 = fig.add_axes([0.09, 0.66, 0.86, 0.31])
a2 = fig.add_axes([0.09, 0.10, 0.45, 0.43])
rl = np.array([3.0, 2.0, 1.0])
lev = np.exp(-rl) / rl
cs = a1.contour(X, Z, GN, levels=lev, colors=[BLUE], linewidths=0.9)
a1.clabel(cs, fmt={v: f"r = {r:g}" for v, r in zip(lev, rl)}, fontsize=7)
a1.add_patch(plt.Rectangle((-DX / 2, -DZ / 2), DX, DZ, fill=False, ec=INK, lw=1.0))
a1.annotate(r"cell $\Delta_x \times \Delta_z$, $\Delta_x = 4\Delta_z$", xy=(DX / 2, DZ / 2), xytext=(13.5, 3.4), ha="right", va="top", fontsize=8, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.6))
a1.set_aspect("equal")
a1.set_xlim(-14, 14)
a1.set_ylim(-4, 4)
a1.set_xlabel(r"$x/\Delta_z$ (horizontal)")
a1.set_ylabel(r"$z/\Delta_z$")
a1.text(-13.6, 3.5, "(a)", va="top")

a2.semilogx(a, np.ones_like(a), color=INK2, lw=1.0, ls=":", label=r"$\max(\Delta_i)$")
a2.semilogx(a, dear_pan, color=BLUE, lw=1.3, label="Deardorff (1970), pancake")
a2.semilogx(a, dear_pan * f, color=BLUE, lw=1.3, ls="--", label="Scotti et al. (1993), pancake")
a2.semilogx(a, dear_cig, color=ORANGE, lw=1.3, label="Deardorff (1970), cigar")
a2.semilogx(a, dear_cig * f, color=ORANGE, lw=1.3, ls="--", label="Scotti et al. (1993), cigar")
a2.set_xlim(1e-2, 1)
a2.set_ylim(0, 1.05)
a2.set_xlabel(r"Aspect ratio $a = \Delta_{min}/\Delta_{max}$")
a2.set_ylabel(r"$\Delta/\Delta_{max}$")
a2.text(0.04, 0.95, "(b)", transform=a2.transAxes, va="top")
a2.legend(frameon=False, loc="center left", bbox_to_anchor=(1.03, 0.5), fontsize=8)
save(fig, "figN10_anisotropic_filter_v1")
