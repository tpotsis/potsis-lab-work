"""Figure 5: Flow pattern around a sharp-edged bluff body."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# --- (a) Plan view ---
ax = axes[0]
ax.set_xlim(-3, 7)
ax.set_ylim(-3.5, 3.5)
ax.set_aspect('equal')
ax.set_title('(a) Plan view', fontsize=11, fontweight='bold')

# Building (plan)
bw, bh = 1.5, 1.5
rect = mpatches.Rectangle((-bw/2, -bh/2), bw, bh, fc='#CCCCCC', ec='k', lw=2)
ax.add_patch(rect)
ax.text(0, 0, 'Building', fontsize=9, ha='center', va='center', fontweight='bold')

# Incoming flow arrows
for y in np.linspace(-2.5, 2.5, 8):
    ax.annotate('', xy=(-1.2, y), xytext=(-2.8, y),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1.2))
ax.text(-3, 0, 'U', fontsize=14, color='#0066cc', fontweight='bold', ha='right', va='center')

# Separation at corners (top and bottom edges)
# Top separation
theta = np.linspace(0, np.pi*0.8, 50)
sep_x = bw/2 + 0.8*np.cos(theta) + np.linspace(0, 2, 50)
sep_y = bh/2 + 0.8*np.sin(theta)
ax.plot(sep_x, sep_y, 'r-', lw=1.5)
# Bottom separation
ax.plot(sep_x, -sep_y, 'r-', lw=1.5)

# Recirculation zones (side)
for sign in [1, -1]:
    # Shear layer
    x_shear = np.linspace(bw/2, bw/2+3.5, 50)
    y_shear = sign * (bh/2 + 0.3*np.exp(-(x_shear-bw/2)*0.5))
    ax.plot(x_shear, y_shear, 'r-', lw=1.5)
    # Recirculation bubble
    cx, cy = bw/2+1.5, sign*0.0
    el = mpatches.Ellipse((bw/2+1.8, sign*0), 2.5, 1.8, fill=False,
                            ec='gray', ls='--', lw=1)
    ax.add_patch(el)

# Recirculation arrows in wake
for angle in [30, 150, 210, 330]:
    cx, cy = bw/2+1.8, 0
    r = 0.5
    ax.annotate('', xy=(cx+r*np.cos(np.radians(angle+30)), cy+r*np.sin(np.radians(angle+30))),
                xytext=(cx+r*np.cos(np.radians(angle)), cy+r*np.sin(np.radians(angle))),
                arrowprops=dict(arrowstyle='->', color='gray', lw=1))

# Labels
ax.annotate('Separation', xy=(bw/2+0.1, bh/2+0.5), fontsize=8, color='red',
            fontstyle='italic')
ax.text(bw/2+1.8, 0, 'Recirculation\nzone', fontsize=8, ha='center', va='center',
        color='gray', fontstyle='italic')
ax.annotate('Reattachment', xy=(bw/2+3.2, 0.3), fontsize=8, color='#006600',
            fontstyle='italic')
ax.text(bw/2+4.5, 0, 'Wake', fontsize=9, ha='center', va='center',
        color='#660066', fontweight='bold')

ax.set_xlabel('x', fontsize=10)
ax.set_ylabel('y', fontsize=10)
ax.grid(True, alpha=0.15)

# --- (b) Elevation view ---
ax = axes[1]
ax.set_xlim(-3, 7)
ax.set_ylim(-0.5, 5)
ax.set_aspect('equal')
ax.set_title('(b) Elevation view', fontsize=11, fontweight='bold')

# Ground
ax.fill_between([-3, 7], [-0.5, -0.5], [0, 0], color='#8B7355', alpha=0.4)
ax.plot([-3, 7], [0, 0], 'k-', lw=1.5)

# Building
bw2, bh2 = 1.5, 2.5
rect2 = mpatches.Rectangle((-bw2/2, 0), bw2, bh2, fc='#CCCCCC', ec='k', lw=2)
ax.add_patch(rect2)
ax.text(0, 1.25, 'Building', fontsize=9, ha='center', va='center', fontweight='bold')

# Incoming flow
for y in [0.3, 0.8, 1.3, 1.8, 2.3, 3.0, 3.5, 4.0]:
    ax.annotate('', xy=(-1.2, y), xytext=(-2.8, y),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1.0))

# Roof separation
x_roof = np.linspace(bw2/2, bw2/2+3, 50)
y_roof = bh2 + 0.6*np.exp(-(x_roof - bw2/2)*0.8) * np.sin(np.pi*(x_roof-bw2/2)/3)
ax.plot(x_roof[:30], bh2 + 0.5*np.exp(-(x_roof[:30]-bw2/2)*0.6), 'r-', lw=1.5)

# Roof recirculation
el_roof = mpatches.Ellipse((bw2/2+0.8, bh2+0.15), 1.5, 0.5, fill=False,
                             ec='gray', ls='--', lw=1)
ax.add_patch(el_roof)
ax.text(bw2/2+0.8, bh2+0.15, 'Roof\nrecirculation', fontsize=7, ha='center',
        va='center', color='gray')

# Horseshoe vortex at base
theta_horse = np.linspace(0, np.pi, 30)
hx = -bw2/2 - 0.3 + 0.4*np.cos(theta_horse)
hy = 0.4*np.sin(theta_horse)
ax.plot(hx, hy, 'purple', lw=1.5)
ax.annotate('', xy=(hx[-1], hy[-1]), xytext=(hx[-2], hy[-2]),
            arrowprops=dict(arrowstyle='->', color='purple', lw=1.5))
ax.text(-bw2/2-0.8, 0.6, 'Horseshoe\nvortex', fontsize=7, ha='center', color='purple',
        fontstyle='italic')

# Wake behind building
el_wake = mpatches.Ellipse((bw2/2+2, 1.2), 3, 2.0, fill=False,
                             ec='gray', ls='--', lw=1)
ax.add_patch(el_wake)
ax.text(bw2/2+2, 1.2, 'Wake\nrecirculation', fontsize=8, ha='center', va='center',
        color='gray', fontstyle='italic')

# Separation label
ax.annotate('Separation', xy=(bw2/2+0.1, bh2+0.4), fontsize=8, color='red',
            fontstyle='italic')

# Stagnation point
ax.plot(-bw2/2, bh2*0.7, 'ko', ms=5)
ax.annotate('Stagnation\npoint', xy=(-bw2/2, bh2*0.7),
            xytext=(-bw2/2-1.2, bh2*0.7+0.5), fontsize=7,
            arrowprops=dict(arrowstyle='->', lw=0.8))

ax.set_xlabel('x', fontsize=10)
ax.set_ylabel('z', fontsize=10)
ax.grid(True, alpha=0.15)

fig.suptitle('Flow Pattern Around a Sharp-Edged Bluff Body', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/home/claude/figures/fig05_bluff_body_flow.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 05 done")
