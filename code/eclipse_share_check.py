"""Validation (D6): does today's eclipse geometry reproduce the real split of central eclipses into total,
hybrid and annular?

Target: the Five Millennium Canon of Solar Eclipses, -1999 to +3000 (Espenak & Meeus 2006, NASA/TP-2006-214141):
7,604 central eclipses: 3,147 total, 569 hybrid and 3,888 annular. These counts exclude 26 noncentral total and
68 noncentral annular eclipses (https://eclipse.gsfc.nasa.gov/SEcat5/SEcatalog.html).

Method:
  1. Integrate the Sun-perturbed Moon (perigee_feasibility.py) for YEARS years, with the starting eccentricity set
     so the mean eccentricity is the real 0.0549, and record every new Moon (conjunction in ecliptic longitude) with
     the Moon's distance d, the Sun's distance and the Moon's ecliptic latitude.
  2. Classify each new Moon with the model's own geometry (eclipse_model.py: lunar radius k = 0.272274, solar radius
     695,700 km):
       total   if the Moon covers the Sun even at the ends of the track, where the observer is about d away;
       annular if it fails to cover the Sun even at mid-track, d - R sqrt(1 - gamma^2) away;
       hybrid  otherwise (total near mid-track, annular towards the ends).
     gamma is the shadow axis's closest distance from Earth's centre in Earth radii, d sin(latitude) / R.
  3. Two estimates: (a) all new Moons, averaging over gamma uniform in (-1, 1), which is how central eclipses are
     distributed; (b) only the new Moons that actually give a central eclipse (|gamma| < 1), with their own gamma.

Run:  python3 eclipse_share_check.py      (reuses data/eclipse_share_newmoons.csv; add --integrate to redo the
      1,000-year integration, a few minutes)
Writes data/eclipse_share_newmoons.csv and results/eclipse_share_check.md.
"""
import csv
import sys
from datetime import date
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

import eclipse_model as m
import perigee_feasibility as pf

HERE = Path(__file__).resolve().parent.parent
CSV_OUT = HERE / "data" / "eclipse_share_newmoons.csv"
MD_OUT = HERE / "results" / "eclipse_share_check.md"
YEARS = 1000.0
A0 = 386_600.0
E0 = 0.076 + (m.E_MOON_NOW - 0.054606)        # today's run gives mean e 0.054606 at 0.076 (data/m4_orbit_runs.csv)
CANON = {"total": 3147, "hybrid": 569, "annular": 3888}
CANON_SUN_ARCSEC = 959.63                      # solar semi-diameter at 1 au used by the Canon (Espenak & Meeus 2006)


def new_moons(years: float = YEARS):
    """Integrate and return arrays (t, Moon distance, Sun distance, Moon ecliptic latitude) at each new Moon."""
    def conj(t, y):                                                     # z-component of r_moon x r_sun
        s = pf.sun_from_earth(t)
        return y[0] * s[1] - y[1] * s[0]
    conj.direction = -1.0          # sin(lambda_sun - lambda_moon) falls through 0 at new Moon, rises at full Moon
    sol = solve_ivp(pf.rhs, (0.0, years * pf.YEAR), pf.initial_state(A0, E0), method="DOP853",
                    rtol=1e-10, atol=1e-3, events=conj)
    t, y = sol.t_events[0], sol.y_events[0]
    keep = []
    for ti, yi in zip(t, y):                                            # keep conjunctions, drop oppositions
        s = pf.sun_from_earth(ti)
        keep.append(yi[0] * s[0] + yi[1] * s[1] > 0)
    keep = np.array(keep)
    t, y = t[keep], y[keep]
    r = np.linalg.norm(y[:, :3], axis=1)
    sun = np.array([np.linalg.norm(pf.sun_from_earth(ti)) for ti in t])
    lat = np.arcsin(y[:, 2] / r)
    return t, r, sun, lat


def classify(d, sun_d, gamma, sun_radius_km=m.R_SUN_KM, k=m.K_TOTALITY):
    """'total', 'hybrid' or 'annular' for one central eclipse."""
    sun_ang = np.arctan(sun_radius_km / sun_d)
    moon = lambda dist: np.arctan(k * m.R_EARTH_KM / dist)
    if moon(np.sqrt(d ** 2 - m.R_EARTH_KM ** 2)) >= sun_ang:
        return "total"
    if moon(d - m.R_EARTH_KM * np.sqrt(1.0 - gamma ** 2)) < sun_ang:
        return "annular"
    return "hybrid"


def shares_all(d, sun_d, sun_radius_km=m.R_SUN_KM, k=m.K_TOTALITY, n_gamma=201, weighted=False):
    """Shares over all new Moons, averaging over gamma uniform in (-1, 1) (vectorised form of classify).
    weighted: weight each new Moon by its chance of giving a central eclipse, which is proportional to the latitude
    window arcsin(R / d), so a closer Moon counts for more."""
    g = np.linspace(-1, 1, n_gamma + 2)[1:-1][None, :]
    d, sun_d = np.asarray(d)[:, None], np.asarray(sun_d)[:, None]
    sun_ang = np.arctan(sun_radius_km / sun_d)
    ends = np.arctan(k * m.R_EARTH_KM / np.sqrt(d ** 2 - m.R_EARTH_KM ** 2)) >= sun_ang
    mid = np.arctan(k * m.R_EARTH_KM / (d - m.R_EARTH_KM * np.sqrt(1.0 - g ** 2))) >= sun_ang
    total = np.broadcast_to(ends, mid.shape)
    hybrid = mid & ~total
    w = np.broadcast_to(np.arcsin(m.R_EARTH_KM / d) if weighted else np.ones_like(d), mid.shape)
    n = w.sum()
    return {"total": (w * total).sum() / n, "hybrid": (w * hybrid).sum() / n, "annular": (w * (~mid & ~total)).sum() / n}


def shares_central(d, sun_d, lat, sun_radius_km=m.R_SUN_KM, k=m.K_TOTALITY):
    gamma = d * np.sin(lat) / m.R_EARTH_KM
    sel = np.abs(gamma) < 1.0
    counts = {"total": 0, "hybrid": 0, "annular": 0}
    for di, si, gi in zip(d[sel], sun_d[sel], gamma[sel]):
        counts[classify(di, si, gi, sun_radius_km, k)] += 1
    n = sum(counts.values())
    return {c: v / n for c, v in counts.items()}, n


def load_new_moons(path: Path = CSV_OUT):
    data = np.loadtxt(path, delimiter=",", skiprows=1)
    return data[:, 0] * pf.YEAR, data[:, 1], data[:, 2], data[:, 3]


def main():
    if CSV_OUT.exists() and "--integrate" not in sys.argv:
        t, d, sun_d, lat = load_new_moons()
    else:
        t, d, sun_d, lat = new_moons()
        CSV_OUT.parent.mkdir(exist_ok=True)
        with open(CSV_OUT, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["t_yr", "moon_distance_km", "sun_distance_km", "moon_latitude_rad"])
            for row in zip(t / pf.YEAR, d, sun_d, lat):
                w.writerow([f"{row[0]:.5f}", f"{row[1]:.2f}", f"{row[2]:.1f}", f"{row[3]:.6f}"])
    canon_n = sum(CANON.values())
    canon = {c: v / canon_n for c, v in CANON.items()}
    canon_sun_km = np.tan(CANON_SUN_ARCSEC * m.ARCSEC) * m.AU_KM
    sc, nc = shares_central(d, sun_d, lat)
    rows = [("**Central eclipses only, their own gamma (headline)**", sc, nc),
            ("All new Moons, gamma averaged, weighted by the central-eclipse window", shares_all(d, sun_d, weighted=True), len(d)),
            ("All new Moons, gamma averaged, unweighted", shares_all(d, sun_d), len(d)),
            ("As the headline, with the Canon's solar radius", shares_central(d, sun_d, lat, canon_sun_km)[0], nc)]
    lines = ["# Validation: today's split of central eclipses (D6)", "",
             f"Generated by `eclipse_share_check.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             f"{YEARS:,.0f}-year Sun-perturbed integration, {len(d):,} new Moons (mean Moon distance at new Moon "
             f"{d.mean():,.0f} km; range {d.min():,.0f}-{d.max():,.0f} km). Target: Five Millennium Canon "
             f"(Espenak & Meeus 2006), {canon_n:,} central eclipses.", "",
             "| Estimate | New Moons used | Total | Hybrid | Annular |", "|---|---|---|---|---|",
             f"| Five Millennium Canon | {canon_n:,} | {canon['total']:.1%} | {canon['hybrid']:.1%} | {canon['annular']:.1%} |"]
    for name, sh, n in rows:
        lines.append(f"| {name} | {n:,} | {sh['total']:.1%} | {sh['hybrid']:.1%} | {sh['annular']:.1%} |")
    worst = max(abs(sc[c] - canon[c]) for c in CANON)
    lines += ["", f"The headline agrees with the Canon to within {100 * worst:.1f} percentage points in every class, against a "
              f"sampling uncertainty of about +/-{100 * np.sqrt(0.45 * 0.55 / nc):.1f} points for {nc:,} eclipses. A closer Moon "
              "has a wider latitude window for a central eclipse, so real central eclipses favour a close Moon and hence "
              "totality; the unweighted average over all new Moons misses this and gives too few totals, and weighting by "
              "the window restores them. The Canon uses a solar semi-diameter of "
              f"{CANON_SUN_ARCSEC}\" at 1 au ({canon_sun_km:,.0f} km); the model uses the IAU nominal radius "
              f"{m.R_SUN_KM:,.0f} km, which makes no material difference.", "",
              "What this validates: today's calibration (lunar radius, the Moon's distances from the orbit runs, the "
              "Sun's size, the observer's position). It says nothing about the future evolution.", ""]
    MD_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
