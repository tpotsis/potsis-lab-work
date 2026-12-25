"""Figure 1.11 (v0.7): mean pressure coefficients on a cube in a uniform flow and in a boundary layer, redrawn
after Baines (1963) as unfolded cubes. Only the Cp values printed on the original figure are shown (course Lectures
4-5, slide 15); positions approximate. Isobars of the original are not redrawn: no values exist between them."""
from matplotlib.patches import Rectangle, FancyArrowPatch
from bookstyle import *
from ch1_digitized_data import BAINES_UNIFORM, BAINES_BL

# net layout (face lower-left corners, unit faces): windward W at the bottom, roof R above it, sides L and S left and
# right of the roof, leeward E on top (as in the original drawing)
NET = {"W": (0, 0), "R": (0, 1), "L": (-1, 1), "S": (1, 1), "E": (0, 2)}
NAME = {"W": "windward", "R": "roof", "L": "side", "S": "side", "E": "leeward"}


def net(ax, vals, title, sym=False):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.15, 2.15); ax.set_ylim(-0.75, 3.15)
    for k, (x0, y0) in NET.items():
        ax.add_patch(Rectangle((x0, y0), 1, 1, fc="#f4f4f4", ec=INK, lw=0.9))
        ax.text(x0 + 0.03, y0 + 0.03, NAME[k], fontsize=7, color=INK2, va="bottom")
    for k, pts in vals.items():
        x0, y0 = NET[k]
        for u, v, s in pts:
            c = ORANGE if not s.startswith("-") else BLUE
            ax.text(x0 + 0.06 + 0.88 * u, y0 + 0.06 + 0.88 * v, s, ha="center", va="center", fontsize=8,
                    color=c, weight="bold")
    if sym:
        ax.plot([0.5, 0.5], [-0.05, 3.05], color=INK2, lw=0.6, ls=(0, (6, 2, 1, 2)))
        ax.text(-0.5, 1.5, "symmetric\nabout the\ncentre line", ha="center", va="center", fontsize=7.5,
                color=INK2)
    ax.add_patch(FancyArrowPatch((0.5, -0.70), (0.5, -0.12), arrowstyle="-|>", mutation_scale=9, color=INK, lw=1.0))
    ax.text(0.62, -0.45, "wind", fontsize=8.5, va="center")
    ax.text(0.5, 3.12, title, ha="center", va="top", fontsize=9)


fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.9))
fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99, wspace=0.02)
net(axs[0], BAINES_UNIFORM, "(a) uniform velocity field")
bl = dict(BAINES_BL)
net(axs[1], bl, "(b) boundary-layer velocity field", sym=True)
fig.text(0.5, 0.015, "Orange: pressure ($C_p$ > 0). Blue: suction ($C_p$ < 0).", ha="center", fontsize=8,
         color=INK2)
save(fig, "fig1_11_baines1963_cube_v1")
