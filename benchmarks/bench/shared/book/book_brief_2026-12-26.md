# Book brief (state on 2026-12-26)

Working title: "Computational Wind Engineering: From Research to Practice" (T. Potsis and T. Stathopoulos). Target about 263 pages.

State: Chapter 1 is at draft v0.7 (narrative sentences and proposed figures), Chapter 2 at v1.00, Chapters 3 to 6 are outlines (one paragraph per section). Chapter 1 follows the BLDG 6071 Wind Engineering course of Prof. Stathopoulos and Potsis (2024) PhD thesis; Chapter 2 follows the Concordia course "Modelling turbulent flows".

## Chapters

1. Introduction (~20 p): origin of wind, mean wind and terrain categories, turbulence and spectra, wind climate and extremes, building aerodynamics, time-dependent loads, full-scale and boundary layer wind tunnel testing, the step from wind tunnels to CWE, synoptic vs non-synoptic winds as the scope limit.
2. Foundations of CWE (~50 p): turbulence and Kolmogorov scales, law of the wall and RANS closure, LES (filtering, SGS models incl. WALE, grid requirements after Chapman 1979 and Choi and Moin), finite volume numerics (SIMPLE/PISO/PIMPLE), discretization schemes and CFL, boundary conditions, practical OpenFOAM set-ups.
3. Turbulent inflow generation (~30 p): the LES-DT (Dynamic Terrain) method in three steps: velocity time series, time-space discretization, calibration of mean velocity and turbulence intensity; exercises on an empty domain.
4. Environmental CWE (~60 p): pedestrian-level wind, pollutant dispersion, urban wind energy, wind-driven rain.
5. Structural CWE (~60 p): pressure extraction and peak estimation (Cook-Mayne, Lieblein BLUE), isolated low-rise and high-rise buildings, idealized urban low-rise, realistic urban high-rise.
6. Codes, standards and practice (~40 p): status of CFD in codes, validation metrics (hit rate, FAC2, FB), consultancy use, ASCE pre-standard, outlook.

## Test cases

- Empty domain (ABL inflow without buildings): Chapters 2 and 3, LES-DT inflow vs wind tunnel targets.
- TPU high-rise 1:1:2 (TPU aerodynamic database), 0 deg: Chapter 1 (measured Cp, vortex shedding, inter-facility scatter TPU vs Concordia WT vs LES-DT) and Chapter 5.2.
- Isolated low-rise 8x16x24 m vs NIST, Concordia WT and TPU: Chapter 5.2 (Potsis et al., JWEIA 2024).
- Low-rise 12x16x24 m, isolated and in an idealized urban canyon, vs TPU: Chapter 5.3.
- Downtown Montreal, 1:500 model in the Concordia boundary layer wind tunnel plus LES (dataset on Zenodo, DOI 10.5281/zenodo.23424665, restricted access: files on request): Chapters 4 (pedestrian wind, dispersion) and 5.4.
- AIJ Case D (pedestrian wind) and Tominaga and Stathopoulos (2010) cube dispersion: Chapter 4, planned, not yet run.
- Classic experiments shown in Chapter 1 (redrawn): Jensen (1965) model law house, Baines (1963) cube, Texas Tech full-scale building.

## Software

OpenFOAM (blockMesh, snappyHexMesh, pimpleFoam with LES/WALE, set-up dictionaries explained file by file), the LES-DT inflow generator (Python, open package), Python for post-processing and figures. Runs on Digital Research Alliance of Canada clusters (Narval, Rorqual).

Note: WRF and mesoscale-to-LES coupling are NOT in the current draft. The book is about neutral, horizontally homogeneous ABL flow driven by a synthetic inflow at the domain inlet. If the course covers WRF, that part needs a source other than this book, or a decision by Prof. Potsis to add it.
