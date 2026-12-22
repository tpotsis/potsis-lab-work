"""Figure 26 data: empty-domain LES-DT run DTv2_hyb_zm_s20_D23_it8 (job 28777653, LES-DT1, polyMeshV2_D23mm 1.69 M cells).
Reads the supervisor's probes (read only) and writes mean U and TI_u = sigma_u / U at every probe, t = 2-12 s
(same window as his LES-DTv2_compareA/it8_profiles_spectra.png).
Output: figures/data/fig26_it8_fetch_stats.csv (x_m, z_m, U, TIu)."""
import re, os
import numpy as np

PP = os.environ.get("PP", "/scratch/potsis/LES-DT1/postProcessing_DTv2_hyb_zm_s20_D23_it8")
OUT = os.environ.get("OUT", "/scratch/potsis/potsis-lab/benchmarks/book/figures/data/fig26_it8_fetch_stats.csv")
T0, T1 = 2.0, 12.0
rows = []
for probe in ("probesV2Fetch", "probesIncident"):
    f = os.path.join(PP, probe, "0", "U")
    pts, data = [], []
    with open(f) as fh:
        for line in fh:
            if line.startswith("# Probe"):
                pts.append([float(v) for v in re.search(r"\((.*)\)", line).group(1).split()])
            elif line.startswith("#"):
                continue
            else:
                t = float(line.split(None, 1)[0])
                if T0 <= t <= T1:
                    vals = line.replace("(", " ").replace(")", " ").split()
                    data.append(np.array(vals[1::3], dtype=float))  # u component of every probe
    u = np.vstack(data)
    print(probe, u.shape, "samples")
    for k, (x, y, z) in enumerate(pts):
        U = u[:, k].mean()
        rows.append((probe, x, z, U, u[:, k].std() / U))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as fh:
    fh.write("probe,x_m,z_m,U_mps,TIu\n")
    for r in rows:
        fh.write("%s,%.3f,%.3f,%.4f,%.5f\n" % r)
print(OUT)
