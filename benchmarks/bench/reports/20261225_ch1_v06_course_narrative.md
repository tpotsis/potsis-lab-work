## What
Chapter 1 rebuilt as v0.6. It follows the BLDG 6071 slides of Prof. Stathopoulos (Lectures 1 to 5) and your thesis, not Holmes or Simiu-Yeo. File: CWE_v0.6_full_book.docx (attached, and in /scratch/potsis/potsis-lab/benchmarks/shared/book/). Chapter 2 is the same as in v0.5. Fig. 1.12 (Jensen house) comes from slide 21 of Lectures 4-5. No runs.

## How
- I read both decks (59 and 66 slides) and kept their order: wind and its origin, mean wind profiles, wind structure, climatology, aerodynamics, time-dependent loads, full scale against wind tunnel. Internal pressures are one sentence.
- Your thesis gives the opening and the close: Cermak's definition, the Davenport chain, environmental vs structural needs (Ch. 2), inter-facility scatter as the threshold of accuracy, the EVA convention, and the six computational targets (Ch. 3).
- Each bullet has a blue tag with its origin: [course L1] to [course L4-5], [thesis Ch. n], [draft] for your v0.4 sentences, and [Holmes]/[Simiu-Yeo] for the 8 points from the last check that fit the course line. The 8 are: turbulence effect on separation, quasi-steady assumption, TTU corner peaks, Aylesbury, Holmes' CFD statement, neutral ABL, roughness changes, open databases. Wrong tags from v0.5 are corrected.
- Same format as v0.5: narrative sentences, "Proposed Figure 1.x", one sentence on why, then Source. References are at the end of the chapter (43).

## Why
You asked for a Chapter 1 that follows the course and your thesis more than the textbooks, with a more complete narrative.

## Findings
New structure (9 sections, 20 figures, 2 tables):

- 1.0 Opening: definition, the two families of problems, then the Davenport chain as Fig. 1.1 (moved from 1.11). The chain gives the reader the order of the chapter.
- 1.1 Origin and types of wind: circulation, tropical and extratropical cyclones, local winds (Fig. 1.2).
- 1.2 Mean wind: gradient height, power and log laws, topography. New Table 1.1 gives the course terrain categories (z_G 250 to 500 m, z0 0.001 to 3 m, alpha 0.11 to 0.36). Fig. 1.3 follows.
- 1.3 Wind structure: mechanical turbulence, stationarity, the spectral gap, the gust spectrum, and the high-frequency target from the thesis (n > 0.1). Figs. 1.4, 1.5 (new, Van der Hoven 1957) and 1.6.
- 1.4 Climate: averaging time (60 to 85 knots in one storm), Weibull, Gumbel, lifetime risk (64 % over 50 years), and the EVA of peak Cp. Figs. 1.7 (new, Durst 1960) and 1.8.
- 1.5 Aerodynamics: Bernoulli, Cp, Reynolds number effects (Fig. 1.10, new, Scruton and Rogers 1971), Baines (1963) uniform vs boundary layer flow (Fig. 1.11, new) and Jensen (Fig. 1.12). Baines then Jensen show that the incident flow sets the loads. That is the thread of the book.
- 1.6 Time-dependent loads: the three sources of unsteadiness, Strouhal number, peak factor and the Montreal full-scale g of 4.0 to 4.5 (up to 6.6), admittance and quasi-steady theory, and Davenport's spectral procedure (Fig. 1.16, new). Aerodynamic damping and internal pressures are one sentence each, with scope stated.
- 1.7 Experiments: WERFL, Tieleman (1992) TTU vs wind tunnel (Fig. 1.17, new), Commerce Court, Concordia BLWT, similitude, ASCE 49-21.
- 1.8 From wind tunnels to CWE: Aylesbury, then Chavez 2022 and Shelley 2023 scatter (thesis Ch. 3), PRMSE/PoA, RANS limits, NBCC. The six thesis targets map onto Chapters 2 to 6.
- 1.9 Synoptic vs non-synoptic winds as the scope of the book (Fig. 1.20).

Fig. 1.12, found on slide 21. The h/z0 = 170 case matches full scale: roof 0.30 to 1.07 against 0.28 to 1.14. The slide cites Jensen (1965), so the source is now Jensen and Franck (1965). The numbers can be read, so it can be redrawn in the book style.

![Fig 1.12, Jensen house, full scale vs wind tunnel at h/z0 = infinity, 4400, 170, 13](fig1_12_jensen1965_house_course_slide.png)

- For the 5 new figures (1.5, 1.7, 1.10, 1.11, 1.17), the docx shows the course slide only as a placeholder. None is drawn yet.
- Dropped: the v0.5 coherence figure (not in the course) and the Silsoe cube sentence.
- To check before v1: Tieleman (1992) page numbers; full references for Chavez 2022 and Shelley 2023; the source of Table 1.1 and of the Montreal peak factors (Prof. Stathopoulos would know).

## Next
Your comments on the new order and on which proposed figures to keep. Then I redraw the figures you choose (1.12 first) in the book style. No cores needed.
