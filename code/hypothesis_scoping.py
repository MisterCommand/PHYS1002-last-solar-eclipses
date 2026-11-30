"""Scoping numbers behind hypotheses H1 and H2, the flickering ratio and the
ocean-loss idea in research-plan.md (26 Nov 2026). Preliminary, not results.

Run:  python3 hypothesis_scoping.py      (numpy + scipy; under a minute)
"""
import numpy as np
from scipy.stats import rice
from scoping_calculation import (last_total, sun_growth, AU, R_EARTH, R_SUN_0,
                                 R_MOON, A_MOON_0, Q_MOON_0)

ADOT0 = 38.30e-6 * 1e9        # km per Gyr (Williams & Boggs 2016: 38.30 mm/yr)
DE_DT = 1.50e-11              # per year, tidal eccentricity rate (Williams & Boggs 2016)
F_SOLID = 0.03                # ASSUMED dissipation after ocean loss (solid-Earth tides only); needs a source
LO, MID, HI = 1.65, 2.3, 3.83 # cm/yr: rock-record average (low end), middle, today's rate


def h1_swings():
    print("H1: change in T2 (and T1) from each input, Sun growing, constant-rate scoping model")
    print(f"  Recession {LO}-{HI} cm/yr:  T2 {last_total(LO, 0.058) - last_total(HI, 0.058):.0f} Myr,"
          f" T1 {last_total(LO, 0.0) - last_total(HI, 0.0):.0f} Myr")
    print(f"  Recession 0-{HI} cm/yr (not plausible; for comparison): T2 "
          f"{last_total(0.0, 0.058) - last_total(HI, 0.058):.0f} Myr")
    print(f"  Sun growth switched off at {MID} cm/yr (upper limit on a solar-model difference): T2 "
          f"{last_total(MID, 0.058, sun_grows=False) - last_total(MID, 0.058):.0f} Myr")
    e_eff = 1 - Q_MOON_0 / A_MOON_0
    prop = 1 - e_eff                                   # closest Moon grows in proportion to mean distance
    coupled = prop - A_MOON_0 * DE_DT / (ADOT0 * 1e-9)  # with tidal eccentricity growth
    for r in (MID, HI):
        print(f"  Moon's eccentricity trend at {r} cm/yr: T2 "
              f"{last_total(r * coupled / prop, 0.058) - last_total(r, 0.058):+.0f} Myr")
    print(f"H2: closest-Moon growth per km of recession: {prop:.3f} (proportional), "
          f"{coupled:.3f} (with eccentricity trend) -> still positive, so the 0 cm/yr case is an upper limit")


def a_track(f, law, t, t_ocean=None):
    a = np.empty_like(t); a[0] = A_MOON_0; dt = t[1] - t[0]
    for i in range(1, len(t)):
        ff = F_SOLID if (t_ocean is not None and t[i - 1] >= t_ocean) else f
        weaken = (a[i - 1] / A_MOON_0) ** -5.5 if law == "tidal" else 1.0
        a[i] = a[i - 1] + ADOT0 * ff * weaken * dt
    return a


def e_crit(t, a):
    """Earth eccentricity needed for totality (Earth at aphelion, closest Moon, observer under the Moon)."""
    moon = R_MOON / (Q_MOON_0 * a / A_MOON_0 - R_EARTH)
    return R_SUN_0 * sun_growth(t) / (AU * moon) - 1.0


def p_total(t, ec):
    """Fraction of time Earth's eccentricity exceeds e_crit: Laskar (2008) Table 6 Rice fit, Earth (N=3)."""
    nu = 0.01951 + 0.00013 * t
    sig = np.sqrt(3.181e-4 + 3.323e-6 * t)
    return np.where(ec <= 0, 1.0, rice.sf(np.maximum(ec, 0), nu / sig, scale=sig))


def flicker_and_h2():
    t = np.linspace(0, 3.4, 34001)
    scen = [("Constant, today's rate", 1.0, "const"), ("Tides weaken, today's strength", 1.0, "tidal"),
            ("Tides weaken, rock-record high", 0.60, "tidal"), ("Tides weaken, rock-record low", 0.43, "tidal"),
            ("No recession (H2 limit)", 0.0, "const")]
    print("\nT1/T2 (Myr) and flickering ratio (T2-T1)/T1 under different definitions of T1 and T2")
    print(f"{'scenario':32s} {'extremes 0/0.058':>22s} {'99%/1%':>22s} {'95%/5%':>22s} {'99.9%/0.1%':>22s}")
    for lab, f, law in scen:
        a = a_track(f, law, t); ec = e_crit(t, a); p = p_total(t, ec)
        pairs = [(t[np.argmax(ec > 0.0)], t[np.argmax(ec > 0.058)])]
        pairs += [(t[np.argmax(p < hi)], t[np.argmax(p < lo)]) for hi, lo in ((0.99, 0.01), (0.95, 0.05), (0.999, 0.001))]
        print(f"{lab:32s} " + " ".join(f"{T1*1e3:5.0f}/{T2*1e3:5.0f} r={(T2-T1)/T1:4.2f}".rjust(22) for T1, T2 in pairs))
    T1, T2 = last_total(3.8, 0.0, sun_grows=False), last_total(3.8, 0.058, sun_grows=False)
    print(f"Meeus's assumptions: ratio {(T2 - T1) / T1:.2f}; his own dates 620/1210 Myr: {(1210 - 620) / 620:.2f}")


def ocean_loss():
    t = np.linspace(0, 4.0, 40001)
    print(f"\nOcean loss: T2 (e=0.058, Myr) when dissipation drops to {F_SOLID:.0%} of today's at the given time")
    for lab, f in (("Tides weaken, today's strength", 1.0), ("Tides weaken, rock-record high", 0.60),
                   ("Tides weaken, rock-record low", 0.43)):
        row = []
        for to in (None, 1.0, 1.5, 2.0):
            ec = e_crit(t, a_track(f, "tidal", t, to))
            row.append(t[np.argmax(ec > 0.058)] * 1e3)
        print(f"  {lab:32s} oceans kept {row[0]:5.0f} | gone at 1.0 Gyr {row[1]:5.0f} | 1.5 Gyr {row[2]:5.0f} | 2.0 Gyr {row[3]:5.0f}")


if __name__ == "__main__":
    h1_swings()
    flicker_and_h2()
    ocean_loss()
