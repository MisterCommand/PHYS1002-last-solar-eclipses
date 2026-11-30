"""Scoping calculation for the literature review (NOT a final result).

Question: after what time can the closest possible Moon no longer cover the
smallest possible Sun, for an observer with the Moon directly overhead?

It exists to show how far published-style assumptions move the answer, and to
check that the simple model reproduces the numbers attributed to Meeus (2002).

Run:  python3 scoping_calculation.py      (needs numpy only)
"""
import numpy as np

# ---- Constants -------------------------------------------------------------
AU = 149_597_870.7        # km
R_EARTH = 6378.137        # km, equatorial radius
R_SUN_0 = 695_700.0       # km, IAU 2015 nominal solar radius
K_UMBRA = 0.272274        # Moon radius / Earth radius for totality (Meeus 2003, Remark 1)
R_MOON = K_UMBRA * R_EARTH
A_MOON_0 = 384_400.0      # km, mean Earth-Moon distance today
Q_MOON_0 = 357_345.0      # km, closest Moon at the record aphelion eclipse of 2186 (Meeus 2003, Remark 3)

# Standard solar model of Bahcall, Pinsonneault & Basu (2001), Table 1: age (Gyr), R/R_sun
_AGE = np.array([4.6, 4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 6.2, 6.4, 6.6, 6.8, 7.0, 7.2, 7.4, 7.6, 7.8, 8.0])
_RAD = np.array([1.001, 1.008, 1.016, 1.023, 1.031, 1.040, 1.048, 1.057, 1.066, 1.075,
                 1.085, 1.095, 1.105, 1.116, 1.127, 1.139, 1.152, 1.166])
AGE_NOW = 4.57            # Gyr


def sun_growth(t_gyr):
    """Solar radius at t Gyr from now, relative to today."""
    return np.interp(AGE_NOW + t_gyr, _AGE, _RAD) / np.interp(AGE_NOW, _AGE, _RAD)


def last_total(rate_cm_yr, e_earth, sun_grows=True, observer_under_moon=True, t_max_gyr=3.4):
    """Myr from now after which totality is impossible for the given Earth eccentricity.

    Assumptions (all to be relaxed in the real analysis):
      * constant recession rate of the Moon's mean distance;
      * closest-Moon distance grows in proportion to the mean distance;
      * Earth at aphelion with eccentricity e_earth, semi-major axis fixed at 1 au.
    """
    t = np.linspace(0.0, t_max_gyr, 340_001)                                  # Gyr, 10 kyr steps
    q = Q_MOON_0 * (1.0 + rate_cm_yr * 1e-5 * t * 1e9 / A_MOON_0)             # km
    d_moon = q - (R_EARTH if observer_under_moon else 0.0)
    d_sun = AU * (1.0 + e_earth)
    r_sun = R_SUN_0 * (sun_growth(t) if sun_grows else 1.0)
    ratio = (R_MOON / d_moon) / (r_sun / d_sun)                               # Moon / Sun apparent size
    below = np.nonzero(ratio < 1.0)[0]
    return float("nan") if below.size == 0 else t[below[0]] * 1e3


if __name__ == "__main__":
    E_CIRC, E_NOW, E_MAX = 0.0, 0.0167, 0.058

    print("Moon/Sun apparent-size ratio today (closest Moon, aphelion Sun):")
    for under in (False, True):
        d = Q_MOON_0 - (R_EARTH if under else 0.0)
        ratio = (R_MOON / d) / (R_SUN_0 / (AU * (1 + E_NOW)))
        print(f"  observer {'under the Moon' if under else 'at Earth centre'}: {ratio:.4f}")

    print("\nMyr until totality becomes impossible")
    print(f"{'recession':>12} {'Sun':>7} {'e=0':>7} {'e=0.0167':>9} {'e=0.058':>8}")
    cases = [(3.8, False), (3.8, True), (2.5, True), (1.9, True), (0.0, True)]
    for rate, grows in cases:
        row = [last_total(rate, e, grows) for e in (E_CIRC, E_NOW, E_MAX)]
        print(f"{rate:9.1f} cm {'grows' if grows else 'fixed':>7} {row[0]:7.0f} {row[1]:9.0f} {row[2]:8.0f}")

    print("\nTextbook check (Earth-centre observer, 3.8 cm/yr, fixed Sun, e=0.0167):",
          f"{last_total(3.8, E_NOW, False, False):.0f} Myr  (Fienberg 2006: 'more than 600')")
    print(f"Solar growth in the next 1 Gyr: {(sun_growth(1.0) - 1) * 100:.1f}%   next 2 Gyr: {(sun_growth(2.0) - 1) * 100:.1f}%")

    # Check of the Odenwald (2024) blog formulas, T in units of 100 Myr:
    #   perigee Moon diameter  = T^2 - 27 T + 2010 arcsec
    #   aphelion Sun diameter  = 17 T + 1908 arcsec
    t_blog = (44 - np.sqrt(44**2 - 4 * 102)) / 2 * 100
    print(f"\nOdenwald (2024) formulas give {t_blog:.0f} Myr; their solar slope is {17 / 1908 * 1000:.1f}% per Gyr")
