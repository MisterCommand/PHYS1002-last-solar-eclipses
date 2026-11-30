"""M4 orbit runs: how the Moon's closest approach depends on its eccentricity and its distance.

Uses the Sun-perturbed Earth-Moon integrator in perigee_feasibility.py (validated there against the
real Moon to about 0.2%). Each run lasts 200 years. Two questions:

  beta : if the Moon's MEAN eccentricity rises by de (fixed distance), how much does the closest
         perigee near Earth's aphelion move, as a fraction of the Moon's distance?
         q/a = c - beta * (e_mean - e_mean_today)
  gamma: if the Moon recedes (fixed mean eccentricity), does the closest perigee stay in proportion
         to the distance? (q/a) / (q/a)_today = 1 + gamma * (a / a_today - 1)
  delta: does beta change as the Moon recedes? beta(a) = beta * (1 + delta * (a / a_today - 1)),
         fitted from one combined run and checked against another.

This replaces the +6% comparison in perigee_feasibility.py, which kept the starting (osculating)
eccentricity fixed rather than the mean eccentricity, and measured distance by the time-averaged
separation. Here:
  - the mean eccentricity is held fixed by adjusting the starting eccentricity (secant iterations);
  - distance is measured by the mean motion n, as a = (mu / n^2)^(1/3), because the laser-ranging
    recession rate (Williams & Boggs 2016) is converted from the measured change in n in the same way.

Run:  python3 m4_orbit_runs.py      (numpy + scipy; about 5 minutes on 8 cores)
M7 adds runs closer than today and records the farthest apogee near perihelion (for annular eclipses).
Writes data/m4_orbit_runs.csv, which eclipse_model.py's M4 constants are fitted from (checked by the tests).
"""
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

import perigee_feasibility as pf

OUT = Path(__file__).resolve().parent.parent / "data" / "m4_orbit_runs.csv"
YEARS = 200.0
STEP_S = 7200.0                       # 2-hour samples; perigees refined by a parabola through 3 samples
A0, E0 = 386_600.0, 0.076             # calibrated starting values (perigee_feasibility.py)
E_TOL = 2e-5                          # mean-eccentricity matching tolerance
NEAR_APHELION = 0.9995                # perigee counts as "near aphelion" if the Sun is beyond 0.9995 x a(1 + e)
NEAR_PERIHELION = 1.0005              # apogee counts as "near perihelion" if the Sun is within 1.0005 x a(1 - e) (M7)

# (label, distance factor on the starting a, mean-eccentricity offset from today's run)
DESIGN = [("today", 1.00, 0.0),
          ("e-0.005", 1.00, -0.005), ("e+0.005", 1.00, 0.005), ("e+0.010", 1.00, 0.010), ("e+0.020", 1.00, 0.020),
          ("e+0.035", 1.00, 0.035),
          ("a+3%", 1.03, 0.0), ("a+6%", 1.06, 0.0), ("a+10%", 1.10, 0.0),
          ("a+10%,e+0.020", 1.10, 0.020),          # fits delta: beta grows as the Moon recedes
          ("a+6%,e+0.030", 1.06, 0.030),           # second combined run
          # M7 (the past, when the Moon was closer): farthest apogee near perihelion
          ("e-0.010", 1.00, -0.010), ("a-3%", 0.97, 0.0), ("a-6%", 0.94, 0.0), ("a-10%", 0.90, 0.0),
          ("a-10%,e-0.010", 0.90, -0.010), ("a-6%,e-0.005", 0.94, -0.005)]


def run(a_start: float, e_start: float, years: float = YEARS) -> dict:
    t_eval = np.arange(0.0, years * pf.YEAR, STEP_S)
    sol = solve_ivp(pf.rhs, (0.0, t_eval[-1]), pf.initial_state(a_start, e_start), method="DOP853",
                    t_eval=t_eval, rtol=1e-10, atol=1e-3)
    r, v, t = sol.y[:3], sol.y[3:], sol.t
    dist = np.linalg.norm(r, axis=0)
    v2, rv = (v ** 2).sum(0), (r * v).sum(0)
    e_osc = np.linalg.norm(((v2 - pf.MU_EM / dist) * r - rv * v) / pf.MU_EM, axis=0)
    lon = np.unwrap(np.arctan2(r[1], r[0]))
    n = np.polyfit(t, lon, 1)[0]                                   # mean motion, rad/s
    a_n = (pf.MU_EM / n ** 2) ** (1.0 / 3.0)
    i = np.nonzero((dist[1:-1] < dist[:-2]) & (dist[1:-1] < dist[2:]))[0] + 1
    q, tq = _refine(dist, t, i)                                      # perigees
    sun_d = np.linalg.norm(pf.sun_from_earth(tq), axis=0)
    near = sun_d > pf.AU * (1 + pf.E_EARTH) * NEAR_APHELION
    j = np.nonzero((dist[1:-1] > dist[:-2]) & (dist[1:-1] > dist[2:]))[0] + 1
    big_q, tbq = _refine(dist, t, j)                                  # apogees
    near_p = np.linalg.norm(pf.sun_from_earth(tbq), axis=0) < pf.AU * (1 - pf.E_EARTH) * NEAR_PERIHELION
    return dict(a_start_km=a_start, e_start=e_start, years=years, a_n_km=a_n, mean_e=e_osc.mean(),
                mean_dist_km=dist.mean(), q_mean_km=q.mean(), q_min_km=q.min(),
                q_min_near_aphelion_km=q[near].min(), n_near_aphelion=int(near.sum()),
                apogee_max_km=big_q.max(), apogee_max_near_perihelion_km=big_q[near_p].max(),
                n_near_perihelion=int(near_p.sum()))


def _refine(dist, t, i):
    """Parabola through three samples around each extremum: (value, time)."""
    y0, y1, y2 = dist[i - 1], dist[i], dist[i + 1]
    return y1 - 0.125 * (y2 - y0) ** 2 / (y2 - 2 * y1 + y0), t[i] + 0.5 * STEP_S * (y0 - y2) / (y2 - 2 * y1 + y0)


def matched_run(label: str, a_factor: float, de: float, e_target: float) -> dict:
    """Run at a_factor x A0, adjusting the starting eccentricity until the mean eccentricity is e_target."""
    a = A0 * a_factor
    guesses = [E0 + de, E0 + de + 0.002]
    results = [run(a, g) for g in guesses]
    for _ in range(4):
        (g0, r0), (g1, r1) = (guesses[-2], results[-2]), (guesses[-1], results[-1])
        if abs(r1["mean_e"] - e_target) < E_TOL:
            break
        g = g1 + (e_target - r1["mean_e"]) * (g1 - g0) / (r1["mean_e"] - r0["mean_e"])
        guesses.append(g); results.append(run(a, g))
    best = min(results, key=lambda r: abs(r["mean_e"] - e_target))
    if abs(best["mean_e"] - e_target) >= E_TOL:
        raise RuntimeError(f"{label}: mean eccentricity {best['mean_e']:.6f} did not reach {e_target:.6f}")
    return {"label": label, "a_factor": a_factor, "e_offset": de, **best}


def main():
    today = run(A0, E0)
    e_today = today["mean_e"]
    with ProcessPoolExecutor() as pool:
        rows = list(pool.map(matched_run, *zip(*[(lab, af, de, e_today + de) for lab, af, de in DESIGN])))
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow({k: (f"{v:.8g}" if isinstance(v, float) else v) for k, v in row.items()})
    for row in rows:
        print(f"{row['label']:8s} a_n {row['a_n_km']:,.1f} km  mean e {row['mean_e']:.5f}  "
              f"closest near aphelion {row['q_min_near_aphelion_km']:,.1f} km (from {row['n_near_aphelion']} perigees)  "
              f"closest {row['q_min_km']:,.1f}  mean perigee {row['q_mean_km']:,.1f}")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
