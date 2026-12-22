"""Figure 25: blockMesh and snappyHexMesh workflow, with the cell counts and checks of the book's case study
(TPU low-rise 12x16x24 at 1:400, isolated, 45 deg, variant CA00_45; job 29974216, OpenFOAM v2312, logs in
benchmarks/04_tpu_lowrise_12x16x24/jobs). blockMesh 2 x 1.8 x 0.5 m, 150 x 90 x 95 cells, vertical grading 10."""
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from bookstyle import *

steps = [
    ("blockMesh", "background hexahedra\n2.0 × 1.8 × 0.5 m\n150 × 90 × 95, grading 10", "1,282,500"),
    ("surfaceFeature-\nExtract", "building edges from\nthe .stl (feature angle)", "–"),
    ("snappyHexMesh\ncastellatedMesh", "refine boxes and surface,\nremove cells inside\nthe building", "1,588,944"),
    ("snappyHexMesh\nsnap", "move points onto\nthe surface", "1,588,944"),
    ("snappyHexMesh\naddLayers", "prism layers on\nthe building walls", "2,107,956"),
    ("checkMesh", "max non-orthogonality 89.2\nmax skewness 11.0\n(10 faces above 4)", "–"),
]
fig = plt.figure(figsize=(6.5, 3.3))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 6.5); ax.set_ylim(0, 3.3); ax.axis("off")
w, gap = 0.95, 0.115
for i, (t, d, c) in enumerate(steps):
    x = 0.12 + i * (w + gap)
    fc = "#e7f6f1" if i == 5 else ("#dfeaf8" if 2 <= i <= 4 else "#f4f4f4")
    ax.add_patch(FancyBboxPatch((x, 1.85), w, 0.75, boxstyle="round,pad=0.01,rounding_size=0.05", fc=fc, ec=INK,
                                lw=0.9))
    ax.text(x + w / 2, 2.225, t, ha="center", va="center", fontsize=8.2, weight="bold", linespacing=1.05)
    ax.text(x + w / 2, 1.70, d, ha="center", va="top", fontsize=7.6, color=INK2, linespacing=1.1)
    ax.text(x + w / 2, 0.72, c, ha="center", va="center", fontsize=9, color=BLUE if c != "–" else LIGHT)
    if i < 5:
        ax.add_patch(FancyArrowPatch((x + w + 0.01, 2.225), (x + w + gap - 0.01, 2.225), arrowstyle="-|>",
                                     mutation_scale=8, color=INK2, lw=0.9, shrinkA=0, shrinkB=0))
ax.plot([0.12, 6.38], [0.98, 0.98], color=LIGHT, lw=0.7)
ax.text(0.12, 0.98 + 0.03, "Cells", fontsize=8.5, color=BLUE, va="bottom")
ax.text(1.18 + 2 * (w + gap) - 1.06, 3.05, "snappyHexMeshDict", fontsize=8.5, color=BLUE, ha="left")
ax.plot([0.12 + 2 * (w + gap), 0.12 + 4 * (w + gap) + w], [2.95, 2.95], color=BLUE, lw=0.8)
ax.text(3.25, 0.25, "Case study: TPU low-rise building 12 × 16 × 24 m at 1:400, isolated, 45°; OpenFOAM v2312. "
        "A failed check sends the user back to the dictionary.", ha="center", va="center", fontsize=7.8,
        color=INK2)
save(fig, "fig25_mesh_workflow_v1")
