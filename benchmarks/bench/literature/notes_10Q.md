# Notes: Ten Questions Concerning CFD Inflow Methods (Potsis, Stathopoulos, Wang), draft

Read 2026-12-21, cycle 6. Source: /project/6076309/potsis/10Q/ (read only).

## Versions found (this matters)

| File | Date | State |
|---|---|---|
| Ten_Questions_CFD_Inflow.pdf | 2026-03-31 | proposal (step 1) |
| Reviewer1.pdf, R1.docx | 2026-09-28 / R1/R1.docx 2026-10-29 | two reviewers + the supervisor's replies |
| Ten_Questions_CFD_Inflow_SecondDraft.md (+pdf) | 2026-10-02 | full prose, 9,700 words, 83 refs, 10 figures in figures/ |
| R1/Response_v1.docx | 2026-10-02 | "How this draft responds" list (matches SecondDraft) |
| R1/Ten_Questions_CFD_Inflow_v1_s.docx | 2026-11-05 (latest) | 4,300 words; Q1 and Q2 rewritten in the supervisor's own voice; Q3 to Q10 headline answers + "Suggested additions" blocks |
| R1/Figures/Fig1..Fig7 (.py, .png, captions) | 2026-11-24 | new figure set, Fig1 uses Concordia WT urban PO data, Fig2/Fig4 use the Montreal geometry |

The SecondDraft and the latest v1_s disagree on structure:
- SecondDraft removes the AI question and adds Q5 on thermal effects and stability.
- The supervisor's replies to Reviewer 1 (R1.docx) and v1_s keep AI as Q5 ("role of AI"), keep neutral stratification only, restrict Q6 to wind-tunnel validation, and keep RANS to Q1 only.
So v1_s is the current line; the SecondDraft's "responses" list (AI removed, thermal Q5) is out of date against the supervisor's own replies. Worth one line to the supervisor.

## Content that matters for the book

- Q1 (v1_s): RANS steady inflow + consistent roughness BCs gives physically realistic profiles; LES needs unsteady inflow. Transition RANS to LES driven by HPC and transient (safety, resilience) studies.
- Q2 (v1_s): inflow = at the inlet plane; incident = at the building location in the empty domain (example: x = 2 m at reduced scale). Difference = turbulence decay, physical and numerical.
  - Physical: Buildings 2022 empty WT, Iu drops up to 15 % at 10 m (full scale) across the turntable; roughness-to-smooth transition; WT practice calibrates roughness blocks so the decayed flow matches the target at the turntable centre. LES resolves this physical decay.
  - Numerical: dissipative SGS models (no backscatter, Germano dynamic), scheme dissipation (Pope: LES is a numerical model), non-NS inflow fields producing pressure peaks (Patruno and de Miranda 2020; Potsis and Stathopoulos).
- Q3: three aspects = source of the time series, time-space discretization at the inlet, calibration of the incident flow. Same three steps as book Ch3 (3.1, 3.2, 3.3) and JWEIA 2026 Fig. 2. Families: precursor/recycling (Lund 1998), synthetic (Klein 2003 DFM, Jarrin 2006 SEM, Smirnov 2001 RFG, Patruno and Ricci 2018), hybrid/forcing; divergence-free (Kim, Castro, Xie 2013; Melaku and Bitsuamlak 2021); calibration by optimization (Lamberti 2018, 2020).
- Q6 validation hierarchy (v1_s suggestions): (1) U(z), (2) Iu or k, (3) Reynolds stresses, (4) Lu, Lv, Lw, (5) PSD at representative heights; spectra near the building natural frequency for structural work; metrics FAC2, FB, NMSE, R reported systematically. SecondDraft adds resolved TKE fraction about 80 % (Pope 2000).
- Q8: spectral content and length scales of the incident flow drive peak pressures (structural); LES now replacing RANS in environmental work, so inflow is equally important there. Dagnew and Bitsuamlak (2014) CAARC: RFG within about 5 % of WT base loads.
- Q10 priorities: (1) standardized validation of inflow and incident flow, "currently no unified benchmark exists for comparing inflow methods under identical conditions"; (2) UQ linking inflow uncertainty to errors in Cp, concentrations, ventilation; (3) higher-order statistics and spectra; (4) open benchmark databases with standardized test cases and reference experimental data.

## Map to the book (CWE_v0.3)

- Q1, Q2 -> Ch2 boundary conditions and the empty-domain benchmark (Fig 26 placeholder). The 15 % decay number and the physical/numerical split are ready-made text for Ch2.
- Q3 -> Ch3 structure (one-to-one).
- Q6 -> Ch2 empty-domain benchmark and Ch6 V&V (FAC2, FB, hit rate).
- Q8 -> bridge between Ch4 (environmental) and Ch5 (structural).
- Q10 (1) and (4) -> the benchmark library itself: the book can offer the standardized empty-domain and building cases that Q10 says are missing.

## For the benchmarks (on hold)

- Empty-domain benchmark should report the Q6 hierarchy (U, Iu, uw, Lux, PSD) at the inlet and at the building location, with FAC2/FB/NMSE against the WT target, plus the decay inlet -> incident in Iu. The it8 runs (LES-DT1/2) can give all of these.
