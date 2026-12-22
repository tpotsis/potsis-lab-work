# Case study 04: TPU low-rise building 12 x 16 x 24 m, isolated and in an idealized urban area

Book: Sect. 5.2.1 (isolated low-rise) and Sect. 5.3.1 (idealized low-rise urban configuration).
Paper: Potsis and Stathopoulos (2026), JWEIA 268, 106295, doi:10.1016/j.jweia.2025.106295.
Status (2026-12-21, cycle 24): ready to build, build test passed (see Build test). `./build_case.sh <variant> <run_dir> [archived|rebuilt] [cores=192] [hours=168]` writes the run job
(and the mesh job for a rebuilt mesh), then `lab submit`. Inflow = the archived DT v1.0 inflow of the paper runs (see Inflow). No flow run.

## Variants

| Variant | CA | Angle | Surrounding buildings | Archived run of the supervisor | Cells in that run | Cells in the paper |
|---|---|---|---|---|---|---|
| CA00_45 | 0 (isolated) | 45 | 0 | 45_00_proper (confirmed by the supervisor) | 1,874,698 | 2.2 M |
| CA01_45 | 0.1 | 45 | 10 | not located | - | 2.7 M |
| CA03_90 | 0.3 | 90 | 26 | 90_03 (confirmed by the supervisor) | 2,064,464 | 2.6 M |

Archived runs: /project/6076309/potsis/Migrate/2025/LESDT_Suburban_400/postProcessing<name>.
In the file names 90 means the 0.04 m side of the building along x. The matching TPU wind angle is to be confirmed.
Still to add: CA = 0 at 90, CA = 0.1 at 90, CA = 0.3 at 45.

## Mesh generation

`./build_mesh.sh <variant> <new folder> [cores]`, inside a job (see jobs/mesh_test.sh).

1. geometry/make_geometry.py writes target.stl and surroundings.stl. The corners agree with the supervisor's
   STL files (CA = 0, 0.1, 0.5 at 45 and 90) within 0.25 mm (geometry/check_geometry.py). No STL was found for CA = 0.3:
   the layout was recovered from the mesh of run 90_03 (spacing 0.0733 x 0.1097 m, CA = 0.299).
2. blockMesh: 2 x 1.8 x 0.5 m, 150 x 90 x 95 cells, vertical grading 10 (1.28 M cells).
3. snappyHexMesh in two passes: castellated and snap, then layers.

The snappy settings are those of MeshBirthNITPU: 45_00 for CA00_45, 45_05 for CA01_45, 90_05 for CA03_90 (except its zones).
Using the CA = 0.5 settings for CA = 0.1 and 0.3 is my choice, since no dictionary with these names was found.

Mesh check, job 29974216 (OpenFOAM v2312):

| Variant | Cells, snap | Cells, layers | Archived |
|---|---|---|---|
| CA00_45 | 1,588,944 | 2,107,956 | 1,588,937 (snap), 1,874,698 (run) |
| CA03_90, zones of 90_05 | 7,286,464 | 7,904,457 | 2,064,464 (run) |
| CA03_90, zones of CA01_45 (job 29974919) | 1,627,188 | 2,226,577 | 2,064,464 (run) |

CA03_90 was too fine because of the zone (0.3 2) of 90_05; with the zones of CA01_45 it has 2.23 M cells, 8 % above the run (2.06 M)
and 14 % below the paper (2.6 M). CA00_45 is 12 % above its run (2.11 M against 1.87 M). The layer stage adds more cells in v2312 than in the v2012 runs (to be confirmed).
checkMesh fails on skewness (max 10.3 to 11.0 for CA00_45; CA03_90 7.6 after snap, 10.3 with layers, 304 faces). Max non-orthogonality 88.6.
The archived meshes were checked in the same way (jobs/checkmesh_archived.sh, job 29976213, v2312, on copies in runs/archived_mesh_*):

| Mesh | Cells | Max skewness (faces > 4) | Max non-orthogonality | Max aspect ratio |
|---|---|---|---|---|
| archived 45_00_proper (run) | 1,874,698 | 11.2 (8) | 75.5 | 81 |
| rebuilt CA00_45, layers | 2,107,956 | 11.0 (10) | 89.2 | - |
| archived 90_03 (run) | 2,064,464 | 21.9 (989) | 79.8 | 146 |
| rebuilt CA03_90, layers | 2,226,577 | 10.3 (304) | 88.6 | - |

The runs of the paper also fail the skewness test, thus a skewness of 10 to 11 is acceptable for this case study.
The rebuilt meshes have a higher maximum non-orthogonality (88 to 89 against 76 to 80). To check: the layer controls
(featureAngle, maxNonOrtho in meshQualityControls) of v2312 against the v2012 runs.
The snappyHexMeshDict inside the archived runs is not the one that made their mesh (it has no building).

## OpenFOAM set-up (from run 90_03)

pimpleFoam, WALE, LUST for convection, backward in time, 12 s, maxCo 1, maxDeltaT 4e-5 s.
Inlet timeVaryingMappedFixedValue, outlet inletOutlet with p = 0, symmetry on sides and top, noSlip on ground and buildings.
The runs used OpenFOAM v2012; the mesh check uses v2312.

## Inflow (DT v1.0 of the paper runs)

The inflow of both paper runs is the archive /project/6076309/potsis/Migrate/2025/LESDT_Suburban_400/constant/boundaryData/inlet
(model scale, 44 points: 22 heights at y = 0.15 and 1.65 m, file inlet/points; t = 0 to 12 s, step-wise at 5000 Hz, 0.0002 s).
The file boundaryData/points next to it is full scale (y = -840 m) and belongs to the later FS runs; OpenFOAM reads inlet/points.

Verification (inflow/check_inflow_match.py, cycle 22): the inlet face values that 45_00_proper and 90_03 wrote at t = 12 s were
compared with the archive at t = 11.9998 s, interpolated linearly on the inlet plane. Inside the hull of the 44 points (6,764 of 8,550 faces):
median |dU| 0.0004 m/s, 94 % of faces within 0.01 m/s (the archive has 4 decimals), mean |dU| 0.10, 0.06, 0.08 m/s (u, v, w).
The same comparison with the archive at a wrong time (t = 10.63 s) gives 3.0, 4.1, 2.0 m/s. The remaining 6 % are faces where my
triangulation differs from the one of OpenFOAM. Thus this archive is the inflow of both runs.

The archive is incomplete: the 995 time folders from 0.00059999 to 0.09999999 s are empty (one holds a 0-byte rsync temporary file).
The other 26,482 U files (0 to 0.0004 s and 0.1 to 12 s) are complete (1,046 to 1,108 bytes, 44 vectors each).
jobs/pack_inflow.sh packs these 26,482 files and inlet/points into one tar, inflow/LESDT_Suburban_400_inlet_DTv1.tar (with its md5),
since the bench has room for one file but not for 26,000 (scratch file quota). The run job extracts it on each node into $SLURM_TMPDIR
and links constant/boundaryData to it. In a rerun the first 0.1 s of inflow is a linear ramp between t = 0.0004 and 0.1 s.
This only changes the start-up transient, which is excluded from the statistics.

What is lost: the DT v1.0 input file of these model-scale runs. inflow/Data_example is the input of the later full-scale runs (FS0 to FS2,
inlet frequency 6.25 Hz, time_end 9600 s), not of these runs. Thus the inflow can be reused exactly but not regenerated from parameters.
The empty-domain iterations that tuned it are archived as postProcessing0, 1, 2a, 2b, 2c (Nov 26 to Dec 2 2024, probes110 and probesIncident);
the building runs started on Dec 11 2024.
inflow/DTv1.cpp is the DT v1.0 code.

## Build test (cycle 24)

Inflow tar: job 29987841 packed 26,483 entries (26,482 U files + points), 54 MB, md5 21423b8293fc87e0614826265df08eaf;
every file compared with the source after packing, 0 differences.

`./build_case.sh CA00_45 runs/build_test_archived` (3 s on the login node), compared with postProcessing45_00_proper:
- constant/polyMesh: identical (the archive also has polyMesh/sets, removed in the build: not read by the solver).
- 0/U, 0/p, 0/nut: identical except blank lines and trailing spaces.
- system/blockMeshDict, decomposeParDict, fvSchemes, fvSolution, meshQualityDict: identical.
- system/probesTPU: identical to his probesTPU_45_00 (240 taps), except white space.
- system/controlDict: the template is the controlDict of 90_03. Against 45_00_proper it differs in two places:
  the probes include (probesTPU in place of probesTPU_45_00, same taps) and the fieldAverage of U, active from 6 to 12 s
  every 10 steps in 90_03 and the template, commented out in 45_00_proper. It writes mean fields only and does not change the solution.
No flow run was made (no reruns for now, supervisor 2026-12-22 00:22 UTC).

Cost of a rerun at 192 cores (from the archived logs at 320 cores, linear scaling, + 20 %): 90_03 about 136 h (one 7-day job);
45_00_proper about 280 h (two 7-day jobs; the run job restarts from latestTime when resubmitted).

## Probes

Pressure taps on the target: system/probesTPU, 240 taps (CA00_45) and 256 taps (CA01_45, CA03_90), written every time step.
Incident-flow probes are not yet included.

## Cost of the archived runs (320 cores)

45_00_proper: 507,055 s in its last log (about 141 h, 45,000 core-hours). 90_03: 245,094 s (68 h, 21,800 core-hours).
The paper quotes about 72 h.

## Validation in the paper

Peak Cp PRMSE below 6 % in all cases. The TPU reference series and the plotting script are still needed.
