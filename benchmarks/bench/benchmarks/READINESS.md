# Benchmark library: readiness of each case (2026-12-21, cycle 7)

Decision of the supervisor (2026-12-22 00:22 UTC): no reruns now. Each case must be ready to build, with the validation already published in the paper. A rerun of everything with LES-DTv2 may come later. LES-DTv2 is used now for the structural application: isolated high-rise and the realistic Montreal case.

M = /project/6076309/potsis/Migrate

| Case | Paper | Geometry | Mesh recipe | Results on Rorqual | Missing |
|---|---|---|---|---|---|
| AIJ Case H (1:1:2, 0.1x0.1x0.2 m) | Meccanica 2024 | M/MeshBirthTURNTABLE/constant/triSurface/TPU010102a.stl has these dimensions (named TPU, to confirm) | base mesh 1.2825 M present; Grid #3B refinement (H/40, H/80, H/160) not identified | none | data on Narval; AIJ reference data |
| AIJ Case D (cluster) | Meccanica 2024 | same folder, ValCasaeD.stl, 1.4x1.35x0.25 m | base mesh present; 5.4 M snappy setup not identified | none | data on Narval; AIJ reference data |
| TPU low-rise 12x16x24, isolated | JWEIA 2026 | ITPU_121624_400*.stl (0.04x0.06x0.03 m, 0 to 90 deg) | M/MeshBirthITPU (setUp, blockMesh, snappy, currently 45 deg STL) | M/Pressures/p_ITPU (240 taps, to 8.53 s) and pNITPU_45_00 (240 taps, to 7.22 s); angle and link to the paper not verified | TPU reference series, plotting script |
| TPU low-rise, non-isolated | JWEIA 2026 | INTPU_12over12_r01_400cc.stl | M/MeshBirthNITPU | M/2024/TPUNI_12o12_r01_400 (1.996 M cells, 256 taps, to 12 s) | CA 0.3 run not located; TPU reference series |
| Isolated high-rise TPU 1:1:2 | LES-DTv2 | in TPU112 meshes | polyMeshTPU112_NewMesh_0_11M | v1 0 deg Cp in /scratch/potsis/TPU112A | v2 run (Loads student) |
| Montreal | LES-DTv2 | zenodo_montreal_les_wt/geometry | to extract | Zenodo SW, NE | v2 run |

## Update, cycle 8

One folder per case: 01_empty_domain, 02_aij_case_h, 03_aij_case_d, 04_tpu_lowrise_12x16x24, 05_tpu_highrise_112, 06_montreal. Only 04 has a set-up so far.

The TPU low-rise runs are located, this replaces the two TPU low-rise rows above: M/2025/LESDT_Suburban_400/postProcessing45_00_proper (CA 0, 1.87 M cells, 240 taps, 12 s) and postProcessing90_03 (CA 0.3, 2.06 M cells, 256 taps, 12 s), with mesh, system and taps. postProcessing90_05 is CA 0.5 (2.15 M), not in the paper. Cell counts are lower than in the paper (2.2 M and 2.6 M): to ask. CA 0.1 run in the 2025 folder: not located.

## Correction to earlier notes

M/2024/TPUI_121624_400 is NOT the TPU 12x16x24 building, despite its name. The building in its mesh is 24 x 38 x 12 m full scale (x, y, z, at 1:400), which matches NIST_0950603_90.stl, and it was sampled with probesNIST90 (655 taps, to 7.60 s). Mesh 2.187 M cells. It also has no setUp file, which its blockMeshDict includes.

Measured from the wall patch of constant/polyMesh.

## AIJ data transfer

Landing folder: /scratch/potsis/potsis-lab/benchmarks/incoming/aij_narval/
Use one tar file: scratch is at 804K of 1000K files (space is fine, 330 GB of 20 TB).
After arrival: list the tar with `tar -tvf` before extracting, and extract only what is needed.

## Update, cycle 19 (2026-12-21)

01_empty_domain is READY TO BUILD: `./build_case.sh <run_dir>` builds the it8 case (D23 mesh, inflow-v2.0 pinned in the case, inflow generated in $SLURM_TMPDIR by the job), then `lab submit`. Build check against the supervisor's it8 case passed (see its README). Post-processing (dt2_post.py and book Fig 26) reproduces the Fig 26 data exactly. Cost of a rerun: 192 cores, 46.4 h, about 8,900 core-hours.
Next folder to build: 05_tpu_highrise_112 or 06_montreal (LES-DTv2 structural application), then 04 inflow, then 02/03 when the AIJ data arrives.

## Update, cycle 20 (2026-12-21)

05_tpu_highrise_112 is READY TO BUILD: `./build_case.sh <run_dir>` builds Ringo's TPU112_0_D23_DTv2_it8 set-up (2,436,700 cells, snapshot of mesh, recipe and case in the folder), with the inflow regenerated from inflow-v2.0 in $SLURM_TMPDIR as in case 01. Build check: system/ and 0/ identical to Ringo's staged case, polyMesh identical. v1 figures and statistics of the supervisor copied into validation/v1_supervisor. Cost not measured yet (Ringo's job 29976710, pending). Missing: post script for the ExtractPressure output and the v2 comparison figure.
Next folder: 06_montreal, then 04 inflow, then 02/03 when the AIJ data arrives.

## Update, cycle 21 (2026-12-21)

06_montreal is READY TO BUILD: `./build_case.sh <run_dir>` builds the supervisor's Montreal_0_D23_DTv2_it8 set-up (SW, MeshBirthMontreal_D23, 28,758,434 cells, mesh read in place from /project), inflow-v2.0 regenerated in $SLURM_TMPDIR on each of the 2 nodes. Deco job (1 core) and run job (384 cores, needs approval). Build check: system/ and 0/ identical to his set-up. probesEBSP0160 = the 160 Zenodo SW WT locations. Validation for the book now: v1 published (Zenodo statistics and his summary_comparison figures, copied). Cost: 40,800 core-hours per second of flow (106 h on 384 cores); to t = 12 s about 490,000 core-hours.
Next folder: 04 inflow, then 02/03 when the AIJ data arrives.
