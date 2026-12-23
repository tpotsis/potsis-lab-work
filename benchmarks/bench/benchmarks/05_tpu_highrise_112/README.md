# Case study 05: isolated high-rise TPU 1:1:2, 0 deg (LES-DT v2)

Status (2026-12-21, cycle 20): READY TO BUILD. Not run from this folder. The same set-up is
queued by Ringo (Loads) in LES-DT1 (job 29976710, 192 cores, 24 h first job = timing test).

- Book: Sect. 5.2.2 (structural application, isolated high-rise).
- Building: 0.1 x 0.1 x 0.2 m (B x D x H), 1:400 (40 x 40 x 80 m full scale), front face at x = 1.0 m.
- Reference: TPU high-rise aerodynamic database, model 1:1:2, 0 deg, suburban exposure
  (/scratch/potsis/TPU112A/TPU_Pressures_112_025_0.txt and TPU_112_016_0.txt, 1000 Hz, 200 taps,
  not copied: 280 MB). Tap layout: reference/T112_PressureTaps.jpg. Concordia WT taps (64) are sampled too.

## Build and run

    ./build_case.sh <run_dir> [mesh_case] [hours=24] [endTime=12.0]
    lab submit <run_dir>/run_TPU112_0_D23_DTv2_it8_<run_dir name>.sh

The job (1 node, 192 ranks) does, in order:
1. generates the it8 inflow with release inflow-v2.0 (commit 6f57d9d, git archive kept in
   ../01_empty_domain/inflow/) into node-local $SLURM_TMPDIR, links constant/boundaryData to it;
2. first job only: writeCellCentres, init_U.py (it8 initial U(z) on the building cells), decomposePar 192;
3. pimpleFoam, restart-safe (startFrom latestTime). Resubmit the same script to continue.

## Contents

| Path | What | Source |
|---|---|---|
| case_template/0deg | 0/, constant/, system/ (controlDict with ExtractPressure, probes, forces, fieldAverage), init_U, Ringo's own slot job scripts | Ringo, case112/staging/TPU112_0_D23_DTv2_it8 (gen_case112.py), 2026-12-21 |
| mesh/TPU112_D23_0deg | constant/polyMesh, 2,436,700 cells (points cmp-identical to Ringo's) | Ringo, mesh job 29974996 |
| mesh/recipe | gen_mesh112.py (--recipe cle --fit), fit_box.py, check_upstream.py, templates; TPU112_D23_0deg/ with system/, triSurface, mesh_job.sh, logs | Ringo, mesh112/ |
| post/supervisor_v1 | the supervisor's v1 extraction and comparison scripts (extract_cp_fast.py, compare_cp.py, ...) | /scratch/potsis/TPU112A |
| validation/v1_supervisor | v1 figures and per-tap statistics (statistics_summary.txt) | /scratch/potsis/TPU112A/comparison |
| runs/build_test | build check (below) | this folder |

Mesh (from Ringo's report): it8 D23 background (23 mm), L1 11.5 mm (x 0.92 to 1.70 m), L2 5.75 mm
(x 0.955 to 1.40 m), L3 2.875 mm in a 20 mm shell around the walls (35 cells across B). No snapping:
fit_box.py moves grid planes onto the walls. Max non-orthogonality 26.4, max skewness 0.34, Mesh OK.
Identical to the it8 empty mesh for x < 0.92 m (check_upstream PASS, 0 points moved).
Mesh made with openfoam/v2312, run with openfoam/v2012 (as the supervisor's runs).

Numerics: it8 (pimpleFoam, maxCo 0.8, maxDeltaT 1e-4 s), writeInterval 0.25 s with purgeWrite 2.
Pressure on 200 TPU taps and 64 CWT taps at 5000 Hz (ExtractPressure, 1 mm off the wall),
fieldAverage U, p from t = 2 s, building forces.

## Build check (2026-12-21)

runs/build_test built with the defaults: system/ and 0/ are identical to Ringo's staged case
(diff -r), polyMesh files identical (cmp). The only difference from Ringo's run is the inflow:
regenerated from inflow-v2.0 in $SLURM_TMPDIR, against the it8 boundaryData already in LES-DT1.
John's exact-regeneration test of inflow-v2.0 against the supervisor's it8 is what makes the two equal.

## v1 result (supervisor, for the book now)

LES-DT v1, 0 deg, 13.8 M cells: R2 against TPU 0.967 (mean Cp), 0.829 (rms), 0.944 (peak).
LES 9.68 s at 500 Hz, TPU 9.00 s at 500 Hz (downsampled), peaks by EVA-I (10 segments, fractile 0.78).

## Missing

- v2 result: Ringo's run 29976710 (pending). When it has data: a post script for the ExtractPressure
  output (the v1 scripts read OpenFOAM probes files), then the comparison figure against TPU.
- Cost of a rerun: not measured yet. Ringo's estimate 0.75 to 3 days on 192 cores for 5 s
  (3,500 to 14,000 core-hours); the 24 h first job gives the real number.
- 45 deg variant: Ringo's mesh is installed in LES-DT2, run not approved yet.
- Nibi (cycle 39): CFG now points to ../01_empty_domain/inflow/cwt_montreal_it8_nibi.json (paths on /home/potsis/projects) and the job exports LESDT2_CWT_DIR. The run script still loads openfoam/v2012, which is not on Nibi (Ringo's Nibi job uses StdEnv/2023 openfoam/v2312). See 01 README, Open points.
