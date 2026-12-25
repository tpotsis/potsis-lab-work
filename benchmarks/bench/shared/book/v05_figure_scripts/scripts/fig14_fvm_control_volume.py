"""Figure 14: finite volume discretisation, after Versteeg and Malalasekera (2007), Ch. 4 to 5 notation.
Cell P with neighbours W, E, S, N; faces w, e, s, n; outward normals; face fluxes; the integral transport
equation and its discrete form, with linear interpolation of the face value."""
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *

fig = plt.figure(figsize=(6.5, 3.4))
a = fig.add_axes([0.0, 0.0, 0.52, 1.0])
a.set_xlim(-0.15, 3.15); a.set_ylim(-0.2, 3.35); a.set_aspect("equal"); a.axis("off")


def arr(p0, p1, col, lw=1.3, ms=9):
    a.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=col, lw=lw,
                                shrinkA=0, shrinkB=0, zorder=5))


for i in range(4):
    a.plot([i, i], [0, 3], color=LIGHT, lw=0.8)
    a.plot([0, 3], [i, i], color=LIGHT, lw=0.8)
a.add_patch(Rectangle((1, 1), 1, 1, fc="#dfeaf8", ec=INK, lw=1.4, zorder=2))
cells = {"P": (1.5, 1.5), "W": (0.5, 1.5), "E": (2.5, 1.5), "S": (1.5, 0.5), "N": (1.5, 2.5)}
for n, (x, y) in cells.items():
    a.plot(x, y, "o", ms=5 if n == "P" else 4, color=INK, zorder=6)
    a.text(x + 0.07, y + 0.07, n, fontsize=11 if n == "P" else 10, weight="bold", zorder=6)
faces = {"w": (1, 1.5, -1, 0), "e": (2, 1.5, 1, 0), "s": (1.5, 1, 0, -1), "n": (1.5, 2, 0, 1)}
for n, (x, y, nx, ny) in faces.items():
    a.plot(x, y, "s", ms=4, mfc="white", mec=INK, zorder=6)
    arr((x, y), (x + 0.33 * nx, y + 0.33 * ny), ORANGE)
    off = (-0.12 * nx, 0.12) if nx else (0.12, -0.12 if ny > 0 else 0.12)
    a.text(x + off[0], y + off[1], n, fontsize=10, style="italic", ha="center", va="center", zorder=6,
           bbox=dict(fc="white", ec="none", pad=0.2) if nx else None)
a.text(2.36, 1.36, r"$\mathbf{n}_e$", fontsize=10, color=ORANGE)
a.text(2.20, 1.62, r"$F_e$", fontsize=9.5, color=BLUE, ha="center")
a.text(0.80, 1.62, r"$F_w$", fontsize=9.5, color=BLUE, ha="center")
a.text(0.5, 0.75, r"$F_f=(\rho\,\mathbf{u}\cdot\mathbf{n}\,A)_f$", fontsize=8.5, color=BLUE, ha="center")
a.annotate("", (1, 0.12), (2, 0.12), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.7, mutation_scale=6))
a.text(1.5, 0.16, r"$\Delta x$", ha="center", va="bottom", fontsize=9)
a.annotate("", (0.12, 1), (0.12, 2), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=0.7, mutation_scale=6))
a.text(0.16, 1.5, r"$\Delta y$", ha="left", va="center", fontsize=9)
a.text(1.5, 3.08, "Control volume of cell P", ha="center", va="bottom", fontsize=9)

t = fig.add_axes([0.53, 0.0, 0.47, 1.0]); t.axis("off")
lines = [
    (0.94, "Integral transport equation of $\\phi$ over the cell", 9, "bold"),
    (0.83, r"$\frac{\partial}{\partial t}\int_V \rho\phi\,dV+\oint_A \mathbf{n}\cdot(\rho\phi\mathbf{u})\,dA"
           r"=\oint_A \mathbf{n}\cdot(\Gamma\nabla\phi)\,dA+\int_V S_\phi\,dV$", 9.5, None),
    (0.70, "Sum over the faces of P", 9, "bold"),
    (0.59, r"$\frac{(\rho\phi)_P^{n+1}-(\rho\phi)_P^{n}}{\Delta t}V_P+\sum_{f}F_f\,\phi_f"
           r"=\sum_{f}\Gamma_f A_f\frac{\phi_N-\phi_P}{d_{PN}}+S_P V_P$", 9.5, None),
    (0.46, "Face value from the cell centres", 9, "bold"),
    (0.36, r"linear:  $\phi_e=f_x\,\phi_P+(1-f_x)\,\phi_E$", 9.5, None),
    (0.27, r"upwind:  $\phi_e=\phi_P$ if $F_e>0$, else $\phi_E$", 9.5, None),
    (0.14, "Conservation holds by construction: the flux leaving P\n"
           "through $e$ is the flux entering E through the same face.", 8.5, None),
]
for y, s, fs, w in lines:
    t.text(0.0, y, s, fontsize=fs, weight=w, va="center", color=INK if w else INK)
save(fig, "fig14_fvm_control_volume_v1")
