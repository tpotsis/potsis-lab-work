"""Figure 24: OpenFOAM case directory, drawn from the case study of this book (TPU low-rise 12x16x24, bench
benchmarks/04_tpu_lowrise_12x16x24/template, plus the folders a run creates). Inflow files of LES-DT live in
constant/boundaryData/inlet (timeVaryingMappedFixedValue)."""
from bookstyle import *

tree = [
    (0, "case/", "", True),
    (1, "0/", "initial and boundary conditions", True),
    (2, "U", "velocity; inlet reads constant/boundaryData", False),
    (2, "p", "kinematic pressure", False),
    (2, "nut", "SGS (LES) or turbulent viscosity", False),
    (1, "constant/", "mesh and physical properties", True),
    (2, "polyMesh/", "points, faces, owner, neighbour, boundary", True),
    (2, "triSurface/", "building geometry (.stl)", True),
    (2, "boundaryData/inlet/", "LES-DT inflow: points + one folder per time", True),
    (2, "transportProperties", r"viscosity $\nu$", False),
    (2, "turbulenceProperties", "LES, WALE; or RAS, kEpsilon", False),
    (1, "system/", "controls of the run", True),
    (2, "controlDict", "time step, maxCo, end time, function objects", False),
    (2, "fvSchemes", "discretisation: Gauss linear, backward", False),
    (2, "fvSolution", "solvers, PIMPLE loop", False),
    (2, "blockMeshDict", "background mesh", False),
    (2, "snappyHexMeshDict", "refinement, snapping, layers", False),
    (2, "decomposeParDict", "parallel decomposition", False),
    (1, "processor0 ... N/", "decomposed case, one per core", True),
    (1, "postProcessing/", "probes (velocity), pressure taps, forces", True),
]
fig = plt.figure(figsize=(6.5, 4.6))
ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
n = len(tree)
ax.set_xlim(0, 6.5); ax.set_ylim(n + 0.3, -0.6)
dx = 0.32
for i, (lvl, name, note, folder) in enumerate(tree):
    x = 0.2 + lvl * dx
    if lvl:
        ax.plot([x - dx + 0.08, x - dx + 0.08, x - 0.05], [i - 0.55, i, i], color=LIGHT, lw=0.8)
    col = BLUE if folder else INK
    ax.text(x, i, name, fontsize=9, color=col, weight="bold" if folder else None, va="center",
            family="DejaVu Sans Mono" if not folder else None)
    if note:
        ax.text(3.0, i, note, fontsize=8.5, color=INK2, va="center")
    if lvl == 1:
        ax.add_patch(plt.Rectangle((0.1, i - 0.5), 6.3, 0.02, fc=LIGHT, ec="none"))
save(fig, "fig24_openfoam_case_tree_v1")
