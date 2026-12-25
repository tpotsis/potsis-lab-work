# -*- coding: utf-8 -*-
"""Chapter 1 of CWE v0.7: narrative sentences and proposed figures.

v0.7 (supervisor, 2026-12-25 18:37Z): every figure redrawn by us in Python from the original, scripts in
book/v07/figures/scripts, PNG in book/v07/figures/png; Fig 1.19 reproduced from Potsis and Stathopoulos (2024);
sources named on every figure; numbered references in order of first citation (builder).


v0.6 rebuilds Chapter 1 on the BLDG 6071 Wind Engineering course of Prof. Stathopoulos
(Lectures 1 to 5, slides attached by the supervisor on 2026-12-25) and on Potsis (2024),
PhD thesis. Points from Holmes (2015) and Simiu and Yeo (2019) are kept only where they
fit that line. Chapter 2 is unchanged from v0.5 (imported).

Items as in v0.5, plus:
  ('legend', text)                       grey italic paragraph
  ('tabnew', num, title, rows, reason, source)   new table, rows[0] = header
Tags in blue: [course L..], [thesis Ch..], [Holmes ..], [Simiu-Yeo ..], [draft].
"""
import sys
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v05')
from content_v05 import CH2, CH2_EXTRA_REFS, CH1_REFS as CH1_REFS_V05  # noqa: E402,F401

PNG = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07/figures/png/'
EXT = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07/figures/extracted/'
SL = PNG + 'course_slides/'
CRS = 'Stathopoulos, BLDG 6071 Wind Engineering course'

L1 = '[course L1]'   # Introduction, wind characteristics
L2 = '[course L2]'   # Wind structure
L3 = '[course L3]'   # Wind climatology
L4 = '[course L4-5]'  # Building aerodynamics and wind-building interaction
TH = '[thesis Ch. %s]'

CH1 = [
    ('h1', '1. Introduction [~20 pages]'),
    ('legend', 'Reading key for v0.7. Each bullet is one sentence of the narrative, not text for the book. Blue tags give the origin of each point: [course L1] to [course L4-5] = BLDG 6071 slides of Prof. Stathopoulos (L1 wind characteristics, L2 wind structure, L3 wind climatology, L4-5 building aerodynamics and wind-building interaction); [thesis Ch. n] = Potsis (2024); [Holmes ..] and [Simiu-Yeo ..] = the book points kept from the v0.5 check; [draft] = a sentence of the v0.4 draft kept as it was. All figures are drawn for this book in Python; the source line of each figure names the original. Figures marked [to be drawn] are proposed only.'),

    # ---------------- 1.0 opening ----------------
    ('b', 'Wind engineering is the rational treatment of the interaction between the wind in the atmospheric boundary layer and humans and their works on the surface of the Earth (Cermak 1975). ' + L1 + ' ' + TH % '1'),
    ('b', 'It is a synthesis of fluid mechanics, meteorology, structural mechanics and physiology; aerodynamics is central, but most applications are not aeronautical. ' + L1),
    ('b', 'The field is young: its knowledge sits mostly in conference proceedings and journals, and the first documented wind disaster on a structure, the Brighton Chain Pier, dates from 1836. ' + L1 + ' ' + TH % '1'),
    ('b', 'Wind problems split into two families: environmental problems (pedestrian comfort, dispersion, ventilation) need time-averaged values, and structural problems (cladding and structural loads) need instantaneous and peak values. ' + TH % '2'),
    ('b', 'The Davenport wind loading chain connects the wind climate, the terrain, the aerodynamics, the dynamics and the design criteria, and it is the map of this chapter and of the book. ' + TH % '1' + ' [draft]'),
    ('fig', '1.1', 'The Davenport wind loading chain and the role of CWE', PNG + 'fig06_davenport_chain_v1.png',
     'Shows the links of the chain and marks the links that CWE treats in this book (incident flow and aerodynamics); placed first, it gives the reader the order of Chapter 1 and of the book.',
     'Drawn for this book after Davenport (1982) and Isyumov (2012).'),
    ('b', 'Each section of the chapter follows one link: the wind and its origin (1.1), the mean wind (1.2), the wind structure (1.3), the wind climate (1.4), the building aerodynamics (1.5), the time-dependent loads (1.6), the experimental tools (1.7), and the step from wind tunnels to CWE (1.8).'),

    # ---------------- 1.1 origin ----------------
    ('h2', '1.1 The wind: origin and types'),
    ('b', 'The wind takes its energy from the sun: solar radiation is strongest at the equator, the temperature differences create pressure belts, and the pressure differences drive the atmospheric circulation. ' + L1),
    ('b', 'Seasonal effects (the annual march of the sun north and south of the equator), geographical effects (the uneven distribution of land and water) and the rotation of the Earth modify this circulation. ' + L1),
    ('fig', '1.2', 'Global atmospheric circulation', PNG + 'fig01_global_circulation_v1.png',
     'Shows the three-cell circulation, the pressure belts and the surface wind belts; it places the wind of a building site inside the global system that drives it.',
     'Drawn for this book after Stull (1988) and ' + CRS + ', Lecture 1.'),
    ('b', 'Above the boundary layer the wind is close to geostrophic, set by the pressure gradient and the Coriolis force. [Simiu-Yeo 1.1]'),
    ('b', 'Wind types carry many local names, and the same wind has different names in different countries. ' + L1),
    ('b', 'Secondary circulations: tropical cyclones (hurricanes, typhoons, cyclones; 150 to 300 km/h) take their energy from the latent heat of condensation between latitudes 5 and 20 deg; extratropical cyclones form along fronts and mountain barriers and give the large-scale (synoptic) storms of mid-latitudes such as Canada. ' + L1),
    ('b', 'Local winds: foehn and chinook winds behind mountain ridges, jet-effect winds in valleys, thunderstorm downbursts that act like wall jets, and tornadoes, vortices of about 300 m diameter that cause the greatest damage. ' + L1),
    ('b', 'This book treats synoptic winds in a neutral, horizontally homogeneous boundary layer; non-synoptic winds are discussed at the end of the chapter (Section 1.9) as the limit of the methods. [draft]'),

    # ---------------- 1.2 mean wind ----------------
    ('h2', '1.2 The mean wind: variation with height'),
    ('b', 'Ground obstructions slow the air near the surface; above the gradient height z_G, which depends on the ground roughness, the wind is no longer affected and blows at the gradient speed U_G. ' + L1),
    ('b', 'Engineers describe the mean profile with the empirical power law U(z)/U_G = (z/z_G)^alpha; meteorologists use the logarithmic law U(z) = 2.5 u* ln(z/z0), based on the physics of the boundary layer and valid in its lowest 20 to 30 %. ' + L1),
    ('b', 'The logarithmic law is the law of the wall of Chapter 2 applied to a rough surface: z0 and the friction velocity u* = sqrt(tau0/rho) carry the effect of the terrain into the CFD inlet and wall conditions. ' + L1 + ' [draft]'),
    ('tabnew', '1.1', 'Terrain categories: gradient height, roughness length and power-law exponents',
     [['Category', 'Terrain', 'z_G (m)', 'z0 (m)', 'alpha (mean)', 'alpha (gust)'],
      ['1', 'Open sea, ice, tundra, desert', '250', '0.001', '0.11', '0.07'],
      ['2', 'Open country, low scrub or scattered trees', '300', '0.03', '0.15', '0.09'],
      ['3', 'Suburban areas, small towns, well wooded areas', '400', '0.3', '0.25', '0.14'],
      ['4', 'Numerous tall buildings, city centres, industrial areas', '500', '3', '0.36', '0.20']],
     'Gives the four terrain categories with the constants of both laws; it is the bridge between the exposure of a site and the target profile of a wind tunnel or an LES inflow.',
     CRS + ', Lecture 1 (values as on the slide; original source to be given by the authors).'),
    ('fig', '1.3', 'ABL structure over open, suburban and urban terrain', PNG + 'fig02_abl_structure_v4.png',
     'Shows the growth of the boundary layer and the change of the mean profile from open terrain to the city centre; it illustrates Table 1.1 on the authors’ city picture.',
     'Drawn for this book: power-law profiles with the constants of ASCE (1998), Commentary Table C6-4, over the city illustration of the authors.'),
    ('b', 'Local abrupt topography (hills, escarpments) speeds up the wind near the ground; the speed-up depends on the shape of the hill, the position of the building and the height above ground. ' + L1),
    ('b', 'Changes of roughness (open to suburban, suburban to city) create internal boundary layers, so a real site is rarely in equilibrium with one terrain category. [draft] [Holmes 3.4, 3.5]'),

    # ---------------- 1.3 wind structure ----------------
    ('h2', '1.3 Wind structure: turbulence'),
    ('b', 'The wind speed is the sum of a mean speed and a fluctuating part, the turbulence. ' + L2),
    ('b', 'Turbulence comes from convection (thermal) or from the ground roughness (mechanical); in strong winds the mechanical part dominates and the boundary layer is close to neutral, which is the case of interest to engineers and the assumption of this book. ' + L2 + ' [Simiu-Yeo 2.3.3]'),
    ('b', 'Mechanical turbulence is higher over rough terrain than over smooth terrain and decreases with height above the ground. ' + L2),
    ('b', 'Three gust parameters matter: the turbulence intensity (standard deviation over mean speed), the gust size or integral length scale, and the gust frequency (the spectrum). ' + L2),
    ('fig', '1.4', 'ABL wind characteristics for open, suburban and urban terrain', PNG + 'fig03_abl_wind_characteristics_v2.png',
     'Shows the mean speed, turbulence intensity and integral length scale profiles of Exposures C, B and A; it gives the target incident flow that the wind tunnel and the LES inflow must reproduce.',
     'Drawn for this book from ASCE (1998), Commentary Table C6-4.'),
    ('b', 'The mean speed stays steady over 10 min to 1 h, because the weather systems that drive it change over days; this stationarity is the basic idea behind wind tunnel testing, and of every LES record of finite length. ' + L2),
    ('b', 'The Van der Hoven (1957) spectrum shows two humps, one at about 4 days (passage of pressure systems, with a daily peak) and one at about 1 min (turbulence), separated by a gap between 10 min and 1 h. ' + L2),
    ('b', 'The gap separates the mean wind from the gusts, so a 10 min to 1 h average gives a stable mean; thunderstorms are the exception. ' + L2),
    ('fig', '1.5', 'Spectrum of the horizontal wind speed over a wide frequency range', PNG + 'fig1_05_vanderhoven1957_spectrum_v1.png',
     'Shows the macro- and micro-meteorological peaks and the spectral gap; it justifies the 10 min to 1 h averaging time of codes, wind tunnels and LES records, and the quasi-stationary inflow of Chapter 3.',
     'Redrawn for this book after Van der Hoven (1957); peak positions and relative heights values read from the original figure as reproduced in ' + CRS + ', Lecture 2.'),
    ('b', 'Inside the turbulence hump the energy peaks near n = 0.01 Hz (periods of about 100 s) and drops sharply above 1 Hz; structures with a natural frequency above 1 Hz therefore show little resonant response to gusts. ' + L2),
    ('b', 'Davenport (1961, 1967) gave the first gust spectrum for strong winds, with a length of 1200 m and a surface drag coefficient of 0.001 to 0.04 for terrain categories 1 to 4; the von Kármán spectrum is used today in the codes and in this book. ' + L2),
    ('b', 'For CWE, the high-frequency part of the spectrum (n = fH/U above about 0.1) controls the peak pressures on low buildings, so it is the main computational target of the inflow, with the turbulence intensity at roof height. ' + TH % '3' + ' (Morrison and Kopp 2018; Tieleman 2003)'),
    ('fig', '1.6', 'Power spectral density of the longitudinal velocity at z = 10 m', PNG + 'fig04_power_spectral_density_v2.png',
     'Shows the von Kármán spectrum against the measured Concordia wind tunnel spectrum (z = 10 m full scale); it introduces the spectral content that the inflow of Chapter 3 must contain. ',
     'Drawn for this book: von Kármán (1948) spectrum and wind tunnel data of the authors (Concordia boundary layer wind tunnel, empty tunnel, z = 20 mm at 1:500; Potsis and Stathopoulos 2022).'),
    ('b', 'Integral length scales grow with height (empirical form L = C z^m) and are about 100 to 200 m in the lower ABL; the turbulence of the city and of open country differ in both intensity and scale. ' + L2),

    # ---------------- 1.4 wind climate ----------------
    ('h2', '1.4 Wind climate and design wind speed'),
    ('b', 'The value of a wind speed depends on its averaging time: in one storm the hourly mean may be 60 knots, the 10 min mean 65, the 1 min mean 80 and the 3 s gust 85 knots. ' + L3),
    ('b', 'The gust duration curve of Durst (1960) converts one averaging time to another; for example a 1 min sustained speed of 120 mph corresponds to a 3 s gust of 147 mph. ' + L3),
    ('b', 'Codes, wind tunnels and LES must therefore be compared at the same averaging time, and the full-scale duration of a wind tunnel or LES record follows from the velocity and length scales. ' + L3 + ' ' + TH % '3'),
    ('fig', '1.7', 'Gust duration curve: ratio of the t-second speed to the hourly mean', PNG + 'fig1_07_durst1960_gust_duration_v1.png',
     'Shows U_t/U_3600 from 1.56 at 1 s to 1.0 at 1 h; it fixes the averaging time behind every wind speed in the book (3 s gust of codes, hourly mean of wind tunnels).',
     'Redrawn for this book after Durst (1960), non-hurricane winds; values read from the original figure as reproduced in ' + CRS + ', Lecture 3.'),
    ('b', 'The wind climate of a site is described by a Weibull distribution of the hourly mean speed for each of 16 directions. ' + L3),
    ('b', 'Design speeds come from extremes: the annual maxima of at least 10 years are fitted with the Fisher-Tippett Type I (Gumbel) distribution, with its mode and dispersion, after Simiu and Scanlan (1996). ' + L3),
    ('b', 'The mean recurrence interval is the inverse of the annual probability of exceedance: P_a = 0.02 gives a 50-year wind. ' + L3),
    ('b', 'The probability that the design speed is exceeded during the life of a structure is 1 - (1 - P_a)^n: 64 % for a 50-year wind over 50 years, 18 % over 10 years. ' + L3),
    ('fig', '1.8', 'Extreme value analysis of annual maximum wind speeds [to be drawn]', None,
     'Will show the annual maxima of a Canadian station on a Gumbel plot with the fitted line and the 50-year speed; it connects the wind climate to the design speed and introduces the extreme value method used again for peak pressures.',
     'Proposed: method of Gumbel (1958) as in ' + CRS + ', Lecture 3; annual maxima from Environment and Climate Change Canada (station to be chosen, e.g. Montreal-Trudeau).'),
    ('b', 'The same extreme value analysis gives the peak pressure coefficients of wind tunnel and LES records: 10 segments, Gumbel fit by BLUE, 78 % non-exceedance (Chapter 5). ' + TH % '3'),

    # ---------------- 1.5 building aerodynamics ----------------
    ('h2', '1.5 Fundamentals of building aerodynamics'),
    ('b', 'Bernoulli’s equation, p + 1/2 rho U^2 = constant, is the basis for pressures: where the flow slows down (stagnation) the pressure rises above ambient, where it speeds up the pressure falls below. ' + L4),
    ('b', 'Bernoulli holds only without turbulence; in real wind the pressure is written as a coefficient times the dynamic pressure, Cp = (p - p0)/(1/2 rho U_ref^2), and drag and lift coefficients are defined the same way. ' + L4),
    ('fig', '1.9', 'Definition of Cp and mean pressure coefficients on a 1:1:2 building', PNG + 'fig07_cp_distribution_v1.png',
     'Shows the definition of Cp and the measured mean Cp with windward pressures and side and leeward suctions; it fixes the notation of all pressure results of the book.',
     'Drawn for this book from the TPU Aerodynamic Database (Tokyo Polytechnic University), high-rise building 1:1:2, wind normal to the face.'),
    ('b', 'On a circular cylinder the pressure distribution, and the drag, change with the Reynolds number as the separation point moves; on sharp-edged sections the separation is fixed at the edges and the drag depends little on Re, while corner radius and surface roughness matter. ' + L4),
    ('b', 'This is why sharp-edged buildings can be tested at small scale in wind tunnels and simulated with LES at model scale. ' + L4 + ' [Holmes 4.4]'),
    ('b', 'The after-body (the depth of the section in the wind direction) changes the drag of rectangular cylinders, because it controls whether the separated shear layers reattach. ' + L4),
    ('fig', '1.10', 'Effect of Reynolds number, corner radius and roughness on the drag of circular and square sections', PNG + 'fig1_10_scruton1971_cd_re_v1.png',
     'Shows C_D against Re for circular and rounded square sections in the sub-critical, critical and super-critical ranges; it explains why the book works with sharp-edged buildings at model scale and what changes for curved shapes.',
     'Redrawn for this book after Scruton and Rogers (1971); values read from the original figure as reproduced in ' + CRS + ', Lectures 4-5.'),
    ('b', 'Baines (1963) compared a wall and a cube in a uniform flow and in a boundary layer: in the boundary layer the stagnation point moves to the upper part of the face, a standing vortex forms at the base, and the windward and roof pressures change completely. ' + L4),
    ('b', 'The standing vortex brings high speeds to street level, the first concern for pedestrian comfort near tall buildings. ' + L4),
    ('b', 'Free-stream turbulence adds a second effect: it increases entrainment into the separated shear layers, shortens the separation bubbles and changes the mean and rms pressures. [Holmes 4.4.3] [Simiu-Yeo 5.4.2]'),
    ('fig', '1.11', 'Mean pressure coefficients on a cube in a uniform flow and in a boundary layer', PNG + 'fig1_11_baines1963_cube_v1.png',
     'Shows the windward Cp of 0.99 in uniform flow against 0.7 in the boundary layer and the different roof, side and leeward suctions; it shows that the incident flow, and not the geometry alone, sets the loads, which is the thread of the book.',
     'Redrawn for this book after Baines (1963) as unfolded cubes with the Cp values printed on the original (isobars not redrawn); values read from the original figure as reproduced in ' + CRS + ', Lectures 4-5.'),
    ('b', 'Jensen (1958, 1965) completed the argument: model pressures on a house agree with full-scale pressures only when the model sits in a turbulent boundary layer with the same ratio h/z0 (the Jensen number) as the full-scale site. ' + L4 + ' [Holmes 4.4.5]'),
    ('fig', '1.12', 'Pressures on a house at full scale and on its model in boundary layers of different roughness', PNG + 'fig1_12_jensen1965_house_v2.png',
     'Shows the full-scale pressures on a 1:20 house against wind tunnel pressures for h/z0 = infinity, 4400, 170 and 13; the case h/z0 = 170, the full-scale ratio, matches (roof 0.30 to 1.07 against 0.28 to 1.14), and this is the origin of boundary layer wind tunnels and of the incident-flow targets of LES-DT.',
     'Redrawn for this book after Jensen and Franck (1965) from the Cp values printed on the original; values read from the original figure as reproduced in ' + CRS + ', Lectures 4-5.'),
    ('b', 'Common features of building pressures: positive on the windward face, decreasing toward the edges and downward along the centre line; negative and fairly uniform on the leeward face; mostly negative on the roof and sides with large local suctions at eaves and corners (Jensen 1965 roof contours). ' + L4),
    ('b', 'The pressure difference between the wake and the base of the windward face drives flow through arcades and around corners, hard to control for very tall buildings. ' + L4),

    # ---------------- 1.6 time-dependent loads ----------------
    ('h2', '1.6 Time-dependent wind loads'),
    ('b', 'Wind loads vary in time for three reasons: the flow in the building’s own wake (vortex shedding), the turbulence of the oncoming wind or of the wake of an upstream building (buffeting), and the motion of the structure itself (aeroelastic effects). ' + L4),
    ('fig', '1.13', 'Flow features around a sharp-edged building', PNG + 'fig05_bluff_body_flow_v1.png',
     'Shows separation, roof recirculation, reattachment, the horseshoe vortex and the wake; it names the flow features behind the three sources of unsteadiness and that the turbulence models of Chapter 2 must capture.',
     'Drawn for this book after ' + CRS + ', Lectures 4-5 (interaction of a building with the oncoming flow).'),
    ('b', 'Vortices are shed at a regular frequency given by the Strouhal number St = nD/U; shedding becomes critical when its frequency matches a natural frequency of the structure. ' + L4),
    ('b', 'The shedding forces are correlated over a finite span, measured by the correlation length, and their spectrum has a narrow peak at the shedding frequency. ' + L4),
    ('fig', '1.14', 'Vortex shedding and Strouhal number', PNG + 'fig08_vortex_shedding_v1.png',
     'Shows a vortex street and the measured across-wind force of a 1:1:2 building with its shedding peak (St = 0.080); it introduces the periodic loads of tall buildings and the Strouhal number used to check LES.',
     'Drawn for this book: (a) after Lyn et al. (1995); (b), (c) from the TPU Aerodynamic Database (Tokyo Polytechnic University), 1:1:2 building, 0 deg.'),
    ('b', 'The peak pressure is written Cp_max = Cp_mean + g Cp_rms, with a peak factor g of about 4 for one hour; full-scale measurements on a building in Montreal gave g of 4.0 to 4.5 on average and up to 6.6 at some taps. ' + L4),
    ('b', 'Such values show that pressures in separated regions are not Gaussian, while the velocity fluctuations nearly are; mean, rms and peak coefficients are therefore all needed. ' + L4 + ' [Holmes 8.3.4]'),
    ('fig', '1.15', 'Pressure time series, peak factor and non-Gaussian peaks [to be drawn]', None,
     'Will show the Cp time series of a corner tap and a windward tap with mean, rms and peak and their probability densities against the Gaussian; it explains the peak factor of the course and why LES, not RANS, is needed for cladding loads.',
     'Proposed: TPU Aerodynamic Database (Tokyo Polytechnic University), 1:1:2 building, 0 deg, same record as Figure 1.14.'),
    ('b', 'Small gusts (wavelength U/f much smaller than the building) are poorly correlated and load only small elements; large gusts are well correlated and load the whole building; cladding and structural loads therefore differ. ' + L4),
    ('b', 'For a small body the force follows the gust quasi-steadily, S_F(f) = (4 F^2/U^2) S_u(f); for a large body the aerodynamic admittance reduces the high-frequency part. ' + L4 + ' [Holmes 4.6.2]'),
    ('b', 'The quasi-steady assumption is the basis of most codes, and it fails in separated regions where the body-induced fluctuations dominate. [Holmes 4.6.2]'),
    ('b', 'The response of a structure has a background part from the low-frequency gusts and a resonant part near its natural frequency; with a peak factor of 3 to 4 they give the gust response factor G (Davenport 1967). ' + L4),
    ('fig', '1.16', 'Spectral procedure from gust to response', PNG + 'fig1_16_davenport1967_spectral_chain_v1.png',
     'Shows velocity, force and response in time and frequency, linked by the aerodynamic and the mechanical admittance; it is the spectral form of the chain of Figure 1.1 and shows which part (gust spectrum to force spectrum) CWE replaces.',
     'Redrawn for this book after Davenport (1967) as reproduced in ' + CRS + ', Lectures 4-5; curves computed from the von Kármán (1948) spectrum, an aerodynamic admittance of the Vickery (1965) form and a single-degree-of-freedom mechanical admittance.'),
    ('b', 'The motion of a tall building adds aerodynamic damping, of the order of 1 % at 0.15 Hz, and if the damping becomes negative the amplitudes grow (galloping); this book treats rigid models only. ' + L4),
    ('b', 'Internal pressures act with the external ones (net load = q (GCp - GCpi)), are as dynamic as the external pressures and depend on the openings and the porosity of the envelope (Stathopoulos et al. 1979); they are outside the scope of the book. ' + L4),

    # ---------------- 1.7 experimental ----------------
    ('h2', '1.7 Experimental wind engineering'),
    ('b', 'Wind tunnel and full-scale data are the reference against which all computational results of the book are judged. [draft]'),
    ('h3', '1.7.1 Full-scale measurements'),
    ('b', 'Full-scale data hold the true complexity of the wind and the building, but the experimenter has no control over the approaching wind, so repeatability is limited. [draft]'),
    ('b', 'The Wind Engineering Research Field Laboratory of Texas Tech University (WERFL) measures surface and internal pressures on a metal building in open terrain (ASCE 7 Exposure C) with a 50 m meteorological tower. ' + L4 + ' (Levitan and Mehta 1992)'),
    ('b', 'Full-scale and wind tunnel wall pressures agree, but the full-scale corner roof suctions are larger than the model ones (Tieleman 1992), because the low-frequency eddies and the small-scale turbulence near the roof are not both simulated at 1:50 to 1:100. ' + L4 + ' [Holmes 8.2.2] [Simiu-Yeo 5.4.4]'),
    ('b', 'For tall buildings, the full-scale and model pressures on the 41st floor of Commerce Court, Toronto, agreed well (Dalgliesh 1975). ' + L4),
    ('fig', '1.17', 'Full-scale and wind tunnel pressure coefficients on the Texas Tech building', PNG + 'fig1_17_tieleman1992_ttu_v1.png',
     'Shows (a) wall pressures and (b) corner roof pressures at full scale and in wind tunnels; it shows where the wind tunnel reference itself is uncertain, which sets the limits of any validation.',
     'Redrawn for this book after Tieleman (1992), full scale and CSU wind tunnel (UWO points of the original not redrawn); values read from the original figure as reproduced in ' + CRS + ', Lectures 4-5.'),
    ('h3', '1.7.2 Boundary layer wind tunnels'),
    ('b', 'A boundary layer wind tunnel grows the ABL over a long fetch of roughness blocks, with spires or a barrier at the entrance, until the profiles of Figure 1.4 are matched at the model. [draft] [Holmes 7.3]'),
    ('fig', '1.18', 'The Concordia boundary layer wind tunnel', PNG + 'fig1_18_wind_tunnel_v5.png',
     'Shows the tunnel to scale with the roughness fetch, the measurement stations and the Montreal model on the turntable; it introduces the facility that produced most validation data of the book.',
     'Drawn for this book after Potsis and Stathopoulos (2022), Fig. 1 (CC BY), and Stathopoulos (1984); Montreal city model from the open data set of the authors (1:500 STL). Roughness layout schematic; fetch shortened in the drawing.'),
    ('b', 'Similitude requires the geometry, the profiles of mean speed and turbulence, the length scales and the Jensen number to be kept; the Reynolds number cannot be kept and is relaxed for sharp-edged bodies. [draft]'),
    ('tab', '1.2', 'Similitude requirements', 0,
     'Lists the dimensionless parameters of a wind tunnel test at full scale and model scale for a 100 m building at 1:400; it shows which ratios are kept and which are relaxed.',
     'After Cermak (1971) and ASCE (2022).'),
    ('b', 'The ASCE 49-21 standard sets the requirements for boundary layer wind tunnel tests and is the reference for the quality of the experimental data used in this book. [draft]'),
    ('b', 'Two data types are used: velocities (Cobra probes, hot wires) and pressures (tap arrays, tubing correction, sampling rate). [draft]'),
    ('b', 'Open aerodynamic databases (TPU, NIST) give pressure time series on many buildings and allow both database-assisted design and the validation of CWE. [draft] [Simiu-Yeo 8.2]'),

    # ---------------- 1.8 WT to CWE ----------------
    ('h2', '1.8 From wind tunnels to computational wind engineering'),
    ('b', 'Wind tunnels do not agree with each other: in the Aylesbury experiment 17 tunnels tested the same 1:100 house and found large differences in Cp. [Holmes 8.2.2]'),
    ('b', 'Recent comparisons give the same picture: 25 to 50 % differences in area-averaged peaks between Concordia, Western and full scale (Chavez et al. 2022), up to 60 % at edges between TPU and NIST (Shelley et al. 2023), and about 10 % PRMSE for roof peaks between CWT and NIST. ' + TH % '3'),
    ('b', 'This inter-facility scatter is the threshold of accuracy that a computational result must meet, measured with PRMSE and the percentage of taps within a tolerance (PoA). ' + TH % '3' + ' (Potsis and Stathopoulos 2025)'),
    ('fig', '1.19', 'Mean and peak pressure coefficients on the roof of a low-rise building from two wind tunnels and LES', EXT + 'potsis_stathopoulos_2024_jweia_fig16.png',
     'Shows the mean (top) and peak (bottom) roof Cp of the same low-rise building from the NIST and Concordia (CWT) wind tunnels and from LES with the Dynamic Terrain inflow, wind normal to the long side, open exposure; the two experiments differ as much as the LES differs from either, which is the threshold of accuracy discussed in this section.',
     'Reproduced from Potsis and Stathopoulos (2024), Fig. 16; NIST data from the NIST aerodynamic database (NIST 2003). Permission of the publisher (Elsevier) to be confirmed before publication.'),
    ('b', 'CWE started as a field with the CWE92 conference in Tokyo; RANS models give reasonable mean pressures but miss the separation on roofs and the fluctuating and peak pressures (Stathopoulos 1997; Murakami 1997). ' + TH % '2' + ' [Holmes 7.8]'),
    ('b', 'There is still no general procedure for peak loads from CFD, and codes such as the NBCC (2020) do not accept CFD for specified wind loads. ' + TH % '2-3'),
    ('b', 'The thesis sets six targets for a computational tool: accuracy within the inter-facility scatter, efficiency, minimum complexity with documentation, reliability for design, extreme value analysis and post-processing, and high-frequency eddies with the correct energy. ' + TH % '3'),
    ('b', 'These targets organise the book: Chapter 2 gives the LES basis, Chapter 3 the inflow (LES-DT), Chapters 4 and 5 the environmental and structural applications with validation against the wind tunnel data of this chapter, and Chapter 6 the uncertainty. ' + TH % '3' + ' [draft]'),

    # ---------------- 1.9 scope ----------------
    ('h2', '1.9 Synoptic and non-synoptic winds: the scope of the book'),
    ('b', 'Synoptic winds give the quasi-stationary, neutral ABL profiles assumed by codes, wind tunnels and the CFD methods of this book. [draft]'),
    ('b', 'Thunderstorm downbursts and tornadoes give transient, non-stationary flows with nose-shaped profiles and vortex cores, outside the boundary layer assumption (Section 1.1). ' + L1 + ' [draft]'),
    ('b', 'In mixed climates the extremes of each storm type are analysed separately and then combined. [Holmes 2.4]'),
    ('fig', '1.20', 'Synoptic vs non-synoptic velocity profiles', PNG + 'fig12_synoptic_nonsynoptic_v1.png',
     'Shows the synoptic ABL profile against a downburst profile and the tangential velocity of tornado vortex models; it marks the limit of the methods of the book.',
     'Drawn for this book: (a) downburst profile of Wood et al. (2001); (b) Rankine and Burgers-Rott vortex models (Burgers 1948; Rott 1958).'),
]

NEW_REFS = [
    'Baines, W.D. (1963). Effects of velocity distribution on wind loads and flow patterns on buildings. Proceedings of the Conference on Wind Effects on Buildings and Structures, Teddington, National Physical Laboratory, HMSO, London, 197-225.',
    'Cermak, J.E. (1975). Applications of fluid mechanics to wind engineering. A Freeman Scholar lecture. Journal of Fluids Engineering 97(1), 9-38.',
    'Chavez, M. et al. (2022). [Full reference as in Potsis (2024), Ch. 3.]',
    'Dalgliesh, W.A. (1975). Comparison of model/full-scale wind pressures on a high-rise building. Journal of Wind Engineering and Industrial Aerodynamics 1, 55-66.',
    'Davenport, A.G. (1967). Gust loading factors. Journal of the Structural Division, ASCE 93(ST3), 11-34.',
    'Jensen, M., Franck, N. (1965). Model-Scale Tests in Turbulent Wind, Part II. Danish Technical Press, Copenhagen.',
    'Morrison, M.J., Kopp, G.A. (2018). Effects of turbulence intensity and scale on surface pressure fluctuations on the roof of a low-rise building in the atmospheric boundary layer. Journal of Wind Engineering and Industrial Aerodynamics 183, 140-151.',
    'Murakami, S. (1997). Current status and future trends in computational wind engineering. Journal of Wind Engineering and Industrial Aerodynamics 67-68, 3-34.',
    'NRC (2020). National Building Code of Canada 2020. National Research Council of Canada, Ottawa.',
    'Potsis, T. (2024). Computational modeling of wind flow and wind-induced loads on low buildings. PhD thesis, Concordia University, Montreal. https://spectrum.library.concordia.ca/id/eprint/995007/',
    'Potsis, T., Tominaga, Y., Stathopoulos, T. (2023). Computational wind engineering: 30 years of research progress in building structures and environment. Journal of Wind Engineering and Industrial Aerodynamics 234, 105346. https://doi.org/10.1016/j.jweia.2023.105346',
    'Scruton, C., Rogers, E.W.E. (1971). Steady and unsteady wind loading of buildings and structures. Philosophical Transactions of the Royal Society A 269, 353-383.',
    'Shelley, E. et al. (2023). [Full reference as in Potsis (2024), Ch. 3.]',
    'Sill, B.L., Cook, N.J., Blackmore, P.A. (1989). IAWE Aylesbury Comparative Experiment: preliminary results of wind tunnel comparisons. Journal of Wind Engineering and Industrial Aerodynamics 32, 285-302.',
    'Simiu, E., Scanlan, R.H. (1996). Wind Effects on Structures, 3rd ed. Wiley, New York.',
    'Stathopoulos, T. (1997). Computational wind engineering: past achievements and future challenges. Journal of Wind Engineering and Industrial Aerodynamics 67-68, 509-532.',
    'Stathopoulos, T. BLDG 6071 Wind Engineering, course notes, Lectures 1 to 5. Department of Building, Civil and Environmental Engineering, Concordia University, Montreal.',
    'Stathopoulos, T., Surry, D., Davenport, A.G. (1979). Internal pressure characteristics of low-rise buildings due to wind action. Proceedings of the 5th International Conference on Wind Engineering, Fort Collins, Pergamon, 451-463.',
    'Tieleman, H.W. (1992). Problems associated with flow modelling procedures for low-rise structures. Journal of Wind Engineering and Industrial Aerodynamics 41-44 [pages to be checked].',
    'Tieleman, H.W. (2003). Wind tunnel simulation of wind loading on low-rise structures: a review. Journal of Wind Engineering and Industrial Aerodynamics 91, 1627-1649.',
    'Potsis, T., Stathopoulos, T. (2024). Wind induced peak pressures on low-rise building roofs via dynamic terrain computational methodology. Journal of Wind Engineering and Industrial Aerodynamics 245, 105630. https://doi.org/10.1016/j.jweia.2024.105630',
    'Vickery, B.J. (1965). On the flow behind a coarse grid and its use as a model of atmospheric turbulence in studies related to wind loads on buildings. NPL Aero Report 1143, National Physical Laboratory, Teddington.',
    'NIST (2003). NIST aerodynamic database. https://www.nist.gov/el/materials-and-structural-systems-division-73100/nist-aerodynamic-database',
    'Van der Hoven, I. (1957). Power spectrum of horizontal wind speed in the frequency range from 0.0007 to 900 cycles per hour. Journal of Meteorology 14, 160-164.',
]
DROP_V05 = ('ESDU 86010', 'Richards, P.J., Hoxey')  # coherence figure and Silsoe cube no longer cited
CH1_REFS = [r for r in CH1_REFS_V05 if not r.startswith(DROP_V05)] + NEW_REFS
