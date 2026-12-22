"""Figure 24: OpenFOAM case directory tree."""
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 10))
ax.axis('off')

tree = """
<case_directory>/
├── 0/                          ← Initial & boundary conditions
│   ├── U                       (velocity)
│   ├── p                       (pressure)
│   ├── k                       (turbulent kinetic energy)
│   ├── epsilon / omega         (dissipation / specific dissipation)
│   └── nut                     (turbulent viscosity)
│
├── constant/                   ← Mesh & physical properties
│   ├── polyMesh/               (mesh data)
│   │   ├── points
│   │   ├── faces
│   │   ├── owner
│   │   ├── neighbour
│   │   └── boundary
│   ├── transportProperties     (viscosity)
│   └── turbulenceProperties    (turbulence model selection)
│
├── system/                     ← Simulation controls
│   ├── controlDict             (time stepping, write interval)
│   ├── fvSchemes                (discretisation schemes)
│   ├── fvSolution              (solvers, SIMPLE/PISO/PIMPLE)
│   ├── blockMeshDict           (block-structured mesh)
│   ├── snappyHexMeshDict       (automatic mesh refinement)
│   ├── decomposeParDict        (parallel decomposition)
│   └── sampleDict / probes     (post-processing)
│
└── postProcessing/             ← Output data
    ├── probes/
    ├── surfaces/
    └── fieldAverage/
"""

ax.text(0.02, 0.98, tree, fontsize=9, fontfamily='monospace', va='top',
        transform=ax.transAxes,
        bbox=dict(boxstyle='round', fc='#f8f8f8', ec='#2c5aa0', lw=1.5))

ax.set_title('OpenFOAM Case Directory Structure', fontsize=13,
             fontweight='bold', pad=10)

plt.tight_layout()
plt.savefig('/home/claude/figures/fig24_openfoam_case_tree.png', dpi=300,
            bbox_inches='tight', facecolor='white')
plt.close()
print("Fig 24 done")
