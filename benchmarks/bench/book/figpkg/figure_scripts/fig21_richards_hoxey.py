"""Figure 21: Richards and Hoxey ABL profiles and downstream degradation."""
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 3, figsize=(14, 5))

z = np.linspace(0.01, 500, 500)
z0 = 0.03  # roughness length
ustar = 0.5
kappa = 0.41
Cmu = 0.09

# Richards & Hoxey profiles
U_rh = (ustar / kappa) * np.log((z + z0) / z0)
k_rh = ustar**2 / np.sqrt(Cmu) * np.ones_like(z)
eps_rh = ustar**3 / (kappa * (z + z0))

# Panel (a): Mean velocity — inlet vs degraded
ax = axes[0]
ax.plot(U_rh, z, 'b-', lw=2.5, label='Inlet (R&H)')
U_degraded = (ustar / kappa) * np.log((z + z0) / z0) * (1 - 0.15 * np.exp(-z/200))
ax.plot(U_degraded, z, 'r--', lw=2, label='Degraded (5H downstream)')
U_degraded2 = (ustar / kappa) * np.log((z + z0) / z0) * (1 - 0.25 * np.exp(-z/150))
ax.plot(U_degraded2, z, 'r:', lw=2, label='Degraded (10H downstream)')

ax.set_xlabel('U (m/s)', fontsize=10)
ax.set_ylabel('z (m)', fontsize=10)
ax.set_title('(a) Mean Velocity Profile', fontsize=10, fontweight='bold')
ax.set_ylim(0, 500)
ax.legend(fontsize=8)
ax.grid(True, alpha=0.3)

# Panel (b): TKE
ax = axes[1]
ax.plot(k_rh, z, 'b-', lw=2.5, label='Inlet (R&H)')
k_degraded = k_rh * (1 - 0.3 * np.exp(-z/100))
ax.plot(k_degraded, z, 'r--', lw=2, label='Degraded (5H)')
k_degraded2 = k_rh * (1 - 0.5 * np.exp(-z/80))
ax.plot(k_degraded2, z, 'r:', lw=2, label='Degraded (10H)')

ax.annotate('TKE decay\nnear ground', xy=(k_degraded[10], z[10]),
            xytext=(k_rh[10]+0.5, 100),
            fontsize=8, color='red',
            arrowprops=dict(arrowstyle='->', color='red', lw=1))

ax.set_xlabel(r'$k$ (m²/s²)', fontsize=10)
ax.set_ylabel('z (m)', fontsize=10)
ax.set_title('(b) Turbulent Kinetic Energy', fontsize=10, fontweight='bold')
ax.set_ylim(0, 500)
ax.legend(fontsize=8)
ax.grid(True, alpha=0.3)

# Panel (c): Dissipation rate
ax = axes[2]
ax.semilogx(eps_rh, z, 'b-', lw=2.5, label='Inlet (R&H)')
eps_degraded = eps_rh * (1 + 0.4 * np.exp(-z/50))
ax.semilogx(eps_degraded, z, 'r--', lw=2, label='Degraded (5H)')

ax.set_xlabel(r'$\varepsilon$ (m²/s³)', fontsize=10)
ax.set_ylabel('z (m)', fontsize=10)
ax.set_title(r'(c) Dissipation Rate $\varepsilon$', fontsize=10, fontweight='bold')
ax.set_ylim(0, 500)
ax.legend(fontsize=8)
ax.grid(True, alpha=0.3)

# Equation
fig.text(0.5, -0.03,
         (r'Richards & Hoxey (1993):  $U = \frac{u_*}{\kappa} \ln\frac{z+z_0}{z_0}$,  '
          r'$k = \frac{u_*^2}{\sqrt{C_\mu}}$,  '
          r'$\varepsilon = \frac{u_*^3}{\kappa(z+z_0)}$'),
         fontsize=10, ha='center',
         bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

fig.suptitle('Richards & Hoxey ABL Profiles and Downstream Degradation in RANS',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig21_richards_hoxey.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 21 done")
