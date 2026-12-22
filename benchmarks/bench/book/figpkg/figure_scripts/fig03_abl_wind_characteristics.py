"""Figure 3: ABL wind characteristics (a) mean velocity, (b) TI, (c) integral length scales.
Based on ASCE 49-21 formulations."""
import matplotlib.pyplot as plt
import numpy as np

# ASCE 49-21 terrain parameters
# Exposure: alpha (power law), z_g (gradient height m), z_0 (roughness m)
exposures = {
    'A (Urban)':     {'alpha': 0.33, 'z_g': 460, 'z_0': 2.0,   'c': 0.45, 'color': '#cc3300', 'ls': '-'},
    'B (Suburban)':  {'alpha': 0.25, 'z_g': 370, 'z_0': 0.3,   'c': 0.30, 'color': '#0066cc', 'ls': '--'},
    'C (Open)':      {'alpha': 0.15, 'z_g': 270, 'z_0': 0.02,  'c': 0.20, 'color': '#009933', 'ls': '-.'},
}

z = np.linspace(5, 500, 200)  # height in metres

fig, axes = plt.subplots(1, 3, figsize=(14, 6), sharey=True)

# (a) Mean velocity profiles (power law)
ax = axes[0]
U_ref = 20.0  # reference at gradient height
for name, p in exposures.items():
    U = U_ref * (z / p['z_g'])**p['alpha']
    U = np.clip(U, 0, U_ref)
    ax.plot(U, z, color=p['color'], ls=p['ls'], lw=2, label=name)
ax.set_xlabel('Mean wind speed U(z) [m/s]', fontsize=10)
ax.set_ylabel('Height z [m]', fontsize=10)
ax.set_title('(a) Mean velocity profiles', fontsize=11, fontweight='bold')
ax.set_xlim(0, 22)
ax.set_ylim(0, 500)
ax.legend(fontsize=8, loc='upper left')
ax.grid(True, alpha=0.3)
# Power law annotation
ax.text(5, 420, r'$U(z) = U_g \left(\frac{z}{z_g}\right)^{\alpha}$',
        fontsize=10, bbox=dict(boxstyle='round', fc='white', alpha=0.8))

# (b) Turbulence intensity profiles
ax = axes[1]
for name, p in exposures.items():
    # ASCE 49-21 approximation: Iu = c * (10/z)^(alpha)
    # Simplified model based on ASCE provisions
    Iu = p['c'] * (10.0/z)**(p['alpha'])
    Iu = np.clip(Iu, 0.03, 0.6)
    ax.plot(Iu, z, color=p['color'], ls=p['ls'], lw=2, label=name)
ax.set_xlabel('Turbulence intensity Iu(z)', fontsize=10)
ax.set_title('(b) Turbulence intensity profiles', fontsize=11, fontweight='bold')
ax.set_xlim(0, 0.5)
ax.legend(fontsize=8, loc='upper right')
ax.grid(True, alpha=0.3)
ax.text(0.25, 420, r'$I_u(z) = c \left(\frac{10}{z}\right)^{\alpha}$',
        fontsize=10, bbox=dict(boxstyle='round', fc='white', alpha=0.8))

# (c) Integral length scales
ax = axes[2]
for name, p in exposures.items():
    # ASCE 49-21: Lux increases with height, depends on terrain
    # Approximate model: Lux = l_0 * (z/10)^epsilon
    if 'Urban' in name:
        l_0, eps = 60, 0.33
    elif 'Suburban' in name:
        l_0, eps = 100, 0.25
    else:
        l_0, eps = 150, 0.20
    Lux = l_0 * (z/10)**eps
    ax.plot(Lux, z, color=p['color'], ls=p['ls'], lw=2, label=name)
ax.set_xlabel(r'Integral length scale $L_u^x$ [m]', fontsize=10)
ax.set_title('(c) Integral length scales', fontsize=11, fontweight='bold')
ax.set_xlim(0, 500)
ax.legend(fontsize=8, loc='upper left')
ax.grid(True, alpha=0.3)
ax.text(50, 420, r'$L_u^x = l_0 \left(\frac{z}{10}\right)^{\epsilon}$',
        fontsize=10, bbox=dict(boxstyle='round', fc='white', alpha=0.8))

fig.suptitle('ABL Wind Characteristics — ASCE 49-21 Exposures', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/home/claude/figures/fig03_abl_wind_characteristics.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 03 done")
