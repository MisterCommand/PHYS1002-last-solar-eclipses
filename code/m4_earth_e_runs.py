"""Orbit runs at different values of Earth's eccentricity: does the Moon's closest approach at an aphelion eclipse
depend on how eccentric Earth's orbit is?

The Sun's forcing of the lunar orbit (evection, variation) scales as the inverse cube of the Sun's distance, so a
more eccentric Earth orbit puts the Sun farther away at aphelion, weakens that forcing there and leaves the closest
perigee near aphelion slightly farther out. The model's closest Moon (357,345 km) is calibrated at today's Earth
eccentricity (0.0167); T1 and T2 are reached at other eccentricities (about 0.003 and 0.066), so this run measures the
size of that effect for the paper's limitations section.

Each run uses the integrator of perigee_feasibility.py with Earth's eccentricity set to the given value and the Moon's
mean eccentricity matched to today's run (m4_orbit_runs.py), 200 years each.

Run:  python3 m4_earth_e_runs.py      (numpy + scipy; about two minutes on 8 cores)
Writes data/m4_earth_e_runs.csv; eclipse_model.py's PERIGEE_EARTH_E_COEFF is fitted from it (checked by the tests).
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import m4_orbit_runs as runs
import perigee_feasibility as pf

OUT = Path(__file__).resolve().parent.parent / "data" / "m4_earth_e_runs.csv"
EARTH_E = [0.001, 0.0167, 0.058, 0.066]
E_MOON_TARGET = 0.054606            # mean lunar eccentricity of today's run (data/m4_orbit_runs.csv)


def one(e_earth: float) -> dict:
    pf.E_EARTH = e_earth            # read at call time by pf.sun_from_earth and by the near-aphelion test in runs.run
    pf.N_EARTH = (pf.MU_S / pf.AU ** 3) ** 0.5
    row = runs.matched_run(f"e_earth={e_earth}", 1.0, 0.0, E_MOON_TARGET)
    row["e_earth"] = e_earth
    return row


def main():
    with ProcessPoolExecutor() as pool:
        rows = list(pool.map(one, EARTH_E))
    OUT.parent.mkdir(exist_ok=True)
    keys = ["e_earth", "a_n_km", "mean_e", "q_min_near_aphelion_km", "n_near_aphelion", "q_min_km", "e_start"]
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{r[k]:.8g}" if isinstance(r[k], float) else r[k]) for k in keys})
    for r in rows:
        print(f"Earth e {r['e_earth']:.4f}: closest perigee near aphelion {r['q_min_near_aphelion_km']:,.1f} km, "
              f"q/a_n {r['q_min_near_aphelion_km'] / r['a_n_km']:.5f}, mean lunar e {r['mean_e']:.5f}")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
