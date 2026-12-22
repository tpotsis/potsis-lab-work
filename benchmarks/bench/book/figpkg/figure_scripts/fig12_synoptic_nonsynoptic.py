"""Figure 12: Synoptic vs non-synoptic velocity profiles."""
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(8, 7))
z = np.linspace(1, 500, 200)

# Synoptic ABL (power law)
U_ref_syn = 30
alpha_syn = 0.25
z_g = 370
U_syn = U_ref_syn * (z/z_g)**alpha_syn
U_syn = np.clip(U_syn, 0, U_ref_syn)

# Thunderstorm downburst (Wood & Kwok model)
z_max = 80
U_max = 35
U_db = U_max * (z/z_max)**(1/6) * np.exp(1 - (z/z_max)/6)
U_db = np.clip(U_db, 0, 50)

# Tornado (Rankine-like)
r_max = 100
U_max_t = 40
U_tornado = U_max_t * np.exp(-((z-50)/150)**2) * (z/50)**0.5
U_tornado = np.clip(U_tornado, 0, 50)
# Tornado has max at some height then decreases
z_t_max = 60
U_tornado = U_max_t * (z/z_t_max) * np.exp(0.5*(1-(z/z_t_max)**2))

ax.plot(U_syn, z, 'b-', lw=2.5, label='Synoptic ABL (power law)')
ax.plot(U_db, z, 'r-', lw=2.5, label='Thunderstorm downburst')
ax.plot(U_tornado, z, 'g--', lw=2.5, label='Tornado (vertical profile)')

# Annotations
ax.annotate('Log/power law\nvalid here', xy=(U_syn[50], z[50]),
            xytext=(U_syn[50]+8, z[50]+50), fontsize=8, color='blue',
            arrowprops=dict(arrowstyle='->', color='blue', lw=1))

ax.annotate('Nose profile:\nmax near ground', xy=(U_db[15], z[15]),
            xytext=(35, 150), fontsize=8, color='red',
            arrowprops=dict(arrowstyle='->', color='red', lw=1))

# Reference height
ax.axhline(y=10, color='gray', ls=':', lw=1, alpha=0.5)
ax.text(1, 12, 'z = 10 m (reference)', fontsize=7, color='gray')

ax.set_xlabel('Wind speed U(z) [m/s]', fontsize=11)
ax.set_ylabel('Height z [m]', fontsize=11)
ax.set_title('Synoptic vs. Non-Synoptic Wind Speed Profiles', fontsize=12, fontweight='bold')
ax.set_xlim(0, 45)
ax.set_ylim(0, 500)
ax.legend(fontsize=9, loc='upper right')
ax.grid(True, alpha=0.3)

ax.text(20, 460, 'Conventional ABL\nassumptions break\ndown for non-synoptic\nevents',
        fontsize=9, ha='center', fontstyle='italic', color='#660000',
        bbox=dict(boxstyle='round', fc='lightyellow', ec='#660000', alpha=0.8))

plt.tight_layout()
plt.savefig('/home/claude/figures/fig12_synoptic_nonsynoptic.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 12 done")
