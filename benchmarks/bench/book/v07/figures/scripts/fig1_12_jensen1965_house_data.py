"""Data of Figure 1.12: pressure coefficients on the Jensen and Franck (1965) house, full scale and 1:20 model.

Source: Jensen, M. and Franck, N. (1965) Model-scale tests in turbulent wind, Part II, Danish Technical Press,
Copenhagen; figure as reproduced in Stathopoulos, BLDG 6071 course, Lectures 4-5, slide 21.
The original book is not available online; values were read by eye from the slide (1035 x 622 px), zoomed 3x to 8x.
Values are magnitudes of the mean pressure coefficient, as printed on the original figure: windward wall
positive (pressure), roof and leeward wall negative (suction).

House (model, cm): 15.2 long, 7.5 wide, wall height h = 8.0, roof pitch 1/10 (full scale 305, 150, 160 cm).
Taps on the mid section across the 7.5 cm width. Wind from the windward (right) side.
Wall tap heights z/h read from the drawing: 0.92, 0.73, 0.52, 0.30, 0.11 (the full-scale taps are the upper 4
on the windward wall and the upper 3 on the leeward wall). Roof: 6 taps equally spaced, leeward to windward.

Uncertain readings (flagged): 4400 roof tap 2 read 0.67 (could be 0.63); 170 windward tap 3 read 0.56 (could be
0.36; arrow length agrees with 0.5 to 0.56); 13 windward tap 1 printed ".358", read 0.58.
"""

Z_WALL = [0.92, 0.73, 0.52, 0.30, 0.11]

CASES = {
    # name: (h/z0 label, windward top to bottom, roof leeward to windward, leeward top to bottom)
    "full": ("Full scale", [0.53, 0.76, 0.63, 0.54], [0.28, 0.36, 0.58, 0.71, 1.14, 1.05], [0.22, 0.22, 0.20]),
    "inf": (r"$h/z_0 = \infty$", [0.34, 0.85, 0.95, 0.93, 0.95], [0.90, 0.87, 0.82, 0.81, 0.80, 0.79],
            [0.77, 0.70, 0.66, 0.63, 0.63]),
    "4400": (r"$h/z_0 = 4400$", [0.48, 0.71, 0.62, 0.53, 0.58], [0.59, 0.67, 0.73, 0.80, 0.80, 0.70],
             [0.43, 0.39, 0.34, 0.32, 0.32]),
    "170": (r"$h/z_0 = 170$", [0.45, 0.67, 0.56, 0.48, 0.57], [0.30, 0.42, 0.59, 0.80, 1.07, 1.07],
            [0.24, 0.24, 0.23, 0.22, 0.21]),
    "13": (r"$h/z_0 = 13$", [0.58, 0.68, 0.57, 0.54, 0.64], [0.12, 0.19, 0.33, 0.37, 0.56, 1.16],
           [0.10, 0.10, 0.10, 0.10, 0.10]),
}

if __name__ == "__main__":
    import csv, os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "fig1_12_jensen1965_house.csv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "surface", "tap", "position", "Cp_magnitude", "sign"])
        for k, (_, ww, rf, lw) in CASES.items():
            for i, v in enumerate(ww):
                w.writerow([k, "windward", i + 1, "z/h=%.2f" % Z_WALL[i], v, "+"])
            for i, v in enumerate(rf):
                w.writerow([k, "roof", i + 1, "x/B=%.3f" % ((i + 0.5) / 6), v, "-"])
            for i, v in enumerate(lw):
                w.writerow([k, "leeward", i + 1, "z/h=%.2f" % Z_WALL[i], v, "-"])
    print(os.path.normpath(out))
