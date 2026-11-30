"""When do total solar eclipses end?  Models M0-M4 of research-plan.md.

M0  Geometry: does the closest Moon look larger than the smallest Sun?
M1  Published estimates reproduced from their own assumptions, then changed
    one assumption at a time into ours (a "waterfall") to trace why they differ.
M2  The Sun's growth from a standard solar model (Bahcall et al. 2001),
    checked against Schroder & Smith (2008) and the MIST track.
M3  Earth's chaotic eccentricity as statistics (Laskar 2008): T1, T2, flickering ratio.
M4  The shape of the Moon's orbit: the tidal trend in its eccentricity (Williams & Boggs 2016)
    and the Sun's stretching of the orbit as the Moon recedes (m4_orbit_runs.py).
M5  Physical recession histories: today's rate continuing (S1), supercontinent futures (S2, Davies et al.
    2020), an ocean-resonance model (S3, Tyler 2021) and the rock-record mean (S4), with backward checks.
M7  The window: when annular eclipses first became possible, so how long total and annular eclipses coexist.
    (M6, the Monte Carlo and sensitivity ranking, is in run_m6.py.)

Conventions: time t in Gyr from today; distances in km; angles in radians
unless the name ends in _arcsec. Every constant names its source.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass, field, replace
from functools import lru_cache
from pathlib import Path
from typing import Callable, Optional

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import rice

ARCSEC = np.pi / (180.0 * 3600.0)
MILE_KM = 1.609344

# ---------------------------------------------------------------- constants
AU_KM = 149_597_870.7            # IAU 2012 Resolution B2
R_EARTH_KM = 6378.137            # equatorial radius (WGS84)
R_SUN_KM = 695_700.0             # IAU 2015 Resolution B3 nominal radius (Prsa et al. 2016)
K_TOTALITY = 0.272274            # lunar radius / Earth radius used for the umbra (Meeus 2003, Remark 1)
K_MEAN = 0.272508                # IAU 1982 mean-radius ratio (Meeus 2003, Remark 1)
A_MOON_KM = 384_400.0            # mean Earth-Moon distance
Q_APHELION_KM = 357_345.0        # closest Moon at an aphelion eclipse: 2186 July 16 (Meeus 2003, Remark 3)
RECESSION_CM_YR = 3.830          # Williams & Boggs (2016): 38.30 +/- 0.08 mm/yr
E_EARTH_NOW = 0.0167             # Earth's present orbital eccentricity
E_EARTH_MAX = 0.058              # top of Earth's eccentricity range over recent Myr (Berger & Loutre 1991, as cited in the
                                 # paper); integrations over +/-250 Myr reach 0.0679 (Laskar et al. 2004)
SUN_AGE_GYR = 4.57               # present solar age used by Bahcall et al. (2001), Table 1 note

CM_PER_YR_TO_KM_PER_GYR = 1e4    # 1 cm/yr = 1e-5 km/yr = 1e4 km/Gyr

# ------------------------------------------------------------- solar models
# Bahcall, Pinsonneault & Basu (2001), ApJ 555, 990: Tables 1 and 2 (standard solar model),
# radius and luminosity relative to today, ages 0.0-8.0 Gyr in 0.2 Gyr steps. Transcribed
# from the PDF; check against Articles/ before citing.
BP01_AGE_GYR = np.round(np.arange(0.0, 8.0 + 1e-9, 0.2), 1)
BP01_RADIUS = np.array([
    0.869, 0.882, 0.888, 0.892, 0.897, 0.901, 0.906, 0.910, 0.915, 0.920, 0.924,
    0.929, 0.934, 0.940, 0.945, 0.951, 0.956, 0.962, 0.968, 0.974, 0.981,
    0.987, 0.994, 1.001, 1.008, 1.016, 1.023, 1.031, 1.040, 1.048, 1.057,
    1.066, 1.075, 1.085, 1.095, 1.105, 1.116, 1.127, 1.139, 1.152, 1.166])
BP01_LUMINOSITY = np.array([
    0.677, 0.721, 0.733, 0.744, 0.754, 0.764, 0.775, 0.786, 0.797, 0.808, 0.820,
    0.831, 0.844, 0.856, 0.869, 0.882, 0.896, 0.910, 0.924, 0.939, 0.954,
    0.970, 0.986, 1.003, 1.020, 1.037, 1.055, 1.073, 1.092, 1.112, 1.132,
    1.152, 1.172, 1.193, 1.214, 1.235, 1.256, 1.278, 1.304, 1.332, 1.363])
assert len(BP01_AGE_GYR) == len(BP01_RADIUS) == len(BP01_LUMINOSITY) == 41

SolarTrack = Callable[[np.ndarray], np.ndarray]


def _bp01(column: np.ndarray, t_gyr) -> np.ndarray:
    age = SUN_AGE_GYR + np.asarray(t_gyr, dtype=float)
    if np.any(age < BP01_AGE_GYR[0] - 1e-9) or np.any(age > BP01_AGE_GYR[-1] + 1e-9):
        raise ValueError(f"solar age outside Bahcall et al. (2001) table (0-8 Gyr): t = {t_gyr}")
    return np.interp(age, BP01_AGE_GYR, column) / np.interp(SUN_AGE_GYR, BP01_AGE_GYR, column)


def sun_bahcall2001(t_gyr) -> np.ndarray:
    """Solar radius relative to today (Bahcall et al. 2001, Table 1), t in Gyr from today."""
    return _bp01(BP01_RADIUS, t_gyr)


def luminosity_bahcall2001(t_gyr) -> np.ndarray:
    """Solar luminosity relative to today (Bahcall et al. 2001, Table 2)."""
    return _bp01(BP01_LUMINOSITY, t_gyr)


def sun_fixed(t_gyr) -> np.ndarray:
    """No solar growth."""
    return np.ones_like(np.asarray(t_gyr, dtype=float))


def sun_linear(percent_per_gyr: float) -> SolarTrack:
    """Radius growing linearly by the given percentage per Gyr (as some published estimates assume)."""
    def track(t_gyr):
        return 1.0 + percent_per_gyr / 100.0 * np.asarray(t_gyr, dtype=float)
    track.__name__ = f"sun_linear_{percent_per_gyr:g}pct"
    return track


def sun_scaled(base: SolarTrack, factor: float) -> SolarTrack:
    """Same shape as `base` but with its growth (R - 1) multiplied by `factor`."""
    def track(t_gyr):
        return 1.0 + factor * (base(t_gyr) - 1.0)
    track.__name__ = f"{base.__name__}_x{factor:.3f}"
    return track


# MIST v1.2 (Choi et al. 2016), 1.0 solar-mass track, [Fe/H] = 0, no rotation, extracted by
# extract_mist_track.py into data/mist_sun_track.csv (provenance in data/mist/README.md).
# Caution: this grid track starts with Y = 0.2703, Z = 0.0143, not the composition of MIST's own
# solar-calibrated model (Y = 0.2612, Z = 0.0150; Choi et al. 2016, Table 2). At 4.57 Gyr it is
# 2.5% larger and 11% brighter than the Sun, so it is compared both at the same AGE and at the
# same EVOLUTIONARY STATE (from the point where it has today's radius, or today's luminosity).
MIST_CSV = Path(__file__).resolve().parent.parent / "data" / "mist_sun_track.csv"


@lru_cache(maxsize=1)
def mist_table() -> dict:
    with open(MIST_CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    return {k: np.array([float(r[k]) for r in rows]) for k in ("age_gyr", "radius_rsun", "luminosity_lsun", "teff_k")}


def mist_start_age(match: str) -> float:
    """Age on the MIST track that stands in for 'today'."""
    tab = mist_table()
    if match == "age":
        return SUN_AGE_GYR
    column = {"radius": "radius_rsun", "luminosity": "luminosity_lsun"}[match]
    ms = tab["age_gyr"] < 9.0                                   # main sequence: radius and luminosity rise steadily
    return float(np.interp(1.0, tab[column][ms], tab["age_gyr"][ms]))


def sun_mist(match: str = "radius") -> SolarTrack:
    """Solar radius relative to 'today' from the MIST track; match = 'age', 'radius' or 'luminosity'."""
    tab, age0 = mist_table(), mist_start_age(match)
    r0 = float(np.interp(age0, tab["age_gyr"], tab["radius_rsun"]))

    def track(t_gyr):
        age = age0 + np.asarray(t_gyr, dtype=float)
        if np.any(age > tab["age_gyr"][-1]) or np.any(age < tab["age_gyr"][0]):
            raise ValueError(f"age outside the extracted MIST track: t = {t_gyr}")
        return np.interp(age, tab["age_gyr"], tab["radius_rsun"]) / r0
    track.__name__ = f"sun_mist_{match}"
    return track


# Schroder & Smith (2008), MNRAS 386, 155, Section 2: stated luminosity and effective
# temperature at two future ages (present age 4.58 Gyr, present Teff 5774 K).
SS08_AGE_NOW_GYR = 4.58
SS08_TEFF_NOW_K = 5774.0
SS08_POINTS = {7.13: (1.26, 5820.0), 10.0: (1.84, 5751.0)}   # age Gyr: (L / L_now, Teff K)
SS08_STATED_RADIUS_10GYR = 1.37                                 # "37 per cent larger than today"


def ss08_radius(luminosity: float, teff_k: float) -> float:
    """Radius relative to today from Stefan-Boltzmann: R ~ sqrt(L) / Teff^2."""
    return float(np.sqrt(luminosity) * (SS08_TEFF_NOW_K / teff_k) ** 2)


# ----------------------------------------------------------- the model (M0)
@dataclass(frozen=True)
class Setup:
    """One complete set of assumptions for the eclipse geometry and its evolution."""
    label: str
    recession_cm_yr: float = RECESSION_CM_YR   # growth rate of the Moon's MEAN distance
    perigee_growth: str = "proportional"       # "proportional": closest distance grows by (q0/a0) x rate
                                               # "direct": the rate is applied to the closest distance itself
    q0_km: float = Q_APHELION_KM               # closest Earth-centre distance of the Moon today
    moon_k: float = K_TOTALITY                 # lunar radius in Earth radii
    observer: str = "surface"                  # "surface": Moon overhead (1 Earth radius closer); "centre"
    earth_e: float = E_EARTH_NOW               # Earth's eccentricity; the Sun is at aphelion, a(1 + e)
    sun_now_arcsec: Optional[float] = None     # override: the Sun's present angular diameter at that distance
    sun_growth: SolarTrack = field(default=sun_bahcall2001)
    moon_diam_arcsec: Optional[Callable] = None  # override: Moon's angular diameter vs t (reproductions only)
    # M4: the shape of the Moon's orbit. The defaults switch it off (the M2-M3 model).
    moon_e_trend: str = "none"                 # "none"; "held": today's 1.50e-11/yr forever (pair only with
                                               # today's recession rate); "tidal": tied to the tides (moon_e)
    k_earth: float = None                      # "tidal": Earth-tide pumping, d ln e = k_earth x d ln a
                                               # (None = K_EARTH_LLR, today's measured ratio)
    lunar_tide_factor: float = 1.0             # "tidal": tides raised in the Moon, relative to today's
    solar_stretch: float = 0.0                 # gamma: (q/a) changes by gamma x (a/a0 - 1) as the Moon recedes
    # M5: a recession history replaces the constant rate when given (recession_cm_yr is then ignored)
    history: Optional["RecessionHistory"] = None
    moon_edot_per_gyr: Optional[float] = None  # "held" trend: eccentricity change per Gyr (None = today's 0.015)
    perigee_beta: Optional[float] = None       # closest-approach response to eccentricity (None = M4_BETA)
    perigee_delta: Optional[float] = None      # change of that response with distance (None = M4_DELTA)
    perigee_earth_e_coeff: float = 0.0         # d(q/a)/d(Earth e) at an aphelion eclipse; 0 = off (limitations check,
                                               # PERIGEE_EARTH_E_COEFF from m4_earth_e_runs.py)
    # M7: how much larger the Moon must look than the Sun for the eclipse to count (diameters, arcsec).
    # 0 = any total eclipse; 30 = Gonzalez's (1999) "perfect eclipse" criterion.
    excess_arcsec: float = 0.0

    def __post_init__(self):
        if self.perigee_growth not in ("proportional", "direct"):
            raise ValueError(f"perigee_growth must be 'proportional' or 'direct', not {self.perigee_growth!r}")
        if self.observer not in ("surface", "centre"):
            raise ValueError(f"observer must be 'surface' or 'centre', not {self.observer!r}")
        if self.moon_e_trend not in ("none", "held", "tidal"):
            raise ValueError(f"moon_e_trend must be 'none', 'held' or 'tidal', not {self.moon_e_trend!r}")
        if self.perigee_growth == "direct" and (self.moon_e_trend != "none" or self.solar_stretch != 0.0):
            raise ValueError("the M4 orbit-shape terms need perigee_growth='proportional'")


def moon_distance_km(t_gyr, s: Setup) -> np.ndarray:
    """The Moon's mean distance at time t: from the recession history if the setup has one (M5),
    otherwise from a constant recession rate."""
    if s.history is not None:
        return s.history.a(t_gyr)
    return A_MOON_KM + s.recession_cm_yr * CM_PER_YR_TO_KM_PER_GYR * np.asarray(t_gyr, dtype=float)


def closest_moon_km(t_gyr, s: Setup) -> np.ndarray:
    """Closest Earth-centre distance of the Moon at time t.
    'proportional' (our model): q = a x [q0/a0 - beta (1 + delta x) (e - e0)] x [1 + gamma x], x = a/a0 - 1,
    where e is the Moon's mean eccentricity (M4); with the M4 terms off this is q0 x a/a0.
    'direct' (some published estimates): the recession rate is added to the closest distance itself."""
    t = np.asarray(t_gyr, dtype=float)
    if s.perigee_growth == "direct":
        return s.q0_km + s.recession_cm_yr * CM_PER_YR_TO_KM_PER_GYR * t
    a = moon_distance_km(t, s)
    x = a / A_MOON_KM - 1.0
    beta = M4_BETA if s.perigee_beta is None else s.perigee_beta
    delta = M4_DELTA if s.perigee_delta is None else s.perigee_delta
    shape = s.q0_km / A_MOON_KM - beta * (1.0 + delta * x) * (moon_e(t, s) - E_MOON_NOW)
    shape = shape + s.perigee_earth_e_coeff * (np.asarray(s.earth_e) - E_EARTH_NOW)
    return a * shape * (1.0 + s.solar_stretch * x)


def moon_angle(t_gyr, s: Setup) -> np.ndarray:
    """Largest angular radius of the Moon for the chosen observer, less half the required excess (M7)."""
    if s.moon_diam_arcsec is not None:
        return 0.5 * (s.moon_diam_arcsec(np.asarray(t_gyr, dtype=float)) - s.excess_arcsec) * ARCSEC
    d = closest_moon_km(t_gyr, s) - (R_EARTH_KM if s.observer == "surface" else 0.0)
    return np.arctan(s.moon_k * R_EARTH_KM / d) - 0.5 * s.excess_arcsec * ARCSEC


def sun_angle(t_gyr, s: Setup) -> np.ndarray:
    """Smallest angular radius of the Sun (Earth at aphelion), including solar growth."""
    if s.sun_now_arcsec is not None:
        base = 0.5 * s.sun_now_arcsec * ARCSEC
    else:
        base = np.arctan(R_SUN_KM / (AU_KM * (1.0 + s.earth_e)))
    return np.arctan(np.tan(base) * s.sun_growth(t_gyr))


def margin(t_gyr, s: Setup) -> np.ndarray:
    """How much larger the Moon looks than the Sun (0.08 = 8%). Totality possible while > 0."""
    return moon_angle(t_gyr, s) / sun_angle(t_gyr, s) - 1.0


BP01_T_MAX_GYR = BP01_AGE_GYR[-1] - SUN_AGE_GYR      # last time covered by the solar table (3.43 Gyr)


def end_time_myr(s: Setup, t_max_gyr: Optional[float] = None) -> float:
    """Myr from now when totality FIRST becomes impossible under setup s.
    Searches to 10 Gyr, or to the end of the solar table when the solar track is table-based.
    Scans on a 1 Myr grid for the first sign change, then refines it, so fitted curves that
    turn around later (e.g. a quadratic) do not mislead it. Returns nan if no crossing is found."""
    if t_max_gyr is None:
        t_max_gyr = 10.0
        try:
            margin(t_max_gyr, s)
        except ValueError:                               # solar track only defined to 8 Gyr of age
            t_max_gyr = BP01_T_MAX_GYR
    t = np.linspace(0.0, t_max_gyr, int(round(t_max_gyr * 1000)) + 1)
    m = margin(t, s)
    if m[0] <= 0.0:
        return 0.0
    below = np.nonzero(m <= 0.0)[0]
    if below.size == 0:
        return float("nan")
    i = below[0]
    return brentq(lambda x: float(margin(x, s)), t[i - 1], t[i], xtol=1e-9) * 1e3


def present_margins() -> dict:
    """M0 check: today's best-case margin for each observer (closest Moon, Sun at present aphelion)."""
    return {obs: float(margin(0.0, Setup("today", observer=obs, sun_growth=sun_fixed)))
            for obs in ("surface", "centre")}


def sun_diameter_arcsec(distance_au: float) -> float:
    return 2.0 * np.arctan(R_SUN_KM / (AU_KM * distance_au)) / ARCSEC


# ------------------------------------------------- M4: the shape of the Moon's orbit
# Williams & Boggs (2016), Table 11, LLR solution D (their preferred solution), rates today:
#   Earth tides: da/dt = 38.71 mm/yr, de/dt = +20.74e-12 /yr
#   Moon tide:   da/dt = -0.39 mm/yr, de/dt = -5.72e-12 /yr   (Moon core-mantle boundary: 0)
#   Total:       da/dt = 38.30 mm/yr, de/dt = 15.02e-12 /yr   (abstract: (1.50 +/- 0.10)e-11 /yr)
# Lunar mean eccentricity 0.0549 (their constants table).
E_MOON_NOW = 0.0549
EDOT_TOTAL_PER_YR = 1.50e-11
EDOT_EARTH_PER_YR = 20.74e-12
EDOT_MOON_PER_YR = -5.72e-12
# Earth-tide pumping as d ln e = K d ln a. Calibrated so that today's TOTAL recession rate gives today's
# Earth-tide de/dt; the Earth-tide recession alone (38.71 mm/yr) is 1% faster than the total.
K_EARTH_LLR = EDOT_EARTH_PER_YR * A_MOON_KM / (E_MOON_NOW * RECESSION_CM_YR * 1e-5)      # = 3.79
# Textbook ratio for an Earth with the same tidal lag at every frequency (constant Q): de/dt = (19/8)(e/a) da/dt
# (Goldreich 1963, sole author; Murray & Dermott 1999, Sect. 4.9). The research note (revision R21) records checking
# the 19/8 ratio against Goldreich. Used as the low case.
K_EARTH_CONSTANT_Q = 19.0 / 8.0
# Tides raised in the Moon damp e as e x a^(-13/2) for a constant lunar Q (same sources, same caveat).
LUNAR_TIDE_POWER = -6.5

# Fitted from data/m4_orbit_runs.csv (m4_orbit_runs.py: Sun-perturbed integration, 200 years per run):
M4_BETA = 1.19      # closest perigee near aphelion: d(q/a)/d(mean e) = -1.19 (runs at mean e - 0.005 ... + 0.035)
M4_GAMMA = -0.041   # solar stretching: (q/a) falls 0.41% per 10% of recession at fixed mean e (runs at +3, +6, +10%)
M4_DELTA = 0.45     # beta grows by delta x (a/a0 - 1) as the Moon recedes (two runs where both change: 0.35-0.55)
# M7: farthest apogee near perihelion (the best case for an annular eclipse), from the orbit runs. Today's run gives
# 406,525 km; corrected to the real mean eccentricity (0.0549 against the run's 0.0546) with beta_ap, 406,710 km.
# The same correction brings the run's closest perigee near aphelion to within 67 km of Meeus's 357,345 km, and
# 406,710 km is within 11 km of the 406,720 km "most distant apogee" used in the scoping (that figure has no confirmed
# source; M7 is not in the paper).
Q_APOGEE_PERIHELION_KM = 406_710.0
M7_BETA_AP = 1.22    # d(Q/a)/d(mean e) for the farthest apogee near perihelion (runs at mean e - 0.010 ... + 0.035)
M7_GAMMA_AP = -0.011  # Q/a changes by gamma x (a/a0 - 1) at fixed mean e (runs at -3, -6, -10%)
M7_DELTA_AP = 0.32   # beta_ap changes by delta x (a/a0 - 1) (two runs where both change)


M4_RUNS_CSV = Path(__file__).resolve().parent.parent / "data" / "m4_orbit_runs.csv"


def _orbit_runs(path: Path = M4_RUNS_CSV) -> dict:
    with open(path, newline="", encoding="utf-8") as fh:
        return {r["label"]: {k: (v if k == "label" else float(v)) for k, v in r.items()} for r in csv.DictReader(fh)}


def fit_m4_orbit_runs(path: Path = M4_RUNS_CSV) -> dict:
    """Fit beta (runs at today's distance), gamma (runs at today's mean eccentricity) and delta (runs where both
    change), each by least squares through today's run, then compare the full formula with every run.
    q/a uses the closest perigee near aphelion and the mean-motion distance a_n."""
    rows = {k: r for k, r in _orbit_runs(path).items() if r["a_factor"] >= 1.0}   # the future: Moon farther than today
    today = rows["today"]
    ratio = lambda r: r["q_min_near_aphelion_km"] / r["a_n_km"]
    xof = lambda r: r["a_n_km"] / today["a_n_km"] - 1.0
    deof = lambda r: r["mean_e"] - today["mean_e"]
    c0 = ratio(today)
    e_rows = [r for r in rows.values() if r["a_factor"] == 1.0 and r["label"] != "today"]
    a_rows = [r for r in rows.values() if r["e_offset"] == 0.0 and r["a_factor"] > 1.0]
    combos = [r for r in rows.values() if r["a_factor"] > 1.0 and r["e_offset"] != 0.0]
    de = np.array([deof(r) for r in e_rows])
    beta = -float(de @ np.array([ratio(r) - c0 for r in e_rows]) / (de @ de))
    dx = np.array([xof(r) for r in a_rows])
    gamma = float(dx @ np.array([ratio(r) / c0 - 1.0 for r in a_rows]) / (dx @ dx))

    def formula(r, delta):
        x = xof(r)
        return (c0 - beta * (1.0 + delta * x) * deof(r)) * (1.0 + gamma * x) / c0 - 1.0
    delta = 0.0
    if combos:                                           # the formula is linear in delta
        slope = np.array([formula(r, 1.0) - formula(r, 0.0) for r in combos])
        miss = np.array([ratio(r) / c0 - 1.0 - formula(r, 0.0) for r in combos])
        delta = float(slope @ miss / (slope @ slope))
    checks = [dict(label=r["label"], run=ratio(r) / c0 - 1.0, model=formula(r, delta)) for r in rows.values()]
    return dict(beta=beta, gamma=gamma, delta=delta, c0=c0, today=today, rows=rows, checks=checks,
                max_residual=max(abs(c["run"] - c["model"]) for c in checks),
                n_combined=len(combos))


EARTH_E_RUNS_CSV = Path(__file__).resolve().parent.parent / "data" / "m4_earth_e_runs.csv"
# d(q/a)/d(Earth e) for the closest perigee near aphelion, fitted from data/m4_earth_e_runs.csv (m4_earth_e_runs.py).
# Off by default (Setup.perigee_earth_e_coeff = 0); used only for the limitations check in paper_numbers.py.
PERIGEE_EARTH_E_COEFF = 0.041


def fit_earth_e_runs(path: Path = EARTH_E_RUNS_CSV) -> dict:
    """Least-squares slope of q/a_n against Earth's eccentricity, through the run at today's eccentricity."""
    with open(path, newline="", encoding="utf-8") as fh:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(fh)]
    ref = min(rows, key=lambda r: abs(r["e_earth"] - E_EARTH_NOW))
    ratio = lambda r: r["q_min_near_aphelion_km"] / r["a_n_km"]
    x = np.array([r["e_earth"] - ref["e_earth"] for r in rows if r is not ref])
    y = np.array([ratio(r) - ratio(ref) for r in rows if r is not ref])
    coeff = float(x @ y / (x @ x))
    return dict(coeff=coeff, rows=rows, max_residual=float(np.max(np.abs(y - coeff * x))))


def moon_e(t_gyr, s: Setup) -> np.ndarray:
    """The Moon's mean orbital eccentricity at time t.
    'tidal': de/dt = K (e/a) da/dt + EDOT_MOON x lunar_tide_factor x (e/e0)(a/a0)^(-13/2): Earth tides pump e
    with the recession; tides in the Moon damp it whatever the recession. Closed form for a constant rate."""
    t = np.asarray(t_gyr, dtype=float)
    if s.moon_e_trend == "none":
        return np.full_like(t, E_MOON_NOW)
    if s.moon_e_trend == "held":
        if s.history is not None:
            raise ValueError("the 'held' eccentricity trend is only used with today's constant recession rate")
        rate = EDOT_TOTAL_PER_YR * 1e9 if s.moon_edot_per_gyr is None else s.moon_edot_per_gyr
        return E_MOON_NOW + rate * t
    k = K_EARTH_LLR if s.k_earth is None else s.k_earth
    x = moon_distance_km(t, s) / A_MOON_KM
    rate_gyr = s.recession_cm_yr * CM_PER_YR_TO_KM_PER_GYR / A_MOON_KM          # (da/dt)/a0 per Gyr
    if s.history is not None:
        damping_time = s.history.lunar_integral(t)                               # integral of x^-6.5 dt
    elif rate_gyr > 0:
        damping_time = (1.0 - x ** (LUNAR_TIDE_POWER + 1.0)) / (-(LUNAR_TIDE_POWER + 1.0) * rate_gyr)
    else:
        damping_time = t                                                         # integral of x^-6.5 dt
    lunar = s.lunar_tide_factor * EDOT_MOON_PER_YR * 1e9 / E_MOON_NOW * damping_time
    return E_MOON_NOW * x ** k * np.exp(lunar)


def moon_e_rate_per_yr(t_gyr, s: Setup, h: float = 1e-4) -> np.ndarray:
    """de/dt in 1/yr (numerical derivative; for checks and reporting)."""
    t = np.asarray(t_gyr, dtype=float)
    return (moon_e(t + h, s) - moon_e(np.maximum(t - h, 0.0), s)) / ((t + h - np.maximum(t - h, 0.0)) * 1e9)


ECC_SCENARIOS = {
    "E0": ("No trend (M2-M3 assumption)", dict(moon_e_trend="none")),
    "E1": ("Today's 1.50e-11/yr held", dict(moon_e_trend="held")),
    "E2": ("Tidal, today's ratios (central)", dict(moon_e_trend="tidal")),
    "E2-": ("Tidal, constant-Q pumping (low)", dict(moon_e_trend="tidal", k_earth=K_EARTH_CONSTANT_Q)),
    "E2+": ("Tidal, no lunar damping (high)", dict(moon_e_trend="tidal", lunar_tide_factor=0.0)),
}


# Decision D8 (26 Nov 2026): the plausible range of the eccentricity trend is E2- to E2; E2+ and E0 are
# sensitivity cases only. M6 samples the Earth pumping K across this range, with today's lunar damping.
D8_PLAUSIBLE = ("E2-", "E2")
K_EARTH_PLAUSIBLE = (K_EARTH_CONSTANT_Q, K_EARTH_LLR)


def with_orbit_shape(s: Setup, scenario: str = "E2", stretch: bool = True) -> Setup:
    """Setup s with an M4 eccentricity scenario (key of ECC_SCENARIOS) and, by default, the solar stretching."""
    return replace(s, solar_stretch=M4_GAMMA if stretch else 0.0, **ECC_SCENARIOS[scenario][1])


# ------------------------------------------------------------ M5: recession histories
# da/dt = (today's rate) x f(t) x (a/a0)^(-11/2): f is tidal dissipation relative to today at a FIXED orbit;
# the power law is the constant-Q weakening of the tidal torque with distance (Murray & Dermott 1999, Sect. 4.9;
# not yet checked against the text). A history is computed once on a time grid and then interpolated.
TIDAL_DISTANCE_POWER = -5.5


@dataclass(frozen=True, eq=False)
class RecessionHistory:
    """The Moon's mean distance on a time grid (Gyr from now; negative = past). Asking for a time outside the
    grid raises ValueError, which end_time_myr treats like the end of a solar table."""
    name: str
    t_gyr: np.ndarray
    a_km: np.ndarray

    def __post_init__(self):
        t, a = np.asarray(self.t_gyr, float), np.asarray(self.a_km, float)
        if np.any(np.diff(t) <= 0):
            raise ValueError("history times must increase")
        y = (a / A_MOON_KM) ** LUNAR_TIDE_POWER
        cum = np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] + y[:-1]) * np.diff(t))])
        object.__setattr__(self, "t_gyr", t)
        object.__setattr__(self, "a_km", a)
        object.__setattr__(self, "_lunar", cum - np.interp(0.0, t, cum))

    def _check(self, t):
        t = np.asarray(t, dtype=float)
        if np.any(t < self.t_gyr[0] - 1e-12) or np.any(t > self.t_gyr[-1] + 1e-12):
            raise ValueError(f"time outside the {self.name} history ({self.t_gyr[0]:.2f} to {self.t_gyr[-1]:.2f} Gyr)")
        return t

    def a(self, t_gyr) -> np.ndarray:
        return np.interp(self._check(t_gyr), self.t_gyr, self.a_km)

    def lunar_integral(self, t_gyr) -> np.ndarray:
        """Integral from today to t of (a/a0)^(-13/2) dt, in Gyr (used by the lunar-tide damping in moon_e)."""
        return np.interp(self._check(t_gyr), self.t_gyr, self._lunar)

    def mean_rate_cm_yr(self, t0: float, t1: float) -> float:
        return float((self.a(t1) - self.a(t0)) / (t1 - t0) / CM_PER_YR_TO_KM_PER_GYR)


def history_from_dissipation(name: str, f: Callable, t_end_gyr: float = 3.6, rate_cm_yr: float = RECESSION_CM_YR,
                             step_gyr: float = 0.001) -> RecessionHistory:
    """da/dt = rate x f(t) x (a/a0)^(-11/2) from today to t_end (negative for a backward run).
    The equation separates, so it is solved exactly: (a/a0)^6.5 = 1 + 6.5 (rate/a0) x integral of f dt. The integral
    is a trapezoid sum on the grid, exact for piecewise-linear f with its corners on the grid (1 Myr steps).
    A backward run that would bring the Moon inside 30% of today's distance stops there (the 'collapse')."""
    n = int(round(abs(t_end_gyr) / step_gyr)) + 1
    t = np.linspace(0.0, t_end_gyr, n)
    fv = np.array([f(tt) for tt in t], dtype=float)
    integral = np.concatenate([[0.0], np.cumsum(0.5 * (fv[1:] + fv[:-1]) * np.diff(t))])
    power = 1.0 - TIDAL_DISTANCE_POWER                                       # 6.5
    base = 1.0 + power * rate_cm_yr * CM_PER_YR_TO_KM_PER_GYR / A_MOON_KM * integral
    bad = np.nonzero(base <= 0.3 ** power)[0]
    if bad.size:
        t, base = t[:bad[0]], base[:bad[0]]
    a = A_MOON_KM * base ** (1.0 / power)
    if t_end_gyr < 0:
        t, a = t[::-1], a[::-1]
    return RecessionHistory(name, t, a)


def collapse_time_gyr(f_const: float, rate_cm_yr: float = RECESSION_CM_YR) -> float:
    """Gyr ago at which a backward run with constant f reaches a = 0 (analytic): a0 / (6.5 x rate x f)."""
    return A_MOON_KM / (-(TIDAL_DISTANCE_POWER - 1.0) * rate_cm_yr * CM_PER_YR_TO_KM_PER_GYR * f_const)


def f_constant_through(age_gyr: float, a_km: float, rate_cm_yr: float = RECESSION_CM_YR) -> float:
    """Constant dissipation f for which a backward run passes through distance a_km at age_gyr (analytic)."""
    n = 1.0 - TIDAL_DISTANCE_POWER                                   # 6.5
    return (1.0 - (a_km / A_MOON_KM) ** n) / (n * rate_cm_yr * CM_PER_YR_TO_KM_PER_GYR * age_gyr / A_MOON_KM)


# Rock-record distances (age Gyr, distance km, 1-sigma km or None, source, role), as in the paper's Table 4.
# Zhou et al. (2024) give 1-sigma errors. Meyers & Malinverno (2018) and Lantink et al. (2022) give 2-sigma errors
# (+/-2,600 and +/-6,500 km), halved here to 1-sigma. Fan et al. (2026) is a supporting point (not fitted): the mean of
# two non-independent methods on one section, with an adopted 1-sigma of about 1,150 km.
ROCK_RECORD = [
    (1.215, 341_370.0, 1_700.0, "Zhou et al. (2024)", "primary"),
    (1.40, 340_900.0, 1_300.0, "Meyers & Malinverno (2018)", "primary"),
    (1.48, 333_560.0, 2_100.0, "Zhou et al. (2024)", "primary"),
    (1.634, 330_290.0, 1_640.0, "Zhou et al. (2024)", "primary"),
    (1.787, 330_512.0, 1_150.0, "Fan et al. (2026), mean of two methods", "supporting"),
    (2.46, 321_800.0, 3_250.0, "Lantink et al. (2022)", "primary"),
    (3.22, 0.70 * A_MOON_KM, None, "Eulenfeld & Heubeck (2023), 'about 70%'", "primary"),
]


def fit_s4(points=ROCK_RECORD) -> dict:
    """Constant-f fits to the rock record: f through each point, and a weighted least-squares fit to the
    primary points that have uncertainties."""
    each = [(age, a, sig, src, role, f_constant_through(age, a)) for age, a, sig, src, role in points]
    prim = [p for p in each if p[4] == "primary"]
    weighted = [(age, a, sig) for age, a, sig, src, role, f in prim if sig is not None]

    def a_back(age, f):
        base = 1.0 - (1.0 - TIDAL_DISTANCE_POWER) * RECESSION_CM_YR * CM_PER_YR_TO_KM_PER_GYR * f * age / A_MOON_KM
        return A_MOON_KM * max(base, 0.0) ** (1.0 / (1.0 - TIDAL_DISTANCE_POWER))
    chi2 = lambda f: sum(((a_back(age, f) - a) / sig) ** 2 for age, a, sig in weighted)
    best = minimize_scalar(chi2, bounds=(0.2, 1.0), method="bounded").x
    fs = sorted(p[5] for p in prim)
    return dict(points=each, f_wls=float(best), chi2=float(chi2(best)), n_wls=len(weighted), a_back=a_back,
                f_min=fs[0], f_median=float(np.median(fs)), f_max=fs[-1])


S4_F = {"S4-low": 0.43, "S4": 0.60, "S4-high": 0.68}   # min, median, max of the primary points (checked by tests)

DAVIES_CSV = Path(__file__).resolve().parent.parent / "data" / "davies2020_fig3.csv"
DAVIES_SCENARIOS = ("pangea_ultima", "novopangea", "aurica", "amasia")


@lru_cache(maxsize=1)
def davies_table() -> dict:
    """Digitised Davies et al. (2020) Fig. 3 totals, each rescaled to start at exactly 1 (data/README_digitised.md)."""
    with open(DAVIES_CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out = {}
    for k in DAVIES_SCENARIOS:
        pts = [(float(r["t_myr"]), float(r[k])) for r in rows if r[k]]
        t, v = np.array(pts).T
        out[k] = (t / 1e3, v / v[0])
    return out


def f_davies(scenario: str, f_after: float = S4_F["S4"]) -> Callable:
    """f(t): the digitised supercontinent curve (piecewise linear) until it ends, then the rock-record mean."""
    t_tab, v_tab = davies_table()[scenario]

    def f(t):
        return float(np.interp(t, t_tab, v_tab)) if t <= t_tab[-1] else f_after
    return f


TYLER_CSV = Path(__file__).resolve().parent.parent / "data" / "tyler2021_fig6b.csv"


def history_tyler2021() -> RecessionHistory:
    """S3: Tyler (2021) Fig. 6B distance, shifted to start at today's mean distance (data/README_digitised.md)."""
    with open(TYLER_CSV, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    t = np.array([float(r["t_gyr"]) for r in rows])
    d = np.array([float(r["distance_km"]) for r in rows])
    keep = np.concatenate([[True], np.diff(t) > 0])
    t, d = t[keep], d[keep]
    d = np.maximum.accumulate(d)                       # the true curve only rises; removes pixel jitter downwards
    return RecessionHistory("S3 (Tyler 2021)", np.concatenate([[0.0], t]), A_MOON_KM + np.concatenate([[0.0], d - d[0]]))


@lru_cache(maxsize=None)
def scenario_history(key: str) -> RecessionHistory:
    """Future recession histories S1-S4 (keys: S1, S1-climate-low, S1-climate-high, S2-<supercontinent>, S3,
    S4-low, S4, S4-high)."""
    if key == "S1":
        return history_from_dissipation("S1", lambda t: 1.0)
    if key in ("S1-climate-low", "S1-climate-high"):                # Kiani Shahvandi (2025): +/- 1 mm/yr
        rate = RECESSION_CM_YR + (-0.1 if key.endswith("low") else 0.1)
        return history_from_dissipation(key, lambda t: 1.0, rate_cm_yr=rate)
    if key.startswith("S2-"):
        return history_from_dissipation(key, f_davies(key[3:]))
    if key == "S3":
        return history_tyler2021()
    if key in S4_F:
        return history_from_dissipation(key, lambda t, f=S4_F[key]: f)
    raise KeyError(key)


RECESSION_SCENARIOS = ["S1", *[f"S2-{k}" for k in DAVIES_SCENARIOS], "S3", "S4-low", "S4", "S4-high"]

# H3: ocean loss. Once the oceans are gone only the solid Earth's tidal friction remains: about 5% of today's
# (Williams & Boggs 2016, Sect. 5.3; their Table 6 gives the solid body 0.0013 of the M2 tide's 0.0250 imaginary Love
# number). Expected timing: runaway greenhouse at about +10% solar flux, about 1.1 Gyr (Leconte et al. 2013), to
# significant and then rapid water loss at +19% and +21%, about 2.0-2.2 Gyr (Wolf & Toon 2015); dates from Bahcall's
# luminosity table. The oceans are treated as lost at one moment.
F_SOLID_EARTH = 0.05
OCEAN_LOSS_WINDOW_GYR = (1.1, 2.2)


def with_ocean_loss(base: RecessionHistory, t_ocean_gyr: float, rate_cm_yr: float = RECESSION_CM_YR,
                    f_solid: float = F_SOLID_EARTH) -> RecessionHistory:
    """The base (future) history until the oceans are lost, then solid-Earth friction only:
    (a/a0)^6.5 grows by 6.5 (rate/a0) f_solid per unit time from its value at t_ocean (exact for constant f)."""
    t, a = base.t_gyr, base.a_km
    if t_ocean_gyr >= t[-1]:
        return base
    a_oc = float(base.a(t_ocean_gyr))
    after = t > t_ocean_gyr
    power = 1.0 - TIDAL_DISTANCE_POWER
    k = power * rate_cm_yr * CM_PER_YR_TO_KM_PER_GYR * f_solid / A_MOON_KM
    a_after = A_MOON_KM * ((a_oc / A_MOON_KM) ** power + k * (t[after] - t_ocean_gyr)) ** (1.0 / power)
    keep = t < t_ocean_gyr
    return RecessionHistory(f"{base.name}, oceans lost at {t_ocean_gyr:.2f} Gyr",
                            np.concatenate([t[keep], [t_ocean_gyr], t[after]]),
                            np.concatenate([a[keep], [a_oc], a_after]))


def with_history(s: Setup, key: str) -> Setup:
    return replace(s, history=scenario_history(key), label=f"{s.label} [{key}]")


# ------------------------------------------------- M7: annular eclipses in the past (the window)
# The most favourable annular eclipse: the Moon at its farthest (an apogee with the Sun on the apse line, near
# Earth's perihelion), seen from Earth's limb (distance sqrt(Q^2 - R^2)), against the Sun at its largest (Earth at
# perihelion), with the Moon's mean radius k = 0.272508 (Meeus 2003, Remark 1). The farthest apogee and its
# response to eccentricity and distance come from the orbit runs (m4_orbit_runs.py), fitted like M4's perigee.
def fit_m7_apogee_runs(path: Path = M4_RUNS_CSV) -> dict:
    """Fit the farthest apogee near perihelion, Q/a = [c0 + beta (1 + delta x)(e - e0)] (1 + gamma x), to the runs
    at today's distance or closer (the past), and compare the formula with each of them."""
    rows = {k: r for k, r in _orbit_runs(path).items() if r["a_factor"] <= 1.0}
    today = rows["today"]
    ratio = lambda r: r["apogee_max_near_perihelion_km"] / r["a_n_km"]
    xof = lambda r: r["a_n_km"] / today["a_n_km"] - 1.0
    deof = lambda r: r["mean_e"] - today["mean_e"]
    c0 = ratio(today)
    e_rows = [r for r in rows.values() if r["a_factor"] == 1.0 and r["label"] != "today"]
    a_rows = [r for r in rows.values() if r["e_offset"] == 0.0 and r["a_factor"] < 1.0]
    combos = [r for r in rows.values() if r["a_factor"] < 1.0 and r["e_offset"] != 0.0]
    de = np.array([deof(r) for r in e_rows])
    beta = float(de @ np.array([ratio(r) - c0 for r in e_rows]) / (de @ de))
    dx = np.array([xof(r) for r in a_rows])
    gamma = float(dx @ np.array([ratio(r) / c0 - 1.0 for r in a_rows]) / (dx @ dx))

    def formula(r, delta):
        x = xof(r)
        return (c0 + beta * (1.0 + delta * x) * deof(r)) * (1.0 + gamma * x) / c0 - 1.0
    slope = np.array([formula(r, 1.0) - formula(r, 0.0) for r in combos])
    miss = np.array([ratio(r) / c0 - 1.0 - formula(r, 0.0) for r in combos])
    delta = float(slope @ miss / (slope @ slope)) if combos else 0.0
    checks = [dict(label=r["label"], run=ratio(r) / c0 - 1.0, model=formula(r, delta)) for r in rows.values()]
    return dict(c0=c0, beta=beta, gamma=gamma, delta=delta, today=today, rows=rows, checks=checks,
                max_residual=max(abs(c["run"] - c["model"]) for c in checks), n_combined=len(combos))


def farthest_moon_km(t_gyr, s: Setup) -> np.ndarray:
    """Farthest Earth-centre distance of the Moon (apogee near perihelion), with the M4-style shape terms."""
    t = np.asarray(t_gyr, dtype=float)
    a = moon_distance_km(t, s)
    x = a / A_MOON_KM - 1.0
    shape = Q_APOGEE_PERIHELION_KM / A_MOON_KM + M7_BETA_AP * (1.0 + M7_DELTA_AP * x) * (moon_e(t, s) - E_MOON_NOW)
    return a * shape * (1.0 + M7_GAMMA_AP * x)


def annular_critical_eccentricity(t_gyr, s: Setup, excess_arcsec: float = 0.0) -> np.ndarray:
    """Earth eccentricity above which an annular eclipse is possible (the Moon at its smallest, seen from Earth's
    limb, inside the Sun at perihelion). With excess_arcsec > 0: above which an eclipse with the Moon at most that
    much larger than the Sun is possible (the start of Gonzalez-style 'perfect' eclipses)."""
    q = farthest_moon_km(t_gyr, s)
    moon = np.arctan(K_MEAN * R_EARTH_KM / np.sqrt(q ** 2 - R_EARTH_KM ** 2)) - 0.5 * excess_arcsec * ARCSEC
    return 1.0 - R_SUN_KM * s.sun_growth(t_gyr) / (AU_KM * np.tan(moon))


def p_annular_possible(t_gyr, s: Setup, excess_arcsec: float = 0.0) -> np.ndarray:
    """Fraction of time an annular eclipse is possible. Laskar's (2008) fit is for the future; for the past its
    T = 0 form is used (it changes by under 2% per Gyr)."""
    ec = annular_critical_eccentricity(t_gyr, s, excess_arcsec)
    m_, s_ = rice_params(0.0)
    return np.where(ec <= 0.0, 1.0, rice.sf(np.maximum(ec, 0.0), m_ / s_, scale=s_))


def annular_start_myr(s: Setup, definition: str = "99% / 1%", t_min_gyr: float = -3.0,
                      excess_arcsec: float = 0.0) -> float:
    """Myr ago when annular eclipses first became possible: possible 1% of the time ('99% / 1%'), 5% ('95% / 5%'),
    0.1% ('99.9% / 0.1%'), or at Earth's eccentricity extreme 0.058 ('extremes'). nan if before t_min_gyr."""
    if s.history is not None:
        t_min_gyr = max(t_min_gyr, float(s.history.t_gyr[0]))
    t = np.linspace(t_min_gyr, 0.0, int(round(-t_min_gyr * 1000)) + 1)
    if definition == "extremes":
        g = annular_critical_eccentricity(t, s, excess_arcsec) - E_EARTH_MAX
        target = lambda x: float(annular_critical_eccentricity(x, s, excess_arcsec)) - E_EARTH_MAX
        ok = g <= 0.0
    else:
        p = THRESHOLDS[definition][1] if definition in THRESHOLDS else definition_fraction(definition)
        ok = p_annular_possible(t, s, excess_arcsec) >= p
        target = lambda x: float(p_annular_possible(x, s, excess_arcsec)) - p
    if ok[0]:
        return float("nan")
    i = np.nonzero(ok)[0][0]
    return -brentq(target, t[i - 1], t[i], xtol=1e-9) * 1e3


# The past: constant dissipation fitted to the rock-record points that bracket the start of the window
# (1.2-1.6 Ga, Zhou et al. 2024; Meyers & Malinverno 2018): f = 0.59-0.68, median 0.61 (checked by tests).
PAST_F = {"low": 0.59, "central": 0.61, "high": 0.68}


@lru_cache(maxsize=None)
def past_history(f: float, t_min_gyr: float = -3.0) -> RecessionHistory:
    """Backward history with constant f (stops if the Moon would come within 30% of today's distance)."""
    return history_from_dissipation(f"past, f = {f}", lambda t: f, t_end_gyr=t_min_gyr)


def mean_size_ratio(t_gyr, s: Setup, observer: str = "centre") -> np.ndarray:
    """Moon's mean apparent diameter over the Sun's mean apparent diameter (Earth at 1 AU): the quantity behind
    'near-perfect' coincidence arguments. observer 'surface' puts the Moon overhead (one Earth radius closer)."""
    d = moon_distance_km(t_gyr, s) - (R_EARTH_KM if observer == "surface" else 0.0)
    return np.arctan(K_MEAN * R_EARTH_KM / d) / np.arctan(R_SUN_KM * s.sun_growth(t_gyr) / AU_KM)


# ------------------------------------------------- M7: Gonzalez (1999), reproduced from his stated inputs
# Gonzalez, G. 1999, A&G 40, 3.18 (PDF in Articles/), paraphrased. A "perfect eclipse" is one in which the Moon looks at
# least 30" larger than the Sun (p. 3.20), large enough to hide the photosphere but not the chromosphere; his
# example, the eclipse of 24 Oct 1995, was 45" larger (p. 3.18). His stated inputs: the Moon's maximum apparent size
# today 35'11" (osculating elements of Simon et al. 1994); a constant recession of 3.82 cm/yr; the Sun's diameter
# growing by 6 cm/yr (Sackmann et al. 1993); the Moon's mean eccentricity falling by 1.6e-8 per century (Simon et
# al.). Total eclipses without interruption mean the Moon beats the Sun at its smallest for Earth's smallest
# eccentricity (his Fig. 4). His results (p. 3.20): total eclipses without interruption for up to about 300 Myr; the
# 30" criterion shortens this by about 50 Myr, giving perfect eclipses without interruption for about 250 Myr.
GONZALEZ_PERFECT_EXCESS_ARCSEC = 30.0
GONZALEZ_EXAMPLE_EXCESS_ARCSEC = 45.0
GONZALEZ_MOON_MAX_ARCSEC = 35 * 60 + 11.0
GONZALEZ_RECESSION_CM_YR = 3.82
GONZALEZ_SUN_GROWTH_PCT_GYR = 3e-5 * 1e9 / R_SUN_KM * 100        # radius +3 cm/yr = 3e-5 km/yr, as % per Gyr (4.31)
GONZALEZ_EDOT_PER_GYR = -1.6e-8 / 100 * 1e9                       # -1.6e-8 per century


def gonzalez_moon_diameter(e_decline: bool = True) -> Callable:
    """His maximum lunar diameter (arcsec) over time: perigee pushed out by the recession and, if e_decline, by the
    extrapolated decrease in the mean eccentricity."""
    q0 = K_MEAN * R_EARTH_KM / np.tan(0.5 * GONZALEZ_MOON_MAX_ARCSEC * ARCSEC)
    rate = GONZALEZ_RECESSION_CM_YR * CM_PER_YR_TO_KM_PER_GYR

    def diam(t):
        t = np.asarray(t, dtype=float)
        q = q0 + (q0 / A_MOON_KM) * rate * t - (A_MOON_KM * GONZALEZ_EDOT_PER_GYR * t if e_decline else 0.0)
        return GONZALEZ_MOON_MAX_ARCSEC * q0 / q
    return diam


def gonzalez_setup(excess_arcsec: float = 0.0, e_decline: bool = True) -> Setup:
    """Gonzalez's 'uninterrupted' case: his maximum Moon against the Sun at Earth's smallest eccentricity (taken
    as 0, the mean Sun), Sun growing linearly."""
    return Setup("Gonzalez (1999)", moon_diam_arcsec=gonzalez_moon_diameter(e_decline), moon_k=K_MEAN,
                 sun_now_arcsec=sun_diameter_arcsec(1.0), sun_growth=sun_linear(GONZALEZ_SUN_GROWTH_PCT_GYR),
                 recession_cm_yr=GONZALEZ_RECESSION_CM_YR, excess_arcsec=excess_arcsec)


def gonzalez_waterfall(excess_arcsec: float = 0.0) -> list:
    """From Gonzalez's inputs to ours, one change at a time. 'Without interruption' becomes T1 (possible 99% of the
    time). Returns [(step, Myr)]."""
    s = gonzalez_setup(excess_arcsec)
    out = [("Reproduced from his stated inputs", end_time_myr(s))]
    s = replace(s, moon_diam_arcsec=gonzalez_moon_diameter(e_decline=False))
    out.append(("No extrapolated decline in the Moon's eccentricity", end_time_myr(s)))
    s = replace(s, moon_diam_arcsec=None, moon_k=K_TOTALITY, observer="surface", q0_km=Q_APHELION_KM,
                perigee_growth="proportional")
    out.append(("Closest Moon from Meeus (2003), observer under the Moon (not his 35'11\")", end_time_myr(s)))
    s = replace(s, sun_growth=sun_bahcall2001)
    out.append(("Sun's growth: Bahcall et al. (2001)", end_time_myr(s)))
    s = replace(s, sun_now_arcsec=None, earth_e=0.0)
    out.append(("'Without interruption' as possible 99% of the time (Laskar 2008)", t1_t2(s, "99% / 1%")[0]))
    s = replace(s, recession_cm_yr=RECESSION_CM_YR)
    out.append(("Recession 3.83 cm/yr (Williams & Boggs 2016)", t1_t2(s, "99% / 1%")[0]))
    s = with_orbit_shape(s, "E2")
    out.append(("Moon's orbit shape: tidal eccentricity trend (E2) and solar stretching (M4)", t1_t2(s, "99% / 1%")[0]))
    s = with_history(s, "S4")
    out.append(("Physical recession history (S4, M5)", t1_t2(s, "99% / 1%")[0]))
    return out


# ------------------------------------------- M3: Earth's eccentricity statistics
# Laskar (2008), Icarus 196, 1, Table 6, Earth (N = 3): the eccentricity over each 250 Myr window,
# across 1001 solutions, follows a Rice distribution with m = 0.01951 + 0.00013 T and
# sigma^2 = 3.181e-4 + 3.323e-6 T, T in Gyr after J2000 (checked against the PDF, p. 11).
# Figure 13 shows the fit (dashed) has a longer high-eccentricity tail than the simulations above
# ~0.06, so probabilities below ~1% rely on the least trustworthy part of the fit.
LASKAR08_M = (0.01951, 0.00013)
LASKAR08_SIGMA2 = (3.181e-4, 3.323e-6)

THRESHOLDS = {"99% / 1%": (0.99, 0.01), "95% / 5%": (0.95, 0.05), "99.9% / 0.1%": (0.999, 0.001)}


def definition_fraction(definition: str) -> float:
    """'possible 99%' style labels used by M7 for 'without interruption': the fraction as a number."""
    if definition.startswith("possible "):
        return float(definition.split()[1].rstrip("%")) / 100.0
    raise KeyError(definition)


def rice_params(t_gyr):
    """(m, sigma) of Laskar's Rice fit for Earth's eccentricity at time t (Gyr from now)."""
    t = np.asarray(t_gyr, dtype=float)
    return LASKAR08_M[0] + LASKAR08_M[1] * t, np.sqrt(LASKAR08_SIGMA2[0] + LASKAR08_SIGMA2[1] * t)


def earth_e_pdf(e, t_gyr):
    m_, s_ = rice_params(t_gyr)
    return rice.pdf(e, m_ / s_, scale=s_)


def earth_e_exceeds(e, t_gyr):
    """Fraction of time Earth's eccentricity is above e (Laskar 2008 fit)."""
    m_, s_ = rice_params(t_gyr)
    return rice.sf(e, m_ / s_, scale=s_)


def critical_eccentricity(t_gyr, s: Setup) -> np.ndarray:
    """Earth eccentricity at which the closest Moon exactly covers the Sun at aphelion.
    Totality is geometrically possible whenever Earth's eccentricity exceeds this value."""
    if s.sun_now_arcsec is not None or s.moon_diam_arcsec is not None:
        raise ValueError("critical_eccentricity needs a geometric setup (no angular-size overrides)")
    if not s.perigee_earth_e_coeff:
        return R_SUN_KM * s.sun_growth(t_gyr) / (AU_KM * np.tan(moon_angle(t_gyr, s))) - 1.0
    ec = np.full_like(np.asarray(t_gyr, dtype=float), E_EARTH_NOW)      # the closest Moon depends weakly on Earth's e:
    for _ in range(6):                                                   # iterate to the self-consistent value
        ec = R_SUN_KM * s.sun_growth(t_gyr) / (AU_KM * np.tan(moon_angle(t_gyr, replace(s, earth_e=ec)))) - 1.0
    return ec


def p_total_possible(t_gyr, s: Setup) -> np.ndarray:
    """Fraction of time (over Earth's ~100 kyr eccentricity cycles) during which a total eclipse is
    geometrically possible at its most favourable configuration. Earth's eccentricity in `s` is ignored."""
    ec = critical_eccentricity(t_gyr, s)
    return np.where(ec <= 0.0, 1.0, earth_e_exceeds(np.maximum(ec, 0.0), t_gyr))


def time_when_probability_below(s: Setup, p: float, t_max_gyr: Optional[float] = None) -> float:
    """Myr from now when the fraction of time totality is possible first drops below p (nan if never)."""
    if t_max_gyr is None:
        t_max_gyr = 10.0
        try:
            p_total_possible(t_max_gyr, s)
        except ValueError:
            t_max_gyr = BP01_T_MAX_GYR
    t = np.linspace(0.0, t_max_gyr, int(round(t_max_gyr * 1000)) + 1)
    below = np.nonzero(p_total_possible(t, s) < p)[0]
    if below.size == 0:
        return float("nan")
    i = below[0]
    if i == 0:
        return 0.0
    return brentq(lambda x: float(p_total_possible(x, s)) - p, t[i - 1], t[i], xtol=1e-9) * 1e3


def t1_t2(s: Setup, definition: str) -> tuple:
    """(T1, T2) in Myr. definition: 'extremes' (Earth eccentricity 0 and 0.058) or a key of THRESHOLDS."""
    if definition == "extremes":
        return (end_time_myr(replace(s, earth_e=0.0)), end_time_myr(replace(s, earth_e=E_EARTH_MAX)))
    hi, lo = THRESHOLDS[definition]
    return time_when_probability_below(s, hi), time_when_probability_below(s, lo)


def flickering_ratio(t1: float, t2: float) -> float:
    """Length of the intermittent era relative to the remaining continuous era: (T2 - T1) / T1."""
    return (t2 - t1) / t1


# ---------------------------------------------------------- our M2 baseline
def baseline(earth_e: float, label: str = "", sun_growth: SolarTrack = sun_bahcall2001) -> Setup:
    """Our assumptions: 38.30 mm/yr (constant), closest Moon at aphelion scaled with the mean distance,
    umbral lunar radius, observer under the Moon, Bahcall et al. (2001) Sun."""
    return Setup(label or f"This work, Earth e = {earth_e}", earth_e=earth_e, sun_growth=sun_growth)


# ------------------------------------------------- published estimates (M1)
def _q_from_diameter(diam_arcsec: float, k: float = K_MEAN) -> float:
    """Earth-centre distance at which the Moon has the given angular diameter."""
    return k * R_EARTH_KM / np.tan(0.5 * diam_arcsec * ARCSEC)


@dataclass(frozen=True)
class Published:
    key: str
    source: str
    kind: str                 # "peer-reviewed", "book", "magazine", "blog", "web page", "preprint"
    reported_myr: float
    setup: Setup
    note: str


HOLMES_EDOT_PER_GYR = 0.0143     # Holmes (undated): the Moon's eccentricity rising 0.0143 per Gyr


def _odenwald_moon(t_gyr):
    T = 10.0 * t_gyr                                   # his T is in units of 100 Myr
    return T**2 - 27.0 * T + 2010.0                    # perigee Moon, arcsec (Odenwald 2024)


PUBLISHED = [
    Published("meeus_t1", "Meeus (2002), via Fienberg (2006) and Benningfield (2024)", "book", 620.0,
              Setup("Meeus: totals start to fail", recession_cm_yr=3.8, earth_e=0.0, sun_growth=sun_fixed),
              "Constant 3.8 cm/yr, no solar growth. Our inference: his first date corresponds to a nearly "
              "circular Earth orbit. Not checked against the book."),
    Published("meeus_t2", "Meeus (2002), via Fienberg (2006) and Benningfield (2024)", "book", 1210.0,
              Setup("Meeus: last total eclipse", recession_cm_yr=3.8, earth_e=E_EARTH_MAX, sun_growth=sun_fixed),
              "As above; our inference: his last date corresponds to Earth's maximum eccentricity."),
    Published("fienberg", "Fienberg (2006), Sky & Telescope", "magazine", 600.0,
              Setup("Fienberg: simple estimate", recession_cm_yr=3.8, perigee_growth="direct",
                    q0_km=_q_from_diameter(33.5 * 60), moon_k=K_MEAN, observer="centre",
                    sun_now_arcsec=31.5 * 60, sun_growth=sun_fixed),
              "Closest Moon 33.5', smallest Sun 31.5', seen from Earth's centre; 3.8 cm/yr applied to the "
              "perigee distance ('more than 600 million years')."),
    Published("odenwald", "Odenwald (2024), Astronomy Cafe blog", "blog", 246.0,
              Setup("Odenwald: fitted curves", moon_diam_arcsec=_odenwald_moon, moon_k=K_MEAN, observer="centre",
                    q0_km=_q_from_diameter(2010.0), sun_now_arcsec=1908.0,
                    sun_growth=sun_linear(17.0 / 1908.0 * 10 * 100)),
              "His fitted curves: perigee Moon T^2 - 27T + 2010 arcsec; aphelion Sun 17T + 1908 arcsec "
              "(T in 100 Myr). The lunar fit implies ~4.5 cm/yr of perigee recession, although the post "
              "states ~3 cm/yr; his present aphelion Sun is 1.1% larger than the true value."),
    Published("popinchalk", "Popinchalk (2024), arXiv:2403.20175 (April Fools)", "preprint", 380.0,
              Setup("Popinchalk: mean orbits", recession_cm_yr=3.8, q0_km=A_MOON_KM * (1 - 0.0549),
                    moon_k=K_MEAN, observer="centre", earth_e=0.0,
                    sun_now_arcsec=2 * np.arctan(K_MEAN * R_EARTH_KM / (234_400 * MILE_KM)) / ARCSEC,
                    sun_growth=sun_fixed),
              "Moon's mean perigee (mean eccentricity 0.0549) must come within his stated 234,400 miles; "
              "Earth at mean distance; linear 3.8 cm/yr; no solar growth; 10 Myr steps."),
    Published("holmes_nosun", "Holmes (undated), web page", "web page", 3537.0,
              Setup("Holmes: Meeus at 1.3 cm/yr", recession_cm_yr=1.3, earth_e=E_EARTH_MAX, sun_growth=sun_fixed),
              "His recalculation of Meeus's 'no totals' date with a 1.3 cm/yr rate, before adding solar growth."),
    Published("holmes", "Holmes (undated), web page", "web page", 1170.0,
              Setup("Holmes: with solar growth", recession_cm_yr=1.3, earth_e=E_EARTH_MAX,
                    sun_growth=sun_linear(10.0 / 1.1), moon_e_trend="held", moon_edot_per_gyr=HOLMES_EDOT_PER_GYR),
              "1.3 cm/yr, a Sun 10% larger in 1.1 Gyr, and his secular rise in the Moon's eccentricity (0.0143 per "
              "Gyr), mapped to the closest approach with the orbit-run response (beta = 1.19, delta = 0.45). Without "
              "the eccentricity rise: 979 Myr; with a Keplerian response (beta = 1, delta = 0): 1,133 Myr."),
]


def holmes_variants() -> dict:
    """Holmes's estimate under three treatments of the Moon's eccentricity (Myr)."""
    full = published("holmes").setup
    return {"no eccentricity rise": end_time_myr(replace(full, moon_e_trend="none")),
            "Keplerian response (beta = 1, delta = 0)": end_time_myr(replace(full, perigee_beta=1.0, perigee_delta=0.0)),
            "orbit-run response (beta = 1.19, delta = 0.45)": end_time_myr(full)}


def published(key: str) -> Published:
    for p in PUBLISHED:
        if p.key == key:
            return p
    raise KeyError(key)


# -------------------------------------------------------------- waterfall
def waterfall(start: Setup) -> list:
    """Change one assumption at a time from `start` to ours (same Earth eccentricity convention).
    Returns [(description, end time in Myr)], starting with the unchanged setup.
    The order matters: each step's size is measured with the earlier steps already applied."""
    steps = [
        ("Moon's distance: 38.30 mm/yr, closest distance scaled with the mean",
         dict(recession_cm_yr=RECESSION_CM_YR, perigee_growth="proportional", moon_diam_arcsec=None)),
        ("Closest Moon today: 357,345 km at aphelion (Meeus 2003)", dict(q0_km=Q_APHELION_KM)),
        ("Lunar radius for totality: k = 0.272274", dict(moon_k=K_TOTALITY)),
        ("Observer under the Moon (not Earth's centre)", dict(observer="surface")),
        ("Sun's present size: IAU radius at that distance", dict(sun_now_arcsec=None)),
        ("Sun's growth: Bahcall et al. (2001)", dict(sun_growth=sun_bahcall2001)),
    ]
    out = [(f"Reproduced: {start.label}", end_time_myr(start))]
    s = start
    for text, change in steps:
        if all(getattr(s, k) == v for k, v in change.items()):
            continue
        s = replace(s, **change)
        out.append((text, end_time_myr(s)))
    return out
