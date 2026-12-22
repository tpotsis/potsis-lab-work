"""Figure 18: Sub-grid scale (SGS) model concept for LES."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# Panel (a): Filtering concept
ax = axes[0]
ax.set_xlim(0, 10)
ax.set_ylim(-2, 2)

x = np.linspace(0, 10, 1000)
# Full signal (DNS-like)
np.random.seed(42)
signal_full = (0.8*np.sin(2*np.pi*0.3*x) + 0.4*np.sin(2*np.pi*1.2*x) +
               0.2*np.sin(2*np.pi*3*x) + 0.1*np.sin(2*np.pi*8*x))
# Filtered (resolved, LES)
signal_filtered = 0.8*np.sin(2*np.pi*0.3*x) + 0.4*np.sin(2*np.pi*1.2*x)
# SGS (difference)
signal_sgs = signal_full - signal_filtered

ax.plot(x, signal_full, 'k-', lw=0.8, alpha=0.5, label='Full signal (DNS)')
ax.plot(x, signal_filtered, 'b-', lw=2.5, label=r'Resolved $\bar{u}_i$ (LES)')
ax.fill_between(x, signal_filtered, signal_full, alpha=0.15, color='red',
                label=r"Sub-grid $u_i'$ (modelled)")

ax.axhline(0, color='gray', lw=0.5, ls=':')
ax.set_xlabel('Time or space', fontsize=10)
ax.set_ylabel('Velocity', fontsize=10)
ax.set_title('(a) LES Filtering: Resolved vs Sub-Grid Scales', fontsize=10,
             fontweight='bold')
ax.legend(fontsize=8, loc='upper right')
ax.grid(True, alpha=0.2)

# Panel (b): Grid cell with resolved and SGS eddies
ax = axes[1]
ax.set_xlim(-0.5, 6.5)
ax.set_ylim(-0.5, 6.5)
ax.set_aspect('equal')
ax.axis('off')

# Grid
for i in range(4):
    for j in range(4):
        rect = mpatches.Rectangle((i*1.5+0.25, j*1.5+0.25), 1.5, 1.5,
                                    fc='white', ec='#888888', lw=1)
        ax.add_patch(rect)

# Highlight one cell
cell_x, cell_y = 1.75, 1.75
highlight = mpatches.Rectangle((cell_x, cell_y), 1.5, 1.5,
                                 fc='#E8F4FD', ec='#2c5aa0', lw=2.5)
ax.add_patch(highlight)

# Large resolved eddies (spanning multiple cells)
for (cx, cy, r) in [(2.5, 4.0, 1.2), (4.5, 2.5, 1.0), (1.5, 3.8, 0.8)]:
    theta = np.linspace(0, 2*np.pi, 50)
    ax.plot(cx + r*np.cos(theta), cy + r*np.sin(theta), 'b-', lw=2, alpha=0.6)
    # Arrow showing rotation
    idx = 10
    ax.annotate('', xy=(cx+r*np.cos(theta[idx]), cy+r*np.sin(theta[idx])),
                xytext=(cx+r*np.cos(theta[idx-3]), cy+r*np.sin(theta[idx-3])),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5))

# Small SGS eddies inside highlighted cell
for (cx, cy, r) in [(2.1, 2.1, 0.15), (2.6, 2.3, 0.12), (2.3, 2.7, 0.1),
                     (2.8, 2.6, 0.13), (2.5, 2.0, 0.11)]:
    theta = np.linspace(0, 2*np.pi, 30)
    ax.plot(cx + r*np.cos(theta), cy + r*np.sin(theta), 'r-', lw=1.2)

# Labels
ax.text(3.0, 0.0, 'Grid cell Δ', fontsize=9, ha='center', color='#888888')
ax.annotate('Resolved eddies\n(computed)', xy=(3.5, 4.5), xytext=(5.5, 5.5),
            fontsize=9, color='blue', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='blue', lw=1.5))
ax.annotate('SGS eddies\n(modelled)', xy=(2.5, 2.4), xytext=(4.5, 1.0),
            fontsize=9, color='red', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

# Delta annotation
ax.annotate('', xy=(cell_x+1.5, cell_y-0.15), xytext=(cell_x, cell_y-0.15),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(cell_x+0.75, cell_y-0.35, 'Δ', fontsize=11, ha='center', fontweight='bold')

ax.set_title('(b) Resolved vs Sub-Grid Scale Eddies', fontsize=10, fontweight='bold')

# Equation box
eq = (r'$\tau_{ij}^{SGS} = \overline{u_i u_j} - \bar{u}_i \bar{u}_j$'
      '\n'
      r'$\tau_{ij}^{SGS} \approx -2 \nu_{SGS} \bar{S}_{ij}$')
fig.text(0.5, -0.02, eq, fontsize=11, ha='center',
         bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

fig.suptitle('Sub-Grid Scale (SGS) Modelling Concept in LES', fontsize=12,
             fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig18_sgs_model_concept.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 18 done")
