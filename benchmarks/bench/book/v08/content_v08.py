# -*- coding: utf-8 -*-
"""CWE v0.8 content = v0.7 content with the supervisor's changes of 2026-12-28 00:10Z:
- Ch1: Fig 1.4 (ABL wind characteristics, ASCE 1998) removed completely; Fig 1.5 redrawn from the wind tunnel
  velocity time series at z = 10 m full scale (Urban_PO, Potsis and Stathopoulos 2026); later figures renumbered.
- Ch2: Fig 2.7 (stagnation-point anomaly) removed, the text on the models and their problems kept;
  Fig 2.8 = v3 with DNS (cycle 20); later figures renumbered.
- All tables with all borders (done in build_v08.py).
Mapping v0.7 -> v0.8: Ch1 1.5->1.4 (new), 1.6->1.5, ..., 1.20->1.19; Ch2 2.8->2.7, ..., 2.22->2.21.
"""
import sys
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07')
import content_v07 as c7  # noqa: E402

PNG8 = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v08/figures/png/'

NEW_FIG15 = ('fig', '1.5', 'Longitudinal wind velocity at z = 10 m (full scale) measured in the boundary layer wind tunnel',
             PNG8 + 'fig1_05_wt_time_series_z10m_v2.png',
             'Shows about 4 h (full scale) of the longitudinal velocity at z = 10 m with its 10 min and 1 h means, and a 10 min window with the mean, the standard deviation and the peak 3 s gust; the 10 min means stay within 2.4 % (rms) of the record mean, which is the stationarity behind the averaging times of codes, wind tunnels and LES records.',
             'Drawn for this book from wind tunnel data of the authors (Concordia boundary layer wind tunnel, urban exposure, Cobra probe, z = 20 mm at 1:500 = 10 m full scale, 1000 Hz; Potsis and Stathopoulos 2026). Full-scale time from the length scale 1:500 and a full-scale mean speed of 20 m/s at z = 10 m.')

REF_2026 = 'Potsis, T., Stathopoulos, T. (2026). Wind flow and wind loading by using the Dynamic Terrain approach. Journal of Wind Engineering and Industrial Aerodynamics 268, 106295. https://doi.org/10.1016/j.jweia.2025.106295'


def _renum(num, chap, removed):
    c, n = num.split('.')
    n = int(n)
    return '%s.%d' % (c, n - 1) if c == chap and n > removed else num


def _fix(item, chap, removed, repl):
    it = list(item)
    if it[0] in ('fig', 'tab', 'tabnew'):
        it[1] = _renum(it[1], chap, removed) if it[0] == 'fig' else it[1]
    for k, v in enumerate(it):
        if isinstance(v, str):
            for a, b in repl:
                v = v.replace(a, b)
            it[k] = v
    return tuple(it)


# ---------- Chapter 1 ----------
CH1_REPL = [('until the profiles of Figure 1.4 are matched', 'until the target profiles of Table 1.1 are matched'),
            ('same record as Figure 1.14', 'same record as Figure 1.13')]
CH1 = []
for it in c7.CH1:
    if it[0] == 'fig' and it[1] == '1.4':
        continue
    if it[0] == 'fig' and it[1] == '1.5':
        it = NEW_FIG15
    CH1.append(_fix(it, '1', 4, CH1_REPL))
CH1[1] = ('legend', CH1[1][1].replace('Reading key for v0.7', 'Reading key for v0.8'))
CH1_REFS = c7.CH1_REFS + [REF_2026]

# ---------- Chapter 2 ----------
CH2_REPL = [('measured spectrum of Figure 1.4', 'measured spectrum of Figure 1.5'),
            ('from the record of Figure 1.4', 'from the record of Figure 1.5'),
            ('links Figure 1.4 to Figure 2.3', 'links Figure 1.5 to Figure 2.3'),
            ('length scales of Figure 1.3', 'length scales of Section 1.3'),
            ('record of Figure 1.4 (Cobra probe', 'record of Figure 1.5 (Cobra probe'),
            ('cut-offs of Figure 2.8', 'cut-offs of Figure 2.7')]
CH2 = []
for it in c7.CH2:
    if it[0] == 'fig' and it[1] == '2.7':
        continue
    if it[0] == 'fig' and it[1] == '2.8':
        it = ('fig', '2.8', 'Decomposition of the energy spectrum in RANS, URANS, LES and DNS',
              PNG8 + 'fig2_08_spectrum_decomposition_v3.png',
              'Shows which part of the spectrum is resolved and which is modelled in RANS, URANS, LES and DNS; it is the single picture that defines the four approaches.',
              'Redrawn after Sagaut (2006), Figs. 1.1 to 1.3; row (d) DNS added for this book.')
    CH2.append(_fix(it, '2', 7, CH2_REPL))
CH2_EXTRA_REFS = c7.CH2_EXTRA_REFS
