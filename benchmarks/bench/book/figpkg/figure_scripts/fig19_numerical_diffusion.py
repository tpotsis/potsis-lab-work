"""Figure 19: Numerical diffusion illustration."""
import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Panel (a): 1D advection — exact vs first-order upwind vs second-order
ax = axes[0]
x = np.linspace(0, 10, 200)

# Initial top-hat profile advected
x_centre = 5.0
width = 2.0
exact = np.where(np.abs(x - x_centre) < width/2, 1.0, 0.0)

# First-order upwind (heavily diffused)
sigma1 = 0.8
first_order = 0.5 * (
    np.tanh((x - (x_centre - width/2)) / sigma1) -
    np.tanh((x - (x_centre + width/2)) / sigma1)
)

# Second-order (less diffused)
sigma2 = 0.2
second_order = 0.5 * (
    np.tanh((x - (x_centre - width/2)) / sigma2) -
    np.tanh((x - (x_centre + width/2)) / sigma2)
)

ax.plot(x, exact, 'k-', lw=2, label='Exact solution')
ax.plot(x, first_order, 'r--', lw=2, label='1st-order upwind')
ax.plot(x, second_order, 'b-.', lw=2, label='2nd-order (linear)')

ax.fill_between(x, exact, first_order, alpha=0.1, color='red')
ax.annotate('Numerical\ndiffusion', xy=(5.8, 0.6), xytext=(7.5, 0.7),
            fontsize=9, color='red', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

ax.set_xlabel('x', fontsize=10)
ax.set_ylabel(r'$\phi$', fontsize=10)
ax.set_title('(a) Advection of a Step Profile', fontsize=10, fontweight='bold')
ax.legend(fontsize=8)
ax.grid(True, alpha=0.3)
ax.set_ylim(-0.1, 1.2)

# Panel (b): Effect of mesh refinement
ax = axes[1]
mesh_sizes = [1.0, 0.5, 0.25, 0.125]
colors = ['#cc0000', '#cc6600', '#0066cc', '#009933']
labels = ['Very coarse (Δ = 1.0)', 'Coarse (Δ = 0.5)',
          'Medium (Δ = 0.25)', 'Fine (Δ = 0.125)']

for ms, col, lab in zip(mesh_sizes, colors, labels):
    sigma = ms * 0.6
    profile = 0.5 * (
        np.tanh((x - (x_centre - width/2)) / sigma) -
        np.tanh((x - (x_centre + width/2)) / sigma)
    )
    ax.plot(x, profile, lw=2, color=col, label=lab)

ax.plot(x, exact, 'k-', lw=2, label='Exact')
ax.set_xlabel('x', fontsize=10)
ax.set_ylabel(r'$\phi$', fontsize=10)
ax.set_title('(b) Effect of Mesh Refinement', fontsize=10, fontweight='bold')
ax.legend(fontsize=8)
ax.grid(True, alpha=0.3)
ax.set_ylim(-0.1, 1.2)

ax.annotate('Finer mesh →\nless diffusion', xy=(4.3, 0.5), xytext=(1.5, 0.7),
            fontsize=9, color='#009933',
            arrowprops=dict(arrowstyle='->', color='#009933', lw=1.5))

fig.suptitle('Numerical Diffusion in CFD: Scheme Order and Mesh Effects',
             fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/figures/fig19_numerical_diffusion.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 19 done")
