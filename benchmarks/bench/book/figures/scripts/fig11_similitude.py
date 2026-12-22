"""Figure 11: similitude requirements of an ABL wind tunnel test, as a table.
Worked example: a 100 m building in a 40 m/s full-scale wind, tested at 1:400 with 10 m/s at roof height
(velocity scale 1:4, time scale 1:100). nu = 1.5e-5 m2/s, f = 1e-4 1/s (mid latitude).
Status after ASCE/SEI 49-21 and Cermak (1971): matched, approximately matched, relaxed."""
from bookstyle import *

nu, f = 1.5e-5, 1e-4
H, U, h, u = 100.0, 40.0, 100.0 / 400, 10.0
Re, re = U * H / nu, u * h / nu
Ro, ro = U / (f * H), u / (f * h)


def sci(x):
    e = int(f"{x:e}".split("e")[1])
    return rf"${x / 10**e:.1f}\times10^{{{e}}}$"


M, A_, R, K = ("Matched", AQUA), ("Approx.", BLUE), ("Relaxed", ORANGE), ("Kept small", INK2)
rows = [
    ("Length scale", r"$L_m/L_p$", "100 m", "0.25 m", M, "geometry, roughness and $z_0$ scaled 1:400"),
    ("Jensen number", r"$H/z_0$", "333", "333", M, "$z_0$ 0.3 m becomes 0.75 mm: roughness carpet"),
    ("Turbulence intensity", r"$I_u=\sigma_u/U$", "0.15 to 0.30", "0.15 to 0.30", M, "spires, barrier, carpet"),
    ("Integral scale ratio", r"$L_u^x/H$", "1 to 3", "0.5 to 3", A_, "often too short at 1:400"),
    ("Spectral shape", r"$fS_u/\sigma_u^2$", "von Kármán", "von Kármán", A_, "inertial range shorter in the tunnel"),
    ("Reynolds number", r"$UH/\nu$", sci(Re), sci(re), R, r"sharp edges: $C_p$ independent above $10^4$"),
    ("Rossby number", r"$U/(fL)$", sci(Ro), sci(ro), R, "Coriolis negligible in the lowest 200 m"),
    ("Strouhal number", r"$f_sB/U$", "0.08 to 0.13", "0.08 to 0.13", M, "follows from geometry and flow"),
    ("Reduced time", r"$tU/L$", "10 min", "6 s", M, "time scale 1:100"),
    ("Blockage ratio", r"$A_{model}/A_{tunnel}$", "–", "< 5 %", K, "correct the pressures when larger"),
]
cols = ["Parameter", "Definition", "Full scale", "Model 1:400", "Status", "Note"]
xs = [0.00, 0.20, 0.335, 0.49, 0.645, 0.795]

fig = plt.figure(figsize=(6.5, 4.3))
ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
ax.set_xlim(0, 1.25); ax.set_ylim(len(rows) + 1.75, -0.2); ax.axis("off")
xs = [x * 1.25 / 1.0 * 0.80 for x in xs]
for x, c in zip(xs, cols):
    ax.text(x + 0.005, 0.35, c, ha="left", va="center", fontsize=9, weight="bold")
ax.plot([0, 1.25], [0.75, 0.75], color=INK, lw=0.9)
for i, (p, d, fs, ms, (st, sc), note) in enumerate(rows):
    y = i + 1.25
    if i % 2 == 0:
        ax.add_patch(plt.Rectangle((0, y - 0.5), 1.25, 1.0, fc="#f4f4f4", ec="none", zorder=0))
    for x, t in zip(xs[:4], (p, d, fs, ms)):
        ax.text(x + 0.005, y, t, ha="left", va="center", fontsize=8.5)
    ax.add_patch(plt.Rectangle((xs[4], y - 0.32), 0.14, 0.64, fc=sc, ec="none", alpha=0.85))
    ax.text(xs[4] + 0.07, y, st, ha="center", va="center", fontsize=8, color="white", weight="bold")
    ax.text(xs[5] + 0.005, y, note, ha="left", va="center", fontsize=8, color=INK2, wrap=True)
ax.plot([0, 1.25], [len(rows) + 0.75] * 2, color=INK, lw=0.9)
ax.text(0.005, len(rows) + 0.85, "Example: $H$ = 100 m, $U_H$ = 40 m/s at full scale; 1:400 model with $U_H$ = 10 m/s\n"
        r"(velocity scale 1:4, time scale 1:100); $\nu$ = 1.5×10$^{-5}$ m$^2$/s, $f$ = 10$^{-4}$ s$^{-1}$.",
        ha="left", va="top", fontsize=8, color=INK2)
save(fig, "fig11_similitude_v1")
