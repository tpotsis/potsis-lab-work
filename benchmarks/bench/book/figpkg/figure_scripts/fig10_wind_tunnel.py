"""Figure 10: ABL wind tunnel schematic."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, ax = plt.subplots(figsize=(14, 5))
ax.set_xlim(0, 14)
ax.set_ylim(-0.5, 4.5)
ax.set_aspect('equal')
ax.axis('off')

# Tunnel walls
ax.plot([0.5, 13.5], [0, 0], 'k-', lw=2)      # floor
ax.plot([0.5, 13.5], [3, 3], 'k-', lw=2)       # ceiling
ax.plot([0.5, 0.5], [0, 3], 'k-', lw=2)        # inlet
ax.plot([13.5, 13.5], [0, 3], 'k-', lw=2)      # outlet

# Fan at inlet
for angle in range(0, 360, 45):
    dx = 0.3*np.cos(np.radians(angle))
    dy = 0.3*np.sin(np.radians(angle))
    ax.plot([0.5+0.1, 0.5+0.1+dx], [1.5+dy*0.5, 1.5+dy], 'k-', lw=1.5)
ax.text(0.5, -0.3, 'Fan/\nContraction', fontsize=7, ha='center')

# Spires
for x in [1.8, 2.2, 2.6]:
    triangle = plt.Polygon([(x-0.08, 0), (x+0.08, 0), (x, 1.8)],
                             fc='#8B4513', ec='k', lw=1)
    ax.add_patch(triangle)
ax.text(2.2, 2.2, 'Spires', fontsize=8, ha='center', fontstyle='italic')

# Roughness elements
for x in np.arange(3.2, 9, 0.3):
    h = np.random.uniform(0.1, 0.25)
    rect = mpatches.Rectangle((x, 0), 0.12, h, fc='#555555', ec='k', lw=0.5)
    ax.add_patch(rect)
ax.text(6, -0.3, 'Roughness elements', fontsize=8, ha='center', fontstyle='italic')

# Turntable
turntable_x = 10.0
circle = plt.Circle((turntable_x, 0), 0.8, fill=False, ec='#cc3300', lw=2, ls='--')
ax.add_patch(circle)
ax.text(turntable_x, -0.3, 'Turntable', fontsize=8, ha='center', color='#cc3300')

# Test building on turntable
building = mpatches.Rectangle((turntable_x-0.2, 0), 0.4, 0.8, fc='#FFD700', ec='k', lw=1.5)
ax.add_patch(building)
ax.text(turntable_x, 1.1, 'Model', fontsize=8, ha='center', color='#cc6600', fontweight='bold')

# Velocity profile developing
profiles_x = [3.5, 6.0, 8.5, 11.5]
for px in profiles_x:
    z = np.linspace(0, 2.5, 30)
    u = 0.8 * (z/2.5)**0.25
    ax.plot(px + u*0.5, z, 'b-', lw=1, alpha=0.5)
    ax.plot([px, px], [0, 2.5], 'b:', lw=0.5, alpha=0.3)

# Flow arrows
for y in [0.5, 1.0, 1.5, 2.0, 2.5]:
    ax.annotate('', xy=(1.5, y), xytext=(0.8, y),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1))

# Labels
ax.text(1.0, 3.3, 'Inlet', fontsize=9, fontweight='bold')
ax.text(13.0, 3.3, 'Outlet', fontsize=9, fontweight='bold')
ax.text(6.0, 3.3, 'Fetch (roughness development)', fontsize=9, ha='center', fontstyle='italic')

# Measurement instruments
ax.plot([11.5, 11.5], [0, 2.0], 'g-', lw=1.5)
ax.plot(11.5, 2.0, 'g^', ms=8)
ax.text(11.8, 2.0, 'Cobra probe /\nHot-wire', fontsize=7, color='green')

# Pressure taps on model
for y in [0.2, 0.4, 0.6]:
    ax.plot(turntable_x-0.2, y, 'r.', ms=3)
ax.text(turntable_x-0.6, 0.6, 'Pressure\ntaps', fontsize=6, color='red', ha='right')

# Dimensions
ax.annotate('', xy=(0.5, 3.6), xytext=(13.5, 3.6),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(7, 3.8, 'Test section length (~12 m typical)', fontsize=8, ha='center')

ax.annotate('', xy=(13.8, 0), xytext=(13.8, 3),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1))
ax.text(14.2, 1.5, 'H ≈ 1.8 m', fontsize=8, va='center', rotation=90)

ax.set_title('Boundary Layer Wind Tunnel Schematic', fontsize=13, fontweight='bold', y=1.1)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig10_wind_tunnel.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 10 done")
