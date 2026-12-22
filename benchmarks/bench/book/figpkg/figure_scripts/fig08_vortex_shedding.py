"""Figure 8: Vortex shedding and Strouhal number."""
import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), gridspec_kw={'height_ratios': [1.2, 1]})

# (a) Vortex street visualisation
ax1.set_xlim(-2, 10)
ax1.set_ylim(-3, 3)
ax1.set_aspect('equal')
ax1.set_title('(a) Vortex street behind a square cylinder', fontsize=11, fontweight='bold')

# Square cylinder
import matplotlib.patches as mpatches
sq = mpatches.Rectangle((-0.5, -0.5), 1, 1, fc='#CCCCCC', ec='k', lw=2)
ax1.add_patch(sq)

# Flow arrows
for y in [-2, -1, 0, 1, 2]:
    ax1.annotate('', xy=(-1.0, y), xytext=(-1.8, y),
                arrowprops=dict(arrowstyle='->', color='#0066cc', lw=1))
ax1.text(-2, 0, 'U', fontsize=12, color='#0066cc', fontweight='bold', ha='right')

# Alternating vortices
vortex_positions = [(2.0, 0.8), (3.5, -0.8), (5.0, 0.8), (6.5, -0.8), (8.0, 0.8)]
for i, (vx, vy) in enumerate(vortex_positions):
    alpha = 1.0 - i*0.15
    r = 0.5 + i*0.05
    color = 'red' if vy > 0 else 'blue'
    circle = plt.Circle((vx, vy), r, fill=False, ec=color, lw=1.5, alpha=alpha)
    ax1.add_patch(circle)
    # Rotation arrow
    theta = np.linspace(0, 1.5*np.pi, 30)
    sign = 1 if vy > 0 else -1
    ax1.plot(vx + (r-0.1)*np.cos(sign*theta), vy + (r-0.1)*np.sin(sign*theta),
             color=color, lw=1, alpha=alpha*0.7)
    # Direction indicator
    ax1.annotate('', xy=(vx + (r-0.1)*np.cos(sign*1.5*np.pi),
                         vy + (r-0.1)*np.sin(sign*1.5*np.pi)),
                xytext=(vx + (r-0.1)*np.cos(sign*1.4*np.pi),
                        vy + (r-0.1)*np.sin(sign*1.4*np.pi)),
                arrowprops=dict(arrowstyle='->', color=color, lw=1, alpha=alpha*0.7))

# Wavelength annotation
ax1.annotate('', xy=(2.0, -2.2), xytext=(5.0, -2.2),
            arrowprops=dict(arrowstyle='<->', color='k', lw=1.5))
ax1.text(3.5, -2.6, r'$\lambda = U/f_s$', fontsize=11, ha='center')

# Strouhal box
ax1.text(8.5, 2.2, r'$St = \frac{f_s D}{U} \approx 0.13$' + '\n(square cylinder)',
         fontsize=10, ha='center', va='center',
         bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

ax1.set_xlabel('x/D', fontsize=10)
ax1.set_ylabel('y/D', fontsize=10)
ax1.grid(True, alpha=0.15)

# (b) Time history of lift coefficient
ax2.set_title('(b) Lift coefficient time history', fontsize=11, fontweight='bold')
t = np.linspace(0, 10, 500)
St = 0.13
D = 1.0
U = 1.0
f_s = St * U / D
Cl = 1.2 * np.sin(2*np.pi*f_s*t) + 0.15*np.random.randn(len(t))
ax2.plot(t, Cl, 'b-', lw=1, alpha=0.8)
ax2.axhline(0, color='k', lw=0.5)

# Period annotation
T = 1/f_s
ax2.annotate('', xy=(1/f_s, -1.5), xytext=(2/f_s, -1.5),
            arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
ax2.text(1.5/f_s, -1.8, f'T = 1/fs = {T:.1f} s', fontsize=9, ha='center', color='red')

ax2.set_xlabel(r'Time $tU/D$', fontsize=10)
ax2.set_ylabel(r'$C_L$', fontsize=12)
ax2.set_ylim(-2, 2)
ax2.grid(True, alpha=0.3)

fig.suptitle('Vortex Shedding and Strouhal Number', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/home/claude/figures/fig08_vortex_shedding.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 08 done")
