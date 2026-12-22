"""Figure 25: blockMesh and snappyHexMesh workflow."""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(13, 7))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8)
ax.axis('off')

def draw_step(ax, x, y, w, h, title, desc, fc='#E8F4FD', ec='#2c5aa0'):
    rect = mpatches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                                     fc=fc, ec=ec, lw=2)
    ax.add_patch(rect)
    ax.text(x+w/2, y+h*0.65, title, fontsize=10, ha='center', va='center',
            fontweight='bold', color=ec)
    ax.text(x+w/2, y+h*0.3, desc, fontsize=7, ha='center', va='center',
            color='#333333', wrap=True)

# Step 1: blockMesh
draw_step(ax, 0.3, 5.5, 3, 2, 'blockMesh',
          'Background hex mesh\nfrom blockMeshDict\n(structured blocks)',
          fc='#D6EBFF')

# Step 2: surfaceFeatureExtract
draw_step(ax, 4.3, 5.5, 3, 2, 'surfaceFeatureExtract',
          'Extract edges from\nSTL geometry files\n(sharp feature lines)',
          fc='#D6EBFF')

# Step 3: snappyHexMesh — castellatedMesh
draw_step(ax, 0.3, 2.5, 3.8, 2.3, 'snappyHexMesh\nStep 1: Castellated',
          'Cell splitting near\nSTL surface; remove\ncells inside building',
          fc='#FFE8D1', ec='#cc6600')

# Step 4: snappyHexMesh — snap
draw_step(ax, 5.0, 2.5, 3.8, 2.3, 'snappyHexMesh\nStep 2: Snap',
          'Move boundary points\nonto STL surface;\niterative relaxation',
          fc='#FFE8D1', ec='#cc6600')

# Step 5: snappyHexMesh — addLayers
draw_step(ax, 9.7, 2.5, 3.8, 2.3, 'snappyHexMesh\nStep 3: Add Layers',
          'Prismatic boundary\nlayers on building\nand ground surfaces',
          fc='#FFE8D1', ec='#cc6600')

# Final: checkMesh
draw_step(ax, 5.0, 0.2, 3.8, 1.5, 'checkMesh',
          'Verify: non-orthogonality,\nskewness, aspect ratio',
          fc='#CCFFCC', ec='#009933')

# Arrows
arrow_style = dict(arrowstyle='->', color='#2c5aa0', lw=2)
# blockMesh -> castellated
ax.annotate('', xy=(2.0, 5.5), xytext=(2.0, 5.0),
            arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=2,
                           connectionstyle='arc3,rad=0'))
ax.plot([2.0, 2.0], [5.5, 4.8], color='#2c5aa0', lw=2)
ax.annotate('', xy=(2.0, 4.8), xytext=(2.0, 5.1),
            arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=2))

# surfaceFeatureExtract -> castellated
ax.plot([5.8, 5.8], [5.5, 5.0], color='#2c5aa0', lw=2)
ax.plot([5.8, 4.1], [5.0, 5.0], color='#2c5aa0', lw=2)
ax.plot([4.1, 4.1], [5.0, 4.0], color='#2c5aa0', lw=2)
ax.annotate('', xy=(4.1, 4.0), xytext=(4.1, 4.3),
            arrowprops=dict(arrowstyle='->', color='#2c5aa0', lw=2))

# castellated -> snap
ax.annotate('', xy=(5.0, 3.6), xytext=(4.1, 3.6),
            arrowprops=dict(arrowstyle='->', color='#cc6600', lw=2.5))

# snap -> addLayers
ax.annotate('', xy=(9.7, 3.6), xytext=(8.8, 3.6),
            arrowprops=dict(arrowstyle='->', color='#cc6600', lw=2.5))

# addLayers -> checkMesh
ax.plot([11.6, 11.6], [2.5, 1.5], color='#009933', lw=2)
ax.plot([11.6, 8.8], [1.5, 1.0], color='#009933', lw=2)
ax.annotate('', xy=(8.8, 1.0), xytext=(9.5, 1.0),
            arrowprops=dict(arrowstyle='->', color='#009933', lw=2))

# Title
ax.set_title('OpenFOAM Meshing Workflow: blockMesh → snappyHexMesh → checkMesh',
             fontsize=13, fontweight='bold', pad=10)

# Quality metrics box
qm = ('Key mesh quality metrics:\n'
      '• Max non-orthogonality < 70°\n'
      '• Max skewness < 4\n'
      '• Max aspect ratio < 1000\n'
      '• y⁺ ≈ 1 (wall-resolved LES)')
ax.text(10.5, 6.5, qm, fontsize=7,
        bbox=dict(boxstyle='round', fc='lightyellow', ec='k', lw=1))

plt.tight_layout()
plt.savefig('/home/claude/figures/fig25_mesh_workflow.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 25 done")
