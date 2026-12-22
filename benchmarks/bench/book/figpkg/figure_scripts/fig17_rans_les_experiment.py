"""Figure 17: RANS vs LES vs experiment velocity field around a building."""
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

def make_flow_field(ax, title, recirculation_len, wake_width, roof_sep):
    """Create a schematic velocity field around a 2D building cross-section."""
    ax.set_xlim(-3, 8)
    ax.set_ylim(-0.5, 5)
    ax.set_aspect('equal')

    # Ground
    ax.axhline(0, color='k', lw=2)
    ax.fill_between([-3, 8], -0.5, 0, color='#f0e8d0', alpha=0.5)

    # Building
    bldg = plt.Rectangle((0, 0), 1, 2, fc='#cccccc', ec='black', lw=2)
    ax.add_patch(bldg)

    # Velocity vectors (simplified)
    # Upstream approach flow
    for y in np.linspace(0.3, 4.5, 8):
        u = 0.6 * (y/4)**0.2
        ax.annotate('', xy=(-0.5, y), xytext=(-0.5-u, y),
                    arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=1))

    # Roof separation bubble
    if roof_sep > 0:
        theta = np.linspace(0, np.pi, 30)
        x_sep = np.linspace(0.1, 0.1+roof_sep, 30)
        y_sep = 2 + 0.3*np.sin(theta)
        ax.plot(x_sep, y_sep, 'r-', lw=1.5)
        ax.annotate('', xy=(x_sep[5], y_sep[5]), xytext=(x_sep[8], y_sep[8]),
                    arrowprops=dict(arrowstyle='->', color='red', lw=1))

    # Wake recirculation
    theta = np.linspace(0, 2*np.pi, 50)
    cx_wake = 1 + recirculation_len/2
    cy_wake = wake_width/2
    rx = recirculation_len/2.2
    ry = wake_width/2.5
    x_w = cx_wake + rx * np.cos(theta)
    y_w = cy_wake + ry * np.sin(theta)
    ax.plot(x_w, y_w, 'r-', lw=1.5)
    ax.annotate('', xy=(x_w[5], y_w[5]), xytext=(x_w[8], y_w[8]),
                arrowprops=dict(arrowstyle='->', color='red', lw=1))

    # Reattachment point
    xr = 1 + recirculation_len
    ax.plot(xr, 0, 'rv', ms=8)
    ax.text(xr, -0.3, f'Xr = {recirculation_len:.1f}H', fontsize=8,
            ha='center', color='red')

    # Downstream recovery
    for y in np.linspace(0.3, 4.5, 6):
        x_start = max(1 + recirculation_len + 0.5, 4)
        u = 0.4 * (y/4)**0.2
        ax.annotate('', xy=(x_start+u, y), xytext=(x_start, y),
                    arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=0.8))

    ax.set_title(title, fontsize=11, fontweight='bold')
    ax.set_xlabel('x / H')
    ax.set_ylabel('z / H')

# RANS k-epsilon: too short recirculation
make_flow_field(axes[0], r'(a) RANS ($k$-$\varepsilon$)',
                recirculation_len=1.5, wake_width=1.2, roof_sep=0.3)
axes[0].text(2.5, 4, 'Under-predicts\nrecirculation', fontsize=8,
             color='red', fontstyle='italic', ha='center',
             bbox=dict(fc='lightyellow', ec='red', alpha=0.8))

# LES: closer to experiment
make_flow_field(axes[1], '(b) LES',
                recirculation_len=2.5, wake_width=1.8, roof_sep=0.6)
axes[1].text(3.5, 4, 'Better wake\nprediction', fontsize=8,
             color='green', fontstyle='italic', ha='center',
             bbox=dict(fc='#e8f8e8', ec='green', alpha=0.8))

# Experiment
make_flow_field(axes[2], '(c) Experiment',
                recirculation_len=2.4, wake_width=1.7, roof_sep=0.5)
axes[2].text(3.5, 4, 'Reference', fontsize=8,
             color='#2c5aa0', fontstyle='italic', ha='center',
             bbox=dict(fc='#e8f4fd', ec='#2c5aa0', alpha=0.8))

fig.suptitle('Comparison of Velocity Fields: RANS vs LES vs Experiment',
             fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig17_rans_les_experiment.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 17 done")
