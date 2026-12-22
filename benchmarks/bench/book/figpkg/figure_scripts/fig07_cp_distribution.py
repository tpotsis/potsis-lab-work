"""Figure 7: Surface pressure coefficient distribution on a rectangular building."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(figsize=(12, 6))
ax.set_xlim(-1, 13)
ax.set_ylim(-1.5, 5)
ax.set_aspect('equal')
ax.axis('off')

# "Unfolded" building surfaces: Windward | Roof | Leeward | Side
surfaces = [
    {'x0': 0, 'w': 2.5, 'h': 3, 'label': 'Windward\nface', 'cp_vals': [0.8, 0.7, 0.6, 0.5]},
    {'x0': 3, 'w': 3, 'h': 3, 'label': 'Roof', 'cp_vals': [-1.2, -0.8, -0.5, -0.3]},
    {'x0': 6.5, 'w': 2.5, 'h': 3, 'label': 'Leeward\nface', 'cp_vals': [-0.3, -0.3, -0.3, -0.3]},
    {'x0': 9.5, 'w': 2.5, 'h': 3, 'label': 'Side\nwall', 'cp_vals': [-0.7, -0.6, -0.5, -0.4]},
]

cmap = plt.cm.RdBu_r
norm = plt.Normalize(vmin=-1.5, vmax=1.0)

for s in surfaces:
    # Draw surface rectangle
    rect = mpatches.Rectangle((s['x0'], 0), s['w'], s['h'], fc='white', ec='k', lw=1.5)
    ax.add_patch(rect)
    # Shade with Cp gradient (vertical bands)
    n_bands = len(s['cp_vals'])
    band_h = s['h'] / n_bands
    for i, cp in enumerate(s['cp_vals']):
        y = s['h'] - (i+1)*band_h
        band = mpatches.Rectangle((s['x0'], y), s['w'], band_h,
                                    fc=cmap(norm(cp)), ec='none', alpha=0.6)
        ax.add_patch(band)
        ax.text(s['x0']+s['w']/2, y+band_h/2, f'Cp = {cp:.1f}',
                fontsize=8, ha='center', va='center', fontweight='bold')
    ax.text(s['x0']+s['w']/2, -0.4, s['label'], fontsize=9, ha='center', va='top')

# Wind arrow
ax.annotate('', xy=(-0.3, 1.5), xytext=(-0.9, 1.5),
            arrowprops=dict(arrowstyle='->', color='#0066cc', lw=3))
ax.text(-0.9, 2.0, 'U', fontsize=14, color='#0066cc', fontweight='bold')

# Pressure distribution arrows on windward
for y_frac in [0.3, 0.5, 0.7]:
    y = y_frac * 3
    length = 0.4 + 0.3 * y_frac
    ax.annotate('', xy=(0, y), xytext=(-length, y),
                arrowprops=dict(arrowstyle='->', color='red', lw=1.2))

# Suction arrows on roof
for x_frac in [0.2, 0.5, 0.8]:
    x = 3 + x_frac * 3
    length = 0.3 + 0.3 * (1-x_frac)
    ax.annotate('', xy=(x, 3+length), xytext=(x, 3),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.2))

# Annotation
ax.text(1.25, 3.3, '+ pressure', fontsize=9, ha='center', color='red', fontweight='bold')
ax.text(4.5, 3.8, '- suction', fontsize=9, ha='center', color='blue', fontweight='bold')
ax.text(7.75, 3.3, '- suction', fontsize=9, ha='center', color='blue', fontweight='bold')

# Cp definition
ax.text(5, 4.5, r'$C_p = \frac{p - p_{\infty}}{\frac{1}{2}\rho U_{\mathrm{ref}}^2}$',
        fontsize=14, ha='center', va='center',
        bbox=dict(boxstyle='round', fc='white', ec='k', lw=1))

# Colorbar
sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])
cbar = plt.colorbar(sm, ax=ax, orientation='horizontal', fraction=0.05, pad=0.15,
                     aspect=30, shrink=0.5)
cbar.set_label('Pressure coefficient Cp', fontsize=10)

ax.set_title('Surface Pressure Coefficient Distribution', fontsize=13,
             fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig07_cp_distribution.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 07 done")
