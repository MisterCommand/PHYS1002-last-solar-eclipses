"""Run model M7 (the window test: the window hypothesis, numbered H3 until it was dropped from the paper) and write results/m7_results.md plus one figure.

Run:  python3 run_m7.py      (numpy, scipy, matplotlib; about a minute)
Outputs are regenerated on every run; do not edit them by hand.

The era of total-plus-annular eclipses runs from when annular eclipses first became possible (A1, in the past)
to the end of totality (T2, from M6). Both use the same thresholds on Earth's eccentricity statistics (D3).
The report also applies Gonzalez's (1999) definition of a "perfect" eclipse (the Moon at least 30" larger than the
Sun), reproduces his dates from his stated inputs, and gives the window under narrow mean-size definitions.
"""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import eclipse_model as m
import run_m6
from run_m3 import INK, INK2, MUTED, GRID, SURFACE, SERIES, style

RESULTS = Path(__file__).resolve().parent.parent / "results"
HEADLINE = "99% / 1%"
EARTH_AGE_GYR = 4.54                 # standard value (radiometric age of Earth); used only to express fractions
GONZALEZ_FRACTION = 0.05             # the 5% window attributed to Gonzalez (1999) by press coverage; not in the paper
SEVERAL = 3                          # window hypothesis: "several times 5%" read as at least three times (15% of Earth's age)
TOLERANCES = [0.01, 0.02, 0.03, 0.05]
EXTREME_PERIGEE_KM = 356_371.0       # closest perigee in AD 1500-2500 (Meeus 2003; as quoted in perigee_feasibility.py)


def combined(past_f: float, future_key: str = "S4") -> m.RecessionHistory:
    """One history from the past (constant f) through today into a future scenario."""
    past, fut = m.past_history(past_f), m.scenario_history(future_key)
    t = np.concatenate([past.t_gyr[:-1], fut.t_gyr])
    a = np.concatenate([past.a_km[:-1], fut.a_km])
    return m.RecessionHistory(f"past f = {past_f} + {future_key}", t, a)


def past_setup(f: float, ecc: str = "E2", solar=m.sun_bahcall2001, k: float = None) -> m.Setup:
    s = m.with_orbit_shape(m.Setup(f"past {f}", sun_growth=solar), ecc)
    if k is not None:
        s = m.replace(s, k_earth=k)
    return m.replace(s, history=m.past_history(f))


def apogee_section(fit) -> list:
    t = fit["today"]
    lines = ["## Farthest Moon: orbit runs", "",
             f"Today's run: farthest apogee near perihelion {t['apogee_max_near_perihelion_km']:,.0f} km "
             f"(from {int(t['n_near_perihelion'])} apogees in 200 years); farthest apogee at any time "
             f"{t['apogee_max_km']:,.0f} km. The model uses {m.Q_APOGEE_PERIHELION_KM:,.0f} km. For comparison, the "
             "scoping script used 406,720 km as the most distant apogee (that figure has no confirmed source; M7 is not in "
             "the paper).", "",
             "| Coefficient | Fitted | Used | Meaning |", "|---|---|---|---|",
             f"| beta (apogee) | {fit['beta']:.3f} | {m.M7_BETA_AP} | each +0.01 in mean eccentricity moves the farthest "
             f"apogee {fit['beta'] * 0.01 / fit['c0']:.2%} farther |",
             f"| gamma (apogee) | {fit['gamma']:.4f} | {m.M7_GAMMA_AP} | change in Q/a per unit (a/a0 - 1), at fixed mean e |",
             f"| delta (apogee) | {fit['delta']:.2f} | {m.M7_DELTA_AP} | change in beta per unit (a/a0 - 1) |", "",
             "| Run | Change in Q/a, integration | Formula | Misfit (percentage points) |", "|---|---|---|---|"]
    for c in fit["checks"][1:]:
        lines.append(f"| {c['label']} | {c['run']:+.3%} | {c['model']:+.3%} | {abs(c['run'] - c['model']) * 1e2:.3f} |")
    lines += ["", f"Largest misfit {fit['max_residual'] * 1e2:.3f} percentage points.", ""]
    return lines


def start_section() -> tuple:
    lines = ["## A1: when annular eclipses first became possible (Myr ago)", "",
             "Past Moon: constant dissipation through the 1.2-1.6 Ga rock-record points (f = "
             f"{m.PAST_F['low']}-{m.PAST_F['high']}, median {m.PAST_F['central']}), with the eccentricity trend run backwards.", "",
             "| Past dissipation f | Eccentricity trend | A1, 1% (headline) | A1, 5% | A1, 0.1% | A1 at Earth e = 0.058 |",
             "|---|---|---|---|---|---|"]
    vals = {}
    for name, f in m.PAST_F.items():
        for ecc in ("E0", "E2-", "E2"):
            s = past_setup(f, ecc)
            row = [m.annular_start_myr(s, d) for d in (HEADLINE, "95% / 5%", "99.9% / 0.1%", "extremes")]
            vals[(name, ecc)] = row[0]
            lines.append(f"| {f} ({name}) | {ecc} | " + " | ".join(f"{v:,.0f}" for v in row) + " |")
    lines += ["", "| Solar track (f central, E2) | A1, 1% |", "|---|---|"]
    for sname, track in run_m6.SOLAR.items():
        lines.append(f"| {sname} | {m.annular_start_myr(past_setup(m.PAST_F['central'], 'E2', track)):,.0f} |")
    return lines + [""], vals


def era_section() -> tuple:
    """Pair each M6 sample with a past history (f uniform over the 1.2-1.6 Ga range), same K and solar track."""
    rng = np.random.default_rng(run_m6.SEED)
    xs = run_m6.draw(run_m6.N_SAMPLES, rng)
    f_past = rng.uniform(m.PAST_F["low"], m.PAST_F["high"], len(xs))
    t2 = np.array([run_m6.evaluate(x)[1] for x in xs])
    a1 = np.array([m.annular_start_myr(past_setup(fp, "E2", run_m6.SOLAR[x["solar"]], k=x["k"]))
                   for x, fp in zip(xs, f_past)])
    w = run_m6.sample_weights(xs, run_m6.WEIGHTS[run_m6.DEFAULT])
    era = (a1 + t2) / 1e3
    q = [0.05, 0.16, 0.5, 0.84, 0.95]
    lines = ["## The era of total-plus-annular eclipses (window hypothesis, our definition)", "",
             "Each M6 sample (D2 weights) is paired with a past history; era = A1 + T2, both at the 99% / 1% thresholds.", "",
             "| Quantity | 5% | 16% | median | 84% | 95% |", "|---|---|---|---|---|---|"]
    for name, v, scale in (("A1 (Myr ago)", a1, 1), ("T2 (Myr ahead)", t2, 1), ("Era (Gyr)", era, 1),
                           ("Era / Earth's age", era / EARTH_AGE_GYR, 1)):
        qq = run_m6.wquantile(v, w, q)
        fmt = (lambda x: f"{x:.0%}") if "age" in name else (lambda x: f"{x:,.2f}") if "Gyr" in name else (lambda x: f"{x:,.0f}")
        lines.append(f"| {name} | " + " | ".join(fmt(x) for x in qq) + " |")
    frac_lo = run_m6.wquantile(era / EARTH_AGE_GYR, w, 0.05)
    lines += ["", f"Even the 5th percentile, {frac_lo:.0%} of Earth's age, is {frac_lo / GONZALEZ_FRACTION:.1f} times the 5% "
              f"window. The window hypothesis {'**survives**' if frac_lo >= SEVERAL * GONZALEZ_FRACTION else '**is refuted**'} under our definition "
              f"(threshold: {SEVERAL} x 5% = {SEVERAL * GONZALEZ_FRACTION:.0%}).", ""]

    # Gonzalez's definition: the Moon at least 30" larger than the Sun, and (for the start) at most 45" larger
    lo_ex, up_ex = m.GONZALEZ_PERFECT_EXCESS_ARCSEC, m.GONZALEZ_EXAMPLE_EXCESS_ARCSEC
    perf = []
    for x, fp in zip(xs, f_past):
        s_f = m.replace(run_m6.setup_for(x), excess_arcsec=lo_ex)
        s_p = past_setup(fp, "E2", run_m6.SOLAR[x["solar"]], k=x["k"])
        t1p, t2p = m.t1_t2(s_f, HEADLINE)
        perf.append((m.annular_start_myr(s_p, HEADLINE, excess_arcsec=up_ex), t2p,
                     m.annular_start_myr(s_p, "possible 99%", excess_arcsec=up_ex), t1p))
    perf = np.array(perf)
    win_any = (perf[:, 0] + perf[:, 1]) / 1e3
    win_cont = (perf[:, 2] + perf[:, 3]) / 1e3
    lines += ["## The window under Gonzalez's (1999) definition of a perfect eclipse", "",
              f"Perfect: the Moon looks at least {lo_ex:.0f}\" larger than the Sun (his criterion) and, for the start of the "
              f"window, at most {up_ex:.0f}\" larger (his example eclipse of 1995), so the chromosphere is not hidden. Same "
              "samples and thresholds as above.", "",
              "| Quantity | 5% | median | 95% | Share of Earth's age (median) |", "|---|---|---|---|---|"]
    for name, v in (("Perfect eclipses first possible, 1% of the time (Myr ago)", perf[:, 0]),
                    ("Perfect eclipses last possible, 1% of the time (Myr ahead)", perf[:, 1]),
                    ("Window, possible at least 1% of the time (Gyr)", win_any),
                    ("Perfect eclipses possible 99% of the time from (Myr ago)", perf[:, 2]),
                    ("... until (Myr ahead)", perf[:, 3]),
                    ("Window without interruption, possible 99% of the time (Gyr)", win_cont)):
        a, b, c = run_m6.wquantile(v, w, [0.05, 0.5, 0.95])
        share = f"{b / EARTH_AGE_GYR:.0%}" if "Gyr" in name else ""
        fmt = (lambda z: f"{z:.2f}") if "Gyr" in name else (lambda z: f"{z:,.0f}")
        lines.append(f"| {name} | {fmt(a)} | {fmt(b)} | {fmt(c)} | {share} |")
    cont_lo = run_m6.wquantile(win_cont / EARTH_AGE_GYR, w, 0.05)
    lines += ["", f"Even the window without interruption is at least {cont_lo:.0%} of Earth's age (5th percentile), "
              f"{cont_lo / GONZALEZ_FRACTION:.1f} times 5%. The window hypothesis {'**survives**' if cont_lo >= SEVERAL * GONZALEZ_FRACTION else '**is refuted**'} "
              "under Gonzalez's own definition too. His paper gives no past start and no 5% figure; the 5% comes from "
              "press coverage.", ""]
    return lines, frac_lo


def window(ratio_t, t, tol):
    inside = np.abs(ratio_t - 1.0) <= tol
    if not inside.any():
        return float("nan"), float("nan"), float("nan")
    idx = np.nonzero(inside)[0]
    runs = np.split(idx, np.nonzero(np.diff(idx) > 1)[0] + 1)
    best = max(runs, key=len)
    return t[best[0]], t[best[-1]], t[best[-1]] - t[best[0]]


def narrow_section() -> list:
    h = combined(m.PAST_F["central"])
    s = m.Setup("ratio", history=h)
    t = np.linspace(-2.5, 3.4, 5901)
    lines = ["## For comparison: when the Moon and Sun look nearly the same size on average", "",
             "The press figure of 5% does not appear in Gonzalez's paper. This family of narrow definitions asks when the "
             "Moon's *mean* apparent size is within a tolerance of the Sun's (past f = 0.61, future S4, Bahcall Sun).", "",
             "| Observer | Mean size ratio today | Ratio = 1 at | Tolerance | Window (Gyr; negative = past) | Length (Myr) | Share of Earth's age |",
             "|---|---|---|---|---|---|---|"]
    centres = []
    for obs in ("centre", "surface"):
        r = m.mean_size_ratio(t, s, obs)
        t_eq = float(np.interp(1.0, r[::-1], t[::-1]))           # the ratio falls with time
        for tol in TOLERANCES:
            a, b, length = window(r, t, tol)
            if tol == TOLERANCES[0]:
                centres.append(0.5 * (a + b))
            lines.append(f"| {obs} | {float(m.mean_size_ratio(0.0, s, obs)):.4f} | {t_eq * 1e3:+,.0f} Myr | +/-{tol:.0%} | "
                         f"{a:+.2f} to {b:+.2f} | {length * 1e3:,.0f} | {length / EARTH_AGE_GYR:.1%} |")
    lines += ["", f"A window of about 5% of Earth's age needs a tolerance of about {TOLERANCES[0]:.0%} on the mean sizes, and "
              f"that window is centred {-max(centres) * 1e3:,.0f}-{-min(centres) * 1e3:,.0f} Myr in the past, not on the "
              "present. So a 5% window needs a much narrower definition than either ours or Gonzalez's.", ""]
    return lines


def gonzalez_section() -> list:
    lines = ["## Gonzalez (1999) reproduced, and traced to this work", "",
             "His stated inputs (paraphrased; Articles/Wonderful eclipses.pdf, pp. 3.18-3.20): the Moon's maximum apparent "
             "size today 35'11\"; recession 3.82 cm/yr; the Sun's diameter growing 6 cm/yr; the Moon's mean "
             "eccentricity falling by 1.6e-8 per century (from Simon et al. 1994); 'without interruption' meaning the "
             "Moon beats the Sun at Earth's smallest eccentricity. His results: total eclipses without interruption for "
             "up to about 300 Myr, and perfect eclipses (30\" criterion) for about 250 Myr.", "",
             "Each step changes one input to ours, with earlier steps kept (Myr from now):", "",
             "| Step | Total eclipses without interruption | Perfect eclipses without interruption |", "|---|---|---|"]
    w0, w30 = m.gonzalez_waterfall(0.0), m.gonzalez_waterfall(m.GONZALEZ_PERFECT_EXCESS_ARCSEC)
    prev0 = prev30 = None
    for (step, a), (_, b) in zip(w0, w30):
        da = "" if prev0 is None else f" ({a - prev0:+,.0f})"
        db = "" if prev30 is None else f" ({b - prev30:+,.0f})"
        lines.append(f"| {step} | {a:,.0f}{da} | {b:,.0f}{db} |")
        prev0, prev30 = a, b
    rate_e = -m.A_MOON_KM * m.GONZALEZ_EDOT_PER_GYR
    q0 = m.K_MEAN * m.R_EARTH_KM / np.tan(0.5 * m.GONZALEZ_MOON_MAX_ARCSEC * m.ARCSEC)
    rate_r = q0 / m.A_MOON_KM * m.GONZALEZ_RECESSION_CM_YR * m.CM_PER_YR_TO_KM_PER_GYR
    real_max = 2 * np.arctan(m.K_TOTALITY * m.R_EARTH_KM / (m.Q_APHELION_KM - m.R_EARTH_KM)) / m.ARCSEC
    ever_max = 2 * np.arctan(m.K_MEAN * m.R_EARTH_KM / (EXTREME_PERIGEE_KM - m.R_EARTH_KM)) / m.ARCSEC
    lines += ["", f"His inputs reproduce his results to within 3% ({w0[0][1]:,.0f} against about 300 Myr; {w30[0][1]:,.0f} "
              "against about 250 Myr). Two of them nearly cancel:", "",
              f"- **The eccentricity decline.** Extrapolated over 10^8 years, the 1.6e-8 per century term pushes the perigee "
              f"out by {rate_e:,.0f} km per Gyr, more than the recession itself ({rate_r:,.0f} km per Gyr). Laser ranging "
              "measures the eccentricity *rising* by 1.5e-11 per year (Williams & Boggs 2016), and the Simon et al. "
              "elements are fits over a few thousand years. Removing the term more than doubles his dates.",
              f"- **The maximum Moon.** His 35'11\" is {(m.GONZALEZ_MOON_MAX_ARCSEC - ever_max) / 60:.1f}' larger than the "
              f"largest the Moon ever looks ({ever_max / 60:.2f}' from directly below at the extreme perigee of "
              f"{EXTREME_PERIGEE_KM:,.0f} km, Meeus 2003), probably from combining the extreme osculating distance and "
              "eccentricity. He also pairs it with the Sun at aphelion, although the closest perigees fall near perihelion; "
              f"the largest Moon at an aphelion eclipse is {real_max / 60:.2f}' (Meeus's 357,345 km). Correcting this removes "
              "most of the gain.",
              "- The rest of the difference comes from Earth's eccentricity statistics, the Moon's orbit shape (M4) and the "
              "physical recession history (M5).", ""]
    return lines


def figure(path):
    h = combined(m.PAST_F["central"])
    s = m.with_orbit_shape(m.Setup("fig", history=h), "E2")
    t = np.linspace(-1.5, 2.4, 781)
    best_total = (m.moon_angle(t, m.replace(s, earth_e=m.E_EARTH_MAX)) / m.sun_angle(t, m.replace(s, earth_e=m.E_EARTH_MAX)))
    q = m.farthest_moon_km(t, s)
    best_ann = np.arctan(m.K_MEAN * m.R_EARTH_KM / np.sqrt(q ** 2 - m.R_EARTH_KM ** 2)) / np.arctan(
        m.R_SUN_KM * s.sun_growth(t) / (m.AU_KM * (1 - m.E_EARTH_MAX)))
    mean_r = m.mean_size_ratio(t, s, "centre")
    fig, ax = plt.subplots(figsize=(10, 4.3), facecolor=SURFACE)
    style(ax)
    a1 = -m.annular_start_myr(m.replace(s, history=m.past_history(m.PAST_F["central"])), "extremes") / 1e3
    t2 = m.end_time_myr(m.replace(s, earth_e=m.E_EARTH_MAX)) / 1e3
    ax.axvspan(a1, t2, color=GRID, alpha=0.7, linewidth=0)
    ax.axhspan(0.99, 1.01, color=SERIES[3], alpha=0.25, linewidth=0)
    ax.axhline(1.0, color=MUTED, linewidth=1)
    ax.plot(t, best_total, color=SERIES[0], linewidth=2)
    ax.plot(t, best_ann, color=SERIES[1], linewidth=2)
    ax.plot(t, mean_r, color=SERIES[2], linewidth=2)
    at = lambda x, y: float(np.interp(x, t, y))
    ax.text(0.15, at(0.15, best_total) + 0.014, "largest Moon / smallest Sun (best case for totality)", color=INK, fontsize=8)
    ax.text(-1.45, 0.875, "smallest Moon / largest Sun\n(best case for annularity)", color=INK, fontsize=8, va="center")
    ax.text(0.75, at(0.75, mean_r) + 0.014, "mean Moon / mean Sun", color=INK, fontsize=8)
    ax.text((a1 + t2) / 2, 1.305, f"total and annular both possible: {(t2 - a1):.1f} Gyr", color=INK2, fontsize=8, ha="center")
    ax.text(2.35, 1.013, "+/-1% band", color=INK2, fontsize=8, ha="right")
    ax.axvline(0, color=MUTED, linewidth=1, linestyle=(0, (3, 3)))
    ax.set_xlim(-1.5, 2.4); ax.set_ylim(0.80, 1.33)
    ax.set_xlabel("Time from now (billion years; negative = past)", color=INK2, fontsize=9)
    ax.set_ylabel("Moon's apparent size / Sun's", color=INK2, fontsize=9)
    ax.set_title("The eclipse window (past f = 0.61, future S4, E2, Earth e = 0.058 extremes, Bahcall Sun)",
                 color=INK, fontsize=10, loc="left")
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    fit = m.fit_m7_apogee_runs()
    lines = ["# Results: model M7 (the window test: the window hypothesis, originally H3)", "",
             f"Generated by `run_m7.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             "Annular eclipses need the Moon at its smallest: the farthest apogee (near perihelion), seen from Earth's "
             "limb, inside the Sun at perihelion, with the Moon's mean radius. Earth's eccentricity statistics as in M3.", ""]
    lines += apogee_section(fit)
    start, _ = start_section()
    lines += start
    era, _ = era_section()
    lines += era + narrow_section()
    lines += gonzalez_section()
    lines += [
              "Figure: `results/m7_window.png`.", ""]
    figure(RESULTS / "m7_window.png")
    (RESULTS / "m7_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
