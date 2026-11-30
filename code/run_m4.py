"""Run model M4 (the shape of the Moon's orbit) and write results/m4_results.md plus one figure.

Run:  python3 run_m4.py      (numpy, scipy, matplotlib; about a minute)
Reads data/m4_orbit_runs.csv, written by m4_orbit_runs.py (a few minutes; rerun it only if the
integrator changes). Outputs are regenerated on every run; do not edit them by hand.
"""
from dataclasses import replace
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import eclipse_model as m
from run_m3 import INK, INK2, MUTED, GRID, SURFACE, SERIES, style

RESULTS = Path(__file__).resolve().parent.parent / "results"
RATES = [3.83, 2.3, 1.65, 0.0]
PLAUSIBLE = (1.65, 3.83)                 # constant-rate stand-ins for the plausible range (H1)
HEADLINE = "99% / 1%"                   # recommended D3 definition
TREND_KEYS = ["E0", "E2-", "E2", "E2+"]  # E1 ("held") is only consistent with today's recession rate
COLOURS = {"E2": SERIES[0], "E2-": SERIES[1], "E2+": SERIES[2], "E1": SERIES[3], "E0": MUTED}
ROCK = [(1.4, 340_900.0, "Meyers & Malinverno (2018)"), (2.46, 321_800.0, "Lantink et al. (2022)")]


def setup(rate, key, stretch=True, earth_e=m.E_EARTH_NOW):
    return m.with_orbit_shape(m.Setup(f"{rate} cm/yr, {key}", recession_cm_yr=rate, earth_e=earth_e), key, stretch)


def fmt(x, nd=0):
    return "n/a" if np.isnan(x) else f"{x:,.{nd}f}"


def t2_with_delta(delta: float) -> float:
    """T2 (E2, today's rate, 99% / 1%) with another value of delta; restores the model constant afterwards."""
    saved, m.M4_DELTA = m.M4_DELTA, delta
    try:
        return m.t1_t2(setup(m.RECESSION_CM_YR, "E2"), HEADLINE)[1]
    finally:
        m.M4_DELTA = saved


def orbit_section(fit) -> list:
    t, rows = fit["today"], fit["rows"]
    lines = ["## (b) Orbit runs: how the closest approach depends on eccentricity and distance", "",
             "Sun-perturbed integrations (m4_orbit_runs.py, 200 years each). 'Distance' a is from the mean "
             "motion, a = (mu / n^2)^(1/3), the same way the laser-ranging recession rate is defined; the mean "
             "eccentricity is held fixed by adjusting the starting eccentricity.", "",
             "**Today's run against the real Moon**", "",
             "| Quantity | Integration | Real Moon | Source |", "|---|---|---|---|",
             f"| Mean eccentricity | {t['mean_e']:.4f} | 0.0549 | Williams & Boggs (2016) |",
             f"| Closest perigee near aphelion | {t['q_min_near_aphelion_km']:,.0f} km | 357,345 km "
             f"({t['q_min_near_aphelion_km'] / m.Q_APHELION_KM - 1:+.2%}) | Meeus (2003) |",
             f"| Time-averaged distance | {t['mean_dist_km']:,.0f} km | about 385,000 km | perigee_feasibility.py |",
             "", "**All runs**", "",
             "| Run | Distance a_n (km) | Mean e | Closest perigee near aphelion (km) | q/a | Perigees near aphelion |",
             "|---|---|---|---|---|---|"]
    for r in rows.values():
        lines.append(f"| {r['label']} | {r['a_n_km']:,.0f} | {r['mean_e']:.4f} | {r['q_min_near_aphelion_km']:,.0f} | "
                     f"{r['q_min_near_aphelion_km'] / r['a_n_km']:.5f} | {int(r['n_near_aphelion'])} |")
    lines += ["", "**Fits** (least squares through today's run)", "",
              "| Coefficient | Fitted | Used in eclipse_model.py | Fitted from | Meaning |", "|---|---|---|---|---|",
              f"| beta | {fit['beta']:.3f} | {m.M4_BETA} | runs at today's distance | "
              f"each +0.01 in mean eccentricity brings the closest approach {fit['beta'] * 0.01 / fit['c0']:.2%} closer |",
              f"| gamma | {fit['gamma']:.4f} | {m.M4_GAMMA} | runs at today's mean eccentricity | "
              f"each 10% of recession leaves the closest approach {abs(fit['gamma']) * 0.1:.2%} closer than proportional |",
              f"| delta | {fit['delta']:.2f} | {m.M4_DELTA} | the {fit['n_combined']} runs where both change | "
              f"beta is {fit['delta'] * 0.1:.1%} larger after 10% of recession (the Sun's forcing of the eccentricity grows) |",
              "", "Full formula: q/a = [q0/a0 - beta (1 + delta x)(e - e0)] (1 + gamma x), with x = a/a0 - 1. "
              "How well it reproduces each run (change in q/a from today's run):", "",
              "| Run | Integration | Formula | Misfit (percentage points) |", "|---|---|---|---|"]
    for c in fit["checks"][1:]:
        lines.append(f"| {c['label']} | {c['run']:+.3%} | {c['model']:+.3%} | {abs(c['run'] - c['model']) * 1e2:.3f} |")
    t2_delta = {d: t2_with_delta(d) for d in (0.0, 0.35, 0.55, m.M4_DELTA)}
    lines += ["", f"Largest misfit {fit['max_residual'] * 1e2:.3f} percentage points (about "
              f"{fit['max_residual'] * m.A_MOON_KM:,.0f} km), from sampling a finite number of perigees near aphelion. "
              "The two runs where both change imply delta of about 0.35 and 0.55 separately. At today's rate (E2, 99% / 1%), "
              f"delta adds {t2_delta[m.M4_DELTA] - t2_delta[0.0]:,.0f} Myr to T2, and 0.35 to 0.55 spans "
              f"{t2_delta[0.35] - t2_delta[m.M4_DELTA]:+,.0f} to {t2_delta[0.55] - t2_delta[m.M4_DELTA]:+,.0f} Myr.", ""]
    lines += ["**Correction to revision R6.** perigee_feasibility.py compared the +6% orbit with today's at the same "
              "*starting* eccentricity and found the closest perigee growing slightly faster than the time-averaged "
              "distance (+5.99% against +5.86%), so it concluded that the Sun's stretching speeds the end. But the Sun's "
              "forcing of the eccentricity (evection) grows as the Moon recedes, so the same starting eccentricity means a "
              "lower mean eccentricity farther out. With the mean eccentricity held fixed the sign reverses: the stretching "
              "slightly *delays* the end. The original AI claim had the right direction; the effect is still small.", ""]
    return lines


def scenario_section() -> list:
    lines = ["## (a) Scenarios for the Moon's eccentricity trend", "",
             "Today's rates (Williams & Boggs 2016, Table 11, solution D): Earth tides +20.74e-12 /yr, tides in the Moon "
             "-5.72e-12 /yr, total 15.02e-12 /yr (abstract: (1.50 +/- 0.10)e-11 /yr). In the tidal scenarios the Earth "
             "part grows with the recession (d ln e = K d ln a) and the Moon part scales as e a^(-13/2).", "",
             "| Key | Scenario | K (Earth pumping) | Moon-tide damping | de/dt today (1e-11 /yr) | e at +0.5 Gyr | e at +1 Gyr |",
             "|---|---|---|---|---|---|---|"]
    for key, (name, kw) in m.ECC_SCENARIOS.items():
        s = setup(m.RECESSION_CM_YR, key)
        k = "n/a" if kw["moon_e_trend"] != "tidal" else f"{kw.get('k_earth') or m.K_EARTH_LLR:.2f}"
        lunar = "n/a" if kw["moon_e_trend"] != "tidal" else f"{kw.get('lunar_tide_factor', 1.0):.0%} of today's"
        rate = float(m.moon_e_rate_per_yr(0.0, s)) * 1e11
        lines.append(f"| {key} | {name} | {k} | {lunar} | {rate:.2f} | {float(m.moon_e(0.5, s)):.4f} | "
                     f"{float(m.moon_e(1.0, s)):.4f} |")
    lines += ["", "At today's recession rate (3.83 cm/yr). E2 reproduces today's measured rate by construction; E2- does "
              "not (0.73e-11 /yr): it assumes today's strong eccentricity pumping, mostly from the N2 tide, gives way "
              "to the textbook constant-Q ratio straight away, so it is a long-run low case. E1 holds today's rate "
              "whatever the recession, so it is used only with today's rate.", ""]
    return lines


def today_section() -> list:
    lines = ["## Effect at today's recession rate (3.83 cm/yr)", "",
             "| Model | T1, 99% (Myr) | T2, 1% (Myr) | T2 at Earth e = 0.058 (Myr) | Flickering ratio (99/1) |",
             "|---|---|---|---|---|"]
    cases = [("M3 (no orbit-shape terms)", m.Setup("m3")),
             ("+ solar stretching only (E0)", setup(3.83, "E0"))]
    cases += [(f"+ stretching and {k}: {m.ECC_SCENARIOS[k][0]}", setup(3.83, k)) for k in ("E1", "E2-", "E2", "E2+")]
    for name, s in cases:
        t1, t2 = m.t1_t2(s, HEADLINE)
        tx = m.end_time_myr(replace(s, earth_e=m.E_EARTH_MAX))
        lines.append(f"| {name} | {t1:,.0f} | {t2:,.0f} | {tx:,.0f} | {m.flickering_ratio(t1, t2):.2f} |")
    return lines + [""]


def rates_section(table) -> list:
    lines = ["## T1 / T2 by scenario and recession rate (99% / 1%, Myr; solar stretching included)", "",
             "| Scenario | " + " | ".join(f"{r} cm/yr" for r in RATES) + " |", "|---|" + "---|" * len(RATES)]
    for key in ["E0", "E1", "E2-", "E2", "E2+"]:
        cells = []
        for r in RATES:
            if key == "E1" and r != m.RECESSION_CM_YR:
                cells.append("not used")
                continue
            t1, t2 = table[(key, r)]
            cells.append(f"{fmt(t1)} / {fmt(t2)} (ratio {m.flickering_ratio(t1, t2):.2f})")
        lines.append(f"| {key}: {m.ECC_SCENARIOS[key][0]} | " + " | ".join(cells) + " |")
    return lines + [""]


def h1_section(table) -> list:
    lo, hi = PLAUSIBLE
    rec = {k: (table[(k, lo)][1] - table[(k, hi)][1], table[(k, lo)][0] - table[(k, hi)][0]) for k in TREND_KEYS}
    lines = ["## H1 check (preliminary: constant rates; the full test is M6's tornado chart)", "",
             f"Recession swing: T2 at {lo} cm/yr minus T2 at {hi} cm/yr, for each eccentricity scenario.", "",
             "| Eccentricity scenario | Recession swing in T2 (Myr) | Recession swing in T1 (Myr) | Refutation threshold for T2 (half) |",
             "|---|---|---|---|"]
    for k in TREND_KEYS:
        lines.append(f"| {k} | {rec[k][0]:,.0f} | {rec[k][1]:,.0f} | {rec[k][0] / 2:,.0f} |")
    ranges = [("E2-", "E2", "(a) E2- to E2: Earth pumping between constant-Q and today's ratio"),
              ("E2-", "E2+", "(b) E2- to E2+: also lets the Moon's own tides fade"),
              ("E0", "E2+", "(c) E0 to E2+: also allows no net trend")]
    lines += ["", "Eccentricity-trend swing in T2 at each recession rate, for three candidate plausible ranges (D8):", "",
              "| Recession | " + " | ".join(r[2] + (" (chosen)" if (r[0], r[1]) == m.D8_PLAUSIBLE else "") for r in ranges)
              + " |", "|---|" + "---|" * len(ranges)]
    for r in (hi, 2.3, lo):
        lines.append(f"| {r} cm/yr | " + " | ".join(f"{table[(b, r)][1] - table[(a, r)][1]:,.0f}" for a, b, _ in ranges) + " |")
    thr = rec["E2"][0] / 2
    verdicts = []
    for a, b, text in ranges:
        sw = [table[(b, r)][1] - table[(a, r)][1] for r in (hi, 2.3, lo)]
        verdict = "survives" if max(sw) < thr else "fails" if min(sw) > thr else "survives or fails depending on the rate"
        chosen = " (chosen in D8)" if (a, b) == m.D8_PLAUSIBLE else ""
        verdicts.append(f"{text.split(':')[0]}{chosen} swings T2 by {min(sw):,.0f}-{max(sw):,.0f} Myr, so H1 {verdict}")
    k_flat = m.K_EARTH_LLR * -m.EDOT_MOON_PER_YR / m.EDOT_EARTH_PER_YR
    lines += ["", f"Against the central scenario's threshold of {thr:,.0f} Myr: " + "; ".join(verdicts) + ". "
              f"No net trend (E0) needs Earth-tide pumping of K = {k_flat:.2f}, well below the standard tidal-lag ratios "
              f"(constant Q: {m.K_EARTH_CONSTANT_Q:.2f}; today: {m.K_EARTH_LLR:.2f}). Decision D8 (26 Nov) chose "
              f"{m.D8_PLAUSIBLE[0]} to {m.D8_PLAUSIBLE[1]}, on physical grounds and before M6; the other ranges are "
              "reported as sensitivity cases. The verdict waits for M6 with the physical recession histories of M5.", ""]
    return lines


def h2_section() -> list:
    lines = ["## H2: the no-recession limit and monotonicity", "",
             "| Eccentricity scenario | T2 at 0 cm/yr, 99% / 1% (Myr) | at Earth e = 0.058 (Myr) | More recession always ends totality sooner? |",
             "|---|---|---|---|"]
    grid = [0.0, 0.5, 1.0, 1.65, 2.3, 3.0, 3.83, 5.0]
    for k in TREND_KEYS:
        t2 = m.t1_t2(setup(0.0, k), HEADLINE)[1]
        tx = m.end_time_myr(setup(0.0, k, earth_e=m.E_EARTH_MAX))
        ends = [m.end_time_myr(setup(r, k, earth_e=m.E_EARTH_MAX)) for r in grid]
        lines.append(f"| {k} | {t2:,.0f} | {tx:,.0f} | {'yes' if np.all(np.diff(ends) < 0) else 'NO'} "
                     f"({ends[0]:,.0f} down to {ends[-1]:,.0f} Myr from 0 to 5 cm/yr) |")
    lines += ["", "With no recession, Earth tides pump nothing, so only the damping by tides in the Moon remains; it lowers "
              "the eccentricity and so ends totality sooner (E2- and E2). The no-trend value therefore stays the generous "
              "upper limit for H2. E1 is excluded: holding today's eccentricity rate with no tides is not physical.", ""]
    return lines


def backward_section() -> list:
    lines = ["## Backward look: what each scenario implies for the past", "",
             "Run backwards at the constant average rate that reaches each rock-record distance. Daher et al. (2021) "
             "find the eccentricity 'relatively constant' back to about 3 Ga in their ocean-tide model. Here E2- does "
             "that (the stronger lunar damping of a closer Moon balances the pumping), E2 lowers the past eccentricity "
             "by about a fifth, and E2+ halves it; E0 is constant by construction. The past therefore favours the lower "
             "half of the tidal range; it does not support E0 as a future, because the Moon's damping weakens as it recedes.", "",
             "| Age | Distance | Average rate (cm/yr) | " + " | ".join(TREND_KEYS) + " |",
             "|---|---|---|" + "---|" * len(TREND_KEYS)]
    for age, dist, src in ROCK:
        rate = (m.A_MOON_KM - dist) / (age * m.CM_PER_YR_TO_KM_PER_GYR)
        cells = [f"{float(m.moon_e(-age, setup(rate, k))):.4f}" for k in TREND_KEYS]
        lines.append(f"| {age} Ga | {dist:,.0f} km ({src}) | {rate:.2f} | " + " | ".join(cells) + " |")
    return lines + [""]


def figure(path, table_by_rate):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.9), facecolor=SURFACE)
    for ax in (ax1, ax2):
        style(ax)
    t = np.linspace(0, 1.5, 301)
    for key in ["E0", "E1", "E2-", "E2", "E2+"]:
        s = setup(m.RECESSION_CM_YR, key)
        e = m.moon_e(t, s)
        ax1.plot(t, e, color=COLOURS[key], linewidth=2, linestyle=(0, (4, 3)) if key == "E0" else "-",
                 label=f"{key}: {m.ECC_SCENARIOS[key][0]}")
        ax1.text(t[-1] + 0.03, e[-1], key, color=INK, fontsize=8, va="center")
    ax1.set_xlim(0, 1.5); ax1.set_ylim(0.05, 0.10)
    ax1.set_xlabel("Time from now (billion years)", color=INK2, fontsize=9)
    ax1.set_ylabel("Moon's mean eccentricity", color=INK2, fontsize=9)
    ax1.set_title("Moon's eccentricity at today's recession rate", color=INK, fontsize=10, loc="left")

    lo, hi = PLAUSIBLE
    ax2.axvspan(lo, hi, color=GRID, alpha=0.6, linewidth=0)
    ax2.text((lo + hi) / 2, 3150, "plausible constant rates", color=INK2, fontsize=8, ha="center")
    for key in TREND_KEYS:
        rates = sorted(table_by_rate[key])
        ax2.plot(rates, [table_by_rate[key][r] for r in rates], color=COLOURS[key], linewidth=2,
                 linestyle=(0, (4, 3)) if key == "E0" else "-", marker="o", markersize=4,
                 markeredgecolor=SURFACE, markeredgewidth=1)
    t2_e1 = m.t1_t2(setup(m.RECESSION_CM_YR, "E1"), HEADLINE)[1]
    ax2.plot([m.RECESSION_CM_YR], [t2_e1], "o", color=COLOURS["E1"], markersize=7, markeredgecolor=SURFACE,
             markeredgewidth=1.5)
    ax2.set_xlim(0, 4.1); ax2.set_ylim(0, 3300)
    ax2.set_xlabel("Recession rate, held constant (cm/yr)", color=INK2, fontsize=9)
    ax2.set_ylabel("T2: total eclipse possible 1% of the time (Myr)", color=INK2, fontsize=9)
    ax2.set_title("End of totality by recession rate and scenario", color=INK, fontsize=10, loc="left")
    handles, labels = ax1.get_legend_handles_labels()
    ax2.legend(handles, labels, frameon=False, fontsize=8, loc="lower left", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    fit = m.fit_m4_orbit_runs()
    table = {}
    for key in ["E0", "E1", "E2-", "E2", "E2+"]:
        for r in RATES:
            if key == "E1" and r != m.RECESSION_CM_YR:
                continue
            table[(key, r)] = m.t1_t2(setup(r, key), HEADLINE)
    by_rate = {k: {r: m.t1_t2(setup(r, k), HEADLINE)[1] for r in np.round(np.arange(0, 4.01, 0.5), 2).tolist() + [1.65, 3.83]}
               for k in TREND_KEYS}

    lines = ["# Results: model M4 (the shape of the Moon's orbit)", "",
             f"Generated by `run_m4.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             "Recession is still a constant rate here (M5 adds physical histories). T1 and T2 use the recommended "
             "99% / 1% definition (D3) with Laskar's eccentricity statistics (M3) and Bahcall's Sun.", ""]
    lines += orbit_section(fit) + scenario_section() + today_section() + rates_section(table)
    lines += h1_section(table) + h2_section() + backward_section()
    lines += ["Figure: `results/m4_moon_eccentricity.png`.", ""]
    figure(RESULTS / "m4_moon_eccentricity.png", by_rate)
    (RESULTS / "m4_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
