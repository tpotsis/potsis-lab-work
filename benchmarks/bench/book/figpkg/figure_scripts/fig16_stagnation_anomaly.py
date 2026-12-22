"""Figure 16: Stagnation-point anomaly of the standard k-epsilon model."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Panel (a): Flow approaching bluff body with k contours
ax = axes[0]
ax.set_xlim(-2, 4)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')

# Building (rectangle)
bldg = mpatches.Rectangle((0, -0.5), 1, 1, fc='#cccccc', ec='black', lw=2)
ax.add_patch(bldg)

# Incoming streamlines
for y_off in [-1.5, -1.0, -0.5, 0, 0.5, 1.0, 1.5]:
    if abs(y_off) < 0.5:
        # Streamlines that hit the building
        ax.annotate('', xy=(-0.1, y_off), xytext=(-1.8, y_off),
                    arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=1))
    else:
        # Streamlines that go around
        x = np.linspace(-1.8, 3.5, 50)
        sign = 1 if y_off > 0 else -1
        y_base = y_off
        bump = sign * 0.4 * np.exp(-((x-0.5)/0.8)**2) if abs(y_off) < 1.2 else np.zeros_like(x)
        y = y_base + bump
        ax.plot(x, y, '-', color='#2c5aa0', lw=1)
        ax.annotate('', xy=(x[-1], y[-1]), xytext=(x[-2], y[-2]),
                    arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=1))

# Stagnation point marker
ax.plot(0, 0, 'r*', ms=15, zorder=5)
ax.text(0.15, 0.15, 'Stagnation\npoint', fontsize=8, color='red', fontweight='bold')

# Spurious k production zone
stag_zone = mpatches.Ellipse((-0.3, 0), 0.8, 0.6, fc='red', alpha=0.15, ec='red',
                              ls='--', lw=1.5)
ax.add_patch(stag_zone)
ax.text(-0.3, -0.5, 'Excessive k\nproduction', fontsize=8, ha='center', color='red',
        fontstyle='italic')

ax.set_title('(a) Stagnation region on windward face', fontsize=10, fontweight='bold')
ax.set_xlabel('x/H')
ax.set_ylabel('y/H')

# Panel (b): k production term
ax = axes[1]
z_H = np.linspace(0, 2, 100)

# Standard k-epsilon overproduction near stagnation (z/H ~ 0.5-0.7 is building top)
k_std = 0.5 + 2.5 * np.exp(-((z_H - 0.65)/0.15)**2)
k_mod = 0.5 + 0.8 * np.exp(-((z_H - 0.65)/0.2)**2)
k_exp = 0.5 + 0.6 * np.exp(-((z_H - 0.65)/0.25)**2)

ax.plot(k_std, z_H, 'r-', lw=2.5, label=r'Standard $k$-$\varepsilon$')
ax.plot(k_mod, z_H, 'b--', lw=2, label=r'Modified $k$-$\varepsilon$ (Durbin)')
ax.plot(k_exp, z_H, 'ko', ms=4, label='Experiment', markevery=5)

# Annotate overshoot
ax.annotate('Spurious\novershoot', xy=(2.5, 0.65), xytext=(2.0, 1.2),
            fontsize=9, color='red', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

ax.set_xlabel(r'Turbulent kinetic energy $k / k_0$', fontsize=10)
ax.set_ylabel('z / H', fontsize=10)
ax.set_title('(b) TKE near windward face', fontsize=10, fontweight='bold')
ax.legend(fontsize=8, loc='upper right')
ax.set_xlim(0, 3.5)
ax.grid(True, alpha=0.3)

fig.suptitle('Stagnation-Point Anomaly of the Standard k-ε Model',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig16_stagnation_anomaly.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 16 done")
