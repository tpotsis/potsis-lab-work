"""Figure 15: SIMPLE/PISO/PIMPLE algorithm flowcharts."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, axes = plt.subplots(1, 3, figsize=(15, 8))

def draw_flowchart(ax, title, steps, color='#2c5aa0'):
    ax.set_xlim(0, 4)
    ax.set_ylim(-0.5, len(steps)*1.4+1)
    ax.axis('off')
    ax.set_title(title, fontsize=12, fontweight='bold', color=color, pad=10)

    box_w, box_h = 3.2, 0.8
    y_start = len(steps)*1.4 - 0.5

    for i, (text, shape, loop_back) in enumerate(steps):
        y = y_start - i*1.4
        x = 0.4

        if shape == 'box':
            rect = mpatches.FancyBboxPatch((x, y), box_w, box_h,
                                             boxstyle="round,pad=0.1", fc='#E8F4FD',
                                             ec=color, lw=1.5)
            ax.add_patch(rect)
        elif shape == 'diamond':
            diamond = plt.Polygon([(x+box_w/2, y+box_h+0.1), (x+box_w, y+box_h/2),
                                    (x+box_w/2, y-0.1), (x, y+box_h/2)],
                                   fc='#FFF2CC', ec=color, lw=1.5)
            ax.add_patch(diamond)
        elif shape == 'start':
            rect = mpatches.FancyBboxPatch((x, y), box_w, box_h,
                                             boxstyle="round,pad=0.2", fc=color,
                                             ec=color, lw=1.5)
            ax.add_patch(rect)
            ax.text(x+box_w/2, y+box_h/2, text, fontsize=8, ha='center', va='center',
                    color='white', fontweight='bold')
            if i < len(steps)-1:
                ax.annotate('', xy=(x+box_w/2, y-0.1), xytext=(x+box_w/2, y),
                            arrowprops=dict(arrowstyle='->', color=color, lw=1.5))
            continue

        ax.text(x+box_w/2, y+box_h/2, text, fontsize=7.5, ha='center', va='center',
                wrap=True)

        # Arrow to next
        if i < len(steps)-1:
            ax.annotate('', xy=(x+box_w/2, y-0.15), xytext=(x+box_w/2, y),
                        arrowprops=dict(arrowstyle='->', color=color, lw=1.2))

        # Loop back arrow
        if loop_back:
            target_y = y_start - loop_back*1.4 + box_h/2
            ax.annotate('', xy=(x-0.1, target_y), xytext=(x-0.1, y+box_h/2),
                        arrowprops=dict(arrowstyle='->', color='red', lw=1.2,
                                        connectionstyle='arc3,rad=0.4'))
            ax.text(x-0.35, (y+box_h/2+target_y)/2, 'repeat', fontsize=6,
                    color='red', rotation=90, va='center')

# SIMPLE
simple_steps = [
    ('Start time step', 'start', None),
    ('Solve momentum\n(predictor): u*, v*, w*', 'box', None),
    ('Solve pressure\ncorrection: p\'', 'box', None),
    ('Correct velocity:\nu = u* + u\'', 'box', None),
    ('Converged?', 'diamond', 1),
    ('Advance to\nnext time step', 'box', None),
]
draw_flowchart(axes[0], 'SIMPLE', simple_steps, '#2c5aa0')

# PISO
piso_steps = [
    ('Start time step', 'start', None),
    ('Solve momentum\n(predictor): u*', 'box', None),
    ('1st pressure\ncorrector: p\'', 'box', None),
    ('Correct velocity', 'box', None),
    ('2nd pressure\ncorrector: p\'\'', 'box', None),
    ('Advance to\nnext time step', 'box', None),
]
draw_flowchart(axes[1], 'PISO', piso_steps, '#cc6600')
axes[1].text(2.0, -0.2, 'No outer iterations\n(non-iterative)', fontsize=8,
             ha='center', color='#cc6600', fontstyle='italic')

# PIMPLE
pimple_steps = [
    ('Start time step', 'start', None),
    ('SIMPLE outer loop\n(momentum + pressure)', 'box', None),
    ('Outer loop\nconverged?', 'diamond', 1),
    ('PISO correctors\n(2+ pressure corrections)', 'box', None),
    ('Advance to\nnext time step', 'box', None),
]
draw_flowchart(axes[2], 'PIMPLE', pimple_steps, '#009933')
axes[2].text(2.0, -0.2, 'SIMPLE + PISO combined\n(larger Δt possible)', fontsize=8,
             ha='center', color='#009933', fontstyle='italic')

fig.suptitle('Pressure-Velocity Coupling Algorithms in OpenFOAM', fontsize=14,
             fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('/home/claude/figures/fig15_pressure_velocity_algorithms.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 15 done")
