#!/usr/bin/env python3
"""
dt2_step3.py  --  LES-DT step 3: required inflow U and sigma_u at the WT heights.

    python dt2_step3.py --out <csv> --base <case>:<name> [--other <case>:<name>]

<case>/inflow_report_<name>/inflow_stats_<name>.csv  : imposed inflow (U_in, TI_in)
<case>/post_<name>/incident_probesIncident.csv        : incident result and target

With one run (v1 rule)  : U_in' = U_in * U_tgt / U_inc ,  s_in' = s_in * s_tgt / s_inc
With --ti_rule (one run): s_in' = s_in * TI_tgt / TI_inc (sigma follows the TI ratio)
With two runs (secant)  : b = d(q_inc)/d(q_in) from the two runs at each height,
                          q_in' = q_in + (q_tgt - q_inc) / b   (base run),
                          v1 rule where b is outside [b_min, b_max] (ill-conditioned).
Output csv: z_mm,U_in,sigma_in  (dt2_inflow.py modification mode "inflow_target").
"""
import argparse
import os

import numpy as np


def load(spec):
    case, name = spec.split(":")
    fi = np.genfromtxt(os.path.join(case, f"inflow_report_{name}", f"inflow_stats_{name}.csv"),
                       delimiter=",", names=True)
    inc = np.genfromtxt(os.path.join(case, f"post_{name}", "incident_probesIncident.csv"),
                        delimiter=",", names=True)
    z = fi["z_mm"]
    I = lambda c: np.interp(z, inc["z_m"] * 1000.0, inc[c])
    U, Ut = I("U"), I("U_tgt")
    return dict(name=name, z=z, U_in=fi["U_in"], S_in=fi["U_in"] * fi["TI_in"],
                U_inc=U, S_inc=U * I("TI"), U_tgt=Ut, S_tgt=Ut * I("TI_tgt"))


def update(q_in, q_inc, q_tgt, b, b_min, b_max):
    ok = np.isfinite(b) & (b >= b_min) & (b <= b_max)
    new = np.where(ok, q_in + (q_tgt - q_inc) / np.where(ok, b, 1.0), q_in * q_tgt / q_inc)
    return new, ok


def monotone(y, w=None):
    """Pool-adjacent-violators: closest non-decreasing sequence (least squares)."""
    y = list(map(float, y)); w = [1.0] * len(y) if w is None else list(w)
    blocks = [[y[i], w[i], 1] for i in range(len(y))]
    out = []
    for b in blocks:
        out.append(b)
        while len(out) > 1 and out[-2][0] > out[-1][0]:
            v2, w2, n2 = out.pop(); v1, w1, n1 = out.pop()
            out.append([(v1 * w1 + v2 * w2) / (w1 + w2), w1 + w2, n1 + n2])
    return np.concatenate([[v] * n for v, _, n in out])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="case:name of the run the update starts from")
    ap.add_argument("--other", help="case:name of a second run (secant)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--b_min", type=float, default=0.5)
    ap.add_argument("--b_max", type=float, default=2.0)
    ap.add_argument("--U_target", action="store_true", help="set U_in equal to the target U")
    ap.add_argument("--keep_U", action="store_true", help="keep U_in of the base run (change only sigma_in)")
    ap.add_argument("--ti_rule", action="store_true",
                    help="one run: s_in' = s_in * TI_tgt / TI_inc (used for it5, it6, it7) instead of s_tgt / s_inc")
    ap.add_argument("--no_monotone", action="store_true", help="do not force U_in to increase with z")
    a = ap.parse_args()
    r0 = load(a.base)
    if a.other:
        r1 = load(a.other)
        bU = (r1["U_inc"] - r0["U_inc"]) / (r1["U_in"] - r0["U_in"])
        bS = (r1["S_inc"] - r0["S_inc"]) / (r1["S_in"] - r0["S_in"])
    else:
        bU = bS = np.full(len(r0["z"]), np.nan)
    U_new, okU = update(r0["U_in"], r0["U_inc"], r0["U_tgt"], bU, a.b_min, a.b_max)
    if a.U_target:
        U_new = r0["U_tgt"].copy()
    if a.keep_U:
        U_new = r0["U_in"].copy()
    U_raw = U_new.copy()
    if not a.no_monotone:
        U_new = monotone(U_new)
    S_new, okS = update(r0["S_in"], r0["S_inc"], r0["S_tgt"], bS, a.b_min, a.b_max)
    if a.ti_rule and not a.other:
        S_new = r0["S_in"] * (r0["S_tgt"] / r0["U_tgt"]) / (r0["S_inc"] / r0["U_inc"])
    np.savetxt(a.out, np.c_[r0["z"], U_new, S_new], delimiter=",", header="z_mm,U_in,sigma_in",
               comments="", fmt="%.6g")
    print(f"step 3 from {r0['name']}" + (f" with secant to {r1["name"]}" if a.other else (" (TI rule)" if a.ti_rule else " (v1 rule)")))
    print(" z_mm |  U_in  U_inc U_tgt  bU   -> U_in' (x)    | s_in  s_inc s_tgt  bS   -> s_in' (x)")
    for k, z in enumerate(r0["z"]):
        print(f"{z:5.0f} | {r0['U_in'][k]:5.2f} {r0['U_inc'][k]:5.2f} {r0['U_tgt'][k]:5.2f} {bU[k]:5.2f}"
              f"{' ' if okU[k] else '*'}-> {U_new[k]:5.2f}{'m' if abs(U_new[k] - U_raw[k]) > 1e-9 else ' '}"
              f"({U_new[k] / r0['U_in'][k]:4.2f}) |"
              f" {r0['S_in'][k]:4.2f} {r0['S_inc'][k]:5.2f} {r0['S_tgt'][k]:5.2f} {bS[k]:5.2f}"
              f"{' ' if okS[k] else '*'}-> {S_new[k]:4.2f} ({S_new[k] / r0['S_in'][k]:4.2f})")
    print("m = U_in made monotonic in z (pool-adjacent-violators)")
    print("* = v1 ratio rule (secant slope outside [%g, %g])" % (a.b_min, a.b_max))
    print(f"written {a.out}")


if __name__ == "__main__":
    main()
