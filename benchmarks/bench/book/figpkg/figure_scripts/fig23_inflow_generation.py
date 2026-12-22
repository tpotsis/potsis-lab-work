"""Figure 23: Classification of LES inflow generation methods."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

def draw_box(ax, x, y, w, h, text, fc='#E8F4FD', ec='#2c5aa0', fs=8, bold=False):
    rect = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                                     fc=fc, ec=ec, lw=1.5)
    ax.add_patch(rect)
    fw = 'bold' if bold else 'normal'
    ax.text(x+w/2, y+h/2, text, fontsize=fs, ha='center', va='center',
            fontweight=fw, wrap=True)

# Title box
draw_box(ax, 4, 8.8, 6, 0.8, 'LES Inflow Generation Methods',
         fc='#2c5aa0', ec='#2c5aa0', fs=12, bold=True)
ax.texts[-1].set_color('white')

# Two main branches
draw_box(ax, 1, 7, 4.5, 0.7, 'Precursor / Recycling', fc='#B3D9FF', fs=10, bold=True)
draw_box(ax, 8.5, 7, 4.5, 0.7, 'Synthetic / Artificial', fc='#FFD9B3', ec='#cc6600', fs=10, bold=True)

# Connecting lines from title
ax.plot([7, 7], [8.8, 8.3], 'k-', lw=2)
ax.plot([3.25, 10.75], [8.3, 8.3], 'k-', lw=2)
ax.plot([3.25, 3.25], [8.3, 7.7], 'k-', lw=2)
ax.plot([10.75, 10.75], [8.3, 7.7], 'k-', lw=2)

# Left branch sub-items
left_items = [
    (0.3, 5.5, 'Separate precursor\nsimulation\n(driver domain)', '#D6EBFF'),
    (0.3, 3.8, 'Recycling method\n(Lund et al., 1998)', '#D6EBFF'),
    (0.3, 2.1, 'Mapped inflow\n(concurrent precursor)', '#D6EBFF'),
]
for x, y, text, fc in left_items:
    draw_box(ax, x, y, 4.5, 1.2, text, fc=fc)

# Lines from left branch
ax.plot([3.25, 3.25], [7, 6.7], 'k-', lw=1.5)
for _, y, _, _ in left_items:
    ax.plot([3.25, 3.25], [y+1.2, y+1.2], 'k-', lw=1)
ax.plot([3.25, 3.25], [6.7, 2.1+1.2], 'k-', lw=1.5)

# Right branch sub-items
right_items = [
    (8.2, 5.5, 'Random Fourier modes\n(spectral synthesiser)\n(Kraichnan, 1970; Smirnov, 2001)', '#FFE8D1'),
    (8.2, 3.8, 'Digital filter method\n(Klein et al., 2003)', '#FFE8D1'),
    (8.2, 2.1, 'Vortex method\n(Mathey et al., 2006;\nSergent, 2002)', '#FFE8D1'),
    (8.2, 0.4, 'Dynamic Terrain\n(Potsis & Stathopoulos,\n2024)', '#CCFFCC'),
]
for x, y, text, fc in right_items:
    ec_color = '#009933' if 'Dynamic' in text else '#cc6600'
    lw = 2.5 if 'Dynamic' in text else 1.5
    draw_box(ax, x, y, 4.5, 1.2, text, fc=fc, ec=ec_color)

# Lines from right branch
ax.plot([10.75, 10.75], [7, 6.7], 'k-', lw=1.5)
ax.plot([10.75, 10.75], [6.7, 0.4+1.2], 'k-', lw=1.5)

# Pro/con annotations
ax.text(5.5, 6.0, '+ Physically correct\n+ Full spectral content\n− Expensive\n− Domain-dependent',
        fontsize=7, color='#2c5aa0',
        bbox=dict(boxstyle='round', fc='white', ec='#2c5aa0', alpha=0.8))

ax.text(5.5, 3.0, '+ Computationally cheaper\n+ Easy to implement\n− May lack spatial\n  correlations\n− Needs development length',
        fontsize=7, color='#cc6600',
        bbox=dict(boxstyle='round', fc='white', ec='#cc6600', alpha=0.8))

ax.set_title('Classification of LES Inflow Generation Methods',
             fontsize=13, fontweight='bold', y=1.02)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig23_inflow_generation.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 23 done")
