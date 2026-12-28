"""Fig 1.14 v3 (book v0.11): (a, b) windward wall tap 104 at wind 0 deg (normal to wall 1);
(c, d) roof corner tap 85 at wind 45 deg (unchanged from v2).
TPU low-rise database, flat roof, D x B x H = 24 x 16 x 8 m (full scale).
Data: .mat files from the supervisor (time_series_of_point_wind_pressure_<angle>.mat), 15 Hz, 600 s full scale,
Usage: python3 fig1_14_tpu_lowrise_cp.py <0 deg .mat>  (the 45 deg file path is fixed below).
Cp referenced to the mean wind pressure at roof height.
Tap map (TPU): surfaces 1-4 are walls unfolded around the roof (surface 5). Surfaces 1 and 2 carry
positive mean Cp, so the wind comes from the corner of surfaces 1 (x = -12) and 2 (y = -8).
Height of a wall tap: the strip row next to the roof is the eave row. Checked against the supervisor's
probesTPU of the TPU 12x16x24 building (benchmarks/04_tpu_lowrise_12x16x24/variants/CA00_45/probesTPU):
every wall is numbered from the eave row down, and its stagger pattern is the one of the strip row next to the roof.
"""
import json
import os
import sys
import numpy as np
import scipy.io as sio
from scipy import stats
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from bookstyle import BLUE, ORANGE, INK, INK2, LIGHT, save  # noqa: E402

MAT45 = ('/media/leonwang/WD5/Theodore/potsis-lab/students/benchmarks/labdata/students/benchmarks/thread/files/'
         '20261228-010007-time_series_of_point_wind_pressure_45.mat')
MAT0 = sys.argv[1]


def load(path, angle):
    m = sio.loadmat(path)
    assert float(m['Wind_direction_angle'][0, 0]) == angle, (path, m['Wind_direction_angle'])
    assert str(m['Roof_type'][0]).strip() == 'flat roof'
    dims = tuple(float(m[k][0, 0]) for k in ('Building_depth', 'Building_breadth', 'Building_height'))
    assert dims == (24.0, 16.0, 8.0), dims
    return m['Location_of_measured_points'], m['Wind_pressure_coefficients'].astype(float), float(m['Sample_frequency'][0, 0])


DATA = {0: load(MAT0, 0), 45: load(MAT45, 45)}
D, B, H = 24.0, 16.0, 8.0


# Wall 1 strip spans x = -30..-22; eave next to the roof (x = -22), ground at x = -30
def wall1_z(x):
    return H + 22.0 + x  # x = -23 -> z = 7 m ... x = -29 -> z = 1 m


YLIM = {104: None, 85: (-7.5, 1.6)}
TAPS = [(104, 0, 'Tap 104, windward wall, wind 0° (stagnation region)', BLUE),
        (85, 45, 'Tap 85, roof, windward corner, wind 45° (separation)', ORANGE)]


def proj(p, az=np.deg2rad(245.0), el=np.deg2rad(30.0)):
    """Axonometric projection; viewer in front of wall 2 (y = -B/2), a little to the -x side, looking down by el."""
    d = np.array([-np.cos(az), -np.sin(az), 0.0])  # horizontal viewing direction (into the page)
    r = np.array([d[1], -d[0], 0.0])               # screen right
    p = np.asarray(p, float)
    return np.array([p @ r, p[2] * np.cos(el) + (p @ d) * np.sin(el)])


def inset_box(ax, tap_pos, colour, angle):
    a, b, h = D / 2, B / 2, H
    P = lambda x, y, z: proj((x, y, z))  # noqa: E731
    faces = [([(-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h)], '#f0f0f0'),
             ([(-a, -b, 0), (-a, b, 0), (-a, b, h), (-a, -b, h)], '#cfcfcf'),
             ([(-a, -b, 0), (a, -b, 0), (a, -b, h), (-a, -b, h)], '#e0e0e0')]
    for pts, fc in faces:
        ax.add_patch(Polygon([P(*q) for q in pts], closed=True, fc=fc, ec=INK2, lw=0.6))
    # wind arrow toward the windward corner, along the 45 deg direction (+x, +y), at roof height
    if angle == 45:   # toward the windward corner of walls 1 and 2
        u = np.array([1.0, 1.0]) / np.sqrt(2)
        tgt = np.array([-a, -b])
    else:             # 0 deg: normal to wall 1 (x = -D/2), aimed at its centre
        u = np.array([1.0, 0.0])
        tgt = np.array([-a, 0.0])
    s0 = tgt - 22 * u
    s1 = tgt - 3 * u
    p0, p1 = P(s0[0], s0[1], h * 0.6), P(s1[0], s1[1], h * 0.6)
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=9, lw=1.2, color=INK, zorder=4))
    # label next to the arrow tail, on the inner side, so it stays clear of the parent axis lines
    ax.text(p0[0] + 1.5, p0[1] - (0.3 if angle == 45 else 1.0), f'wind {angle}°', fontsize=7, ha='left',
            va='center' if angle == 45 else 'top', color=INK)
    # tap
    ax.plot(*P(*tap_pos), 'o', ms=5, mfc=colour, mec=INK, mew=0.6, zorder=5)
    # dimensions
    ax.text(*(P(0, -b, 0) + np.array([0, -0.8])), f'{D:.0f} m', fontsize=6.5, ha='center', va='top', color=INK2)
    ax.text(*(P(-a, 0, h) + np.array([-3.2, 0.6])), f'{B:.0f} m', fontsize=6.5, ha='right', va='bottom', color=INK2)
    ax.text(*(P(a, -b, h / 2) + np.array([0.6, 0])), f'{H:.0f} m', fontsize=6.5, ha='left', va='center',
            color=INK2)
    ax.set_aspect('equal')
    ax.autoscale_view()
    ax.margins(0.05)
    ax.axis('off')


fig, axs = plt.subplots(2, 2, figsize=(6.5, 5.0), gridspec_kw=dict(width_ratios=[2.3, 1]))
rows = []
for k, (n, ang, title, col) in enumerate(TAPS):
    L, CP, fs = DATA[ang]
    t = np.arange(CP.shape[0]) / fs
    assert L[2, n - 1] == n
    x, y, _, s = L[:, n - 1]
    pos = (x, y, H) if s == 5 else (-D / 2, y, wall1_z(x))
    c = CP[:, n - 1]
    mu, sd = c.mean(), c.std()
    pk = c.min() if mu < 0 else c.max()
    g = abs(pk - mu) / sd
    sk, ku = stats.skew(c), stats.kurtosis(c, fisher=False)
    rows.append((n, ang, pos, mu, sd, pk, g, sk, ku))

    ax = axs[k, 0]
    ax.plot(t, c, lw=0.35, color=col)
    ax.axhline(mu, color=INK, lw=0.9, label='mean')
    for v in (mu - sd, mu + sd):
        ax.axhline(v, color=INK, lw=0.7, ls='--')
    i = np.argmin(c) if mu < 0 else np.argmax(c)
    ax.plot(t[i], c[i], 'v' if pk < mu else '^', ms=5, mfc='white', mec=INK, mew=0.8)
    ax.annotate(f'peak {pk:.2f}', (t[i], c[i]), xytext=(6, 0), textcoords='offset points', fontsize=8,
                va='center', color=INK)
    ax.set_xlim(0, t[-1])
    ax.set_ylabel(r'$C_p$')
    ax.set_title(f'({"ac"[k]}) {title}', fontsize=9, loc='left')
    ax.text(0.99, 0.97,
            rf'$\overline{{C_p}}$ = {mu:.2f}, $\sigma$ = {sd:.2f}, $g$ = {g:.1f}',
            transform=ax.transAxes, ha='right', va='top', fontsize=8,
            bbox=dict(fc='white', ec='none', alpha=0.85, pad=1))
    if YLIM[n]:
        ax.set_ylim(*YLIM[n])
    else:  # leave room below the series for the inset
        lo, hi = c.min(), c.max()
        ax.set_ylim(lo - 0.9 * (hi - lo), hi + 0.45 * (hi - lo))
    # inset: box, tap, wind
    ins = ax.inset_axes([0.03, 0.08, 0.36, 0.40])
    ins.patch.set_alpha(0)
    inset_box(ins, pos, col, ang)

    ax = axs[k, 1]
    z = (c - mu) / sd
    bins = np.linspace(z.min(), z.max(), 60)
    hst, e = np.histogram(z, bins=bins, density=True)
    xc = 0.5 * (e[1:] + e[:-1])
    ax.semilogy(xc[hst > 0], hst[hst > 0], 'o', ms=2.5, color=col, label='measured')
    zz = np.linspace(-5, 5, 200) if mu > 0 else np.linspace(-14, 5, 300)
    ax.semilogy(zz, stats.norm.pdf(zz), color=INK, lw=0.9, label='Gaussian')
    ax.set_ylim(1e-5, 1)
    ax.set_xlabel(r'$(C_p-\overline{C_p})/\sigma$')
    ax.set_ylabel('PDF')
    ax.set_title(f'({"bd"[k]}) skewness {sk:.2f}, kurtosis {ku:.1f}', fontsize=9, loc='left')
    if k == 0:
        ax.legend(frameon=False, fontsize=8, loc='upper left' if mu < 0 else 'lower center')
axs[1, 0].set_xlabel('t (s, full scale)')
fig.tight_layout(h_pad=1.0, w_pad=1.0)
save(fig, 'fig1_14_tpu_lowrise_cp_v3')
for r in rows:
    print('tap %d angle %d pos %s mean %.3f std %.3f peak %.3f g %.2f skew %.2f kurt %.2f' % r)

# statistics for the caption (read by book/v11/content_v11.py)
st = {str(r[0]): dict(angle=r[1], z=r[2][2], mean=round(r[3], 2), rms=round(r[4], 2), peak=round(r[5], 2),
                     g=round(r[6], 1), skew=round(r[7], 2), kurt=round(r[8], 1)) for r in rows}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'png', 'fig1_14_tpu_lowrise_cp_v3_stats.json'), 'w') as fh:
    json.dump(st, fh, indent=1)
