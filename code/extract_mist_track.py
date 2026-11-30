"""Extract a small solar-track table from the MIST 1.0 solar-mass track.

Input : data/mist/00100M.track.eep  (MIST v1.2, [Fe/H] = 0, v/vcrit = 0; Choi et al. 2016)
Output: data/mist_sun_track.csv     (age, radius, luminosity, Teff, central hydrogen, phase)

Run (isolated mode, because the input is downloaded data):
    python3 -I extract_mist_track.py data/mist/00100M.track.eep data/mist_sun_track.csv
"""
import csv
import sys

AGE_MIN_GYR, AGE_MAX_GYR = 0.01, 11.0      # main sequence and early subgiant: covers solar ages 0-8+ Gyr


def main(src: str, dst: str) -> None:
    lines = open(src, encoding="ascii").read().splitlines()
    header = [l for l in lines if l.startswith("#")][-1].lstrip("# ").split()
    col = {name: i for i, name in enumerate(header)}
    need = ["star_age", "log_R", "log_L", "log_Teff", "center_h1", "phase"]
    missing = [n for n in need if n not in col]
    if missing:
        sys.exit(f"columns missing from {src}: {missing}")

    rows = []
    for line in lines:
        if not line.strip() or line.startswith("#"):
            continue
        v = line.split()
        if len(v) != len(header):
            sys.exit(f"row with {len(v)} values, expected {len(header)}")
        age = float(v[col["star_age"]]) / 1e9
        phase = float(v[col["phase"]])
        if phase < 0 or not (AGE_MIN_GYR <= age <= AGE_MAX_GYR):   # phase -1 = pre-main sequence
            continue
        rows.append((age, 10 ** float(v[col["log_R"]]), 10 ** float(v[col["log_L"]]),
                     10 ** float(v[col["log_Teff"]]), float(v[col["center_h1"]]), int(phase)))

    ages = [r[0] for r in rows]
    if ages != sorted(ages) or len(set(ages)) != len(ages):
        sys.exit("ages are not strictly increasing")
    with open(dst, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["age_gyr", "radius_rsun", "luminosity_lsun", "teff_k", "center_h1", "phase"])
        for r in rows:
            w.writerow([f"{r[0]:.6f}", f"{r[1]:.6f}", f"{r[2]:.6f}", f"{r[3]:.2f}", f"{r[4]:.6f}", r[5]])
    print(f"wrote {len(rows)} rows, ages {ages[0]:.3f}-{ages[-1]:.3f} Gyr, to {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
