"""Compare the generated buildings with the supervisor's STL files (corner points)."""
import numpy as np
import make_geometry as g

T = "/project/6076309/potsis/Migrate/MeshBirthNITPU/constant/triSurface/"


def read(f):
    t = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    return np.frombuffer(open(T + f, "rb").read()[84:], dtype=t)["v"].reshape(-1, 3)


for f, ca, a in (("NITPU_121624_45_A00.stl", 0, 45), ("NITPU_121624_90_A00.stl", 0, 90),
                 ("NITPU_IUC_45_A01.stl", .1, 45), ("NITPU_IUC_90_A01.stl", .1, 90),
                 ("NITPU_IUC_45_A05.stl", .5, 45), ("NITPU_IUC_90_A05.stl", .5, 90)):
    A, r = read(f), np.radians(90 - a)
    B = np.array([t for x, y in (g.centres(ca) or [(0, 0)]) for t in g.box(x, y, r)]).reshape(-1, 3)
    D = np.linalg.norm(A[:, None] - B[None], axis=2)
    print(f, len(A), len(B), "max corner distance %.5f m" % max(D.min(0).max(), D.min(1).max()))
