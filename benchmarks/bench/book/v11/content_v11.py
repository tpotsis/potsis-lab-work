# -*- coding: utf-8 -*-
"""CWE v0.11 content = v0.10 content with the supervisor's change of 2026-12-28 01:35Z:
- Fig 1.14 v3: first row = tap 104 (windward wall, centre) at wind 0 deg (perpendicular); second row unchanged
  (tap 85, roof corner, 45 deg); wind label of the insets kept inside the axes.
Statistics in the caption are read from figures/png/fig1_14_tpu_lowrise_cp_v3_stats.json (written by the figure script).
"""
import json
import sys
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v10')
import content_v10 as c10  # noqa: E402

PNG11 = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v11/figures/png/'
S = json.load(open(PNG11 + 'fig1_14_tpu_lowrise_cp_v3_stats.json'))
a, b = S['104'], S['85']


def _n(x):
    return '%g' % x


FIG114 = ('fig', '1.14', 'Pressure time series, peak factor and non-Gaussian peaks',
          PNG11 + 'fig1_14_tpu_lowrise_cp_v3.png',
          'Shows the Cp time series and probability densities of two taps on a flat-roof low-rise building: '
          'tap 104 at the centre of the windward wall for wind perpendicular to it (0 deg; mean %s, rms %s, peak %s, '
          'peak factor g = %s, skewness %s, kurtosis %s) and tap 85 at the windward roof corner for wind at 45 deg, '
          'under the separated flow (mean %s, rms %s, peak %s, g = %s, skewness %s, kurtosis %s); it explains the '
          'peak factor of the course and why LES, not RANS, is needed for cladding loads.'
          % (_n(a['mean']), _n(a['rms']), _n(a['peak']), _n(a['g']), _n(a['skew']), _n(a['kurt']),
             _n(b['mean']), _n(b['rms']), _n(b['peak']), _n(b['g']), _n(b['skew']), _n(b['kurt'])),
          'Drawn for this book from the TPU Aerodynamic Database (Tokyo Polytechnic University), low-rise building, '
          'flat roof, D x B x H = 24 x 16 x 8 m (full scale), wind directions 0 and 45 deg, 600 s full scale at 15 Hz, '
          'Cp referenced to the mean wind pressure at roof height.')

CH1 = [FIG114 if (it[0] == 'fig' and it[1] == '1.14') else it for it in c10.CH1]
CH1[1] = ('legend', CH1[1][1].replace('Reading key for v0.10', 'Reading key for v0.11'))
CH1_REFS, CH2, CH2_EXTRA_REFS, PREFACE = c10.CH1_REFS, c10.CH2, c10.CH2_EXTRA_REFS, c10.PREFACE
