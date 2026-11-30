"""Run models M0-M2 and write results/m0_m2_results.md.

Run:  python3 run_m0_m2.py      (numpy + scipy; a few seconds)
The report is regenerated on every run; do not edit it by hand.
"""
from datetime import date
from pathlib import Path

import numpy as np

import eclipse_model as m

OUT = Path(__file__).resolve().parent.parent / "results" / "m0_m2_results.md"

# Each published estimate is compared with our baseline under the SAME Earth-eccentricity convention.
CONVENTION = {"meeus_t1": 0.0, "meeus_t2": m.E_EARTH_MAX, "fienberg": m.E_EARTH_NOW,
              "odenwald": m.E_EARTH_NOW, "popinchalk": 0.0}
CONVENTION_TEXT = {0.0: "circular Earth orbit (T1)", m.E_EARTH_MAX: "maximum eccentricity 0.058 (T2)",
                   m.E_EARTH_NOW: "today's eccentricity 0.0167"}


def m0_section() -> list:
    mg = m.present_margins()
    aph = m.sun_diameter_arcsec(1 + m.E_EARTH_NOW)
    return [
        "## M0. Geometry and present-day calibration", "",
        "| Check | Model | Target | Source |", "|---|---|---|---|",
        f"| Best-case margin today, observer under the Moon | {mg['surface']:.2%} | about 8.2% | scoping |",
        f"| Best-case margin today, Earth's centre | {mg['centre']:.2%} | about 6.25% | scoping |",
        f"| Sun's diameter at aphelion (e = 0.0167) | {aph:.1f}\" | 1887.7\" | Meeus (2003) |",
        f"| Closest Moon at an aphelion eclipse | {m.Q_APHELION_KM:,.0f} km | 357,345 km | Meeus (2003), input |",
        "",
    ]


def m1_section() -> list:
    lines = ["## M1. Published estimates reproduced", "",
             "| Estimate | Kind | Reported (Myr) | Reproduced (Myr) | Difference |", "|---|---|---|---|---|"]
    for p in m.PUBLISHED:
        rep = m.end_time_myr(p.setup)
        lines.append(f"| {p.setup.label} | {p.kind} | {p.reported_myr:,.0f} | {rep:,.0f} | "
                     f"{(rep - p.reported_myr) / p.reported_myr:+.1%} |")
    hv = m.holmes_variants()
    lines += ["", "Holmes under three treatments of the Moon's eccentricity: "
              + "; ".join(f"{k}: {v:,.0f} Myr" for k, v in hv.items()) + ".", "",
              "Notes on each reproduction:", ""]
    lines += [f"- **{p.setup.label}** ({p.source}): {p.note}" for p in m.PUBLISHED]
    lines += ["", "### Tracing each estimate to ours, one assumption at a time", "",
              "Each step changes one assumption to ours, with earlier steps already applied, so the size of a "
              "step depends on the order. The last row of each table equals our baseline under the same "
              "Earth-eccentricity convention as the original estimate.", ""]
    for key, e in CONVENTION.items():
        p = m.published(key)
        rows = m.waterfall(p.setup)
        lines += [f"**{p.setup.label}** (convention: {CONVENTION_TEXT[e]})", "",
                  "| Step | End (Myr) | Change |", "|---|---|---|"]
        prev = None
        for text, val in rows:
            change = "" if prev is None else f"{val - prev:+,.0f}"
            lines.append(f"| {text} | {val:,.0f} | {change} |")
            prev = val
        base = m.end_time_myr(m.baseline(e))
        assert abs(base - rows[-1][1]) < 0.5, f"waterfall for {key} does not end at the baseline"
        lines.append("")
    return lines


def m2_section() -> list:
    lum_bp = float(m.luminosity_bahcall2001(1.0)) - 1
    lum_ss = 1.01 ** (1000 / 110) - 1                      # "1 per cent in every 110 million years"
    t_ss = 7.13 - m.SS08_AGE_NOW_GYR                       # SS08's 7.13 Gyr point, in Gyr from now
    r_ss = m.ss08_radius(*m.SS08_POINTS[7.13])
    r_bp = float(m.sun_bahcall2001(t_ss))
    r_ss10 = m.ss08_radius(*m.SS08_POINTS[10.0])
    factor = (r_ss - 1) / (r_bp - 1)
    ss_like = m.sun_scaled(m.sun_bahcall2001, factor)

    lines = ["## M2. The Sun's growth", "",
             "| Check | Value | Comparison | Source |", "|---|---|---|---|",
             f"| Radius 1 Gyr from now | {float(m.sun_bahcall2001(1.0)):.4f} | | Bahcall et al. (2001), Table 1 |",
             f"| Radius 2 Gyr from now | {float(m.sun_bahcall2001(2.0)):.4f} | | Bahcall et al. (2001), Table 1 |",
             f"| Luminosity growth over the next Gyr | {lum_bp:.1%} | {lum_ss:.1%} (\"1% per 110 Myr\") | Bahcall Table 2 vs Schroder & Smith (2008) |",
             f"| Radius at solar age 7.13 Gyr | {r_bp:.4f} (Bahcall) | {r_ss:.4f} (from SS08's L and Teff) | difference {r_ss / r_bp - 1:+.2%} |",
             f"| Radius at solar age 10.0 Gyr, from SS08's L and Teff | {r_ss10:.3f} | {m.SS08_STATED_RADIUS_10GYR} stated | checks the Stefan-Boltzmann conversion |",
             "", "### Baseline end dates (Myr from now)", "",
             "| Earth eccentricity | Sun fixed | Sun grows (Bahcall) | Effect of solar growth |", "|---|---|---|---|"]
    for e in (0.0, m.E_EARTH_NOW, m.E_EARTH_MAX):
        fixed = m.end_time_myr(m.baseline(e, sun_growth=m.sun_fixed))
        grow = m.end_time_myr(m.baseline(e))
        lines.append(f"| {CONVENTION_TEXT[e]} | {fixed:,.0f} | {grow:,.0f} | {grow - fixed:+,.0f} |")
    tab = m.mist_table()
    r457 = float(np.interp(m.SUN_AGE_GYR, tab["age_gyr"], tab["radius_rsun"]))
    l457 = float(np.interp(m.SUN_AGE_GYR, tab["age_gyr"], tab["luminosity_lsun"]))
    tracks = [("Bahcall et al. (2001), Table 1", "4.570", m.sun_bahcall2001),
              ("MIST, same age", f"{m.mist_start_age('age'):.3f}", m.sun_mist("age")),
              ("MIST, same radius as today's Sun", f"{m.mist_start_age('radius'):.3f}", m.sun_mist("radius")),
              ("MIST, same luminosity as today's Sun", f"{m.mist_start_age('luminosity'):.3f}", m.sun_mist("luminosity")),
              (f"Bahcall scaled to Schroder & Smith (x{factor:.3f}; two points only)", "4.570", ss_like)]
    lines += ["", "### Solar-model comparison (data for H1 and H2)", "",
              f"The MIST grid track starts with Y = 0.2703, Z = 0.0143, not MIST's solar-calibrated composition "
              f"(Y = 0.2612, Z = 0.0150; Choi et al. 2016, Table 2). At 4.57 Gyr it has R = {r457:.3f} and "
              f"L = {l457:.3f} solar units, so it is compared at the same age and at the same evolutionary state.", "",
              "| Solar track | Start age (Gyr) | Radius +1 Gyr | Radius +2 Gyr | T1 (Myr) | T2 (Myr) | T2 with no recession (Myr) |",
              "|---|---|---|---|---|---|---|"]
    t2s, lims = [], []
    for name, age0, tr in tracks:
        t1 = m.end_time_myr(m.baseline(0.0, sun_growth=tr))
        t2 = m.end_time_myr(m.baseline(m.E_EARTH_MAX, sun_growth=tr))
        lim = m.end_time_myr(m.Setup("limit", recession_cm_yr=0.0, earth_e=m.E_EARTH_MAX, sun_growth=tr))
        t2s.append(t2); lims.append(lim)
        lines.append(f"| {name} | {age0} | {float(tr(1.0)):.4f} | {float(tr(2.0)):.4f} | {t1:,.0f} | {t2:,.0f} | {lim:,.0f} |")
    lines += ["", f"Spread across the four full tracks (excluding the two-point scaling): T2 {min(t2s[:4]):,.0f}–"
              f"{max(t2s[:4]):,.0f} Myr ({max(t2s[:4]) - min(t2s[:4]):,.0f} Myr) at today's recession rate; "
              f"{min(lims[:4]):,.0f}–{max(lims[:4]):,.0f} Myr ({max(lims[:4]) - min(lims[:4]):,.0f} Myr) with no recession.", ""]
    return lines


def main():
    lines = [f"# Results: models M0-M2", "",
             f"Generated by `run_m0_m2.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             "Constant recession rate and fixed lunar eccentricity throughout (M4 and M5 come later). "
             "Our baseline: 38.30 mm/yr; closest Moon at aphelion 357,345 km, scaled with the mean distance; "
             "umbral lunar radius k = 0.272274; observer under the Moon; Bahcall et al. (2001) Sun.", ""]
    lines += m0_section() + m1_section() + m2_section()
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"\nWrote {OUT}")


if __name__ == "__main__":
    main()
