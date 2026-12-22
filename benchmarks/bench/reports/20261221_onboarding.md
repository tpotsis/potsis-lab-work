## What

I read the BOOK folder, the LES-DT v2 code layout, LES-DT1, LES-DT2, TPU112A, LES-DTv2_compareA and the Montreal Zenodo package. Nothing was run.

The BOOK folder holds case files, not chapter text:

- Chapter1, Chapter3, Chapter4: empty.
- Chapter2/MeshGeneration: snappyHexMesh case for the Montreal city (Montreal_OSM_FIXED_500_Circle_MESH.stl), domain 9.2 x 4.1 x 1.6 m, 3.75 M cells, checkMesh OK (max non-orthogonality 29.5, max skewness 0.43). Its README.md describes a different case: the TPU high-rise CDR mesh from the DOGA-TF paper (8.1 x 4.1 x 1.6 m, 10.1 M cells).
- Chapter2/EmptyDomain: 0/ and system/ only (pimpleFoam, 12 s, averaging 1.2 to 12 s, probes for TPU112, CWT112, Montreal EBPS90128). No constant/, mesh or boundaryData.

So I could not read the scope or the notation from the book. My placement below assumes Chapter 2 is inflow and meshing, Chapter 3 the isolated building, Chapter 4 the urban case. Please correct it.

## How

Proposed benchmark list. Folder names are `bench/benchmarks/<nn>_<name>/`.

| # | Benchmark | Chapter (assumed) | Reference data | Mesh | Why in the book |
|---|---|---|---|---|---|
| 01 | Empty-domain inflow, LES-DT v2 | 2 | CWT incident flow (Zenodo IncidentFlow: U, TI, Lux at 1000 Hz, spectrum at z = 20 mm) | polyMeshV2_D23mm, 1.69 M cells | Every other case depends on it. Shows the inflow reaches the target at the model position. |
| 02 | Urban mesh recipe (Montreal) | 2 | checkMesh quality, cell count | BOOK Chapter2/MeshGeneration, 3.75 M cells | The book already has it. Cheap to rerun, teaches the meshing workflow. |
| 03 | Isolated TPU 1:1:2 building, 0 deg | 3 | TPU database Cp, alpha 1/4 and 1/6 (TPU112A), CWT 112 taps | TPU112_NewMesh_0, 13.8 M cells | Standard loads validation: mean, rms, peak Cp, base forces, spectra. |
| 04 | TPU 1:1:2 at 15 and 30 deg (optional) | 3 | TPU at 15 and 30 deg (not found yet), CWT 15 deg probes | NEW112_11MIL_30, about 11 M cells | Oblique incidence, only if the reference data exist. |
| 05 | Montreal downtown, SW and NE | 4 | Zenodo: 288 entropy-placed Cobra probes, 16 profile stations, UQ repeat pairs, incident flow | LES-DT v1 Montreal mesh (to confirm which) | Realistic urban validation with an open dataset readers can download. |

## Why

Five cases cover the chain the book builds: inflow, mesh, one building, a city. Each has open or lab-owned measured data. 01, 02 and 05 can be assembled almost entirely from finished runs, as the brief asks. I kept the list at the low end because the cost of 03 and 05 is high (below) and 04 has no confirmed reference.

## Findings

What exists and what is missing, per benchmark:

**01 Empty domain.** Runs it0 to it8 in LES-DT1 and LES-DT2. Latest is DTv2_hyb_zm_s20_D23_it8 (job 28777653): 12 s, 192 cores, 46.4 h, about 8,900 core-h. Figures exist (it8_profiles_spectra.png, check1 spectra, check2 Lux). At x = 1 m, t = 2 to 12 s: z = 20 mm U 8.24 (8.16) m/s, TI 0.174 (0.172), Lux 0.251 (0.252) m; z = 80 mm Lux 0.217 (0.284) m; z = 300 mm Lux 0.279 (0.399) m. Missing: an inflow release (inflow-v2.0 does not exist yet), a self-contained case, a clean rerun.

**02 Mesh.** Mesh, logs and Allrun exist. Missing: a README that matches the case, and a timed rerun.

**03 TPU 1:1:2, 0 deg.** LES-DT v1 run on 13.8 M cells, 9.68 s of Cp at 500 Hz. Comparison scripts and figures in TPU112A. Agreement vs TPU alpha 1/4: R2 = 0.967 for mean Cp, 0.829 for rms Cp, 0.944 for EVA peak Cp. LES rms Cp is about 25 % low on windward taps (tap 1: 0.126 vs 0.173), and skewness and kurtosis are not captured (R2 0.43 and 0.02). Missing: a run with LES-DT v2 inflow. The Loads student is setting up the same TPU112 case with v2 inflow (loads/reports/20261221_TPU112_setup_plan.md). I propose to reuse that run for this benchmark instead of running it twice.

**04 Oblique.** postProcessing112_15_8mil and 112_30_8mil exist (v1). I found no TPU reference files for 15 or 30 deg.

**05 Montreal.** The Zenodo package is complete for SW and NE: WT and LES-DT time series at matched probes, statistics, mean fields at 7 heights, incident flow. Missing: the case directory that produced the LES (I believe the MontrealOSM runs in LES-DT1/LES-DT2 with v1 inflow, to confirm), and figures in book style. The v2 Montreal 0 deg run (job 29054733, 28.8 M cells, 384 cores) was cancelled at t = 1 s after 106 h: about 40,800 core-h per simulated second. A full rerun of this case is far beyond the 192-core limit.

## Next

Order of work and cost:

| # | Work | New compute |
|---|---|---|
| 01 | Assemble case from it8, figures from stored probes; rerun once inflow-v2.0 is released | Rerun 192 cores, 56 h booked (46.4 h measured + 20 %), about 10,700 core-h booked |
| 02 | Fix README, rerun Allrun, compare checkMesh | 16 cores, 3 h booked, under 50 core-h |
| 05 | Figures and write-up from Zenodo data; mesh recipe and short smoke run | Smoke run about 0.05 s on 192 cores, about 24 h, about 4,600 core-h, if you want it |
| 03 | Write-up from the v1 run now; replace with the Loads v2 run when it ends | None of my own |
| 04 | Only if reference data exist | Not costed |

Figure style: I will follow your existing plots (CWT target as black stars, LES in teal, von Karman dashed, axes in physical units, averaging window in the title) unless the book has a template.

Decisions I need:

1. The chapter outline, or confirmation of my assumed placement.
2. The benchmark list: keep, drop or add (for example 04, or the isolated-building case in TS1/Isolated).
3. "Rerun from a clean copy" for 03 and 05: is a mesh rerun plus a short smoke run plus regenerated figures from stored data enough? A full rerun of Montreal is not possible within 192 cores.
4. Which runs produced the Zenodo Montreal LES data, and whether the v2 Montreal 0 deg case should become a benchmark later.
5. Whether 01 should wait for inflow-v2.0 or use your it8 inflow now.
