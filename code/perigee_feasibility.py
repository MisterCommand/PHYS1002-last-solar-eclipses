"""Feasibility test for the research plan's orbit-integration step.

Integrates the Moon's motion about the Earth with the Sun's pull included
(Earth-Moon barycentre on a fixed Kepler ellipse around the Sun), then
measures the Moon's perigee distances. Two checks:

  1. At today's lunar distance, do the perigees look like the real Moon's?
     (closest perigees ~356,400-356,500 km within a few decades; extreme
     356,371 km over AD 1500-2500; closest near Earth's aphelion ~357,300 km;
     Meeus 2003)
  2. If the Moon is moved 6% farther out, does the closest perigee grow by
     less than 6%? (The Sun stretches the orbit more, so the plan's
     "closest perigee proportional to mean distance" assumption would fail.)

Run:  python3 perigee_feasibility.py      (numpy + scipy; about a minute)

Note (M4, revision R13): check 2 is superseded by m4_orbit_runs.py. It keeps the STARTING (osculating)
eccentricity fixed, but the Sun's forcing of the eccentricity grows as the Moon recedes, so the farther
orbit ends up with a lower MEAN eccentricity. With the mean eccentricity held fixed, the closest perigee
grows slightly LESS than the distance (about 0.4% less per 10%), the opposite sign to this script's result.
"""
import numpy as np
from scipy.integrate import solve_ivp

MU_EM = 403_503.2           # km^3 s^-2, G(M_earth + M_moon)
MU_S = 1.32712440018e11     # km^3 s^-2, G M_sun
AU = 149_597_870.7          # km
E_EARTH = 0.0167
N_EARTH = np.sqrt(MU_S / AU**3)
YEAR = 365.25 * 86400.0


def sun_from_earth(t):
    """Position of the Sun seen from the Earth-Moon barycentre (perihelion on +x at t=0)."""
    M = N_EARTH * t
    E = M.copy() if np.ndim(M) else M
    for _ in range(8):                                      # Kepler's equation
        E = E - (E - E_EARTH * np.sin(E) - M) / (1 - E_EARTH * np.cos(E))
    x = AU * (np.cos(E) - E_EARTH)
    y = AU * np.sqrt(1 - E_EARTH**2) * np.sin(E)
    return -np.array([x, y, 0.0 * x])


def rhs(t, s):
    r, v = s[:3], s[3:]
    d = sun_from_earth(t)
    rr = np.linalg.norm(r)
    dr = d - r
    acc = -MU_EM * r / rr**3 + MU_S * (dr / np.linalg.norm(dr)**3 - d / np.linalg.norm(d)**3)
    return np.concatenate([v, acc])


def initial_state(a, e, inc_deg=5.145):
    """Moon at perigee, osculating elements (a, e, i), node on the x-axis."""
    rp = a * (1 - e)
    vp = np.sqrt(MU_EM * (1 + e) / rp)
    i = np.radians(inc_deg)
    return np.array([rp, 0.0, 0.0, 0.0, vp * np.cos(i), vp * np.sin(i)])


def perigees(a, e0, years=60.0):
    t_eval = np.arange(0, years * YEAR, 3600.0)              # hourly samples
    sol = solve_ivp(rhs, (0, t_eval[-1]), initial_state(a, e0), method="DOP853",
                    t_eval=t_eval, rtol=1e-10, atol=1e-3)
    dist = np.linalg.norm(sol.y[:3], axis=0)
    i = np.nonzero((dist[1:-1] < dist[:-2]) & (dist[1:-1] < dist[2:]))[0] + 1
    sun_dist = np.linalg.norm(sun_from_earth(sol.t[i]), axis=0)
    return dist.mean(), dist[i], sun_dist


def summary(label, a, e0):
    mean_d, q, sun_d = perigees(a, e0)
    near_aph = sun_d > AU * (1 + E_EARTH) * 0.9995           # within about two weeks of aphelion
    print(f"{label}: mean distance {mean_d:,.0f} km | mean perigee {q.mean():,.0f} km | "
          f"closest perigee {q.min():,.0f} km | closest near aphelion {q[near_aph].min():,.0f} km")
    return mean_d, q.min(), q[near_aph].min()


if __name__ == "__main__":
    # Starting values calibrated so the run matches the real Moon: time-averaged distance
    # ~385,000 km and mean perigee ~363,300 km (gives 385,233 and 363,173 km over 30 years).
    A0, E0 = 386_600.0, 0.076
    base = summary("Today's Moon      ", A0, E0)
    far = summary("Moon 6% farther   ", A0 * 1.06, E0)
    print(f"\nMean distance grew by {far[0] / base[0] - 1:.2%}; closest perigee by {far[1] / base[1] - 1:.2%}; "
          f"closest perigee near aphelion by {far[2] / base[2] - 1:.2%}")
