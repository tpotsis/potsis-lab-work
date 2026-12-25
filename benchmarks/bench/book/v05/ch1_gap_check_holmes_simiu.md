## What
I checked Chapter 1 of v0.5 (CWE_v0.5_full_book.docx, Sections 1 to 1.4, Figures 1.1 to 1.15) against Holmes (2015), Wind Loading of Structures, 3rd ed. (the PDF you attached, 2014 version date) and Simiu and Yeo (2019), Wind Effects on Structures, 4th ed. Only these two books were used. No runs.

## How
Text layers of both PDFs (literature/txt/holmes2017.txt, simiu_yeo2019.txt). I went through the contents of each book chapter by chapter, kept every topic that belongs to the scope of Chapter 1 (wind, ABL, bluff body aerodynamics, wind tunnels, storm types), and read the sections behind each candidate gap. I also checked the source of every [new: Holmes / Simiu-Yeo] tag of v0.5, since those were written from memory.

## Why
You asked to check, with Simiu and Holmes only, whether Chapter 1 misses anything.

## Findings

**A. Missing, and central to the thread of the book (propose to add)**

1. Effect of free-stream turbulence on bluff body flow. Turbulence increases entrainment into the shear layers, reduces their radius of curvature and shortens or produces reattachment, so mean and rms Cp change (Holmes 4.4.3, Fig. 4.11; Simiu and Yeo 5.4.2). Simiu and Yeo add that small-scale turbulence controls reattachment, not the integral scale. This is the physical reason why the inflow of Chapter 3 matters. Possible figure: shear layer in smooth and turbulent flow, redrawn after Holmes Fig. 4.11.
2. Quasi-steady assumption (Holmes 4.6.2, Eqs. 4.13 to 4.16). Pressure follows the upstream gust, Cp' = 2 Cp u'/U; it is the basis of most codes and it fails in separated regions where body-induced fluctuations dominate. It explains Figure 1.9 (corner tap vs windward tap).
3. Wind tunnels underestimate roof corner peaks. At Texas Tech, quartering-wind corner peaks were much larger than on 1:100 models (Holmes 8.2.2; Simiu and Yeo 5.4.4, Figs. 5.24 to 5.25, also Commerce Court, Toronto). The low-frequency eddies do not fit in a tunnel at 1:50 to 1:100 (Simiu and Yeo 5.4.2, partial turbulence simulation). This supports the spectral argument of LES-DT.
4. Aylesbury Comparative Experiment: 17 wind tunnels tested identical 1:100 models and found significant differences in Cp, mainly from reference pressures and the modelling of upwind hedges (Holmes 8.2.2; Sill et al. 1989, 1992). It is the first inter-facility comparison and belongs in "UQ of wind tunnels", before Potsis and Stathopoulos (2025).
5. Statement of Holmes 7.8 on CFD: common CFD predicts mean pressures with reasonable accuracy but not fluctuating and peak pressures. One sentence in the introduction gives the problem the book answers.
6. Stratification. The book assumes a neutral ABL in strong winds, but Chapter 1 never says so. Simiu and Yeo (1.1.3, 2.3.3) show that the height of a neutral ABL depends on the stratification of the free flow above it (N/|f|), with "truly neutral" and "conventionally neutral" ABLs. The v0.5 sentence "the ABL height depends on the wind speed, the latitude and the roughness" should add this.

**B. Missing, one sentence each (propose to add)**

7. Velocity fluctuations are close to Gaussian (Holmes 3.3.2), pressures in separated flow are not: the contrast makes Figure 1.9.
8. Return period is not a recurrence: lifetime risk r = 1 - (1 - 1/R)^L (Holmes 2.2.2, 2.6.3); a 50-year speed has a 64 % chance to be exceeded in 50 years. Peaks-over-threshold and directionality exist besides annual maxima (Holmes 2.4, 2.2.7; Simiu and Yeo 3.3.5, 13.5).
9. Topographic speed-up and change of terrain (Holmes 3.4, 3.5; Simiu and Yeo 2.5.1, 2.5.2): now only named as "deviations".
10. Uncertainty framework of Simiu and Yeo Ch. 7: wind speed, exposure, Cp and directionality uncertainties; Cp errors come from Reynolds number violation (factor 100 to 1000), the ABL simulation, measurement, peak estimation, record length and blockage (7.3.3). This fills the sentence "sources of uncertainty in wind tunnel measurements".
11. Equivalent time averaging (Holmes 7.5.3): area-averaged peaks from a moving average of point pressures, tau = 1.0 L/U (Holmes 1997; Lawson 1976 gave 4.5 L/U). It links the area sentence to the averaging time sentence.
12. Spectral models: Simiu and Yeo 2.4.3 give Kaimal and von Karman; Figure 1.4 shows von Karman only. Add the Kaimal curve, or one sentence.
13. Pedestrian wind comfort (Simiu and Yeo Ch. 15). Chapter 1 frames only structural loads, but the book also treats environmental applications (Chapter 4). One sentence in the introduction.
14. Climate change effects on storms (Holmes 1.8): one sentence.

**C. In the books, outside the scope of Chapter 1 (no change)**
Debris and loss models (Holmes 1.5 to 1.7), fatigue, galloping, flutter and lock-in (Holmes Ch. 5; Simiu and Yeo Part III), internal pressure dynamics (Holmes Ch. 6), high-frequency balance and aeroelastic models (Holmes 7.6; Simiu and Yeo 5.6), DAD/ESWL design procedures (Simiu and Yeo Part II). The existing one-sentence pointers are enough.

**D. Corrections to v0.5 tags**
- Silsoe 6 m cube (Richards et al. 2001) is NOT in Holmes. Holmes 8.2.2 names Aylesbury, Texas Tech and the Silsoe Structures Building (24 m portal frame, Robertson 1992). The 6 m cube is in Simiu and Yeo Ch. 4 (Richards and Hoxey 2008, 2012). Change the tag and the reference.
- Non-Gaussian pressures: Holmes 8.3.4 and 9.4.3, not Ch. 4.
- Jensen number: Holmes 4.4.5, not Ch. 7.
- Tropical cyclones: Simiu and Yeo 1.3.1 and 2.5.3, not Ch. 3.
- Open databases: Simiu and Yeo 8.2 (DAD); Holmes 8.10 and 9.5.5.
- The other tags (insured losses, about 70 % from wind storms, Holmes 1.4; Durst 1960 in Holmes 3.3.3; coherence Holmes 3.3.6 and Simiu and Yeo 2.4.4; Gumbel Holmes 2.3; area averaging; dynamic response Ch. 5; internal pressures Ch. 6; spires Holmes 7.3) are correct.
- Holmes is the 3rd edition with 2015 copyright: "Holmes (2015)" in v0.5 is right.

## Next
If you agree, I add items 1 to 14 and the corrections to Chapter 1 as v0.6 (narrative sentences, [new] tags, two proposed figures: turbulence effect on shear layers after Holmes Fig. 4.11, and Texas Tech full scale vs wind tunnel corner peaks after Simiu and Yeo Fig. 5.24). Tell me which items to drop. No cores needed.
