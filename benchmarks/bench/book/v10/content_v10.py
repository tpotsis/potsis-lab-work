# -*- coding: utf-8 -*-
"""CWE v0.10 content = v0.9 content with the supervisor's changes of 2026-12-28 00:50Z:
- Fig 1.7: recreated from the Stathopoulos course notes (BLDG 6071 Lecture 3, slides 49-50 and 52-53).
- Fig 1.14: drawn from the TPU low-rise 45 deg .mat (supervisor 01:00Z), taps 106 and 85, inset box.
- Fig 2.4 (Kolmogorov) removed: covered by Fig 2.3.
- Fig 2.5: drawn from Jimi's wind tunnel time series (Urban_PO).
- Fig 2.11 removed; one sentence in the text announces a discussion of LES_IQ, "(potential figure to include)".
- References: entries that are in the PhD thesis (Potsis 2024) are copied from its reference list (build_v10.py).
Chapter 2 renumbering v0.9 -> v0.10: 2.5->2.4, ..., 2.10->2.9, 2.12->2.10, ..., 2.21->2.19.
"""
import sys
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v09')
import content_v09 as c9  # noqa: E402

PNG10 = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v10/figures/png/'

FIG17 = ('fig', '1.7', 'Extreme value analysis of annual maximum wind speeds',
         PNG10 + 'fig1_07_gumbel_eva_v1.png',
         'Shows (a) the 19 annual maximum hourly mean speeds of Sydney on a Gumbel plot with the Type I fit '
         '(mode U = 14.0 m/s, dispersion 1/a = 1.68 m/s, V_R = 14 + 1.68 ln R) and (b) the probability that the design '
         'speed is exceeded during the life of a structure, 64 % for a 50-year wind over 50 years and 18 % over 10 years; '
         'it connects the wind climate to the design speed and introduces the extreme value method used again for '
         'peak pressures.',
         'Redrawn after Stathopoulos, BLDG 6071 Wind Engineering course, Lecture 3 (annual maximum hourly wind speeds '
         'at Observatory Hill, Sydney, 1950-1969; Gumbel plot; probability of exceeding the design wind speed); '
         'method of Gumbel (1958).')

FIG25 = ('fig', '2.5', 'Autocorrelation and integral scale of a wind tunnel velocity record',
         PNG10 + 'fig2_05_autocorrelation_integral_scale_v1.png',
         'Shows (a) the longitudinal velocity fluctuation at z = 20 mm (10 m full scale), (b) its autocorrelation, whose '
         'area up to the first zero gives the integral time scale T_u = 24 ms and, with Taylor’s hypothesis, '
         'L_u = U T_u = 0.15 m (73 m full scale), and (c) L_u at all measured heights; it shows how the length scales '
         'of Section 1.3 and the inflow targets of Chapter 3 are obtained from a record.',
         'Drawn for this book from wind tunnel data of the authors (Concordia boundary layer wind tunnel, urban exposure, '
         'Cobra probe, 1000 Hz, 92.5 s per height, length scale 1:500; Potsis and Stathopoulos 2026); method after '
         'Pope (2000), Ch. 3.')

FIG114 = ('fig', '1.14', 'Pressure time series, peak factor and non-Gaussian peaks',
          PNG10 + 'fig1_14_tpu_lowrise_45deg_cp_v2.png',
          'Shows the Cp time series and probability densities of two taps on a flat-roof low-rise building at 45 deg: '
          'tap 106 on the windward wall near the windward edge (mean 0.62, rms 0.53, peak 2.53, peak factor g = 3.6, '
          'skewness -0.24, close to Gaussian) and tap 85 at the windward roof corner, under the separated flow '
          '(mean -0.64, rms 0.36, peak -5.39, g = 13.1, skewness -2.74, kurtosis 21); it explains the peak factor of '
          'the course and why LES, not RANS, is needed for cladding loads.',
          'Drawn for this book from the TPU Aerodynamic Database (Tokyo Polytechnic University), low-rise building, '
          'flat roof, D x B x H = 24 x 16 x 8 m (full scale), wind direction 45 deg, 600 s full scale at 15 Hz, '
          'Cp referenced to the mean wind pressure at roof height.')

LESIQ = ('b', 'A discussion of the LES quality index LES_IQ of Celik et al. (2005) follows here (potential figure to include).')


def _renum2(num):
    c, n = num.split('.')
    n = int(n)
    if c != '2' or n < 4:
        return num
    return '2.%d' % (n - 1 if n < 11 else n - 2)


# ---------- Chapter 1 ----------
CH1 = []
for it in c9.CH1:
    if it[0] == 'fig' and it[1] == '1.7':
        it = FIG17
    elif it[0] == 'fig' and it[1] == '1.14':
        it = FIG114
    CH1.append(it)
CH1[1] = ('legend', CH1[1][1].replace('Reading key for v0.9', 'Reading key for v0.10'))
CH1_REFS = c9.CH1_REFS

# ---------- Chapter 2 ----------
CH2 = []
for it in c9.CH2:
    if it[0] == 'fig' and it[1] in ('2.4', '2.11'):
        if it[1] == '2.11':
            CH2.append(LESIQ)
        continue
    if it[0] == 'fig' and it[1] == '2.5':
        it = FIG25
    if it[0] == 'fig':
        it = ('fig', _renum2(it[1])) + tuple(it[2:])
    it = tuple(v.replace('cut-offs of Figure 2.7', 'cut-offs of Figure 2.6') if isinstance(v, str) else v for v in it)
    CH2.append(it)
# Fig 2.4 (ex 2.5) cites Potsis and Stathopoulos (2026) in its source line: the entry must be in the Ch2 list too.
CH2_EXTRA_REFS = list(c9.CH2_EXTRA_REFS) + [r for r in CH1_REFS if '106295' in r]
PREFACE = c9.PREFACE
