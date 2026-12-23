# Case study 06: Montreal downtown, realistic urban (SW wind, LES-DT v2)

Status (2026-12-21, cycle 21): READY TO BUILD. Not run from this folder. A rerun needs 384 cores
(2 nodes), above the 192-core standing authorization: approval of the supervisor first.

- Book: Sect. 4.1.2 and 5.4 (realistic urban application).
- Geometry: downtown Montreal, 1:500, SW wind along +x. STL = Zenodo geometry/Montreal_city_SW.stl,
  byte-identical to the mesh recipe's triSurface Montreal_OSM_FIXED_500_Circle_MESH.stl (Ringo, cycle 15).
  City on the turntable circle x 1.20 to 3.00 m, y -0.90 to 0.90 m, z max 0.41 m (205 m full scale).
- Reference: Concordia boundary-layer wind tunnel, Cobra probe at 1000 Hz, 32.768 s per point,
  160 entropy-based probe locations (SW) and 128 (NE). Zenodo dataset
  /scratch/potsis/TS1/zenodo_montreal_les_wt (time series not copied; statistics copied in reference/).

## Build and run

    ./build_case.sh <run_dir> [mesh_case] [hours=168] [endTime=12.0]
    lab submit <run_dir>/deco_Montreal_0_D23_DTv2_it8_<run_dir name>.sh
    lab submit <run_dir>/run_Montreal_0_D23_DTv2_it8_<run_dir name>.sh --approved "<supervisor's words>"

- build_case.sh copies 0/, system/, constant/ from case_template/0deg and the polyMesh from
  mesh_case (default /project/6076309/potsis/MeshBirthMontreal_D23, 3.1 GB, backed up; read in
  place, not copied into this folder).
- deco job (1 core, 120 GB, 4 h, as the supervisor's deco job 29054732): inflow, then decomposePar 384.
- run job (2 nodes x 192, 7 days): inflow, then pimpleFoam, restart-safe (startFrom latestTime).
  Resubmit the same script to continue.
- Inflow: it8 (DTv2_hyb_zm_s20_D23_it8), regenerated from release inflow-v2.0 (commit 6f57d9d, git
  archive kept in ../01_empty_domain/inflow/) into node-local $SLURM_TMPDIR. With 2 nodes, srun starts
  one generator per node, so each node holds its own copy at the same path. Not tested on 2 nodes yet.
  Both copies also write the same small inflow_report_* files into the run folder (same content).

## Contents

| Path | What | Source |
|---|---|---|
| case_template/0deg/0 | U, p, nut (flow from rest, inlet timeVaryingMappedFixedValue, building patch 'montreal' noSlip) | LES-DT1/0_Montreal_0_D23_DTv2_it8 |
| case_template/0deg/system | controlDict (it8: maxCo 0.8, maxDeltaT 1e-4, endTime 12, writeInterval 1), decomposeParDict (384, scotch), fvSchemes, fvSolution, probesEBSP0160, probesIncident | LES-DT1/system (*.Montreal_0_D23_DTv2_it8) |
| case_template/0deg/original_jobs | the supervisor's deco and run scripts | LES-DT1 |
| mesh/recipe | blockMesh/snappy system/, gen_blockMesh.py, mesh_job.sh, triSurface STL, logs of mesh job 28797155, Visual/ (mesh slice plots) | /project/6076309/potsis/MeshBirthMontreal_D23 |
| reference/zenodo_SW, zenodo_NE | WT probe_locations.csv, statistics_raw/filtered.csv; LES-DT_v1/ = published LES statistics | Zenodo dataset |
| reference/incident_flow_statistics.csv | approach flow U, TI, Lux at 900 mm from centre, CWT and LES-DT | Zenodo IncidentFlow |
| validation/v1_supervisor | published comparison figures: summary_comparison_SW/NE (PDF, spectra, NMAE of U, Iu, uu per turbulence state), incident flow | /scratch/potsis/TS1/Section4.1, 4.3 |
| post/supervisor_v1 | matched_compare_DT2.py, make_zenodo_dataset.py, extract_les_planes.py | /scratch/potsis/TS1 |
| runs/build_test | build check with a boundary-only mesh stub (runs/mesh_stub) | this folder |

Mesh (MeshBirthMontreal_D23): 28,758,434 cells, castellated only (no layers), identical to the
D23 empty mesh for x <= 1.035 m, so the it8 inflow arrives unchanged at the city. checkMesh: Mesh OK,
max non-orthogonality 33.9, max skewness 1.0. Made with openfoam/v2312 (32 cores), run with v2012.

The 160 points of probesEBSP0160 are the 160 WT probe locations of Zenodo SW (all equal to 1e-9 m),
so the LES-DT v2 probes compare one to one with the measured series.

## Build check (2026-12-21)

runs/build_test: system/ (all 6 files) and 0/ identical (cmp) to the supervisor's Montreal set-up
in LES-DT1; INFLOW_RELEASE = inflow-v2.0 6f57d9d. Job scripts pass bash -n. Mesh copy and the jobs
not tested (a mesh stub was used to avoid a 3.1 GB copy on the login node).
runs/build_test_bad_continuation: first build, line continuations broken in the job scripts (fixed).

## Results that exist

- v1 (published, Zenodo): SW from slot LES-DTA (probesEBSP0160, t = 1 to 13 s), NE from LES-DTB
  (probesEBPS90128, t = 1 to 13 s). U_ref 7.1 m/s (WT), 10.2 m/s (LES). The v1 meshes are in
  /project/6076309/potsis/MeshBirthNewMontreal (NewMontreal_0: 29,547,944 cells; NewMontreal_90:
  30,623,508). The LES-DTA and LES-DTB folders are not on Rorqual scratch: the raw v1 probes are only
  in the Zenodo series.
- v1 SW agreement (summary_comparison_SW.png, Cobra-filtered LES vs WT, 4 turbulence states, 40 probes
  each): NMAE of U 0.17 to 0.24, of Iu 0.30 to 0.47, of uu 0.53 to 0.90; PDF overlap 0.49 to 0.59.
- v2 (this set-up): job 29054733, cancelled at t = 1.0 s after 106 h. Its probes (to t = 1 s, all
  transient) are in LES-DT1/postProcessing_Montreal_0_D23_DTv2_it8_cancelled_t1s.

## Cost

Measured on job 29054733 (384 cores): 30,740 steps to t = 1.0 s, dt 3.3e-5 to 4.0e-5 s,
12.4 s per step, 106 h (382,524 s) per second of flow = 40,800 core-hours per second of flow.

| Run | Wall time on 384 cores | Core-hours |
|---|---|---|
| decomposePar | under 4 h on 1 core | under 4 |
| 1 s of flow (transient only) | 106 h | 40,800 |
| to t = 5 s | 22 days (4 jobs of 7 days) | 204,000 |
| to t = 12 s (as v1: 1 s transient + 11 s) | 53 days (8 jobs of 7 days) | 490,000 |

A full rerun to prove the case is not realistic at this speed. The supervisor decides whether a short
proof run (for example 0.1 s, about 11 h, 4,100 core-hours) is enough for the book.

## Missing

- v2 statistics: no v2 run past the transient. The book figures use v1 (Zenodo) for now.
- NE (90 deg) set-up for LES-DT v2: no v2 mesh. v1 recipe in MeshBirthNewMontreal/NewMontreal_90.
- Post script that reads v2 probesEBSP0160 output into the Zenodo statistics format (make_zenodo_dataset.py
  does it for v1 and can be adapted).
- Nibi (cycle 39): CFG now points to ../01_empty_domain/inflow/cwt_montreal_it8_nibi.json (paths on /home/potsis/projects) and the inflow block exports LESDT2_CWT_DIR. The deco and run scripts still load openfoam/v2012, which is not on Nibi (Ringo's Nibi job uses StdEnv/2023 openfoam/v2312). See 01 README, Open points.
