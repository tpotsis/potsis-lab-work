"""Figure 1.7 (v0.10, supervisor 2026-12-28 00:50Z: "recreate the figures from the Stathopoulos notes").
Source: Stathopoulos, BLDG 6071 Wind Engineering course, Lecture 3 (L1-3 pdf, slides 49-50 and 52-53):
(a) Gumbel plot of the annual maximum hourly mean speeds at Observatory Hill, Sydney (19 years, table of slide 49),
    with the Fisher-Tippett Type I fit; the slide gives U = 14.0 m/s, 1/a = 1.68 m/s, V_R = 14 + 1.68 ln R.
(b) probability that the design speed is exceeded during the life of a structure, P = 1 - (1 - Pa)^n (slides 52-53).
Data are typed from slide 49 into ../data/fig1_07_sydney_annual_max.csv (the year 1966 appears twice on the slide)."""
import os
import numpy as np
from bookstyle import *

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "data", "fig1_07_sydney_annual_max.csv")
rank, V, year = np.loadtxt(CSV, delimiter=",", skiprows=1, unpack=True)
N = V.size
P = rank / (N + 1)                    # non-exceedance probability (Gringorten-free plotting position of the slide)
y = -np.log(-np.log(P))               # reduced variate

# least-squares line V = U + y / a (as on the slide)
inv_a, U = np.polyfit(y, V, 1)
print(f"fit: U = {U:.2f} m/s, 1/a = {inv_a:.2f} m/s (slide: 14.0, 1.68); V50 = {U + inv_a * np.log(50):.1f} m/s")
U_s, inv_a_s = 14.0, 1.68             # values of the slide, used for the drawn line

fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 3.1), gridspec_kw=dict(width_ratios=[1.15, 1]))
fig.subplots_adjust(left=0.085, right=0.975, bottom=0.15, top=0.93, wspace=0.55)

# (a) Gumbel plot
yy = np.linspace(-1.6, 4.1, 50)
a.plot(U_s + inv_a_s * yy, yy, color=BLUE, lw=1.4, label=r"Type I fit, $V = U + y/a$")
a.plot(V, y, "o", ms=4, mfc=INK, mec=INK, label="annual maxima 1950-1969")
a.axhline(0, color=INK2, lw=0.6)
# mode and dispersion
a.plot([U_s, U_s], [-1.6, 0], color=INK2, lw=0.8, ls="--")
a.annotate(r"$U$ = 14.0 m/s", xy=(U_s, -1.25), xytext=(15.0, -1.25), fontsize=8.5, va="center",
           arrowprops=dict(arrowstyle="->", color=INK2, lw=0.7))
a.plot([U_s + inv_a_s, U_s + inv_a_s], [0, 1], color=INK2, lw=0.6)
a.plot([U_s + 2 * inv_a_s, U_s + 2 * inv_a_s], [0, 2], color=INK2, lw=0.6)
a.plot([U_s + inv_a_s, U_s + 2 * inv_a_s + 1.0], [1, 1], color=INK2, lw=0.6)
a.plot([U_s + 2 * inv_a_s, U_s + 2 * inv_a_s + 1.0], [2, 2], color=INK2, lw=0.6)
a.annotate("", xy=(U_s + inv_a_s, 0.45), xytext=(U_s + 2 * inv_a_s, 0.45),
           arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.7))
a.text(U_s + 2 * inv_a_s + 0.15, 0.45, r"$1/a$ = 1.68 m/s", fontsize=8.5, ha="left", va="center")
a.set_xlim(10, 22)
a.set_ylim(-1.6, 4.1)
a.set_xlabel("Annual maximum hourly mean speed $V$ (m/s)")
a.set_ylabel(r"Reduced variate $y = -\ln(-\ln P)$")
a.legend(loc="upper left", frameon=False, fontsize=8)
a.text(0.97, 0.13, r"$V_R = 14 + 1.68\,\ln R$ (m/s)", transform=a.transAxes, ha="right", fontsize=8.5)
# return period axis
ar = a.twinx()
ar.set_ylim(a.get_ylim())
R = np.array([2, 5, 10, 20, 50])
ar.set_yticks(-np.log(-np.log(1 - 1 / R)))
ar.set_yticklabels([str(r) for r in R])
ar.set_ylabel("Return period $R$ (years)")
a.set_title("(a) Gumbel plot, Sydney (19 years)", fontsize=10, loc="left")

# (b) probability of exceedance during the life of the structure
n = np.arange(1, 101)
b.set_xlim(0, 100)
b.set_ylim(0, 1)
for Pa, col, ls, xl in ((0.04, ORANGE, "-", 75), (0.02, BLUE, "-", 82), (0.01, AQUA, "-", 82), (0.005, INK2, "--", 82)):
    b.plot(n, 1 - (1 - Pa) ** n, color=col, lw=1.3, ls=ls)
    yl = 1 - (1 - Pa) ** xl
    slope = np.log(1 / (1 - Pa)) * (1 - Pa) ** xl          # dP/dn in data units
    ang = b.transData.transform_angles(np.array([np.degrees(np.arctan(slope))]), np.array([[xl, yl]]))[0]
    b.text(xl, yl, f"MRI {1 / Pa:.0f} yr", color=col, fontsize=8, ha="center", va="center", rotation=ang,
           rotation_mode="anchor", bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
for nn, dx, dy in ((10, 12, -0.13), (50, -9, 0.11)):
    p = 1 - 0.98 ** nn
    b.plot(nn, p, "o", ms=4.5, mfc="white", mec=BLUE, mew=1.2)
    b.annotate(f"{p * 100:.0f} %", xy=(nn, p), xytext=(nn + dx, p + dy), fontsize=8.5, color=BLUE,
               arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6))
b.set_xlim(0, 100)
b.set_ylim(0, 1)
b.set_xlabel("Design life $n$ (years)")
b.set_ylabel(r"$P = 1-(1-P_a)^n$")
b.set_title("(b) Exceedance during the life", fontsize=10, loc="left")

save(fig, "fig1_07_gumbel_eva_v1")
