# Reading notes: Potsis (2024) PhD thesis

Source: Potsis, T. (2024). Computational modeling of wind flow and wind-induced loads on low buildings. PhD thesis, Concordia University. https://spectrum.library.concordia.ca/id/eprint/995007/ (pdf/Potsis2024_PhD_thesis.pdf, 214 p.)
Supervisor: T. Stathopoulos. Ch2 = Potsis, Tominaga, Stathopoulos (2023) JWEIA 234:105346. Ch4 = Potsis & Stathopoulos (2024) JWEIA 245:105630. Ch5 partly BBAA IX 2024 (Potsis & Stathopoulos 2024b).

## Ch1 Introduction
- ABL first 400 to 800 m. Cermak (1975) definition of wind engineering (he swaps "man" for "human"). Davenport (1969) wind loading chain: thesis covers the first two links (velocity to force), not response.
- Brighton Chain Pier 1836 as first documented wind disaster (Holmes 2003).
- NS equations, Bernoulli, Cp = (p - p_ref)/(0.5 rho U^2). LES filtering (Sagaut 2006), Boussinesq, eddy viscosity, WALE (Nicoud & Ducros 1999), chosen because it behaves better for BL flows (Potsis & Stathopoulos 2022).
- Motivation: mesh size dictates LES accuracy (Choi & Moin); high Re of ABL makes traditional LES too expensive. Thesis goal: balance efficiency, complexity, accuracy. Low buildings chosen because they sit in the highest turbulence near ground; flow more 3D than for high-rise.

## Ch2 State of the art (CWE review since CWE92 Tokyo, Murakami "father of CWE")
- Review chain: Murakami 1990/1997, Stathopoulos 1997, Tamura 1999/2008, Fernando 2010, Barlow 2014, Blocken 2014, Daniels & Xie 2022.
- Key split: environmental needs time-averaged values (RANS ok); structural needs instantaneous/peak values (LES). Authors argue the two fields should integrate.
- Turbulence models: RANS vs LES comparisons (Murakami 1990 on; Tominaga 2008a: steady RANS overpredicts recirculation, misses Karman shedding).
- ABL modelling: horizontal homogeneity (Richards & Hoxey 1993; Blocken 2007). Inflow for LES: recycling (Lund 1998), RFG (Kondo 1997) then Smirnov 2001, Castro & Paz 2013, Aboshosha 2015b (CDRFG), Yu 2018 (NSRFG), Patruno & Ricci 2018, Bervida 2020, Melaku & Bitsuamlak 2021; SEM (Jarrin 2006), div-free (Poletto 2013, Yan & Li 2015), multi-scale (Luo 2017); digital filter (Klein 2003, Kim 2013, Patruno & de Miranda 2020).
- V&V: Oberkampf; Harms 2011, Hertwig 2011 hierarchy; databases AIJ, CEDVAL, NIST 2003, TPU 2013, QNET-CFD. Tamura 2008 AIJ benchmark (1:1:0.5); Thordal 2020 CAARC digital wind tunnel. No generalized peak load procedure, so codes forbid CFD for wind loads.
- Low-rise: Stathopoulos & Zhou 1993/1995 (k-eps fails at roof edges, oblique). TTU, cube (Murakami 1992, Delaunay 1995). Recycling for 1:1:0.5 (Nozawa & Tamura 2002). Cube LES rms errors mostly < 20 %. rms prediction has not improved much in 20 years. Gough 2019 surroundings.
- High-rise: CAARC (Daniels 2013, Yan & Li 2015, Elshaer 2016), RFG family, errors up to ~40 % for rms at 2/3H as height grows.
- Directionality: Ono 2008, Ricci 2017/2018, Cao 2019, Papp 2021. Oblique needs finer mesh; few studies.
- Future: empirical rms models, ML (Lamberti & Gorle 2021), non-symmetric taps, inconsistent peak definitions, non-Gaussian, downbursts (THUNDERR), Re and Jensen number effects, empty domain first (Blocken 2007), TI at roof height (Tieleman 1997) and high-frequency spectral content (Potsis & Stathopoulos 2022) as key. Inlet optimisation can cut months to days.
- Closing: RANS to LES shift will come, but LES still too expensive for many-case practice; recall Cermak.

## Ch3 Engineering needs, computational targets, V&V
- Wind tunnel scatter: Chavez et al. 2022 (73x73x7 m, Concordia vs Western, field): 25 to 50 % differences on area-averaged peaks by zone. Shelley et al. 2023 TPU vs NIST edge peaks up to 60 %. CWT vs NIST 16x24x8 m roof peaks PRMSE ~10 %. NIST vs TPU whole envelope suburban, many taps > 40 % error.
- Metrics: PRMSE = RMSE / (Cp,max - Cp,min) (Eq 3.1); PoA(tolerance) = fraction of taps with abs error below tolerance (Eq 3.2); R2. PoA catches cases where PRMSE is misleading.
- EVA convention: 10 segments, Gumbel Type I, BLUE fit, 78 % non-exceedance (TPU). Duration target 10 min to 1 h full scale.
- Small-scale spectral content (Morrison/Morris & Kopp 2018: n > 0.1 is minimum) is the main computational target.
- V&V: Oberkampf 2002, ASME 2006, AIAA 1998; consensus points from Scott et al. 2023 (incident flow mean/TI/spectra; local mean/std/peak on whole envelope; UQ of experiments across facilities; UQ of numerics). NBCC 2020 quote forbidding CFD for specified wind loads. Eurocode (Bruno 2023) and AIJ 2019 efforts.
- Six targets: (1) accuracy threshold from inter-facility WT scatter, (2) efficiency, (3) minimum complexity + documentation, (4) reliability for design, (5) EVA + post-processing, (6) high-frequency eddies with correct energy.

## Ch4 LES-DT method (JWEIA 2024)
- Intro arc: Davenport-style opening, author march through inflow methods, numbered "from the authors' perspective" gap (simple procedure; synthetic too complex/sensitive; virtual WT too expensive for many directions), "To achieve the above goals the Dynamic Terrain (hereafter LES-DT) method has been developed".
- Concept: CWT instantaneous velocity profiles at 1000 Hz over 23 s (Fig 4.1). Each instantaneous profile treated as a mean profile of a fictitious terrain; introduced quasi-steadily with timeVaryingMappedFixedValue; "inlet frequency" = how often the fictitious terrain changes. OpenFOAM v2012, PISO, WALE.
- Four steps: (1) WT velocity time series (cobra probe 1000 Hz; > 2000 Hz unstable); (2) spectral tuning: inlet frequency controls high-frequency energy past cut-off nc. Coarse 0.9 M (nc,c = 0.49) vs fine 28 M (nc,f = 1.05): at 1000 Hz (~20 nc,c) both drop after nc; at 5000 Hz (~100 nc,c) coarse matches von Karman. Empirical iteration, coarser mesh needs higher inlet frequency; spectrum checked at incident flow, not inlet; target n = 0.1 to 5. (3) incident flow modification: scale mean and fluctuations per vertical control point to undo decay; linear ratio for suburban, squared ratio for open; mean decay linear. (4) Pressure acquisition: carve building from same mesh; discard transition steps after each profile switch, average per steady interval, then second averaging to output frequency (500 Hz TPU/NIST, 300 Hz CWT).
- Case: 8 x 16 x 24 m (HxBxD) low-rise, open (NIST 1:65, 336 taps; CWT 1:160, 192 taps) and suburban (NIST; TPU 1:100, 96 roof taps), 0 and 45 deg. Table 4.1: Uh, Iu,h per facility (open Iu,h ~14 to 17 %, suburban ~24 to 28 %).
- Mesh: domain 2 x 1.8 x 0.5 m (CWT test section), base 150x180x100, box refinements H/32, H/64, H/128, ~4 M cells, y+ < 5. BCs: inlet tVMFV, sides/top symmetry, no-slip walls, outlet zeroGradient/p=0. CFL 0.4, backward, Gauss linear, GAMG/smoothSolver. Beluga.
- Empty domain: vorticity snapshots t* = 0.2 to 19.8; spectrum at incident flow matches von Karman; HF energy sustained along domain; std Cp stabilises within 0.1 Lx of inlet.
- Results open: NIST vs CWT threshold PRMSE 6.2 / 8.69 / 7.03 % (mean/std/peak, 0 deg). LES-DT peak PRMSE 6.59 % vs NIST, 7.94 % vs CWT. 45 deg: NIST vs CWT 12.02/17.07/11.53 %; LES-DT vs NIST 4.04/5.62/5.29 %. PoA: 80 % of taps within 10 % for peaks vs CWT at 0 deg.
- vs virtual WT (Geleta & Bitsuamlak 2022): 168 M precursor + 9.6 M main, 45 days on 64 cores, vs 4 days on 64 cores for LES-DT: > 11x faster, slightly better PRMSE.
- Suburban: NIST vs TPU mean PRMSE 7.38 %, peaks 8.43 %; LES-DT peaks 9.03 % / 9.94 %. 45 deg: experiments 10.96/9.6/9.87 %, LES-DT vs TPU peak 8.11 %. vs Ricci 2017 MDSRFG: similar or better PoA of std, threefold advantage (no full WT model, no roughness elements, much smaller mesh).
- Benefits list (coarse domain; HF above cut-off; target mean/TI; no non-physical pressures needing div-free corrections; validated mean/std/peak).

## Ch5 Further documentation and validation (BBAA IX 2024)
- Opening: "wind as a friend and an enemy"; rhetorical "Can they aid in modeling the wind in the ABL as well? The answer is yes, but there is one very important limitation" (DNS cost).
- Three inflow families: recycling, synthetic, virtual WT (precursor or full tunnel). Four aspects every method must settle: (a) source of velocity time series, (b) temporal and spatial discretization of inflow, (c) incident flow profiles, (d) pressure time series extraction. This four-aspect frame looks like a natural backbone for a book chapter.
- (a) Sources: numerical (precursor/VWT), analytical (synthetic, needs div-free corrections), LES-DT uses a third: experimental (CWT). Quasi-steady inlet is divergence-free during each constant interval.
- (b) LES-DT decouples solver dt from inlet frequency (usually > 5 time steps per terrain). Morrison & Kopp 2018: 0.1 < n = fH/U < 2 needed for peaks. LES cut-off in literature usually n <= 1 (Geleta & Bitsuamlak 2022; Vranesevic & Glumac 2024). Other methods show a spectral "dive-in" at incident flow (Fig 5.1a); tuned LES-DT inlet is over-energised so that after LES filtering the incident spectrum follows von Karman (Fig 5.1b). CDRFG fmax (Aboshosha 2015), Melaku & Bitsuamlak 2021 1250 Hz, Al-Chalabi et al. 2024 fmax parametric study. Lateral: control-point columns, uniform in y; 1, 2 or 3 columns give same result; planarInterpolation.
- (c) Incident flow: roughness blocks (Ricci 2017), optimisation (Lamberti 2018), Al-Chalabi 2024, stress-model wall BC (Melaku & Bitsuamlak 2024, after Porte-Agel 2011), wall function (Wang & Chen 2020), forcing (Wang 2023), inlet mean/std scaling first by Guichard 2019 (then Melaku 2022, Xing 2023, Sun 2024). LES-DT flowchart (Fig 5.3): mean first, then amplitude, then check TI. Exposure A/B (ASCE 49-21).
- (d) Pressure extraction flowchart (Fig 5.5): all time steps, drop transition steps, re-average to output frequency (WT 300 to 1000 Hz). Time series skewness as expected (Ciarlatani 2023).
- Applications vs TPU, suburban, 0 deg: incident mean/TI within 10 % of TPU; spectrum at h = 12 m matches von Karman and CWT with inlet frequency 50 fc; low-frequency energy low (2e-4 < n < 1e-2).
  - Isolated 12 x 16 x 24 m, Iu,h ~22 %, Uh 8.4 m/s, 1.8 M cells, 240 taps whole envelope; peak PRMSE 6.10 %; PDFs at 4 faces match incl. tails.
  - Street canyon (TPU coverage ratio 0.1), 2.2 M cells, 256 taps, slightly lower accuracy, roof PDF weakest (same mesh kept). No flow-field validation data available: "a big problem in the proper validation of CWE".
- Code: https://github.com/tpotsis/DTv1.0 (DT.cpp inflow generator, PTSE.cpp pressure extraction).

## Ch6 Conclusions (9 numbered)
1 novelty = energy at HF small scales (accepted LES inability treated as research gap); 2 engineering tool, scaling turbulence in frequency domain; 3 spectral content verified at various heights; 4 inlet frequency 50 fc to 100 fc; 5 linear mean scaling, std linear (suburban) / nonlinear (open); 6 quasi-steady inlet, filtering, name justification; 7 works for various meshes, schemes, SGS; 8 accuracy within inter-facility WT scatter; 9 open database.

## Ch7 Future perspectives
Environmental use (Potsis, Ricci, Stathopoulos 2024 Meccanica); spectral tuning could help other inflow methods (Al-Chalabi 2024); codification (AIJ public inflow database ~ similar philosophy; Eurocode Bruno et al. 2024), mesh for many wind directions is the key issue; GIS-based exposures (Yu et al. 2023, z0 from Google Earth); embed DT in OpenFOAM; more urban velocity/pressure databases; high-rise ("no reason to believe that its reliability will be less"); non-rectangular shapes.

## Appendix A (DTv1.0 guidelines)
- DT.cpp reads Data file; 22 control points from 3 mm to 0.45 m (WT scale). Keywords: inlet_frequency, time_start/end, write, wind_tunnel, number_of_control_points, case, include_v/w, inlet_nLines, modification_mean (none/linear/user_defined) + target/result dirs, modification_rms (none/linear/nonlinear/user_defined), modification_rmsV/W.
- Non-embedded library on purpose: works with any OpenFOAM that has timeVaryingMappedFixedValue; points file in constant/boundaryData/inlet.
- Probes in first cells; check tap positions in 3D.
- PTSE.cpp: filter by residual Phi = |p_i - p_{i+1}|/|p_i| > 1, or (preferred, simpler) drop |p| > static pressure at top of ABL; then average to output frequency; normalise; stats.

## Voice observations for book writing (beyond the skill)
- He builds sections as numbered lists of observations or targets (six targets Ch3, four aspects Ch5, nine conclusions Ch6).
- Opens chapters with a one-line purpose statement and "It is based on material from ..." when reusing papers.
- Repeats the threshold argument: computational accuracy judged against inter-facility wind tunnel scatter (PRMSE, PoA).
- Cost comparison stated as days x cores and a speed-up factor (45 days vs 4 days on 64 cores, > 11 x).
- Uses "Dynamic Terrain" and "LES-DT" interchangeably; "inlet frequency", "incident flow", "threshold of accuracy", "quasi-steady".
