#!/usr/bin/env python3
"""init_U.py <case>: set 0/U to the it8 initial profile U(z) (0_DTv2_D23_it8, the target mean
profile per z level of the D23 mesh) on the building mesh cells, from 0/Cz (postProcess
-func writeCellCentres). Linear interpolation in z; constant above the top level."""
import sys, re
import numpy as np
case = sys.argv[1]
def field(path, vec):
    raw = open(path).read()
    m = re.search(r"internalField\s+nonuniform\s+List<\w+>\s*\n?(\d+)\s*\n?\(", raw)
    n = int(m.group(1)); s = m.end()
    e = raw.index("\n)", s)
    txt = raw[s:e].replace("(", " ").replace(")", " ")
    a = np.array(txt.split(), dtype=float)
    return a.reshape(n, 3) if vec else a
nz, nxy = 60, 28210
zc = np.array([0.00023, 0.000735, 0.001338, 0.002058, 0.002919, 0.003947, 0.005175, 0.006642, 0.008394, 0.010488, 0.012989, 0.015977, 0.019546, 0.02381, 0.028903, 0.034988, 0.042257, 0.050941, 0.061314, 0.073706, 0.08851, 0.106195, 0.127322, 0.150322, 0.173322, 0.196322, 0.219322, 0.242322, 0.265322, 0.288322, 0.311322, 0.334322, 0.357322, 0.380322, 0.403322, 0.426322, 0.449322, 0.472322, 0.495322, 0.518322, 0.541322, 0.564322, 0.587322, 0.611472, 0.638037, 0.667258, 0.699402, 0.73476, 0.773654, 0.816437, 0.863498, 0.915266, 0.972211, 1.034849, 1.103752, 1.179545, 1.262918, 1.355491, 1.453294, 1.551098])
u0 = np.array([5.6402, 5.6402, 5.6402, 5.6402, 5.6402, 5.9581, 6.3467, 6.6383, 6.9735, 7.3097, 7.5847, 7.7883, 8.1207, 8.3186, 8.5266, 8.686, 8.8475, 9.005, 9.0557, 9.4545, 9.5269, 9.7483, 9.9385, 10.3061, 10.5809, 10.7729, 10.9557, 11.1368, 11.2415, 11.3081, 11.4213, 11.5827, 11.7194, 11.8034, 11.882, 11.9294, 11.9767, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781, 11.9781])
import os
cz = field(f"{case}/0/Cz", False) if os.path.exists(f"{case}/0/Cz") else field(f"{case}/0/C", True)[:, 2]
u = np.interp(cz, zc, u0)
src = open(f"{case}/0/U").read()
i = src.index("internalField")
j = src.index(";", i)
body = "internalField   nonuniform List<vector>\n%d\n(\n" % len(u) + "\n".join("(%.4f 0 0)" % v for v in u) + "\n)\n"
open(f"{case}/0/U", "w").write(src[:i] + body + src[j:])
print(f"0/U: {len(u)} cells, U from {u.min():.3f} to {u.max():.3f} m/s")
