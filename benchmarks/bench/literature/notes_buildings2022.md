# Potsis & Stathopoulos (2022), Buildings 12, 788, doi:10.3390/buildings12060788

"A Novel Computational Approach for an Improved Expression of the Spectral Content in the Lower ABL". Open access (CC BY). Read 2026-12-21, cycle 3. Text: literature/txt/Potsis2022_Buildings_spectral.txt.

## Content

- Origin paper of the Dynamic Terrain (DT) name and of the inlet-frequency idea (later thesis Ch3 step 2).
- CWT experiment (12 m long, 1.8 m wide, 14 m/s, scale 1:400): 9.6 m roughness carpet then smooth floor; probes at PO, A, B, C (model location), EP; 19 heights up to 0.45 m (180 m full scale); 32.7 s at 1000 Hz.
- Table 1: alpha / z0 decay PO 0.24/0.51 m, A 0.21/0.24, B 0.18/0.10, C 0.14/0.04, EP 0.12/0.0034. Inner boundary layer agrees better with Wood (1982) than Deaves (1981).
- Turbulence decay T.D. = (I_PO - I_i)/I_PO: at C, 40 % near ground to 20 % at 80 m. Decay concentrated in the first 40 m: the low-rise problem. At C mean profile is open (alpha 0.14) but TI is rougher: "generic (decaying)" profile.
- LES: OpenFOAM, PIMPLE, WALE (Cw 0.325), second-order schemes, symmetry sides/top, domain sized for 16x24x8 m building at C. Polyhedral grids 2.6 / 3.7 / 5.5 M; Grid 1 (2.6 M) kept, mean error < 4 % at C. CFLmax 0.2.
- Leg 1: SDFM (Kim et al. 2013, Lamberti et al. 2018 input) vs direct method (WT series at PO, 1000 Hz, 6.6 s, uniform across-wind). Both over-predict TI decay; direct better above 30 m. SDFM spectrum valid only to 70 Hz at 80 m, 15 Hz at 36 m, 10 Hz at 8 m at C.
- Leg 2: DT = same WT series, inlet frequency changed: DT10, DT100 (subsampled), DT5000 (all five segments compressed to 6.6 s, dt 0.0002 s). Higher inlet frequency gives more high-frequency energy at C on the same mesh. DT5000 matches WT spectrum at C at 8, 36, 80 m; TI decay still not matched (fixed later by step 3 calibration).
- Key claim: inlet conditions are a more sensitive parameter for the spectrum than mesh size, numerical schemes and SGS model; contradicts Melaku & Bitsuamlak (2021) and Thomas & Williams (1999) who attribute the high-frequency loss to SGS/numerical dissipation.
- Spectra: Welch, 10 segments; von Karman Su with 70.8 constant; normalised f.S/sigma^2 vs f/Uref (Uref at 80 m).

## Use for the book

- Ch3.1 and 3.2: this is the cleanest pedagogical story for why DT exists (synthetic vs direct vs DT, one mesh, one experiment). Figures 6 to 14 of the paper are candidates for Ch3 (CC BY, reuse with citation).
- Ch1.3.2: CWT description (Stathopoulos 1984), roughness carpet, scale 1:400.
- Ch1.1: inner boundary layer (Deaves vs Wood) and the "generic profile" notion; turbulence decay definition (Eq. 3).
- Ch2.4 / Fig 23: classification recycling vs synthetic (SEM, RFG, digital filter) and DT as neither; text of Section 1 maps directly.

## Voice notes (for writing in his style)

- Opens with field history and a citation of Stathopoulos (1997) "infancy".
- Frequent "It is important to mention that", "thus,", "In this respect", "As can be seen", "Finally,".
- Numbered gaps ("two main hindrances"), then experiment, then method legs.
- Conclusions as prose paragraphs here (numbered conclusions come later, in the thesis).
