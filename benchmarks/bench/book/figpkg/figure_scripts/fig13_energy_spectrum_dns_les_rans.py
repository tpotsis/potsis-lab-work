"""Figure 13: Turbulence energy spectrum with DNS, LES, RANS resolution."""
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(9, 6))

k = np.logspace(-1, 4, 500)
# Model spectrum E(k) ~ k^(-5/3) in inertial range
E = np.zeros_like(k)
k_e = 5  # energy-containing peak
k_d = 2000  # dissipation start
for i, ki in enumerate(k):
    if ki < k_e:
        E[i] = 0.5 * (ki/k_e)**2
    elif ki < k_d:
        E[i] = 0.5 * (ki/k_e)**(-5/3)
    else:
        E[i] = 0.5 * (k_d/k_e)**(-5/3) * np.exp(-(ki-k_d)/500)

ax.loglog(k, E, 'k-', lw=2.5, label='Full spectrum E(κ)')

# -5/3 reference
k_ref = np.logspace(0.8, 2.8, 50)
E_ref = 2 * k_ref**(-5/3)
ax.loglog(k_ref, E_ref, 'k--', lw=1, alpha=0.4)
ax.text(50, 0.03, r'$\kappa^{-5/3}$', fontsize=12, rotation=-38, color='k', alpha=0.5)

# DNS region (all resolved)
ax.fill_between(k, 1e-6, E, where=(k > 0), alpha=0.05, color='green')
ax.text(1, 0.001, 'DNS resolves all', fontsize=9, color='green', fontweight='bold')

# LES cut-off
k_les = 100
ax.axvline(x=k_les, color='orange', ls='--', lw=2, alpha=0.7)
ax.fill_between(k, 1e-6, E, where=(k < k_les), alpha=0.12, color='blue')
ax.fill_between(k, 1e-6, E, where=(k >= k_les), alpha=0.12, color='red')
ax.text(5, 0.3, 'LES resolved', fontsize=10, color='blue', fontweight='bold')
ax.text(300, 0.15, 'LES modelled\n(SGS)', fontsize=9, color='red', fontweight='bold')
ax.annotate(r'LES filter cut-off $\kappa_c = \pi/\Delta$', xy=(k_les, 0.02),
            xytext=(k_les*3, 0.06), fontsize=9, color='orange',
            arrowprops=dict(arrowstyle='->', color='orange', lw=1.5))

# RANS region
ax.annotate('', xy=(0.15, 0.6), xytext=(5000, 0.6),
            arrowprops=dict(arrowstyle='<->', color='#cc3300', lw=2))
ax.text(30, 0.8, 'RANS models everything', fontsize=10, color='#cc3300', fontweight='bold')

# Region labels
ax.text(0.3, 0.0003, 'Energy-\ncontaining\nrange', fontsize=8, ha='center',
        fontstyle='italic', color='#444444')
ax.text(30, 0.0003, 'Inertial\nsubrange', fontsize=8, ha='center',
        fontstyle='italic', color='#444444')
ax.text(3000, 0.0003, 'Dissipation\nrange', fontsize=8, ha='center',
        fontstyle='italic', color='#444444')

ax.set_xlabel(r'Wavenumber $\kappa$ [1/m]', fontsize=11)
ax.set_ylabel(r'Energy spectrum $E(\kappa)$ [m³/s²]', fontsize=11)
ax.set_title('Turbulence Energy Spectrum: DNS, LES and RANS', fontsize=12, fontweight='bold')
ax.set_xlim(0.1, 5000)
ax.set_ylim(1e-5, 2)
ax.grid(True, which='both', alpha=0.15)

import matplotlib.patches as mpatches
legend_elements = [
    mpatches.Patch(fc='blue', alpha=0.2, label='LES resolved scales'),
    mpatches.Patch(fc='red', alpha=0.2, label='LES modelled (SGS)'),
    mpatches.Patch(fc='green', alpha=0.1, label='DNS (all resolved)'),
]
ax.legend(handles=legend_elements, fontsize=9, loc='lower left')

plt.tight_layout()
plt.savefig('/home/claude/figures/fig13_energy_spectrum_dns_les_rans.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 13 done")
