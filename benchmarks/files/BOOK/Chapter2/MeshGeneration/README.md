# TPU High-Rise Building — CDR Mesh (snappyHexMesh)

Reproduction of the **CDR** (rough) computational domain from:

> **DOGA-TF: A Modular Algorithmic Framework for Synthetic Turbulence Generation
> and Frequency-Domain Effects on LES Pressure Predictions over a High-Rise Building**
> Demirbaş & Köken — INDAER-D-26-00279

---

## 1. Mesh Specifications (from the paper)

| Parameter | Value |
|---|---|
| Building (model scale 1:400) | B = D = 0.1 m, H = 0.4 m |
| Domain | (20H+D) × (10H+B) × 4H = **8.1 × 4.1 × 1.6 m** |
| Blockage ratio | ≈ 0.61 % |
| Background cell size (CDR) | H/9 = 0.04444 m |
| Zone 4 cell size | H/18 = 0.02222 m |
| Zone 3 cell size | H/36 = 0.01111 m |
| Zone 2 cell size | H/72 = 0.00556 m |
| Zone 1 cell size (primary) | H/144 = 0.00278 m |
| Inflation layers | 20 on building walls + ground |
| First layer thickness | 5 × 10⁻⁵ m (B/2000) |
| Growth rate | < 1.2 (set to 1.18) |
| y⁺ target | < 0.5 |
| **Total cells (CDR)** | **10,128,203** |
| Avg skewness | 0.068 |
| Max skewness | 0.817 |
| Min orthogonal quality | 0.154 |

## 2. Boundary Conditions

| Boundary | Type |
|---|---|
| Inlet (x = 0) | velocity-inlet (DOGA-TF inflow) |
| Outlet (x = 8.1 m) | outflow |
| Top + sides | symmetry |
| Bottom surface | no-slip wall |
| Building surfaces | no-slip wall |

## 3. Building Placement

- **Front face (windward):** x = 2.0 m (5H from inlet)
- **Rear face (leeward):** x = 2.1 m
- **Laterally centered:** y ∈ [2.0, 2.1] m (center at y = 2.05 = domain half-width)
- **On ground:** z ∈ [0, 0.4] m

## 4. Refinement Zone Extents

The paper's Figure 4 defines four nested octree refinement zones. The exact zone
boundaries were reconstructed from the figure annotations and cross-checked against
the reported total cell count. The across-wind zone widths (H+B, 2H+B, 3H+B) and
vertical heights (1.5H, 2H, 2.5H) are directly readable from the figure; streamwise
extents are estimated to reproduce ~10.1 M cells.

| Zone | Level | Cell size | x range | y range | z range |
|---|---|---|---|---|---|
| Zone 1 | 4 | H/144 | 1.975 – 2.50 | 1.85 – 2.25 | 0 – 0.44 |
| Zone 2 | 3 | H/72  | 1.75  – 2.80 | 1.65 – 2.45 | 0 – 0.55 |
| Zone 3 | 2 | H/36  | 1.30  – 3.60 | 1.40 – 2.70 | 0 – 0.80 |
| Zone 4 | 1 | H/18  | 0.60  – 5.10 | 1.05 – 3.05 | 0 – 1.00 |

**If your cell count is too high or too low**, adjust the zone extents in
`system/snappyHexMeshDict` (the `refinementZone*` searchableBox entries).

## 5. How to Run

### Prerequisites
- OpenFOAM (ESI v2312+ recommended; Foundation v11+ also works with minor syntax changes)
- Python 3
- MPI (OpenMPI or MPICH)

### Quick Start (parallel, recommended)

```bash
# 1. Source OpenFOAM
source /path/to/OpenFOAM-v2312/etc/bashrc   # adjust to your installation

# 2. Enter the case directory
cd TPU_highrise_CDR

# 3. Make scripts executable
chmod +x Allrun Allclean

# 4. Edit core count (optional — default is 16)
#    Edit system/decomposeParDict  OR  pass it as an argument:

# 5. Run
./Allrun -parallel 16      # replace 16 with your available core count
```

### Serial Run (slower, no MPI needed)

```bash
./Allrun
```

### SLURM Cluster Job Script Example

```bash
#!/bin/bash
#SBATCH --job-name=TPU_CDR_mesh
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=32
#SBATCH --time=02:00:00
#SBATCH --mem=64G

module load openfoam/v2312        # adjust to your cluster's module name
source $FOAM_BASH                  # or: source /path/to/etc/bashrc

cd $SLURM_SUBMIT_DIR/TPU_highrise_CDR

chmod +x Allrun
./Allrun -parallel $SLURM_NTASKS
```

### PBS/Torque Cluster Job Script Example

```bash
#!/bin/bash
#PBS -N TPU_CDR_mesh
#PBS -l nodes=1:ppn=32
#PBS -l walltime=02:00:00
#PBS -l mem=64gb

module load openfoam/v2312
source $FOAM_BASH

cd $PBS_O_WORKDIR/TPU_highrise_CDR

chmod +x Allrun
./Allrun -parallel 32
```

## 6. Expected Output

After a successful run you should see:

```
constant/polyMesh/          ← the final mesh
log.blockMesh               ← ~603 K background cells
log.snappyHexMesh           ← refinement + snap + layers
log.checkMesh               ← quality report
```

Target cell count is **~10.1 M**. The actual count will differ slightly because
snappyHexMesh's octree differs from Fluent's. Expect ±10–15 %.

## 7. Assumptions & Differences from the Paper

1. **Meshing tool:** The paper used ANSYS Fluent 2025 R1 with its native octree mesher.
   snappyHexMesh produces a similar hex-dominant octree mesh but not identical cells.

2. **Hex-mapped inlet region:** Fluent used a H/20-thick hex-mapped zone at the inlet.
   In OpenFOAM, the blockMesh background is already structured hex at the inlet, so
   this requirement is automatically satisfied.

3. **Refinement zone extents:** The across-wind widths and heights are extracted from
   Figure 4 annotations. Streamwise extents are estimated to match the total cell count
   and may differ from the exact Fluent zones.

4. **Inflation layers:** Fluent's "last-ratio" growth is replicated with snappyHexMesh's
   geometric expansion. The `relativeSizes true` setting scales the first-layer thickness
   proportionally with local cell size, giving 5×10⁻⁵ m in Zone 1 (level 4) and
   progressively thicker layers in coarser far-field regions.

5. **Layer–ground intersection:** Adding 20 layers simultaneously on the building and
   ground can cause quality issues where the building meets the floor. If checkMesh
   reports layer quality problems, reduce `nSurfaceLayers` on `bottomWall` to 15 or
   reduce the building layers first.

## 8. Troubleshooting

| Problem | Fix |
|---|---|
| Cell count too high | Shrink Zone 1/Zone 2 extents in snappyHexMeshDict |
| Cell count too low | Extend Zone 1 downstream or Zone 2 laterally |
| Layer addition fails | Lower nSurfaceLayers, increase expansionRatio to 1.2, or set `addLayers false` first to debug |
| checkMesh errors | Tighten meshQualityDict thresholds or increase nRelaxedIter |
| Memory issues | Increase SLURM `--mem` or reduce nProcs (each proc needs ~2–4 GB) |
| OpenFOAM Foundation version | Replace `#include "meshQualityDict"` with inline entries if needed |

## 9. File Manifest

```
TPU_highrise_CDR/
├── 0/                              (empty — required by OpenFOAM)
├── constant/
│   ├── transportProperties
│   └── triSurface/
│       └── building.stl            (generated by generateSTL.py)
├── system/
│   ├── blockMeshDict               (background mesh: 182×92×36)
│   ├── controlDict
│   ├── decomposeParDict            (parallel settings)
│   ├── fvSchemes                   (placeholder)
│   ├── fvSolution                  (placeholder)
│   ├── meshQualityDict             (quality criteria)
│   ├── snappyHexMeshDict           (refinement + snap + layers)
│   └── surfaceFeatureExtractDict   (edge extraction)
├── generateSTL.py                  (creates building.stl)
├── Allrun                          (master run script)
├── Allclean                        (cleanup script)
└── README.md                       (this file)
```
