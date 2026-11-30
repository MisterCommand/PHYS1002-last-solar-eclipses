"""Digitise Tyler (2021), PSJ 2, 70, Figure 6, panels B (Earth-Moon distance d0) and F (length of month).

The figure is a raster image on page 13 of the PDF in Articles/. This script extracts it with pdfimages
(poppler), traces the blue curve column by column, and converts pixels to values using the axis frame and
tick marks (pixel positions measured once and written below). Panel F is used only as a check: by Kepler's
third law the month should scale as d0^1.5.

Run:  python3 digitise_tyler2021.py      (needs pdfimages, numpy, Pillow)
Writes data/tyler2021_fig6b.csv (time in Gyr from now, distance in km).
"""
import csv
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
PDF = HERE / "Articles" / "On the tidal history and future of the Earth–Moon orbital system.pdf"
OUT = HERE / "data" / "tyler2021_fig6b.csv"

# Pixel calibration of the 1237 x 1769 image (frame lines and tick marks found by scanning for dark pixels)
X0, PX_PER_GYR = 723.5, 112.9          # panels B and F: t = 0 at the left frame; ticks every 112.9 px per Gyr
B_ROWS = (540.0, 94.5)                 # panel B: rows of d0 = 3.8e8 m (bottom frame) and 4.6e8 m (top frame)
B_VALUES = (3.8e8, 4.6e8)
F_ROWS = (1643.5, 1279.5)              # panel F: tick rows for 28 and 34 days
F_VALUES = (28.0, 34.0)
B_BAND, F_BAND = (96, 539), (1246, 1687)   # rows inside each panel's frame


def extract_image(tmp: Path) -> np.ndarray:
    subprocess.run(["pdfimages", "-f", "13", "-l", "13", "-png", str(PDF), str(tmp / "p13")], check=True)
    return np.asarray(Image.open(tmp / "p13-000.png").convert("RGB")).astype(int)


def trace(im: np.ndarray, band, rows, values, t_max=4.45):
    """Mean row of the blue curve in each pixel column, converted to (time, value)."""
    blue = (im[:, :, 2] - im[:, :, 0]) > 40
    out = []
    for x in range(int(X0) + 2, int(X0 + PX_PER_GYR * t_max)):
        ys = np.nonzero(blue[band[0]:band[1], x])[0]
        if ys.size:
            y = band[0] + ys.mean()
            val = values[0] + (values[1] - values[0]) * (y - rows[0]) / (rows[1] - rows[0])
            out.append(((x - X0) / PX_PER_GYR, val))
    return np.array(out)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        im = extract_image(Path(tmp))
    b = trace(im, B_BAND, B_ROWS, B_VALUES)
    f = trace(im, F_BAND, F_ROWS, F_VALUES)
    # Check: month from Kepler's third law, scaled from the digitised distance, against panel F
    t_chk = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5])
    d = np.interp(t_chk, b[:, 0], b[:, 1])
    lom_kepler = np.interp(0.02, f[:, 0], f[:, 1]) * (d / np.interp(0.02, b[:, 0], b[:, 1])) ** 1.5
    lom_fig = np.interp(t_chk, f[:, 0], f[:, 1])
    print("t (Gyr)  d0 (km)    month from d0 (days)  month read from panel F")
    for t, dd, k, fg in zip(t_chk, d, lom_kepler, lom_fig):
        print(f"{t:5.1f}  {dd / 1e3:10,.0f}  {k:10.3f}  {fg:10.3f}")
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["t_gyr", "distance_km"])
        for t, val in b:
            w.writerow([f"{t:.4f}", f"{val / 1e3:.1f}"])
    print(f"Wrote {OUT} ({len(b)} points); d0 at t = 0: {b[0, 1] / 1e3:,.0f} km")


if __name__ == "__main__":
    main()
