"""Figure 2: ABL structure schematic."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(figsize=(10, 7))
ax.set_xlim(0, 10)
ax.set_ylim(0, 8)
ax.axis('off')

# Ground
ax.fill_between([0, 10], [0, 0], [0.3, 0.3], color='#8B7355', alpha=0.6)
ax.plot([0, 10], [0.3, 0.3], 'k-', lw=1.5)
# Buildings on ground
for x in [0.5, 1.2, 2.0, 2.6, 3.5, 4.5, 5.2, 6.0, 7.0, 7.8, 8.5]:
    h = np.random.uniform(0.2, 0.7)
    w = np.random.uniform(0.15, 0.3)
    rect = mpatches.FancyBboxPatch((x, 0.3), w, h, boxstyle="square,pad=0",
                                     fc='#555555', ec='k', lw=0.5)
    ax.add_patch(rect)

# Layer boundaries
# Surface layer ~ 10% of ABL
surface_h = 1.3
abl_h = 5.5
free_h = 7.5

# Surface layer
ax.fill_between([0, 10], [0.3, 0.3], [surface_h, surface_h], color='#FFE4B5', alpha=0.3)
ax.plot([0, 10], [surface_h, surface_h], 'k--', lw=1, alpha=0.6)

# Ekman/outer layer
ax.fill_between([0, 10], [surface_h, surface_h], [abl_h, abl_h], color='#B0E0E6', alpha=0.2)
ax.plot([0, 10], [abl_h, abl_h], 'k-', lw=1.5, alpha=0.8)

# Free atmosphere
ax.fill_between([0, 10], [abl_h, abl_h], [free_h, free_h], color='#E0E0FF', alpha=0.15)

# Layer labels
ax.text(9.5, 0.75, 'Surface layer\n(~50–200 m)', fontsize=9, ha='right', va='center',
        fontstyle='italic', color='#8B4513')
ax.text(9.5, 3.4, 'Ekman layer\n(outer ABL)', fontsize=9, ha='right', va='center',
        fontstyle='italic', color='#4682B4')
ax.text(9.5, 6.5, 'Free atmosphere\n(geostrophic wind)', fontsize=9, ha='right', va='center',
        fontstyle='italic', color='#6666AA')

# Height annotations
ax.annotate('', xy=(0.15, 0.3), xytext=(0.15, abl_h),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1.2))
ax.text(0.3, 2.9, 'δ ≈ 1–2 km\n(ABL depth)', fontsize=8, va='center', rotation=90)

# Wind engineering region bracket
ax.annotate('', xy=(1.0, 0.3), xytext=(1.0, 2.5),
            arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
ax.text(1.15, 1.4, 'Wind\nengineering\nregion\n(≤ 500 m)', fontsize=8, va='center',
        color='red', fontweight='bold')

# Velocity profile
z = np.linspace(0.3, abl_h, 100)
u_ref = 5.0
z_ref = abl_h
alpha = 0.3  # urban
u = u_ref * ((z - 0.3)/(z_ref - 0.3))**alpha
# Scale for plotting
u_plot = 3.0 + u * 0.8

ax.plot(u_plot, z, 'b-', lw=2.5, label='Mean velocity U(z)')
ax.fill_betweenx(z, 3.0, u_plot, alpha=0.1, color='blue')

# Geostrophic wind above ABL
ax.plot([u_plot[-1], u_plot[-1]+0.3], [abl_h, free_h], 'b--', lw=1.5, alpha=0.5)
ax.annotate('Ug (geostrophic)', xy=(u_plot[-1]+0.3, 6.5), fontsize=8, color='blue')

# U(z) label
ax.annotate('U(z)', xy=(u_plot[50], z[50]), xytext=(u_plot[50]+0.8, z[50]+0.5),
            fontsize=10, color='blue', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='blue', lw=1))

# Turbulent eddies (decorative)
for cx, cy, r in [(4, 1.0, 0.25), (5.5, 1.5, 0.3), (6, 2.5, 0.4),
                   (4.5, 3.5, 0.5), (7, 4.0, 0.45), (5, 4.8, 0.35)]:
    theta = np.linspace(0, 2*np.pi, 50)
    spiral_r = r * (1 + 0.3*np.sin(3*theta))
    ax.plot(cx + spiral_r*np.cos(theta), cy + spiral_r*np.sin(theta),
            color='gray', lw=0.6, alpha=0.4)

# Title
ax.text(5, 7.7, 'Structure of the Atmospheric Boundary Layer', fontsize=13,
        ha='center', fontweight='bold')

# Height scale bar
ax.text(0.3, abl_h+0.15, 'δ', fontsize=11, fontweight='bold')
ax.text(0.3, surface_h+0.1, '~0.1δ', fontsize=8)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig02_abl_structure.png', dpi=300, bbox_inches='tight',
            facecolor='white')
plt.close()
print("Fig 02 done")
