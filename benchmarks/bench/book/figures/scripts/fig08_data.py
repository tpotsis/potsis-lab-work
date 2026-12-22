"""Across-wind force coefficient of the TPU high-rise 1:1:2 model (0.1 x 0.1 x 0.2 m), 0 deg, file 025.
Method of the supervisor (TPU112A/compare_base_all.py): tap order row*20 + face*5 + col, faces 0 windward,
1 and 3 sides, 2 leeward; tributary area (B/5)(H/10); U_H = 10.96 m/s; 1000 Hz.
C_L = sum (Cp_face3 - Cp_face1) A_trib / (B H), C_D the same with faces 0 and 2.
Writes ../data/tpu112_0deg_CL_025.csv (t, C_D, C_L) and ../data/tpu112_0deg_CL_psd_025.csv (f B/U_H, f S/sigma^2)."""
import os
import numpy as np
import pandas as pd
from scipy.signal import welch

D = "/scratch/potsis/TPU112A/TPU_Pressures_112_025_0.txt"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
B, H, U, FS = 0.1, 0.2, 10.96, 1000.0
a = pd.read_csv(D, sep=r"\s+").to_numpy()
t, cp = a[:, 0], a[:, 1:201]
A = (B / 5) * (H / 10)
face = lambda k: np.concatenate([np.arange(r * 20 + k * 5, r * 20 + k * 5 + 5) for r in range(10)])
CD = (cp[:, face(0)] - cp[:, face(2)]).sum(1) * A / (B * H)
CL = (cp[:, face(3)] - cp[:, face(1)]).sum(1) * A / (B * H)
print("samples", len(t), "T =", t[-1], "s; tU/B =", t[-1] * U / B)
print("C_D mean %.3f rms %.3f | C_L mean %.3f rms %.3f" % (CD.mean(), CD.std(), CL.mean(), CL.std()))
for nseg in (8, 16, 32):
    f, S = welch(CL - CL.mean(), fs=FS, nperseg=len(CL) // nseg, window="hann")
    i = np.argmax(S[1:]) + 1
    print("nseg %2d: df %.3f Hz, peak f = %.2f Hz, St = %.3f" % (nseg, f[1], f[i], f[i] * B / U))
f, S = welch(CL - CL.mean(), fs=FS, nperseg=len(CL) // 16, window="hann")
np.savetxt(os.path.join(OUT, "tpu112_0deg_CL_025.csv"), np.c_[t, CD, CL], delimiter=",", fmt="%.5f",
           header="t_s,CD,CL")
np.savetxt(os.path.join(OUT, "tpu112_0deg_CL_psd_025.csv"), np.c_[f * B / U, f * S / CL.var()][1:],
           delimiter=",", fmt="%.6e", header="fB_U,fS_var")
