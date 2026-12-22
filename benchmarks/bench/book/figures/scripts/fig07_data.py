"""Mean Cp of the TPU high-rise 1:1:2 model (0 deg), full record, per tap. Writes ../data/tpu112_0deg_meanCp_<exp>.csv
Rows: z from top to bottom. Columns: faces 1 to 4 going around the building, 5 taps each (T112_PressureTaps.jpg)."""
import os
import numpy as np
import pandas as pd
D = "/scratch/potsis/TPU112A/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
for f, e in (("TPU_Pressures_112_025_0.txt", "025"), ("TPU_112_016_0.txt", "016")):
    a = pd.read_csv(D + f, sep=r"\s+").to_numpy()
    m = a[:, 1:201].mean(0).reshape(10, 20)
    print(e, a.shape, "t =", a[0, 0], a[-1, 0])
    np.savetxt(os.path.join(OUT, f"tpu112_0deg_meanCp_{e}.csv"), m, delimiter=",", fmt="%.4f")
    print(np.array2string(m, precision=2, suppress_small=True, max_line_width=200))
    print("face means", [round(m[:, 5*i:5*i+5].mean(), 3) for i in range(4)])
