"""Data of Figure 9: TPU wind tunnel, Concordia wind tunnel (CWT) and LES-DT, high-rise 1:1:2, 0 deg.
Per-tap mean, std and governing peak Cp of one tap row around the four faces.

Sources (read only, the supervisor's own processing):
  TPU vs LES-DT: /scratch/potsis/TPU112A/comparison/statistics_summary.txt (compare_cp.py: TPU file 025,
      9 s from t = 10 s; LES-DT 13.8 M cells, 9.7 s after 1 s; both 500 Hz; EVA-I 10 segments, 78 %).
      Rows in LES probe order: face*50 + col*10 + z_idx (z_idx 0 = bottom).
  CWT vs TPU: /project/6076309/shared/CWT/Data/CWT/112/compare/0_0/matched_taps.txt (compare_cwt_tpu.py:
      CWT 75x75x150 mm, 0_0.CSV; TPU T112_4_0deg.mat; pairs closer than 0.05 H). TPUpt is 1-based TPU order:
      row*20 + face*5 + col (row 0 = top).
Writes ../data/fig09_row<k>.csv: s/B (perimeter, 0 to 4), then mean, std, peak for TPU, LES, CWT (CWT NaN if no pair)."""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")
S = np.loadtxt("/scratch/potsis/TPU112A/comparison/statistics_summary.txt", comments="#", skiprows=8)
# columns: tap, TPU_mean, LES_mean, TPU_std, LES_std, TPU_skew, LES_skew, TPU_kurt, LES_kurt, TPU_peak, LES_peak
M = []
for ln in open("/project/6076309/shared/CWT/Data/CWT/112/compare/0_0/matched_taps.txt"):
    if ln.startswith("#") or not ln.strip():
        continue
    p = ln.split()[-13:]                         # "Side 1" has two words: count from the end
    pt = int(p[1]) - 1
    mc, sc, pmax, pmin = float(p[5]), float(p[7]), float(p[9]), float(p[11])
    M.append((pt, mc, sc, pmax if abs(pmax) > abs(pmin) else pmin, float(p[2]), float(p[4])))
M = {m[0]: m for m in M}

for row in (3,):                                  # row 3: z = 0.13 m, z/H = 0.65 (CWT row z/H = 0.69)
    out = []
    for face in range(4):
        for col in range(5):
            tpu = row * 20 + face * 5 + col
            les = face * 50 + col * 10 + (9 - row)
            r = S[les]
            c = M.get(tpu, (0, np.nan, np.nan, np.nan, np.nan, np.nan))
            out.append([face + (col + 0.5) / 5, r[1], r[3], r[9], r[2], r[4], r[10], c[1], c[2], c[3]])
    out = np.array(out)
    np.savetxt(os.path.join(OUT, f"fig09_row{row}.csv"), out, delimiter=",", fmt="%.4f",
               header="s_B,TPU_mean,TPU_std,TPU_peak,LES_mean,LES_std,LES_peak,CWT_mean,CWT_std,CWT_peak")
    print(np.array2string(out, precision=2, suppress_small=True, max_line_width=200))
    zs = sorted({round(M[k][5], 2) for k in M if k // 20 == row})
    print("CWT pairs on this row:", sum(k // 20 == row for k in M), "CWT z/H", zs)
    for i, n in enumerate(("mean", "std", "peak")):
        d = out[:, 4 + i] - out[:, 1 + i]
        g = ~np.isnan(out[:, 7 + i])
        dc = out[g, 7 + i] - out[g, 1 + i]
        print(f"{n}: LES-TPU mean abs diff {np.abs(d).mean():.3f}, CWT-TPU {np.abs(dc).mean():.3f} (n={g.sum()})")
