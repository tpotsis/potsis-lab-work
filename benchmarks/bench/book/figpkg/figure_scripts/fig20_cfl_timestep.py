"""Figure 20: CFL number and time-step diagram."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))

# Panel (a): CFL concept — particle moving through cells
ax = axes[0]
ax.set_xlim(-0.5, 8)
ax.set_ylim(-1, 4)
ax.set_aspect('equal')
ax.axis('off')

dx = 1.5
# Draw grid cells
for i in range(5):
    rect = mpatches.Rectangle((i*dx, 0), dx, 2, fc='white', ec='#888888', lw=1)
    ax.add_patch(rect)
    ax.text(i*dx + dx/2, -0.3, f'Cell {i+1}', fontsize=7, ha='center', color='#888888')

# CFL < 1: particle stays in one cell
u_slow = 0.8 * dx  # travels less than one cell
ax.annotate('', xy=(0.2+u_slow, 1.5), xytext=(0.2, 1.5),
            arrowprops=dict(arrowstyle='->', color='green', lw=2.5))
ax.plot(0.2, 1.5, 'go', ms=10)
ax.text(0.2+u_slow/2, 1.8, 'CFL < 1', fontsize=10, ha='center',
        color='green', fontweight='bold')
ax.text(0.2+u_slow/2, 2.3, r'$u \cdot \Delta t < \Delta x$', fontsize=10,
        ha='center', color='green')

# CFL > 1: particle crosses multiple cells
u_fast = 2.5 * dx
ax.annotate('', xy=(0.2+u_fast, 0.5), xytext=(0.2, 0.5),
            arrowprops=dict(arrowstyle='->', color='red', lw=2.5))
ax.plot(0.2, 0.5, 'ro', ms=10)
ax.text(2.0, 0.8, 'CFL > 1', fontsize=10, ha='center',
        color='red', fontweight='bold')

# Delta x label
ax.annotate('', xy=(dx, -0.6), xytext=(0, -0.6),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(dx/2, -0.85, r'$\Delta x$', fontsize=11, ha='center')

ax.set_title('(a) CFL Condition: Information Propagation',
             fontsize=10, fontweight='bold', pad=15)

# CFL equation
ax.text(3.75, 3.5, r'$\mathrm{CFL} = \frac{u \cdot \Delta t}{\Delta x} \leq 1$',
        fontsize=14, ha='center',
        bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

# Panel (b): Time step selection
ax = axes[1]
cfl_targets = np.array([0.1, 0.2, 0.5, 0.8, 1.0, 2.0, 5.0])
dx_val = 0.1  # 0.1 m
u_val = 10.0  # 10 m/s

dt_vals = cfl_targets * dx_val / u_val

colors_bar = ['#009933' if c <= 1 else '#cc0000' for c in cfl_targets]
bars = ax.barh(range(len(cfl_targets)), dt_vals*1000, color=colors_bar, alpha=0.7,
               edgecolor='k', lw=0.5)

ax.set_yticks(range(len(cfl_targets)))
ax.set_yticklabels([f'CFL = {c}' for c in cfl_targets])
ax.set_xlabel(r'$\Delta t$ (ms)', fontsize=10)
ax.set_title(r'(b) Time Step for $\Delta x$ = 0.1 m, U = 10 m/s',
             fontsize=10, fontweight='bold')

# Stability line
ax.axvline(x=dx_val/u_val*1000, color='red', ls='--', lw=2, label='CFL = 1 limit')

# Annotations
ax.text(dx_val/u_val*1000 + 0.5, 5.5, 'Unstable\n(explicit)', fontsize=8,
        color='red', fontweight='bold')
ax.text(dx_val/u_val*1000 - 3, 5.5, 'Stable', fontsize=8,
        color='green', fontweight='bold')

ax.legend(fontsize=8)
ax.grid(True, alpha=0.3, axis='x')

for i, (c, dt) in enumerate(zip(cfl_targets, dt_vals)):
    ax.text(dt*1000 + 0.3, i, f'{dt*1000:.1f} ms', fontsize=8, va='center')

fig.suptitle('Courant-Friedrichs-Lewy (CFL) Number and Time-Step Selection',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig20_cfl_timestep.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 20 done")
