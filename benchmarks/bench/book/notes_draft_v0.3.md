# Notes on CWE_v0.3.docx (book draft) and CWE_figures_package

Read 2026-12-21, cycle 3. Source copies: book/draft/CWE_v0.3.docx (+ CWE_v0.3.md via pandoc), book/figpkg/{figure_scripts,figures,figure_descriptions.txt}.

## Structure (working title in figure_descriptions: "Computational Wind Engineering: From Research to Practice")

| Ch | Title | Target pages | State |
|---|---|---|---|
| Preface | scope, teaching motivation | 3 | 2 sentences |
| 1 | Introduction: ABL, bluff-body aerodynamics, Davenport chain, field + WT (ASCE 49-21), synoptic vs non-synoptic | 20 | bullet outline, Figs 1 to 12 |
| 2 | Foundations of CWE: NS, FVM, SIMPLE/PISO/PIMPLE, RANS/LES/SGS/DES, schemes, CFL, BCs (Richards-Hoxey, LES inflow review), OpenFOAM case, empty-domain benchmark | 50 | bullet outline, Figs 13 to 26 |
| 3 | Turbulence inflow generation = Dynamic Terrain in 3 steps: 3.1 velocity time series, 3.2 time-space discretization, 3.3 mean/TI calibration; exercises on empty domain | 30 | headings only, no figures |
| 4 | Environmental CWE: PLW (AIJ Case D; Montreal downtown 900 x 900 m, Concordia WT), dispersion (Tominaga & Stathopoulos 2010 cube; Montreal), urban wind energy (review), wind-driven rain (empty) | 60 | one paragraph per section |
| 5 | Structural CWE: 5.1 pressure extraction + peaks (Cook-Mayne, Lieblein BLUE); 5.2 isolated low-rise (TPU/NIST/CWT) and high-rise; 5.3 idealized low-rise urban; 5.4 realistic urban high-rise (ongoing Concordia WT campaign) | 60 | one paragraph per section |
| 6 | Codes and standards: status, V&V (hit rate, FAC2, FB), consultancy, ASCE pre-standard, future | 40 | one paragraph per section |

Total target about 263 pages.

## Map to the supervisor's own work (thesis notes in literature/notes_thesis.md)

- Ch2 opening (CWE since 1992 Tokyo): Potsis, Tominaga, Stathopoulos (2023) JWEIA review = thesis Ch2.
- Ch2.4 / Fig 23 inflow classification: thesis Ch2-3 review, Potsis & Stathopoulos (2024, 2025).
- Ch3 three steps: thesis Ch3 (LES-DT steps 1 to 3), Ch5 (four aspects of inflow), Meccanica 2024, JWEIA 2026 (to read). LES-DTv2 code and it8 runs supply real figures.
- Ch5.1 extraction and peaks: thesis Ch3 step 4 (transition filtering), EVA convention (10 segments, Gumbel, BLUE, 78 %).
- Ch5.2.1 low-rise: thesis Ch4 (8x16x24 m vs NIST/CWT/TPU) = JWEIA 2024.
- Ch5.3.1 idealized urban low-rise: thesis Ch6 (12x16x24 m isolated + canyon vs TPU).
- Ch5.2.2 high-rise: TPU112A runs (1:1:2); Ringo's (Loads) work.
- Ch4.1.2 / 4.2.2 / 5.4 Montreal: zenodo_montreal_les_wt, Montreal_0_D23_DTv2_it8.
- Ch4.2.1 dispersion: Tominaga & Stathopoulos (2010), not the supervisor's own paper; no run found yet.
- Ch4.1.1 AIJ Case D: no run found yet.

## Figure package

- 26 scripts + PNGs (300 dpi), matplotlib only. figure_descriptions.txt refers to CWE_v0.1_figures_v3.docx (older name).
- The notes state all 26 are schematic placeholders. Data figures are synthetic: e.g. fig26 empty domain uses made-up degradation factors (0.03, 0.08, 0.15) on a log law, not a run. Same likely for fig09 (full scale), fig16, fig17, fig21.
- Only Figs 1 and 2 are embedded in v0.3; the others are captions with "Source" lines (several cite copyrighted textbook figures: Holmes, Stull, Pope, ASCE 49-21 Figs 5.1 to 5.3). Permission or redraw needed.
- Fig 26 can be replaced by real LES-DT empty-domain results (it8, LES-DTv2_compareA/it8_profiles_spectra.png). Note the draft caption is RANS-style (U, k, epsilon); Ch3 exercises need an LES version.

## Inconsistencies spotted (to report, not to fix now)

1. Ch6 intro and 6.2 say case studies are in "Chapters 3 and 4"; they are in Chapters 4 and 5.
2. 5.4.1 says guidelines "discussed in Chapter 5"; should be Chapter 6.
3. Ch4 intro says it applies "CFD foundations from Chapter 2" but 4.1.1 uses LES-DT (Chapter 3).
4. Ch1 Fig 3 caption says Exposures C, B, A; script and descriptions use B, C, D (ASCE 7 has B, C, D).
5. "Davenport's chain" stray line after Fig 8; stray "Material from Wind Course (?)", "Material form Modelling Turbulent Flows"; typos "et up", "de discussed".
6. Ch2 "in order to" appears (style rule says avoid).
7. Ch4 exercises: "a few hours for RANS and some days for LES" on a workstation; our LES empty domain took 46 h on 192 cores.
