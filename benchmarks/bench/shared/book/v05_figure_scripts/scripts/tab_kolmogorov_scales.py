"""Order-of-magnitude turbulence scales for Section 2.1.5 (Ch2 v0.4).
eps ~ sigma_u^3 / L (Taylor 1935 inviscid estimate), nu = 1.5e-5 m2/s (air, 20 C).
ABL: U10 = 20 m/s, Iu = 0.20, Lu = 100 m (open terrain, z about 10 m).
Wind tunnel: Concordia BLWT record of Fig. 4 v2 (z = 20 mm at 1:500): U 8.16 m/s,
Iu 0.17, Lu 0.252 m.  Taylor microscale lambda = sqrt(15 nu sigma^2 / eps)."""
import csv, os
NU = 1.5e-5
cases = {"Atmospheric boundary layer, z = 10 m": (20.0, 0.20, 100.0),
         "Wind tunnel 1:500, z = 20 mm (Fig. 4)": (8.16, 0.17, 0.252)}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "tab_kolmogorov_scales.csv")
rows = []
for name, (U, Iu, L) in cases.items():
    s = U * Iu
    eps = s ** 3 / L
    eta = (NU ** 3 / eps) ** 0.25
    u_eta = (NU * eps) ** 0.25
    tau = (NU / eps) ** 0.5
    lam = (15 * NU * s ** 2 / eps) ** 0.5
    ReL = s * L / NU
    rows.append(dict(case=name, U=U, Iu=Iu, sigma_u=round(s, 3), L=L, eps=f"{eps:.3g}",
                     eta_mm=f"{eta*1e3:.3g}", u_eta=f"{u_eta:.3g}", tau_eta_s=f"{tau:.3g}",
                     lambda_mm=f"{lam*1e3:.3g}", Re_L=f"{ReL:.3g}", L_over_eta=f"{L/eta:.3g}",
                     ReL_34=f"{ReL**0.75:.3g}", N_DNS=f"{(L/eta)**3:.3g}"))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
for r in rows:
    print(r)
