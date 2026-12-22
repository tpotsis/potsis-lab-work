"""Figure 4: Power spectral density of longitudinal velocity fluctuations (ASCE 49-21)."""
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(9, 6))

# Von Karman spectrum (as referenced in ASCE 49-21)
# nS(n)/sigma^2 = 4 * (nLu/U) / (1 + 70.8*(nLu/U)^2)^(5/6)
U = 15.0  # m/s reference
Lu = 150.0  # integral length scale

f = np.logspace(-3, 2, 1000)  # frequency in Hz
fL_U = f * Lu / U  # reduced frequency

# Von Karman
nS_sigma2 = 4.0 * fL_U / (1 + 70.8 * fL_U**2)**(5.0/6.0)

ax.loglog(fL_U, nS_sigma2, 'b-', lw=2.5, label='Von Kármán spectrum')

# Mark the regions
# Energy-containing range
ax.axvspan(0.001, 0.1, alpha=0.08, color='red')
ax.text(0.02, 0.5, 'Energy-\ncontaining\nrange', fontsize=9, color='#cc0000',
        ha='center', va='center', fontstyle='italic')

# Inertial subrange
ax.axvspan(0.1, 10, alpha=0.08, color='green')
ax.text(1.0, 0.5, 'Inertial\nsubrange', fontsize=9, color='#006600',
        ha='center', va='center', fontstyle='italic')

# Dissipation range
ax.axvspan(10, 100, alpha=0.08, color='blue')
ax.text(30, 0.5, 'Dissipation\nrange', fontsize=9, color='#000066',
        ha='center', va='center', fontstyle='italic')

# -5/3 slope line
f_slope = np.logspace(-0.3, 1.2, 50)
slope_line = 0.3 * f_slope**(-2.0/3.0)
ax.loglog(f_slope, slope_line, 'k--', lw=1, alpha=0.5)
ax.text(3, 0.12, r'$\sim f^{-5/3}$', fontsize=11, rotation=-35, color='k', alpha=0.6)

# RANS vs LES annotation
ax.annotate('', xy=(0.5, 0.005), xytext=(100, 0.005),
            arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
ax.text(7, 0.003, 'RANS models all', fontsize=8, ha='center', color='red')

ax.annotate('', xy=(5, 0.0015), xytext=(100, 0.0015),
            arrowprops=dict(arrowstyle='<->', color='#cc6600', lw=1.5))
ax.text(20, 0.001, 'LES resolves ←  → models (SGS)', fontsize=8, ha='center', color='#cc6600')

# LES filter cut-off
ax.axvline(x=5, color='orange', ls=':', lw=2, alpha=0.7)
ax.text(5.5, 0.35, r'LES filter $\Delta$', fontsize=9, color='orange', rotation=90, va='top')

ax.set_xlabel(r'Reduced frequency $fL_u^x / U$', fontsize=11)
ax.set_ylabel(r'$\frac{fS_u(f)}{\sigma_u^2}$', fontsize=14, rotation=0, labelpad=25)
ax.set_title('Power Spectral Density — Von Kármán Spectrum (ASCE 49-21)', fontsize=12, fontweight='bold')
ax.set_xlim(0.005, 100)
ax.set_ylim(0.0005, 1)
ax.legend(fontsize=10, loc='upper right')
ax.grid(True, which='both', alpha=0.2)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig04_power_spectral_density.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 04 done")
