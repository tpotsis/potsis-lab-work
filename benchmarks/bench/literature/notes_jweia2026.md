# Potsis & Stathopoulos (2026) JWEIA 268, 106295, doi:10.1016/j.jweia.2025.106295

"Wind flow and wind loading by using the Dynamic Terrain approach". Received 25 Aug 2025, online 27 Nov 2025.
PDF: literature/pdf/Potsis_Stathopoulos_2026_JWEIA_106295.pdf ; text: literature/txt/Potsis_Stathopoulos_2026_JWEIA.txt

## Content
- Sect. 2: the four LES-DT steps put against synthetic and precursor methods. Inflow generation about 20 min for LES-DT vs 2-3 h for synthetic (up to 6x faster, author's experience).
- Sect. 3: TPU non-isolated low-rise database; area density CA = b d / (B D). Cases used: CA = 0 (isolated), 0.1, 0.3; 0 and 45 deg.
- Sect. 4.1 empty domain: 2 x 1.8 x 0.5 m, 150 x 90 x 95 cells, vertical grading 1.08, 1.28 M cells (same as Meccanica Grid #3). BCs: timeVaryingMappedFixedValue inlet, symmetry sides/top, noSlip ground and building, zeroGradient outlet. Targets: ASCE 49-21 exposure B and Concordia WT (CWT closer to exposure A). xLu at zref: 82 m ASCE B, 94 m CWT, 66 m LES-DT. Iz is null in first cell. Cost: empty domain about 8 h, building domains about 72 h (Alliance CPUs).
- Sect. 4.2 isolated building 12 x 16 x 24 m (H x B x D), scale 1:400, Iu at roof about 22 %, U = 7.8 m/s, output 500 Hz to match TPU. Domain 40H upstream, 30H sides, 16H top, 26H downstream. Mesh 1.8 M (0 deg), 2.2 M (45 deg). Metrics: R2, PRMSE (RMSE / |Cp,max - Cp,min|), NAE. Peaks: 10 segments, Gumbel, BLUE, 78 %.
- 4.2.1 inflow frequency 10 fc vs 50 fc: Iu at roof 0.20 vs 0.25 (TPU 0.25); xLu 98 m vs 66 m; normalized cut-off frequency at roof 0.39, 50 fc keeps von Karman energy past cut-off.
- Peak Cp PRMSE: isolated 0 deg 5.41 % on 240 taps; about 5.5 % for another isolated set; CA cases 4.47 % and 3.06 %. All cases PRMSE below 6 %, most taps within 20 % absolute error, PDFs non-Gaussian and matched (conical vortex region too).
- Code and guidelines: https://github.com/tpotsis/DTv1.0

## For the book and the benchmarks
- This is the most complete validation set of LES-DT on low-rise: three configurations, two angles, one domain recipe. A natural benchmark: "TPU low-rise 12x16x24, CA = 0, 0.1, 0.3".
- The empty domain (1.28 M, 8 h) is the cheapest benchmark that can be rerun in one job.
- PRMSE < 6 % is a pass criterion consistent with WAS 2025 (about 10 % local inter-facility scatter).
- CORRECTION (cycle 7): TPUI_121624_400 is a NIST building, see benchmarks/READINESS.md.
- Where the runs are (old guess): Migrate/2024/TPUI_121624_400 (isolated 12x16x24, 1:400) and TPUNI_12o12_r01_400 (non-isolated) are likely candidates; to check.
