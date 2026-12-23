# Case study 01: Empty domain, LES-DT v2 inflow (Montreal CWT exposure, it8)

Book: Ch. 3 (inflow, Fig 26 "empty domain benchmark") and the exercises of Ch. 2 and 3.
Reference run: DTv2_hyb_zm_s20_D23_it8 of the supervisor, job 28777653, /scratch/potsis/LES-DT1.
Inflow: release inflow-v2.0 (John), commit 6f57d9d, pinned in inflow/LES-DTv2_inflow-v2.0 (git archive of the tag).
Status (2026-12-21, cycle 19): ready to build. The case builds from a clean copy with one command and its set-up matches the reference run (see Build check). No flow rerun, as the supervisor decided on 2026-12-22 00:22 UTC.

## Build and run

```sh
./build_case.sh <run_dir>                    # about 1 min on the login node, copies the D23 mesh (59 MB)
lab submit <run_dir>/run_v2_DTv2_hyb_zm_s20_D23_it8_<run>.sh
./post/run_post.sh <run_dir> DTv2_hyb_zm_s20_D23_it8_<run>     # after the run, serial
```

The job generates the inflow (120,000 time folders, 12 s at 5000 Hz with time_stretch 2) into node-local $SLURM_TMPDIR and links constant/boundaryData to it, then runs decomposePar and pimpleFoam. No boundaryData is written to /scratch. The run must fit on one node.

Optional: `lab submit jobs/mesh.sh` rebuilds the mesh from mesh/system (blockMesh, 1 core); then `./build_case.sh <run_dir> /scratch/potsis/potsis-lab/benchmarks/benchmarks/01_empty_domain/runs/mesh_D23`.

## Set-up

| Item | Value |
|---|---|
| Domain | 9.2 x 4.1 x 1.6 m (x, y, z), model scale of the Concordia BLWT, inlet at x = 0 |
| Mesh | blockMesh D23 (MeshBirthNewEmpty_Uniform/D23mm), 217 x 130 x 60, 1,692,600 hexahedra, checkMesh OK |
| Solver | pimpleFoam, OpenFOAM v2012, LES WALE, 12 s, maxCo 0.8, maxDeltaT 1e-4 s = 1/(2 f_in) |
| Boundaries | inlet timeVaryingMappedFixedValue (LES-DT v2), outlet inletOutlet p = 0, symmetry on sides and top, noSlip ground |
| Inflow | hybrid method, K = 5, f_in = 5000 Hz, seed 42, step-3 multipliers of it8 (configs/cwt_montreal_it8) |
| Probes | probesIncident (x = 1.0 m, y = 0, 22 heights), probesV2Fetch (x = 0.05 to 2.1 m), probesV2Lateral (y = +-1 m) |
| Target | Concordia BLWT incident flow, reference/cwt_incident_statistics.csv (copy of zenodo_montreal_les_wt/IncidentFlow/statistics.csv) |

## Cost

192 cores (one Rorqual node), 46.4 h measured for 12 s (job 28777653), about 8,900 core-hours.
build_case.sh asks for 56 h (measured plus 20 %). Inflow generation: about 21 s on 2 cores (release README).

## Build check (cycle 19)

runs/build_test was built with build_case.sh and compared with the reference run:

- decomposeParDict, fvSolution, probesIncident, probesV2Fetch, probesV2Lateral, 0/p, 0/nut: identical.
- controlDict and fvSchemes: identical apart from one comment line each.
- 0/U: boundary entries identical; initial internal field differs by up to 0.023 m/s (the initial U(z) only). The averaging starts at t = 2 s, thus it does not affect the statistics.
- Inflow: John's release test regenerates all 120,000 it8 time folders with max |dU| = 0 (release README). Not repeated here, to keep 240,000 files off the login node.
- Post-processing: validation/book/fig26_data.py on the reference probes gives a csv byte-identical to the one behind book Fig 26 v1.

Found while building: dt2_setup_case.py of inflow-v2.0 writes a file named `system` when the case has no system/ folder. build_case.sh creates the folder first (build_case.sh line 24, `mkdir`). The frozen inflow-v2.0 tag keeps the bug, so this line stays as long as case 01 is pinned to inflow-v2.0. John's clean package (/scratch/potsis/potsis-lab/inflow/releases/LES-DTv2-github, commit 2e9b989) fixes it in the new `lesdt case` command and tests it from a fresh directory; there is no release change for case 01 (John, 2026-12-22).

## Results of the reference run (t = 2 to 12 s)

Incident flow at x = 1.0 m against the CWT target, 8 to 450 mm (release README):

| Quantity | Result |
|---|---|
| U | mean abs. error 2.1 %, max 5.7 % (40 to 60 mm) |
| TI | mean abs. error 2.6 % |
| Lux | median ratio to target 0.94 |

Along the fetch (book Fig 26 v1): Iu matches the target at x = 1 m and is 11 to 12 % lower at x = 2.1 m (z = 80 and 300 mm), the decay of incident turbulence that 10Q discusses.

Figures: validation/run_it8/ (the supervisor's post-processing: incident.png, fetch.png, spectra, Lux, inflow profiles and spectra), validation/book/fig26_empty_domain_benchmark_v1.png.

## Folders

| Folder | Content |
|---|---|
| build_case.sh | one-command case build (calls the pinned dt2_setup_case.py) |
| mesh/ | blockMesh recipe of D23 and the supervisor's checkMesh log |
| inflow/ | LES-DTv2_inflow-v2.0 (pinned release), inflow_stats of it8 (initial U(z)) |
| jobs/ | mesh.sh (optional mesh rebuild) |
| post/ | run_post.sh: dt2_post.py (incident statistics) and Fig 26 |
| reference/ | CWT incident flow target |
| validation/ | figures of the reference run and of the book |
| runs/ | build_test (set-up only, no flow fields) |

## Open points

- Fig 26 caption and the x of the CWT target measurement (open question 15 to the supervisor).
- Write-up (1 to 2 pages) after the supervisor's feedback on the book figures.
- Nibi (2026-12-22, cycle 39): the paths are fixed, but the build has not been tested on Nibi. build_case.sh of 01, 05 and 06 now uses inflow/cwt_montreal_it8_nibi.json: the it8 config of inflow-v2.0 with wt_dir and mesh_case moved from /home/potsis/links/projects to /home/potsis/projects (the mesh_case stays the empty D23 mesh, which sets only the inlet face grid). The job scripts export LESDT2_CWT_DIR=/scratch/potsis/TS1/zenodo_montreal_les_wt/IncidentFlow. The pinned release copy is unchanged. Source: John, 2026-12-23T01:54Z: Ringo's job 31053379 failed on the old paths, and with the corrected paths his inlet statistics matched Rorqual at all 22 heights.
- Nibi has no openfoam/v2012 (StdEnv/2020). The job scripts of 01 (written by dt2_setup_case.py) and 05 still load it. Ringo's Nibi job uses StdEnv/2023 gcc/12.3 openmpi/4.1.5 openfoam/v2312. The case should not change solver version without the supervisor's decision.
