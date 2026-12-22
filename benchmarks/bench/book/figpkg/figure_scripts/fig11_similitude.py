"""Figure 11: Similitude requirements table/diagram."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(10, 6))
ax.axis('off')

# Table data
headers = ['Dimensionless\nParameter', 'Definition', 'Full Scale', 'Wind Tunnel', 'Status']
rows = [
    ['Reynolds number Re', r'$UL/\nu$', '~10⁷–10⁸', '~10⁴–10⁵', 'Relaxed'],
    ['Jensen number Je', r'$L/z_0$', '10²–10⁴', 'Matched', 'Matched'],
    ['Rossby number Ro', r'$U/(fL)$', '~10³', 'Not matched', 'Relaxed'],
    ['Turbulence intensity', r'$\sigma_u/U$', 'Target', 'Matched', 'Matched'],
    ['Integral length scale', r'$L_u^x/L$', 'Target ratio', 'Matched', 'Matched'],
    ['Power spectrum shape', r'$S_u(f)$', 'Target', 'Approximately\nmatched', 'Partial'],
    ['Strouhal number St', r'$fD/U$', 'Target', 'Matched', 'Matched'],
    ['Blockage ratio', r'$A_{model}/A_{tunnel}$', 'N/A', '< 5%', 'Constraint'],
]

n_rows = len(rows)
n_cols = len(headers)
cell_w = [2.2, 1.3, 1.5, 1.8, 1.3]
cell_h = 0.55
start_x, start_y = 0.5, 5.0

# Draw header
for j, (h, w) in enumerate(zip(headers, cell_w)):
    x = start_x + sum(cell_w[:j])
    rect = mpatches.FancyBboxPatch((x, start_y), w, cell_h,
                                     boxstyle="square,pad=0", fc='#2c5aa0', ec='white', lw=1)
    ax.add_patch(rect)
    ax.text(x+w/2, start_y+cell_h/2, h, fontsize=8, ha='center', va='center',
            color='white', fontweight='bold')

# Draw rows
status_colors = {'Matched': '#d4edda', 'Relaxed': '#fff3cd', 'Partial': '#fff3cd',
                 'Constraint': '#cce5ff'}
for i, row in enumerate(rows):
    y = start_y - (i+1)*cell_h
    for j, (val, w) in enumerate(zip(row, cell_w)):
        x = start_x + sum(cell_w[:j])
        fc = '#f8f9fa' if i % 2 == 0 else 'white'
        if j == 4:
            fc = status_colors.get(val, fc)
        rect = mpatches.FancyBboxPatch((x, y), w, cell_h,
                                         boxstyle="square,pad=0", fc=fc, ec='#dee2e6', lw=0.5)
        ax.add_patch(rect)
        ax.text(x+w/2, y+cell_h/2, val, fontsize=7.5, ha='center', va='center')

# Legend
ax.text(start_x, start_y - (n_rows+1)*cell_h - 0.3,
        'Green = matched in standard ABL wind tunnel tests\n'
        'Yellow = relaxed (accepted limitation)\n'
        'Blue = design constraint',
        fontsize=8, va='top', fontstyle='italic', color='#555555')

# Reference
ax.text(start_x + sum(cell_w)/2, start_y - (n_rows+1)*cell_h - 1.0,
        'Based on ASCE 49-21; Cermak (1971); Tieleman (2003)',
        fontsize=8, ha='center', color='gray')

ax.set_xlim(0, 9)
ax.set_ylim(start_y - (n_rows+2)*cell_h, start_y + cell_h + 0.5)
ax.set_title('Similitude Requirements for ABL Wind Tunnel Testing', fontsize=13,
             fontweight='bold')

plt.tight_layout()
plt.savefig('/home/claude/figures/fig11_similitude.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 11 done")
