"""Check of the pasted 5-phase plan: run its Models A and B exactly as written,
and test the expected values it states ("~570-600 Myr" and "~250-380 Myr").

Plan's condition (observer under the Moon, Earth at aphelion):
    R_moon / (a_moon (1 - e_moon) - R_earth)  >=  R_sun(t) / (a_earth (1 + e_earth))

Run:  python3 plan_check.py      (needs numpy only)
"""
import numpy as np
from scoping_calculation import sun_growth, AU, R_EARTH, R_SUN_0

R_MOON = 1737.4               # km, mean lunar radius (the plan does not specify a limb correction)
A0 = 384_400.0                # km
E_MOON_MEAN = 0.0549          # plan: "fixed present-day eccentricities"
E_EARTH_NOW = 0.0167


def crossing(rate_cm_yr, e_moon, e_earth, sun_grows, topo=True, law="linear", t_max=3.0):
    """Myr until the plan's inequality first fails."""
    t = np.linspace(0, t_max, 300_001)                      # Gyr
    adot0 = rate_cm_yr * 1e-5 * 1e9                         # km per Gyr
    if law == "linear":
        a = A0 + adot0 * t
    else:                                                    # constant-Q tides: da/dt = adot0 (a/a0)^(-11/2)
        a = (A0**6.5 + 6.5 * adot0 * A0**5.5 * t) ** (1 / 6.5)
    d_moon = a * (1 - e_moon) - (R_EARTH if topo else 0.0)
    r_sun = R_SUN_0 * (sun_growth(t) if sun_grows else 1.0)
    ok = R_MOON / d_moon >= r_sun / (AU * (1 + e_earth))
    return t[np.argmax(~ok)] * 1e3 if (~ok).any() else float("nan")


if __name__ == "__main__":
    print("Plan's Model A (3.83 cm/yr, fixed Sun, e_moon=0.0549, e_earth=0.0167, topocentric):",
          f"{crossing(3.83, E_MOON_MEAN, E_EARTH_NOW, False):.0f} Myr   [plan expects ~570-600]")
    print("Plan's Model B (Model A + solar growth, Bahcall et al. 2001):",
          f"{crossing(3.83, E_MOON_MEAN, E_EARTH_NOW, True):.0f} Myr   [plan expects ~250-380]")

    # What closest-Moon assumption matters: mean perigee vs the closest Moon possible at aphelion
    q_aph = 357_345.0                                        # km, Meeus (2003): record aphelion eclipse of 2186
    e_eff = 1 - q_aph / A0
    print(f"\nEffective lunar eccentricity of the closest Moon at aphelion: {e_eff:.4f} (plan uses 0.0549)")
    print("Model A with that closest Moon:", f"{crossing(3.83, e_eff, E_EARTH_NOW, False):.0f} Myr;",
          "Model B:", f"{crossing(3.83, e_eff, E_EARTH_NOW, True):.0f} Myr")

    # Solar growth needed to reach the plan's 250-380 Myr range in Model B
    print("\nSolar radius growth implied by Odenwald (2024) slope: 8.9% per Gyr;",
          f"Bahcall et al. (2001): {(sun_growth(1.0) - 1) * 100:.1f}% over the next Gyr;",
          "plan states 5-6% per Gyr")

    # Effect of the plan's a^(-11/2) constant-Q scaling
    print("\nModel B with constant-Q a^(-11/2) slowing instead of a constant rate:",
          f"{crossing(3.83, E_MOON_MEAN, E_EARTH_NOW, True, law='q'):.0f} Myr")

    # Constant-Q run backwards: when would the Moon reach Earth? (the classic paradox)
    adot0 = 3.83e-5 * 1e9
    t_collapse = A0 / (6.5 * adot0)                          # Gyr, from a^(13/2) law
    print(f"Constant-Q law run backwards puts the Moon at Earth {t_collapse:.2f} Gyr ago",
          "(the Moon is ~4.5 Gyr old; rock records give 321,800 km at 2.46 Gyr ago)")

    # Mean recession rates implied by the rock record
    for label, age, dist in (("Meyers & Malinverno 2018", 1.40, 340_900), ("Lantink et al. 2022", 2.46, 321_800)):
        print(f"Mean rate since {age} Gyr ago ({label}): {(A0 - dist) / (age * 1e9) * 1e5:.2f} cm/yr")
