"""Figure 1: Global atmospheric circulation patterns."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(1, 1, figsize=(10, 7))
ax.set_xlim(-5, 5)
ax.set_ylim(-4.5, 4.5)
ax.set_aspect('equal')
ax.axis('off')

# Draw Earth as a circle
earth = plt.Circle((0, 0), 3, fill=False, ec='k', lw=2)
ax.add_patch(earth)

# Latitude lines and labels
lats = {90: 3.0, 60: 3*np.sin(np.radians(60)), 30: 3*np.sin(np.radians(30)),
        0: 0, -30: -3*np.sin(np.radians(30)), -60: -3*np.sin(np.radians(60)), -90: -3.0}

for deg, y in lats.items():
    if abs(deg) < 90:
        half_w = 3*np.cos(np.arcsin(abs(y)/3)) if abs(y) < 3 else 0
        ax.plot([-half_w, half_w], [y, y], 'k--', lw=0.5, alpha=0.4)
    ax.text(3.3, y, f'{deg}°', fontsize=8, va='center')

# Cell shading
from matplotlib.patches import FancyArrowPatch
cell_colors = {'Polar': '#cce5ff', 'Ferrel': '#fff2cc', 'Hadley': '#ffe0cc'}

def shade_band(y1, y2, color, label, side='right'):
    theta1, theta2 = np.arcsin(np.clip(y1/3, -1, 1)), np.arcsin(np.clip(y2/3, -1, 1))
    thetas = np.linspace(theta1, theta2, 50)
    xs = 3*np.cos(thetas)
    ys = 3*np.sin(thetas)
    verts = list(zip(xs, ys)) + list(zip(-xs[::-1], ys[::-1]))
    poly = plt.Polygon(verts, alpha=0.2, fc=color, ec='none')
    ax.add_patch(poly)
    mid_y = (y1+y2)/2
    x_pos = 3.9 if side == 'right' else -4.5
    ax.text(x_pos, mid_y, label, fontsize=8, ha='center', va='center',
            fontstyle='italic', color='#444444')

# Northern hemisphere
shade_band(lats[60], lats[90], cell_colors['Polar'], 'Polar\nCell')
shade_band(lats[30], lats[60], cell_colors['Ferrel'], 'Ferrel\nCell')
shade_band(lats[0], lats[30], cell_colors['Hadley'], 'Hadley\nCell')
# Southern hemisphere
shade_band(lats[-90], lats[-60], cell_colors['Polar'], 'Polar\nCell', 'left')
shade_band(lats[-60], lats[-30], cell_colors['Ferrel'], 'Ferrel\nCell', 'left')
shade_band(lats[-30], lats[0], cell_colors['Hadley'], 'Hadley\nCell', 'left')

# Surface wind arrows
arrow_style = dict(arrowstyle='->', lw=1.5, color='#0066cc')
# Trade winds (toward equator, deflected west) - NE trades in NH
for y0 in [0.3, 0.8]:
    ax.annotate('', xy=(-0.8, y0-0.3), xytext=(0.8, y0+0.3),
                arrowprops=dict(arrowstyle='->', color='#cc3300', lw=1.8))
# SE trades in SH
for y0 in [-0.3, -0.8]:
    ax.annotate('', xy=(-0.8, y0+0.3), xytext=(0.8, y0-0.3),
                arrowprops=dict(arrowstyle='->', color='#cc3300', lw=1.8))

# Westerlies (30-60)
for y0 in [1.8, 2.2]:
    ax.annotate('', xy=(0.8, y0+0.15), xytext=(-0.8, y0-0.15),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1.8))
for y0 in [-1.8, -2.2]:
    ax.annotate('', xy=(0.8, y0-0.15), xytext=(-0.8, y0+0.15),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1.8))

# Polar easterlies
for y0 in [2.7]:
    ax.annotate('', xy=(-0.5, y0-0.1), xytext=(0.5, y0+0.1),
                arrowprops=dict(arrowstyle='->', color='#009933', lw=1.8))
for y0 in [-2.7]:
    ax.annotate('', xy=(-0.5, y0+0.1), xytext=(0.5, y0-0.1),
                arrowprops=dict(arrowstyle='->', color='#009933', lw=1.8))

# Vertical circulation arrows (outside globe)
circ_x = -4.0
for (y_bot, y_top, rising) in [(0, lats[30], True), (lats[30], lats[60], False), (lats[60], lats[90], True)]:
    mid = (y_bot + y_top)/2
    if rising:
        ax.annotate('', xy=(circ_x, y_top-0.1), xytext=(circ_x, y_bot+0.1),
                    arrowprops=dict(arrowstyle='->', color='red', lw=1.2))
        ax.text(circ_x-0.35, mid, '↑ Rising', fontsize=6, rotation=90, va='center', color='red')
    else:
        ax.annotate('', xy=(circ_x, y_bot+0.1), xytext=(circ_x, y_top-0.1),
                    arrowprops=dict(arrowstyle='->', color='blue', lw=1.2))
        ax.text(circ_x-0.35, mid, '↓ Sinking', fontsize=6, rotation=90, va='center', color='blue')

# Labels for wind belts
ax.text(0, 0.55, 'NE Trade Winds', fontsize=9, ha='center', color='#cc3300', fontweight='bold')
ax.text(0, -0.55, 'SE Trade Winds', fontsize=9, ha='center', color='#cc3300', fontweight='bold')
ax.text(0, 2.0, 'Westerlies', fontsize=9, ha='center', color='#0066cc', fontweight='bold')
ax.text(0, -2.0, 'Westerlies', fontsize=9, ha='center', color='#0066cc', fontweight='bold')
ax.text(0, 2.75, 'Polar Easterlies', fontsize=8, ha='center', color='#009933', fontweight='bold')
ax.text(0, -2.75, 'Polar Easterlies', fontsize=8, ha='center', color='#009933', fontweight='bold')

# Pressure zones
ax.text(0, 3.3, 'Polar High (H)', fontsize=7, ha='center', color='navy')
ax.text(0, -3.3, 'Polar High (H)', fontsize=7, ha='center', color='navy')

# Equator label
ax.text(-3.5, 0, 'Equator (ITCZ)', fontsize=8, ha='center', color='#cc3300', fontweight='bold')

# Title
ax.text(0, 4.2, 'Global Atmospheric Circulation', fontsize=13, ha='center', fontweight='bold')

# Rotation arrow
ax.annotate('', xy=(1.5, -3.6), xytext=(-1.5, -3.6),
            arrowprops=dict(arrowstyle='->', color='gray', lw=1,
                            connectionstyle='arc3,rad=-0.3'))
ax.text(0, -4.0, 'Earth rotation (Coriolis effect)', fontsize=8, ha='center', color='gray')

plt.tight_layout()
plt.savefig('/home/claude/figures/fig01_global_circulation.png', dpi=300, bbox_inches='tight',
            facecolor='white')
plt.close()
print("Fig 01 done")
