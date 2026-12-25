"""One-off: derive content_v07.py from the copied content_v06.py (supervisor message 2026-12-25 18:37Z).
Changes: all Chapter 1 figures from book/v07/figures/png (scripts in book/v07/figures/scripts), course-slide
placeholders replaced by redrawn figures, Fig 1.12 v2, Fig 1.18 v5, Fig 1.19 from Potsis and Stathopoulos (2024),
source lines rewritten (version notes removed), new references."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f = 'content_v07.py'
s = open(f).read()
CRS_SL = "values read from the original figure as reproduced in ' + CRS + ', "
rep = [
    ('"""Chapter 1 of CWE v0.6: narrative sentences and proposed figures.',
     '"""Chapter 1 of CWE v0.7: narrative sentences and proposed figures.\n\nv0.7 (supervisor, 2026-12-25 18:37Z): every figure redrawn by us in Python from the original, scripts in\nbook/v07/figures/scripts, PNG in book/v07/figures/png; Fig 1.19 reproduced from Potsis and Stathopoulos (2024);\nsources named on every figure; numbered references in order of first citation (builder).\n'),
    ("PNG = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/figures/png/'",
     "PNG = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07/figures/png/'\nEXT = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07/figures/extracted/'"),
    ("('legend', 'Reading key for v0.6.", "('legend', 'Reading key for v0.7."),
    (' Proposed figures marked "course slide, to be redrawn" show the slide only as a placeholder.\'',
     ' All figures are drawn for this book in Python; the source line of each figure names the original. Figures marked [to be drawn] are proposed only.\''),
    # 1.1
    ("'Drawn for this book, after Davenport (1982) and Isyumov (2012); moved from v0.5 Figure 1.11.'",
     "'Drawn for this book after Davenport (1982) and Isyumov (2012).'"),
    ("'Drawn for this book; ' + CRS + ', Lecture 1; Stull (1988). Was v0.5 Figure 1.1.'",
     "'Drawn for this book after Stull (1988) and ' + CRS + ', Lecture 1.'"),
    ("'Profiles drawn for this book over the authors’ city illustration; power-law constants of ASCE 7-98. Was v0.5 Figure 1.2.'",
     "'Drawn for this book: power-law profiles with the constants of ASCE (1998), Commentary Table C6-4, over the city illustration of the authors.'"),
    ("'Drawn for this book; ASCE 7-98, Commentary Table C6-4. Was v0.5 Figure 1.3.'",
     "'Drawn for this book from ASCE (1998), Commentary Table C6-4.'"),
    # 1.5
    ("'Spectrum of the horizontal wind speed over a wide frequency range (Van der Hoven 1957) [new; course slide, to be redrawn]', SL + 'L13_p29.png',",
     "'Spectrum of the horizontal wind speed over a wide frequency range', PNG + 'fig1_05_vanderhoven1957_spectrum_v1.png',"),
    ("'Van der Hoven (1957); ' + CRS + ', Lecture 2. Optional panel (b): Cedar Hill tower 10 min records, October 1961 (same lecture).'",
     "'Redrawn for this book after Van der Hoven (1957); peak positions and relative heights " + CRS_SL + "Lecture 2.'"),
    # 1.6
    ("Proposed change: add the Davenport (1967) curve of the course.',", "',"),
    ("'Drawn for this book; von Kármán (1948); Davenport (1967); wind tunnel data of the authors (Concordia BLWT, empty tunnel, z = 20 mm at 1:500). Was v0.5 Figure 1.4.'",
     "'Drawn for this book: von Kármán (1948) spectrum and wind tunnel data of the authors (Concordia boundary layer wind tunnel, empty tunnel, z = 20 mm at 1:500; Potsis and Stathopoulos 2022).'"),
    # 1.7
    ("'Gust duration curve: ratio of the t-second speed to the hourly mean [new; course slide, to be redrawn]', SL + 'L13_p40.png',",
     "'Gust duration curve: ratio of the t-second speed to the hourly mean', PNG + 'fig1_07_durst1960_gust_duration_v1.png',"),
    ("'Durst (1960); ' + CRS + ', Lecture 3. To be redrawn from Durst (1960) or the ASCE 7 commentary.'",
     "'Redrawn for this book after Durst (1960), non-hurricane winds; " + CRS_SL + "Lecture 3.'"),
    # 1.8
    ("'Proposed: Gumbel (1958); ' + CRS + ', Lecture 3; annual maxima from Environment and Climate Change Canada (station to be chosen, e.g. Montreal-Trudeau). Was v0.5 Figure 1.6.'",
     "'Proposed: method of Gumbel (1958) as in ' + CRS + ', Lecture 3; annual maxima from Environment and Climate Change Canada (station to be chosen, e.g. Montreal-Trudeau).'"),
    # 1.9
    ("'Drawn for this book; TPU Aerodynamic Database (high-rise building 1:1:2, wind normal to the face). Was v0.5 Figure 1.8.'",
     "'Drawn for this book from the TPU Aerodynamic Database (Tokyo Polytechnic University), high-rise building 1:1:2, wind normal to the face.'"),
    # 1.10
    ("'Effect of Reynolds number, corner radius and roughness on the drag of circular and square sections [new; course slide, to be redrawn]', SL + 'L45_p10.png',",
     "'Effect of Reynolds number, corner radius and roughness on the drag of circular and square sections', PNG + 'fig1_10_scruton1971_cd_re_v1.png',"),
    ("'Scruton and Rogers (1971); ' + CRS + ', Lectures 4-5.'",
     "'Redrawn for this book after Scruton and Rogers (1971); " + CRS_SL + "Lectures 4-5.'"),
    # 1.11
    ("'Flow pattern and pressures on a cube in uniform flow and in a boundary layer (Baines 1963) [new; course slides, to be redrawn]', SL + 'L45_p15.png',",
     "'Mean pressure coefficients on a cube in a uniform flow and in a boundary layer', PNG + 'fig1_11_baines1963_cube_v1.png',"),
    ("'Shows the windward Cp of 0.99 in uniform flow against 0.7 in the boundary layer and the different roof and side suctions (flow pattern of the wall on the slide before); it shows",
     "'Shows the windward Cp of 0.99 in uniform flow against 0.7 in the boundary layer and the different roof, side and leeward suctions; it shows"),
    ("'Baines (1963); ' + CRS + ', Lectures 4-5 (slides 12, 13 and 15). Proposed layout: (a) flow pattern of the wall in a boundary layer, (b) cube Cp uniform, (c) cube Cp boundary layer.'",
     "'Redrawn for this book after Baines (1963) as unfolded cubes with the Cp values printed on the original (isobars not redrawn); " + CRS_SL + "Lectures 4-5.'"),
    # 1.12
    ("'Wind load on a house in nature and on its model in boundary layers of different roughness (Jensen 1965) [course slide; to be redrawn]', PNG + 'fig1_12_jensen1965_house_course_slide.png',",
     "'Pressures on a house at full scale and on its model in boundary layers of different roughness', PNG + 'fig1_12_jensen1965_house_v2.png',"),
    ("'Jensen and Franck (1965); ' + CRS + ', Lectures 4-5 (slide 21). Values on the figure are legible and can be redrawn in the book style.'",
     "'Redrawn for this book after Jensen and Franck (1965) from the Cp values printed on the original; " + CRS_SL + "Lectures 4-5.'"),
    # 1.13
    ("'Drawn for this book, after ' + CRS + ', Lectures 4-5 (interaction of a building with the oncoming flow). Was v0.5 Figure 1.7.'",
     "'Drawn for this book after ' + CRS + ', Lectures 4-5 (interaction of a building with the oncoming flow).'"),
    # 1.14
    ("'Drawn for this book; (a) after Lyn et al. (1995); (b), (c) TPU Aerodynamic Database. Was v0.5 Figure 1.10.'",
     "'Drawn for this book: (a) after Lyn et al. (1995); (b), (c) from the TPU Aerodynamic Database (Tokyo Polytechnic University), 1:1:2 building, 0 deg.'"),
    # 1.15
    ("'Proposed: TPU Aerodynamic Database (1:1:2, 0 deg, same record as Figure 1.14). Was v0.5 Figure 1.9.'",
     "'Proposed: TPU Aerodynamic Database (Tokyo Polytechnic University), 1:1:2 building, 0 deg, same record as Figure 1.14.'"),
    # 1.16
    ("'Spectral procedure from gust to response (Davenport 1967) [new; course slide, to be redrawn]', SL + 'L45_p55.png',",
     "'Spectral procedure from gust to response', PNG + 'fig1_16_davenport1967_spectral_chain_v1.png',"),
    ("'Davenport (1967); ' + CRS + ', Lectures 4-5.'",
     "'Redrawn for this book after Davenport (1967) as reproduced in ' + CRS + ', Lectures 4-5; curves computed from the von Kármán (1948) spectrum, an aerodynamic admittance of the Vickery (1965) form and a single-degree-of-freedom mechanical admittance.'"),
    # 1.17
    ("'Full-scale and wind tunnel pressure coefficients on the Texas Tech building (Tieleman 1992) [new; course slide, to be redrawn]', SL + 'L45_p24.png',",
     "'Full-scale and wind tunnel pressure coefficients on the Texas Tech building', PNG + 'fig1_17_tieleman1992_ttu_v1.png',"),
    ("'Tieleman (1992); ' + CRS + ', Lectures 4-5. Alternative: Commerce Court (Dalgliesh 1975), slide 25.'",
     "'Redrawn for this book after Tieleman (1992), full scale and CSU wind tunnel (UWO points of the original not redrawn); " + CRS_SL + "Lectures 4-5.'"),
    # 1.18
    ("PNG + 'fig10_wind_tunnel_v3.png',", "PNG + 'fig1_18_wind_tunnel_v5.png',"),
    ("'Drawn for this book after Potsis and Stathopoulos (2022), Fig. 1 (CC BY); Stathopoulos (1984); ' + CRS + ', Lectures 4-5. Was v0.5 Figure 1.13.'",
     "'Drawn for this book after Potsis and Stathopoulos (2022), Fig. 1 (CC BY), and Stathopoulos (1984); Montreal city model from the open data set of the authors (1:500 STL). Roughness layout schematic; fetch shortened in the drawing.'"),
    # Table 1.2
    ("'After Cermak (1971) and ASCE/SEI 49-21. Was v0.5 Table 1.1.'", "'After Cermak (1971) and ASCE (2022).'"),
    # 1.19
    ("('fig', '1.19', 'Inter-facility scatter of pressure coefficients', PNG + 'fig09_fullscale_comparison_v1.png',\n     'Shows mean, rms and peak Cp of the same 1:1:2 building from the TPU and Concordia wind tunnels and from LES-DT; it gives the size of the experimental scatter that sets the target accuracy of CWE.',\n     'Drawn for this book; TPU Aerodynamic Database; Concordia wind tunnel and LES-DT data of the authors (1:1:2, 0 deg, row z/H = 0.65). Was v0.5 Figure 1.14.'),",
     "('fig', '1.19', 'Mean and peak pressure coefficients on the roof of a low-rise building from two wind tunnels and LES', EXT + 'potsis_stathopoulos_2024_jweia_fig16.png',\n     'Shows the mean (top) and peak (bottom) roof Cp of the same low-rise building from the NIST and Concordia (CWT) wind tunnels and from LES with the Dynamic Terrain inflow, wind normal to the long side, open exposure; the two experiments differ as much as the LES differs from either, which is the threshold of accuracy discussed in this section.',\n     'Reproduced from Potsis and Stathopoulos (2024), Fig. 16; NIST data from the NIST aerodynamic database (NIST 2003). Permission of the publisher (Elsevier) to be confirmed before publication.'),"),
    # 1.20
    ("'Drawn for this book; (a) downburst profile of Wood et al. (2001); (b) Rankine and Burgers-Rott vortex models. Was v0.5 Figure 1.15.'",
     "'Drawn for this book: (a) downburst profile of Wood et al. (2001); (b) Rankine and Burgers-Rott vortex models (Burgers 1948; Rott 1958).'"),
    # refs
    ("    'Van der Hoven, I. (1957).",
     "    'Potsis, T., Stathopoulos, T. (2024). Wind induced peak pressures on low-rise building roofs via dynamic terrain computational methodology. Journal of Wind Engineering and Industrial Aerodynamics 245, 105630. https://doi.org/10.1016/j.jweia.2024.105630',\n"
     "    'Vickery, B.J. (1965). On the flow behind a coarse grid and its use as a model of atmospheric turbulence in studies related to wind loads on buildings. NPL Aero Report 1143, National Physical Laboratory, Teddington.',\n"
      "    'NIST (2003). NIST aerodynamic database. https://www.nist.gov/el/materials-and-structural-systems-division-73100/nist-aerodynamic-database',\n"
     "    'Van der Hoven, I. (1957)."),
]
for a, b in rep:
    assert a in s, a[:80]
    s = s.replace(a, b)
open(f, 'w').write(s)
print('ok')
