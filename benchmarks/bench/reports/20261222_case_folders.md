## What

Case directories built in bench/benchmarks/, following your task "create the case directories" (msg 01:19Z). Four folders are ready to build: 01_empty_domain, 04_tpu_lowrise_12x16x24, 05_tpu_highrise_112, 06_montreal. 02 and 03 (AIJ Cases H and D) wait for the Narval data. No production run was made: each folder rebuilds your (or Ringo's) case and a build check compares it with the original.

Bench: /scratch/potsis/potsis-lab/benchmarks/benchmarks/

## How

Each folder has the same layout: README.md, build_case.sh, case_template (0/, constant/, system/), mesh (polyMesh or recipe), inflow, post, validation, jobs. `./build_case.sh <run_dir>` writes a complete case and its job script; the job is then submitted with `lab submit`. The build check is a `cmp` of 0/ and system/ against the source case, and of the polyMesh where it is copied.

| Case | Source case | Mesh | Inflow | Build check | Rerun cost |
|---|---|---|---|---|---|
| 01 empty domain | your it8 empty run | D23 | inflow-v2.0, pinned in the folder (git archive, commit 6f57d9d), generated per node in $SLURM_TMPDIR | passed; 0/U initial internal field differs by at most 0.023 m/s | 192 cores, 46.4 h, 8,900 core-h |
| 04 TPU low-rise 12x16x24 | 2025/LESDT_Suburban_400, runs 45_00_proper (CA 0) and 90_03 (CA 0.3) | archived meshes, or rebuilt from MeshBirthITPU recipe | archived DT v1 inlet (26,482 steps, 0 to 12 s at 5000 Hz), one tar | passed for CA00_45 (archived mesh): polyMesh identical, 0/ identical except white space, controlDict differs only in the fieldAverage (see Findings 2) | 192 cores: 90_03 about 136 h (26,000 core-h), 45_00_proper about 280 h (54,000 core-h, two 7-day jobs) |
| 05 TPU 1:1:2 | Ringo's TPU112_0_D23_DTv2_it8 | TPU112_D23_0deg, 2,436,700 cells | inflow-v2.0 (shared with 01) | passed; 0/, system/, polyMesh identical | to measure from Ringo's job 29976710 |
| 06 Montreal | your Montreal_0_D23_DTv2_it8 (job 29054733) | MeshBirthMontreal_D23, 28,758,434 cells, read in place from /project | inflow-v2.0 | passed; 0/, system/ identical | 384 cores (needs approval); 12.4 s/step, 40,800 core-h per flow second, about 490,000 core-h to 12 s |

## Why

You decided on 2026-12-22 00:22 UTC: no reruns now, each case ready to build with the validation already published. So the folders reuse the finished runs for the figures, and the rerun stays one command away.

## Findings

1. Case 04 inflow found. Both paper runs used Migrate/2025/LESDT_Suburban_400/constant/boundaryData/inlet (model scale, 44 points). The inlet faces of the run at t = 12 s match the archive: median |dU| 0.0004 m/s, 94 % within 0.01 m/s; the same comparison at a wrong time step gives 3 m/s. The archive is incomplete: 995 time folders from 0.0006 to 0.1 s are empty. The DT v1 input of these runs is lost, so the inflow can be reused but not regenerated.
2. Case 04 build test. The inflow tar (26,482 time steps and inlet/points, 54 MB, one file against the scratch file quota) was packed by job 29987841 and compared file by file with the archive: 0 differences. The build of CA00_45 from the archived mesh takes 3 s on the login node. Against 45_00_proper, the mesh, 0/ and five of six system files are identical. The template controlDict is the one of 90_03: its fieldAverage of U (6 to 12 s) is commented out in 45_00_proper. It writes mean fields and does not change the solution, so I kept it.
3. Case 04 meshes: the archived meshes also fail checkMesh skewness (45_00_proper 11.2, 90_03 21.9), so our rebuilt meshes (10.3) are acceptable. Ours have higher maximum non-orthogonality (88 to 89 against 76 to 80).
4. Case 05 and 06 carry your v1 validation (TPU statistics_summary and figures; Zenodo SW/NE statistics, NMAE U 0.17 to 0.24, Iu 0.30 to 0.47). The v2 figures come after the v2 runs.
5. Case 06 cannot run on one node: the 28.8 M cell mesh needs 384 cores. A rerun to 12 s is about 490,000 core-h.

Rerun costs of case 04 are scaled from the archived logs at 320 cores (45,000 and 21,800 core-h), linear, plus 20 %. The 45_00_proper log (141 h) is twice the 72 h of the paper; the 90_03 log (68 h) agrees with it.

## Next

1. Case 05: v2 post script for the ExtractPressure output when Ringo's job 29976710 ends; measured cost.
2. Cases 02 and 03 when the AIJ data arrives from Narval.
3. Your figure feedback (expected 2026-12-22).
