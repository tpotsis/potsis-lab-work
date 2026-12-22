# Notes: Meccanica 2024 and Wind & Structures 2025 (cycle 4, 2026-12-21)

PDFs: literature/pdf/Potsis2024_Meccanica_DT_environmental.pdf, Potsis2025_WAS_NBCC_CWE.pdf (supervisor's thread attachments).

## Potsis, Ricci, Stathopoulos (2024) Meccanica, doi:10.1007/s11012-024-01810-5
"On the reliability of the dynamic terrain method to generate ABL winds for environmental applications"

- Scope: LES-DT on two AIJ benchmarks. Case study I = AIJ Case H, isolated 1:1:2 high-rise, 0.1x0.1x0.2 m (1:1000, 100x100x200 m full scale). Case study II = AIJ Case D, high-rise H = 125 m in 82 low-rise blocks h = H/10, pedestrian level z = H/50 (2.5 m FS).
- Domain I: building 6H from inlet, 4H to outlet (4H vs 10H outlet tested: insignificant differences), height 2.5H, blockage 2.2 %. Symmetry sides/top, no-slip ground and building, zero-gauge p outlet.
- Grids (empty domain, LES_IQ of Celik 2005): #1 0.38 M (H/12), #2 0.92 M (H/16), #3 1.28 M non-uniform 150x90x95, ground inflation 1.08, H/delta 12 at top to 26 at ground, #4 2.39 M (H/22), #5 6.07 M (H/30). Grid #3 chosen: LES_IQ > 80 % except ~77 % near outlet. LES_IQ unreliable near inlet and ground for DT (large relative values).
- Grid #3B: non-conformal refinement H/40 (r 0.5H), H/80 (r 0.2H), H/160 (r 0.05H), 2.50 M cells. Case II: snappyHexMesh on Grid #3, 1.2 M + 4.2 M = 5.4 M cells.
- Numerics: OpenFOAM v2012, PISO, max Co 0.4, y+ < 5, GAMG p, smoothSolver U, backward / Gauss linear / linear corrected, WALE. 14 s sampled (> 1 h full scale). Beluga.
- Inflow: DT steps 1 to 3 (step 4 pressures not needed). Inlet frequency 70 fc at H. Suburban alpha = 0.2. Spectrum at x = 6H, z = H vs Concordia WT and von Karman; nc = fc H / U = 1.77 (Appendix A iterative estimate after Sagaut/Pope, Eq. 9: fc = (pi/delta^2) sum S_ii(fc)). Overestimation at 0.2 < n < 0.6, as in Buildings 2022. Largest profile mismatch near z/H = 0.1.
- Validation metrics: hit rate q (D = 0.25, W = 0.05) and FAC2, thresholds q > 0.66, FAC2 > 0.5 (Okaze 2021). Case H: 207 points vertical plane, 180 per horizontal plane (z = 0.5H, 0.25H, 0.0625H). Total q / FAC2: U 0.82/0.94; V 0.87/0.90; W 0.82/0.82; u'2 0.91/0.98; v'2 0.98/0.86; w'2 0.98/0.98; k 0.97/0.98. Worst: W at pedestrian level 0.70/0.74.
- Case D: no stated experimental uncertainty; estimated from Thermistor vs Fiber probe: q/FAC2 = 0.51/0.81 with W = 0.05, 0.75/0.81 with W = 0.15, so W = 0.15 used for means. q/FAC2: |U| 0.75/0.84, U 0.78/0.75, V 0.84/0.84, W 0.93/0.93, u'2 0.93/0.81, v'2 0.90/0.90, w'2 1.00/1.00, k 0.97/0.90. Max local error 40 % at probe 47 near a low-rise block. Canyon 1 (probes 1 to 77, along wind), canyon 2 (64 to 55, across, behind tower).
- "Data will be available upon request." Code "will soon be publicly available".

For the book / benchmarks:
- AIJ Case H and Case D have open reference data (AIJ CFD guide site) and are the natural environmental benchmarks (Ch on PLW / validation). Metric set q/FAC2 + LES_IQ fits a benchmark write-up.
- The empty-domain grid study (5 grids, LES_IQ) is a ready template for the "empty domain" benchmark.
- No AIJ case folders found in /scratch/potsis or /project at depth 3 (Beluga runs, 2023): need to ask the supervisor where they are.
- Inconsistency in text: Sect. 4.2.3 says "Eqs. (1) and (2)" for D and W, should be Eqs. (3) and (4); "used for the results in Table 1" should be Table 2. Not important for the book except if the text is reused.

## Potsis & Stathopoulos (2025) Wind and Structures 41(4) 305-319, doi:10.12989/was.2025.41.4.305
"Design wind loads on buildings in Canada: emphasis on computational wind engineering progress"

- NBCC 2020 Part 4.1.7: p = Iw q Ce Ct Cg Cp; static, dynamic, WT procedures. Missing: CpCg for irregular (U, L) buildings.
- WT inter-facility scatter (the "threshold of accuracy" the book needs):
  - Asmerom 2014 NIST vs TPU roof peaks: 71 % taps within 15 %, 95 % within 25 % (37 taps).
  - Shelley 2023 TPU vs Western: local peaks up to 40 %.
  - Chavez 2022 73x73x7 m roof, Concordia vs Western vs field: area-averaged up to ~50 %; field vs NBCC 5 to 40 %; field vs WT 10 to 40 %.
  - 40x40x80 m high-rise (1:1:2), TPU vs Concordia open exposure, Gumbel 78 %: wall forces differ 1 to 15 % mostly, up to 43 % (side wall W3, 40 deg). 72 taps: PRMSE mean 3.1 % / 6.45 % (0 / 45 deg), std < 10 % (10.28 % at 0 deg), peak ~5 % (4.52 %) / 11 %.
  - 16x24x8 m roof, Concordia vs NIST, 192 taps, 20 % / 40 % bands.
  - Summary thresholds: area-averaged 8 to 15 % (high-rise), 25 to 45 % (low-rise); local absolute 10 to 45 %; linear regression (PRMSE) ~10 % both. Thresholds better expressed with regression metrics than absolute differences.
- CWE codes: Eurocode Annex K (Bruno 2023) workflow, scale-resolving = high reliability for preliminary, medium for detailed ULS; AIJ (2019) two-step V&V (isolated + urban), 20 % accuracy on mean and peak; NIST report Scott 2023.
- LES-DT, 4 steps (Fig. 7 workflow). Case I: 16x24x8 m, 192 taps on all walls and roof. NIST vs TPU R2 0.907, PRMSE 7.9 % (0 deg); LES-DT vs TPU R2 0.92, PRMSE 6.25 %. PoA NIST/TPU at 15 / 25 % tolerance: 40 % / 70 % over 192 taps. Oblique: NIST vs TPU R2 0.73, PRMSE 9.16 %; LES-DT within.
- Case II: 40x40x80 m, suburban TPU, 2.5 M cells, 200 taps, 0 deg: PRMSE mean 2.83 % (threshold 3.1), std 8.39 % (10.28), peak 6.18 % (threshold 4.52, explained by 200 vs 72 taps and incident flow). PDFs at z/H = 0.75 on four faces (taps 45, 49, 51, 57); leeward skewness over-predicted.
- Cost: empty domain 1.2 M cells, 4 to 6 h per iteration; with building < 4 M cells, 3 to 4 days; several directions in about a week.
- Future: mesh generation, code verification, inflow documentation, post-processing, urban environments; WT reports should include velocity and pressure time series; ANN/ML.

For the book / benchmarks:
- WAS Case II is the same geometry family as TPU112 (1:1:2). The TPU112A runs (13.8 M cells, R2 mean 0.967, rms 0.829, peak 0.944) are a newer, finer version: benchmark 03 can quote the WAS thresholds (PRMSE mean 3.1 %, std 10.3 %, peak 4.5 % for TPU vs Concordia) as the pass criteria.
- Low-rise 16x24x8 m (thesis + JWEIA 2024 + WAS Case I) gives a second low-rise benchmark with NIST/TPU/Concordia data and inter-facility thresholds already computed.
- The "threshold of accuracy" table (Sect. 3.3) is a good candidate for a book table in the validation chapter.
