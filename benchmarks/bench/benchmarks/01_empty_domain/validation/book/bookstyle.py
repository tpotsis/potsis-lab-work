"""Common style of the book figures. Sizes are final print sizes (text width 6.5 in)."""
import os
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, LIGHT = "#191919", "#555555", "#c8c8c8"
OUT = os.environ.get("FIGOUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "png"))

mpl.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix",
    "font.size": 10, "axes.labelsize": 10, "legend.fontsize": 9,
    "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.edgecolor": INK2, "axes.linewidth": 0.8,
    "text.color": INK, "axes.labelcolor": INK,
    "savefig.facecolor": "white",
})


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.normpath(os.path.join(OUT, name + ".png"))
    fig.savefig(path, dpi=300)
    plt.close(fig)
    print(path)
