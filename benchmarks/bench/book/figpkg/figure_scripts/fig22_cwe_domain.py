"""Figure 22: CWE computational domain with boundary condition types."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(figsize=(12, 7))
ax.set_xlim(-1, 14)
ax.set_ylim(-1, 9)
ax.set_aspect('equal')
ax.axis('off')

# Domain outline
domain = mpatches.Rectangle((0, 0), 12, 7, fc='#f8f8ff', ec='black', lw=2)
ax.add_patch(domain)

# Building
bldg_x, bldg_y = 4, 0
bldg_w, bldg_h = 1, 1.5
bldg = mpatches.Rectangle((bldg_x, bldg_y), bldg_w, bldg_h,
                            fc='#cccccc', ec='black', lw=2.5)
ax.add_patch(bldg)
ax.text(bldg_x + bldg_w/2, bldg_h/2, 'Building', fontsize=8, ha='center',
        va='center', fontweight='bold')

# Inlet (left wall)
ax.annotate('', xy=(0, 3.5), xytext=(-0.5, 3.5),
            arrowprops=dict(arrowstyle='->', color='blue', lw=3))
ax.text(-0.8, 5, 'INLET', fontsize=11, fontweight='bold', color='blue',
        rotation=90, va='center')
inlet_text = ('ABL velocity profile\n'
              r'$U(z), k(z), \varepsilon(z)$' '\n'
              'or LES inflow')
ax.text(-0.9, 2.5, inlet_text, fontsize=7, color='blue', ha='right')

# Outlet (right wall)
ax.annotate('', xy=(12.5, 3.5), xytext=(12, 3.5),
            arrowprops=dict(arrowstyle='->', color='red', lw=3))
ax.text(12.8, 5, 'OUTLET', fontsize=11, fontweight='bold', color='red',
        rotation=90, va='center')
ax.text(12.8, 2.5, 'Zero gradient\nor convective', fontsize=7, color='red', ha='left')

# Top (symmetry / slip)
ax.text(6, 7.3, 'TOP: Symmetry / slip wall', fontsize=10, fontweight='bold',
        ha='center', color='#cc6600')
ax.plot([0, 12], [7, 7], color='#cc6600', lw=3)

# Ground (wall with roughness)
ax.text(6, -0.5, 'GROUND: No-slip wall + roughness', fontsize=10,
        fontweight='bold', ha='center', color='#009933')
ax.plot([0, 12], [0, 0], color='#009933', lw=3)
# Roughness elements
for xr in np.arange(0.5, 12, 0.6):
    if not (bldg_x - 0.3 < xr < bldg_x + bldg_w + 0.3):
        ax.plot([xr, xr+0.15], [0, 0.15], 'g-', lw=0.8)

# Side walls
ax.text(6, 7.8, '(SIDES: Symmetry / periodic — in 3D)', fontsize=8,
        ha='center', color='purple', fontstyle='italic')

# Dimension annotations
# 5H upstream
ax.annotate('', xy=(bldg_x, -0.7), xytext=(0, -0.7),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(bldg_x/2, -0.9, '5H', fontsize=9, ha='center', fontweight='bold')

# 15H downstream
ax.annotate('', xy=(12, -0.7), xytext=(bldg_x+bldg_w, -0.7),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text((12+bldg_x+bldg_w)/2, -0.9, '15H', fontsize=9, ha='center',
        fontweight='bold')

# Height
ax.annotate('', xy=(13, 7), xytext=(13, 0),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(13.3, 3.5, '5–6H', fontsize=9, va='center', fontweight='bold')

# H label on building
ax.annotate('', xy=(bldg_x-0.3, bldg_h), xytext=(bldg_x-0.3, 0),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(bldg_x-0.6, bldg_h/2, 'H', fontsize=10, va='center', fontweight='bold')

# Flow direction arrow
ax.annotate('', xy=(8, 6), xytext=(5, 6),
            arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=2))
ax.text(6.5, 6.3, 'Flow direction', fontsize=9, ha='center', color='#2c5aa0')

# Best practice box
bp_text = ('Best practice guidelines:\n'
           '• Inlet: 5H from building\n'
           '• Outlet: 15H from building\n'
           '• Top/sides: 5–6H from building\n'
           '• Blockage ratio < 3%')
ax.text(9, 3.5, bp_text, fontsize=8, va='center',
        bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1, alpha=0.9))

ax.set_title('Computational Domain and Boundary Conditions for CWE Simulations',
             fontsize=12, fontweight='bold', pad=15)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig22_cwe_domain.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 22 done")
