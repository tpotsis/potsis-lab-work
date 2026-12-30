"""Module 4 closed-loop diagram for 03 (Figure 5), v3: text wrapped to measured box width, no GPU line.
Usage: python3 fig_module4_v3.py out.png"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

out = sys.argv[1]
BG = "#f8f6f1"
C1, C2, C3, C4 = "#1f5f8b", "#1f7a5a", "#b5612a", "#8b1e3f"
INK, GREY = "#222222", "#6b6b6b"
SERIF = "DejaVu Serif"
FS_T, FS_B, FS_L = 7.0, 6.1, 5.6          # title, body, loop labels (pt)
PAD = 0.2                                  # inner padding (data units)
LINE = 1.38                                # body line spacing

W_IN, H_IN = 6.5, 4.95
XMAX, YMAX = 13.0, 13.0 * H_IN / W_IN      # equal scale in x and y
fig = plt.figure(figsize=(W_IN, H_IN), dpi=200, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, XMAX); ax.set_ylim(0, YMAX); ax.axis("off")
R = fig.canvas.get_renderer()
PT = XMAX / (W_IN * 72)                    # data units per point


def width(s, fs, **kw):
    t = ax.text(0, 0, s, fontsize=fs, **kw)
    bb = t.get_window_extent(R).transformed(ax.transData.inverted())
    t.remove()
    return bb.width


def wrap(text, w, fs):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if width(trial, fs) <= w or not cur:
                cur = trial
            else:
                lines.append(cur); cur = word
        lines.append(cur)
    return lines


def need_h(title, body, w):
    n = len(wrap(body, w - 2 * PAD, FS_B))
    return PAD + FS_T * 1.25 * PT + 0.18 + n * FS_B * LINE * PT + PAD


def box(x, y, w, h, col, title, body, fill="white", lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.14",
                                fc=fill, ec=col, lw=lw))
    ax.text(x + PAD, y + h - PAD, title, color=col, fontsize=FS_T, fontweight="bold", va="top", ha="left")
    lines = wrap(body, w - 2 * PAD, FS_B)
    ax.text(x + PAD, y + h - PAD - FS_T * 1.25 * PT - 0.18, "\n".join(lines), color=INK, fontsize=FS_B,
            va="top", ha="left", linespacing=LINE)


def arrow(p, q, col, dashed=False, lw=1.1):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, color=col, lw=lw,
                                 linestyle=(0, (3, 2)) if dashed else "-", shrinkA=0, shrinkB=0))


XL, WL = 0.3, 3.55          # left column
XF, WF = 4.25, 4.5          # Module 4 frame
XM, WM = 4.5, 4.0           # pillar boxes
XR, WR = 9.15, 3.55         # right column

rows = [
    [(C1, "Inflow (1c)", "Five multi-hole probes at the turntable entrance measure mean velocity, turbulence intensity, length scale and spectra"),
     (C4, "Major functionality 1", "Compares the inflow with the target profile and sets the next pattern of the grid and the roughness (reinforcement learning or Bayesian optimization)"),
     (C1, "Inflow control (1a, 1b)", "100 flaps of the active grid\n72 motorized roughness elements\n172 actuators in total")],
    [(C3, "Flow around the model", "14-hole probes on the arms (3b)\nProCAP mean velocity maps (2a)\nCamera check of positions (3c)"),
     (C4, "Major functionality 2", "Active learning selects the next probe locations in order to sample the various turbulence states of the flow, within reach and collision limits"),
     (C3, "Robotic arms (3a)", "Two FANUC CRX-30iA arms move the probes to the selected locations; one arm can stay fixed as a reference")],
    [(C2, "All observations", "Probe statistics (1c, 3b)\nProCAP mean velocity maps (2a)\nMulti-view smoke images (2b, 3c)"),
     (C4, "Major functionality 3", "A neural field fits one continuous 3D flow field to all observations, with the governing equations as soft constraints"),
     (C4, "DAWT database", "Each scenario stored with its inflow, morphology and wind direction, including phase-averaged events; public releases for CWE validation and machine learning")],
]
widths = [WL, WM, WR]
xs = [XL, XM, XR]
heights = [max(need_h(t, b, w) for (c, t, b), w in zip(r, widths)) for r in rows]

TOP = YMAX - 0.85            # below column headers
GAP = 1.05                   # vertical gap between rows (loop lines and labels)
LEG = 0.75                   # legend strip at the bottom
ys, y = [], TOP - 0.25
for h in heights:
    y -= h; ys.append(y); y -= GAP
frame_bot = ys[-1] - 0.25

# column headers
ax.text(XL + WL / 2, YMAX - 0.45, "Measurements", fontsize=7.6, family=SERIF, color=INK, ha="center", va="center", fontweight="bold")
ax.text(XF + WF / 2, YMAX - 0.45, "Module 4 on the GPU server (4a, 4b)", fontsize=7.6, family=SERIF, color=C4, ha="center", va="center", fontweight="bold")
ax.text(XR + WR / 2, YMAX - 0.45, "Commands and outputs", fontsize=7.6, family=SERIF, color=INK, ha="center", va="center", fontweight="bold")

# Module 4 frame
ax.add_patch(FancyBboxPatch((XF, frame_bot), WF, TOP - frame_bot, boxstyle="round,pad=0,rounding_size=0.22",
                            fc="#f3e9ec", ec=C4, lw=1.4))

for r, y, h in zip(rows, ys, heights):
    for (col, t, b), x, w in zip(r, xs, widths):
        fill = "#fbf3f5" if t == "DAWT database" else "white"
        box(x, y, w, h, col, t, b, fill=fill)

# horizontal arrows: measurements solid, commands dashed, DAWT output solid
for i, (y, h) in enumerate(zip(ys, heights)):
    ym = y + h / 2
    col_in = [C1, C3, C2][i]
    arrow((XL + WL, ym), (XM, ym), col_in)
    if i < 2:
        arrow((XM + WM, ym), (XR, ym), col_in, dashed=True)
    else:
        arrow((XM + WM, ym), (XR, ym), C4)

# loop closures through the tunnel: from the actuator box back to the measurement box
xr_c, xl_c = XR + WR / 2, XL + WL / 2
for i, (col, lab) in enumerate([(C1, "new inflow in the tunnel"), (C3, "probes moved to new locations")]):
    yb = ys[i]
    yl = yb - 0.36
    ax.plot([xr_c, xr_c, xl_c], [yb, yl, yl], color=col, lw=0.9, solid_capstyle="butt")
    arrow((xl_c, yl), (xl_c, yb), col, lw=0.9)
    ax.text(xl_c + 0.12, yl + 0.06, lab, color=col, fontsize=FS_L, style="italic", ha="left", va="bottom")

# links between pillars (grey, inside Module 4), below the loop line
xg = XM + 0.45
for i, lab in enumerate(["verified inflow starts each campaign", "each measurement enters the DAWT"]):
    arrow((xg, ys[i]), (xg, ys[i + 1] + heights[i + 1]), GREY, lw=0.9)
    ax.text(xg + 0.14, ys[i] - 0.36 - 0.30, lab, fontsize=FS_L, color=GREY, ha="left", va="center", style="italic")

# legend
yleg = 0.35
ax.plot([0.35, 0.85], [yleg, yleg], color=INK, lw=1); arrow((0.8, yleg), (0.92, yleg), INK, lw=1)
ax.text(1.05, yleg, "Measurements", fontsize=6.0, va="center")
ax.plot([2.75, 3.25], [yleg, yleg], color=INK, lw=1, linestyle=(0, (3, 2))); arrow((3.2, yleg), (3.32, yleg), INK, lw=1)
ax.text(3.45, yleg, "Control commands", fontsize=6.0, va="center")

assert frame_bot > yleg + 0.25, f"layout too tall: frame bottom {frame_bot:.2f}"
fig.savefig(out, dpi=200, facecolor=BG)
print("row heights", [round(h, 2) for h in heights], "frame bottom", round(frame_bot, 2))
