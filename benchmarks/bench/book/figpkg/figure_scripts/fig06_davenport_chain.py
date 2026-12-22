"""Figure 6: Davenport wind loading chain and the role of CWE."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(14, 7))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8)
ax.axis('off')

# Chain links (boxes)
links = [
    ('Wind\nClimate', 1.5, 6, '#E8F4FD'),
    ('Terrain &\nTopography', 4.0, 6, '#E8F4FD'),
    ('Aerodynamic\nLoading', 6.5, 6, '#E8F4FD'),
    ('Dynamic\nResponse', 9.0, 6, '#E8F4FD'),
    ('Design\nCriteria', 11.5, 6, '#E8F4FD'),
]

box_w, box_h = 2.0, 1.2
for label, x, y, color in links:
    rect = mpatches.FancyBboxPatch((x-box_w/2, y-box_h/2), box_w, box_h,
                                     boxstyle="round,pad=0.1", fc=color, ec='#2c5aa0', lw=2)
    ax.add_patch(rect)
    ax.text(x, y, label, fontsize=10, ha='center', va='center', fontweight='bold',
            color='#1a3a6a')

# Arrows between chain links
for i in range(len(links)-1):
    x1 = links[i][1] + box_w/2
    x2 = links[i+1][1] - box_w/2
    ax.annotate('', xy=(x2, 6), xytext=(x1, 6),
                arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=2.5))

# CWE overlay boxes (below the chain)
cwe_links = [
    ('Mesoscale\nmodelling\n(WRF/CFD)', 1.5, 3.5, '#FFF2CC', True),
    ('CFD terrain\nmodelling\n(roughness, hills)', 4.0, 3.5, '#FFF2CC', True),
    ('CWE\npressure/force\nprediction', 6.5, 3.5, '#FFE0CC', True),
    ('FSI / aeroelastic\nCFD coupling', 9.0, 3.5, '#FFE0CC', False),
    ('Code-based\ndesign checks', 11.5, 3.5, '#E8E8E8', False),
]

for label, x, y, color, covered in cwe_links:
    lw = 2.5 if covered else 1.0
    ec = '#cc6600' if covered else '#888888'
    ls = '-' if covered else '--'
    rect = mpatches.FancyBboxPatch((x-box_w/2, y-box_h/2-0.2), box_w, box_h+0.2,
                                     boxstyle="round,pad=0.1", fc=color, ec=ec, lw=lw,
                                     linestyle=ls)
    ax.add_patch(rect)
    ax.text(x, y, label, fontsize=8, ha='center', va='center',
            color='#333333', fontstyle='italic')

# Vertical arrows connecting chain to CWE
for label, x, y, color, covered in cwe_links:
    style = '->' if covered else '->'
    c = '#cc6600' if covered else '#aaaaaa'
    ax.annotate('', xy=(x, y+box_h/2+0.2), xytext=(x, 6-box_h/2),
                arrowprops=dict(arrowstyle='<->', color=c, lw=1.5,
                                linestyle='-' if covered else '--'))

# "This book" bracket
ax.annotate('', xy=(0.3, 2.3), xytext=(8.2, 2.3),
            arrowprops=dict(arrowstyle='|-|', color='#cc3300', lw=2))
ax.text(4.25, 1.9, 'Scope of this book (Chapters 2–8)', fontsize=11,
        ha='center', fontweight='bold', color='#cc3300')

# Approaches row
ax.text(1.5, 1.2, 'Experimental\n(wind tunnel)', fontsize=8, ha='center',
        color='#006600', fontstyle='italic',
        bbox=dict(boxstyle='round', fc='#e8f5e8', ec='#006600', lw=1))
ax.text(4.0, 1.2, 'Computational\n(CFD/CWE)', fontsize=8, ha='center',
        color='#cc6600', fontweight='bold',
        bbox=dict(boxstyle='round', fc='#fff5e8', ec='#cc6600', lw=1.5))
ax.text(6.5, 1.2, 'Full-scale\n(field data)', fontsize=8, ha='center',
        color='#660066', fontstyle='italic',
        bbox=dict(boxstyle='round', fc='#f5e8f5', ec='#660066', lw=1))

# Title
ax.text(7, 7.5, "The Davenport Wind Loading Chain and the Role of CWE",
        fontsize=14, ha='center', fontweight='bold')

# Legend
legend_elements = [
    mpatches.Patch(fc='#FFF2CC', ec='#cc6600', lw=2, label='Addressed by CWE in this book'),
    mpatches.Patch(fc='#E8E8E8', ec='#888888', lw=1, label='Beyond current CWE scope'),
]
ax.legend(handles=legend_elements, loc='lower right', fontsize=9, framealpha=0.9)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig06_davenport_chain.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 06 done")
