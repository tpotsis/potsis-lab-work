"""TPU low-rise buildings, 12 x 16 x 24 m (H x B x D) at 1:400: target and surroundings.
Usage: python make_geometry.py <CA: 0|0.1|0.3|0.5> <angle: 90|45> <output folder>
Angle follows the file names of the supervisor's runs: 90 = the 0.04 m side along x."""
import sys
import numpy as np

b, d, h = 0.04, 0.06, 0.03          # x, y, z size of each building (m, model scale)
xc, yc = 1.22, 0.90                 # target centre in the 2 x 1.8 x 0.5 m domain
# CA: spacing in x and y, and half-width of each row (j = 0, 1, 2, ... symmetric).
# 0.1 and 0.5 from the supervisor's STL files, 0.3 recovered from the mesh of run 90_03.
LAYOUT = {0.0: None,
          0.1: ((0.1265, 0.1897), [2, 1]),
          0.3: ((0.07326, 0.10966), [3, 3, 1]),
          0.5: ((0.05655, 0.0848), [4, 4, 3, 1])}


def centres(ca):
    if LAYOUT[ca] is None:
        return []
    (sx, sy), half = LAYOUT[ca]
    return [(i * sx, j * sy) for j in range(-len(half) + 1, len(half))
            for i in range(-half[abs(j)], half[abs(j)] + 1) if (i, j) != (0, 0)]


def box(cx, cy, ang):
    c, s = np.cos(ang), np.sin(ang)
    R = np.array([[c, -s], [s, c]])
    xy = [R @ (np.array([cx, cy]) + p)
          for p in ((-b / 2, -d / 2), (b / 2, -d / 2), (b / 2, d / 2), (-b / 2, d / 2))]
    v = np.array([[x + xc, y + yc, z] for z in (0, h) for x, y in xy])
    quads = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return [v[[q[0], q[1], q[2]]] for q in quads] + [v[[q[0], q[2], q[3]]] for q in quads]


def write(path, name, tris):
    with open(path, "w") as f:
        f.write(f"solid {name}\n")
        for t in tris:
            n = np.cross(t[1] - t[0], t[2] - t[0])
            n = n / np.linalg.norm(n)
            f.write("facet normal %.8g %.8g %.8g\nouter loop\n" % tuple(n))
            for p in t:
                f.write("vertex %.8g %.8g %.8g\n" % tuple(p))
            f.write("endloop\nendfacet\n")
        f.write(f"endsolid {name}\n")


if __name__ == "__main__":
    ca, ang, out = float(sys.argv[1]), np.radians(90 - float(sys.argv[2])), sys.argv[3]
    write(out + "/target.stl", "target", box(0, 0, ang))
    cs = centres(ca)
    if cs:
        write(out + "/surroundings.stl", "surroundings", [t for x, y in cs for t in box(x, y, ang)])
    print("target + %d surrounding buildings" % len(cs))
