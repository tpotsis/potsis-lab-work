"""Figure 4: power spectral density of the longitudinal velocity (von Karman, 1948).
f S/sigma^2 = 4 x / (1 + 70.8 x^2)^(5/6), x = f Lu/U. The von Karman form has no viscous range:
the drop at high frequency is a schematic factor exp(-5.2 k eta), for sigma_u = 2.5 m/s, Lu = 150 m."""
import numpy as np
from matplotlib.patches import Rectangle
from bookstyle import *

LU, SIG, NU, DX = 150.0, 2.5, 1.5e-5, 5.0
eta = (NU**3 / (SIG**3 / LU))**0.25
xd = 0.1 * LU / (2 * np.pi * eta)          # k eta = 0.1, start of the dissipation range
xc = LU / (2 * DX)                         # LES cut-off, wavelength of two cells
vk = lambda x: 4 * x / (1 + 70.8 * x**2)**(5 / 6)
x = np.logspace(-3, 5, 1500)
print(f"eta = {eta*1000:.2f} mm, dissipation from {xd:.0f}, LES cut-off at {xc:.0f}")
u = np.logspace(-6, np.log10(xc), 40000)
print("variance below the cut-off:", np.trapezoid(vk(u), np.log(u)))

fig = plt.figure(figsize=(6.5, 4.5))
ax = fig.add_axes([0.105, 0.275, 0.865, 0.70])
ax.set(xscale="log", yscale="log", xlim=(1e-3, 1e5), ylim=(1e-5, 3))
XI = 1.0                                   # start of the inertial subrange (slope within 1 % of -2/3)
for a, b, c, t in ((1e-3, XI, "#fdeadf", "Energy-containing\nrange"), (XI, xd, "#e6f0fc", "Inertial subrange"),
                   (xd, 1e5, "#e2f5f0", "Dissipation\nrange")):
    ax.axvspan(a, b, fc=c, ec="none", zorder=0)
    ax.text(np.sqrt(max(a, xc if a == XI else a) * b), 1.35, t, ha="center", va="center", fontsize=10, linespacing=1.1)
ax.plot(x, vk(x), color=INK2, lw=1.2, ls=(0, (4, 2)), label="von Kármán spectrum")
ax.plot(x, vk(x) * np.exp(-5.2 * 2 * np.pi * x * eta / LU), color=BLUE, lw=2.2, label="With viscous dissipation (schematic)")
s = np.array([6, 600.])
ax.plot(s, 0.27 * s**(-2 / 3), color=INK, lw=1)
ax.text(75, 0.024, r"$fS_u \propto f^{-2/3}$   ($S_u \propto f^{-5/3}$)", fontsize=10, ha="left", va="bottom")
ax.axvline(xc, color=ORANGE, lw=1.5, ls=(0, (2, 1.5)))
ax.text(xc * 0.8, 2.2e-4, "LES cut-off\n$fL_u^x/U = L_u^x/2\\Delta$", ha="right", va="center", fontsize=10)
ax.set_ylabel(r"$f\,S_u(f)/\sigma_u^2$")
ax.legend(loc="lower left", frameon=False, bbox_to_anchor=(0.0, 0.0))
ax.minorticks_off()
ax.spines[["top", "right"]].set_visible(False)
ax.set_xlabel("Reduced frequency, $fL_u^x/U$", labelpad=2)

# what each approach resolves, on the same frequency axis
b = fig.add_axes([0.105, 0.02, 0.865, 0.135])
b.set(xscale="log", xlim=(1e-3, 1e5), ylim=(0, 2))
b.axis("off")
for y, name, parts in ((1.08, "RANS", ((1e-3, 1e5, LIGHT, "all turbulent scales modelled"),)),
                       (0.05, "LES", ((1e-3, xc, "#a9cdf5", "resolved"), (xc, 1e5, LIGHT, "modelled (SGS)")))):
    for lo, hi, c, t in parts:
        b.add_patch(Rectangle((lo, y), hi - lo, 0.85, fc=c, ec="white", lw=1))
        b.text(np.sqrt(lo * hi), y + 0.41, t, ha="center", va="center", fontsize=10)
    b.text(-0.012, (y + 0.41) / 2, name, transform=b.transAxes, ha="right", va="center", fontsize=10)
save(fig, "fig04_power_spectral_density_v1")
