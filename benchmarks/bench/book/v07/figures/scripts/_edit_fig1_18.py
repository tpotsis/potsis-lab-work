"""One-off: turn the copied v4 wind tunnel script into v5 (supervisor 2026-12-25 18:37Z)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f = 'fig1_18_wind_tunnel_v5.py'
s = open(f).read()
rep = [
    ('Roughness sizes and layout schematic. Fetch drawn with a break (2.4 to 8.4 m not drawn); all dimensions true."""',
     'Roughness sizes and layout schematic. Fetch drawn with a break (2.4 to 7.2 m not drawn).\n'
     'v5 (supervisor, 2026-12-25 18:37Z): the STL must sit fully inside the tunnel with about 1 m left to the end, and be\n'
     'coloured as in ParaView. The 1.80 m model disc is now centred 1.90 m before the end (downstream edge 1.00 m from the\n'
     'outlet); stations PO, A, B, C, EP keep their spacing relative to C and the roughness fetch ends 0.40 m before PO.\n'
     'Model drawn as a ParaView default solid surface (white, key light near the camera, no edges)."""'),
    ('PO = 10.0\n', 'XC = 12.0 - 1.0 - 0.9                      # model disc centre: downstream edge 1.00 m from the end\n'
                    'PO = XC - 1.25\nRL = PO - 0.40                             # end of the roughness fetch\n'),
    ('XC = ST["C"]\nB0, B1 = 2.4, 8.4', 'B0, B1 = 2.4, 7.2'),
    ('A.set_xlim(-2.75, 7.45)', 'A.set_xlim(-2.75, 8.65)'),
    ('        x = b * 1.2 + 0.15 + i * 0.28\n', '        x = b * 1.2 + 0.15 + i * 0.28\n        if x + s > RL:\n            continue\n'),
    ('np.zeros_like(th)), fc="#b4b4b4"', 'np.zeros_like(th)), fc="#8c8c8c"'),
    ('light = np.array([-0.5, -0.6, 0.8]); light /= np.linalg.norm(light)\nsh = 0.55 + 0.45 * np.clip(nrm @ light, 0, 1)\n'
     'base = np.array([0.93, 0.78, 0.68])',
     'light = np.array([-0.35, -0.75, 0.55]); light /= np.linalg.norm(light)   # ParaView-like key light near the camera\n'
     'sh = 0.25 + 0.75 * np.clip(nrm @ light, 0, 1)\nbase = np.array([1.0, 1.0, 1.0])                 # ParaView default solid colour (white)'),
    ('ec=col * [0.9, 0.9, 0.9, 1], lw=0.12, zorder=4)', 'ec=col, lw=0.1, zorder=4)'),
    ('xp = PO - 1.0\n', 'xp = PO - 1.6\n'),
    ('A.text(X - 0.55, Y, "turntable 1.80 m,', 'A.text(X - 0.1, Y, "turntable 1.80 m,'),
    ('A.text(2.35, 2.62,', 'A.text(2.95, 2.62,'),
    ('dim(0, 9.6, -0.62, "9.60 m, 8 blocks of roughness")', 'dim(0, RL, -0.62, "roughness fetch")\ndim(XC + 0.9, 12.0, -0.30, "1.00 m")'),
    ('save(fig, "fig10_wind_tunnel_v4")', 'save(fig, "fig1_18_wind_tunnel_v5")'),
]
for a, b in rep:
    assert a in s, a[:70]
    s = s.replace(a, b)
open(f, 'w').write(s)
print('ok')
