"""Figure 14: Finite volume discretisation schematic."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(figsize=(9, 7))
ax.set_xlim(-0.5, 8)
ax.set_ylim(-0.5, 7)
ax.set_aspect('equal')
ax.axis('off')

# Draw a grid of cells
cell_size = 2.0
for i in range(3):
    for j in range(3):
        x0 = i * cell_size + 0.5
        y0 = j * cell_size + 0.5
        fc = '#E8F4FD' if (i == 1 and j == 1) else 'white'
        lw = 2.5 if (i == 1 and j == 1) else 1
        ec = '#2c5aa0' if (i == 1 and j == 1) else '#888888'
        rect = mpatches.Rectangle((x0, y0), cell_size, cell_size,
                                    fc=fc, ec=ec, lw=lw)
        ax.add_patch(rect)

# Central cell (P)
cx, cy = 1.5 + cell_size/2, 1.5 + cell_size/2
ax.plot(cx, cy, 'ko', ms=8)
ax.text(cx+0.15, cy+0.15, 'P', fontsize=14, fontweight='bold', color='#2c5aa0')

# Neighbour cell centres
neighbours = {
    'E': (cx+cell_size, cy), 'W': (cx-cell_size, cy),
    'N': (cx, cy+cell_size), 'S': (cx, cy-cell_size),
}
for label, (nx, ny) in neighbours.items():
    ax.plot(nx, ny, 'ko', ms=6)
    dx = 0.15 if 'E' in label else (-0.3 if 'W' in label else 0.15)
    dy = 0.15 if 'N' in label else (-0.25 if 'S' in label else 0.15)
    ax.text(nx+dx, ny+dy, label, fontsize=11, fontweight='bold', color='#cc3300')

# Face centres and labels
faces = {
    'e': (cx+cell_size/2, cy), 'w': (cx-cell_size/2, cy),
    'n': (cx, cy+cell_size/2), 's': (cx, cy-cell_size/2),
}
for label, (fx, fy) in faces.items():
    ax.plot(fx, fy, 's', ms=6, color='#009933')
    offset_x = 0.15 if label == 'e' else (-0.25 if label == 'w' else 0)
    offset_y = 0.15 if label == 'n' else (-0.2 if label == 's' else 0.15)
    ax.text(fx+offset_x, fy+offset_y, label, fontsize=10, color='#009933', fontstyle='italic')

# Flux arrows at faces
flux_style = dict(arrowstyle='->', color='#cc6600', lw=2)
ax.annotate('', xy=(cx+cell_size/2+0.3, cy), xytext=(cx+cell_size/2-0.3, cy),
            arrowprops=flux_style)
ax.annotate('', xy=(cx-cell_size/2+0.3, cy), xytext=(cx-cell_size/2-0.3, cy),
            arrowprops=flux_style)
ax.annotate('', xy=(cx, cy+cell_size/2+0.3), xytext=(cx, cy+cell_size/2-0.3),
            arrowprops=flux_style)
ax.annotate('', xy=(cx, cy-cell_size/2+0.3), xytext=(cx, cy-cell_size/2-0.3),
            arrowprops=flux_style)

# Flux labels
ax.text(cx+cell_size/2+0.35, cy+0.2, r'$F_e$', fontsize=11, color='#cc6600')
ax.text(cx-cell_size/2-0.5, cy+0.2, r'$F_w$', fontsize=11, color='#cc6600')
ax.text(cx+0.2, cy+cell_size/2+0.35, r'$F_n$', fontsize=11, color='#cc6600')
ax.text(cx+0.2, cy-cell_size/2-0.4, r'$F_s$', fontsize=11, color='#cc6600')

# Surface normal vectors
ax.annotate('', xy=(cx+cell_size/2, cy+0.6), xytext=(cx+cell_size/2, cy+0.2),
            arrowprops=dict(arrowstyle='->', color='purple', lw=1.5))
ax.text(cx+cell_size/2+0.1, cy+0.7, r'$\hat{n}_e$', fontsize=9, color='purple')

# Volume integral annotation
ax.text(4, 0, (r'$\int_V \frac{\partial \phi}{\partial t} dV + '
               r'\oint_S \phi \mathbf{u} \cdot \hat{n} \, dS = '
               r'\oint_S \Gamma \nabla\phi \cdot \hat{n} \, dS + \int_V S_\phi \, dV$'),
        fontsize=11, ha='center',
        bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

# Delta x annotation
ax.annotate('', xy=(1.5, 1.2), xytext=(3.5, 1.2),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(2.5, 0.9, r'$\Delta x$', fontsize=11, ha='center')

ax.set_title('Finite Volume Discretisation: Control Volume and Face Fluxes',
             fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/claude/figures/fig14_fvm_control_volume.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 14 done")
