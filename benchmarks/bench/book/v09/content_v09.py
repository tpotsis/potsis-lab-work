# -*- coding: utf-8 -*-
"""CWE v0.9 content = v0.8 content with the supervisor's changes of 2026-12-28 00:28Z:
- Ch1: the v0.8 wind tunnel time-series figure is removed; the previous figure (Van der Hoven 1957 spectrum,
  as in v0.7) is back in its place (numbered 1.4 in the v0.8 numbering).
- Preface: short reference to the anonymous engineer of the Brighton Chain Pier (1836) + Figure P.1 (build_v09.py).
- Reference Potsis and Stathopoulos (2026) JWEIA 268, 106295 kept (confirmed by the supervisor 00:29Z).
Nothing else changed.
"""
import sys
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v07')
sys.path.insert(0, '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v08')
import content_v07 as c7  # noqa: E402
import content_v08 as c8  # noqa: E402

OLD15 = next(it for it in c7.CH1 if it[0] == 'fig' and it[1] == '1.5')
CH1 = []
for it in c8.CH1:
    if it[0] == 'fig' and 'fig1_05_wt_time_series_z10m_v2.png' in (it[3] or ''):
        it = ('fig', it[1]) + tuple(OLD15[2:])
    CH1.append(it)
CH1[1] = ('legend', CH1[1][1].replace('Reading key for v0.8', 'Reading key for v0.9'))
CH1_REFS = c8.CH1_REFS
CH2 = c8.CH2
CH2_EXTRA_REFS = c8.CH2_EXTRA_REFS

PNG9 = '/media/leonwang/WD5/Theodore/potsis-scratch/potsis-lab/benchmarks/book/v09/figures/png/'
PREFACE = [
    ('p', 'Wind engineering starts with a failure. On 20 November 1836, in a storm, the third span of the Chain Pier '
          'at Brighton, England, undulated and gave way. An anonymous engineer sketched how the deck moved just before '
          'the collapse and how the span looked after it (Figure P.1). It is one of the first documented wind-induced '
          'failures of a structure, and one of the first records of a wind effect made by an engineer.'),
    ('p', 'That engineer did what this book asks of its reader: observe the effect of the wind, record it and try to '
          'explain it. The sketch is the motivation of this book and a reference for the rest of the engineering '
          'community: a structure is safe only when the wind and its effects on it are understood.'),
    ('fig', 'P.1', 'The third span of the Brighton Chain Pier before and after it gave way in the storm of 20 November 1836',
     PNG9 + 'figP_01_brighton_chain_pier_1836.png',
     'Shows the undulation of the deck just before the failure (top) and the span after it gave way (bottom); one of the '
     'first documented wind-induced failures of a structure.',
     'Sketches by an anonymous engineer, 1836; as reproduced in Holmes (2003), Wind Loading of Structures.'),
]
