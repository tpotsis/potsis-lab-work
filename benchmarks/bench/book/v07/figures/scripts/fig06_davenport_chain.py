"""Figure 6: the Davenport wind loading chain and the role of CWE.
Columns: links of the chain. Rows: what each approach gives for the link. Filled cells: covered in this book."""
from matplotlib.patches import Polygon, Rectangle
from bookstyle import *

W, H = 6.5, 3.75
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(0, W), ylim=(0, H))
ax.axis("off")
X0, CW = 0.92, 1.11
LINKS = ["Wind\nclimate", "Terrain and\ntopography", "Aerodynamic\neffects", "Dynamic\neffects", "Design\ncriteria"]
ROWS = [("CWE", 1.98, 0.92, ["Mesoscale\nmodels", "Inflow generation,\nroughness,\nsurrounding\nbuildings",
                            "RANS and LES:\nvelocity, surface\npressures, loads", "Pressure time\nseries as input;\nfluid-structure\ninteraction",
                            "Peak pressures,\ndesign loads,\npedestrian\ncomfort"]),
        ("Experiments\nand field", 1.17, 0.74, ["Meteorological\nstations", "Boundary-layer\nwind tunnel,\nfield masts",
                                               "Pressure taps,\nforce balance,\nfull-scale tests", "Aeroelastic\nmodels, building\nmonitoring",
                                               "Human comfort\nstudies"]),
        ("Codes and\nstandards", 0.48, 0.62, ["Wind speed\nmaps", "Exposure and\ntopographic\nfactors", "Pressure and\nforce coefficients",
                                             "Gust effect\nfactor", "Load factors,\nserviceability\nlimits"])]
BOOK = ["Input only", "Ch. 2, 3", "Ch. 2, 4, 5", "Not covered", "Ch. 4, 5, 6"]
IN = [False, True, True, False, True]

for i, t in enumerate(LINKS):
    x, w, y, h, d = X0 + i * CW, CW + 0.05, 3.02, 0.62, 0.11
    if i == len(LINKS) - 1:
        w = CW - 0.03
    pts = [(x, y), (x + w - d, y), (x + w, y + h / 2), (x + w - d, y + h), (x, y + h)]
    if i:
        pts.append((x + d, y + h / 2))
    ax.add_patch(Polygon(pts, fc=BLUE, ec="none"))
    ax.text(x + (CW - 0.05) / 2 + (0.03 if i else 0), y + h / 2, t, ha="center", va="center", color="white", fontsize=9.5,
            weight="bold", linespacing=1.05)
ax.text(X0 - 0.09, 3.33, "Davenport\nchain", ha="right", va="center", fontsize=10, weight="bold", linespacing=1.05)
for name, y, h, cells in ROWS:
    cwe = name == "CWE"
    ax.text(X0 - 0.09, y + h / 2, name, ha="right", va="center", fontsize=10, weight="bold" if cwe else "normal", linespacing=1.05)
    for i, t in enumerate(cells):
        ax.add_patch(Rectangle((X0 + i * CW, y), CW - 0.05, h, fc=("#fbd3bd" if IN[i] else "white") if cwe else "#f3f3f3",
                               ec=ORANGE if cwe else "none", lw=1.2, ls="-" if IN[i] or not cwe else (0, (3, 2))))
        ax.text(X0 + i * CW + (CW - 0.05) / 2, y + h / 2, t, ha="center", va="center", fontsize=9, linespacing=1.1)
ax.text(X0 - 0.09, 0.22, "This book", ha="right", va="center", fontsize=10, weight="bold")
for i, t in enumerate(BOOK):
    ax.text(X0 + i * CW + (CW - 0.05) / 2, 0.22, t, ha="center", va="center", fontsize=10,
            weight="bold" if IN[i] else "normal", color=INK if IN[i] else INK2)
ax.plot([X0, X0 + 5 * CW - 0.05], [0.39, 0.39], color=INK2, lw=0.6)
save(fig, "fig06_davenport_chain_v1")
