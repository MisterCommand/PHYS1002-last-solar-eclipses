"""Run model M5 (physical recession histories) and write results/m5_results.md plus one figure.

Run:  python3 run_m5.py      (numpy, scipy, matplotlib; under a minute)
Reads data/davies2020_fig3.csv and data/tyler2021_fig6b.csv (provenance: data/README_digitised.md).
Outputs are regenerated on every run; do not edit them by hand.
"""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import eclipse_model as m
from run_m3 import INK, INK2, MUTED, GRID, SURFACE, SERIES, style

RESULTS = Path(__file__).resolve().parent.parent / "results"
HEADLINE = "99% / 1%"
ECC = ["E0", "E2-", "E2"]                      # reference, then the D8 range
NAMES = {"S1": "S1: today's dissipation continues", "S2-pangea_ultima": "S2: Pangea Ultima",
         "S2-novopangea": "S2: Novopangea", "S2-aurica": "S2: Aurica", "S2-amasia": "S2: Amasia",
         "S3": "S3: Tyler (2021) ocean-resonance model", "S4-low": "S4-low: f = 0.43", "S4": "S4: f = 0.60",
         "S4-high": "S4-high: f = 0.68"}
TEXT_ANCHORS = [("pangea_ultima", 0.08, 1.20), ("pangea_ultima", 0.12, 1.30), ("pangea_ultima", 0.16, 2.15),
                ("pangea_ultima", 0.25, 0.25), ("novopangea", 0.02, 0.50), ("novopangea", 0.10, 0.15),
                ("novopangea", 0.16, 0.50), ("aurica", 0.04, 0.60), ("aurica", 0.06, 1.14), ("aurica", 0.08, 1.40),
                ("aurica", 0.18, 0.70), ("aurica", 0.25, 0.15), ("amasia", 0.02, 0.60), ("amasia", 0.12, 0.40),
                ("amasia", 0.16, 0.85)]
STATED_MEANS = {"aurica": 0.64, "amasia": 0.70}
COL = {"S1": SERIES[0], "S2": SERIES[1], "S3": SERIES[2], "S4": SERIES[3]}


def setup(key, ecc="E2"):
    return m.with_history(m.with_orbit_shape(m.Setup(f"{key}, {ecc}"), ecc), key)


def inputs_section() -> list:
    tab = m.davies_table()
    lines = ["## Inputs digitised from the literature", "",
             "**Davies et al. (2020), Figure 3** (M2 dissipation at a fixed orbit, relative to their present-day model; "
             "rescaled to start at 1). Readings against the numbers stated in their text:", "",
             "| Scenario | Time (Myr) | Digitised | Stated in the text |", "|---|---|---|---|"]
    for k, t, v in TEXT_ANCHORS:
        lines.append(f"| {k} | {t * 1e3:.0f} | {np.interp(t, *tab[k]):.2f} | {v:.2f} |")
    lines += ["", "| Scenario | Mean of the 20 Myr slices | Stated mean | Time-mean over the curve | Ends at (Myr) |",
              "|---|---|---|---|---|"]
    for k in m.DAVIES_SCENARIOS:
        t, v = tab[k]
        tm = np.trapezoid(v, t) / (t[-1] - t[0])
        stated = f"{STATED_MEANS[k]:.2f}" if k in STATED_MEANS else "not stated"
        lines.append(f"| {k} | {v.mean():.3f} | {stated} | {tm:.3f} | {t[-1] * 1e3:.0f} |")
    h3 = m.scenario_history("S3")
    lines += ["", "**Tyler (2021), Figure 6B** (distance over the next 4.5 Gyr): the digitised curve's month, from "
              "Kepler's third law, matches his panel F to within 0.04 days (digitise_tyler2021.py). His model is fitted "
              f"to the geological record, not to today's rate: it recedes at {h3.mean_rate_cm_yr(0, 0.25):.2f} cm/yr over "
              f"the first 250 Myr and {h3.mean_rate_cm_yr(0, 1):.2f} cm/yr over the first Gyr, against today's measured "
              "3.83 cm/yr, which he describes as unusually high.", ""]
    return lines


def rock_section(fit) -> list:
    lines = ["## S4: the rock-record mean, and backward checks", "",
             "f through each point is the constant dissipation (relative to today) for which a backward run "
             "da/dt = 3.83 cm/yr x f x (a/a0)^(-11/2) passes exactly through it. Residuals are backward runs with "
             "each S4 level, in standard deviations where an uncertainty is given.", "",
             "| Age (Ga) | Distance (km) | 1 sigma (km) | Source | Role | f through the point | "
             + " | ".join(f"{k} residual" for k in m.S4_F) + " |", "|---|---|---|---|---|---|" + "---|" * len(m.S4_F)]
    for age, a, sig, src, role, f in fit["points"]:
        res = []
        for f4 in m.S4_F.values():
            if age >= m.collapse_time_gyr(f4):
                res.append(f"collapses at {m.collapse_time_gyr(f4):.2f} Ga")
                continue
            d = fit["a_back"](age, f4) - a
            res.append(f"{d:+,.0f} km ({d / sig:+.1f} sigma)" if sig else f"{d:+,.0f} km")
        lines.append(f"| {age} | {a:,.0f} | {sig and f'{sig:,.0f}' or 'n/a'} | {src} | {role} | {f:.3f} | " + " | ".join(res) + " |")
    lines += ["", f"A single constant f cannot fit the record: the weighted least-squares fit to the {fit['n_wls']} primary "
              f"points with uncertainties gives f = {fit['f_wls']:.3f} with chi-squared {fit['chi2']:.0f} for "
              f"{fit['n_wls'] - 1} degrees of freedom. The points closer to today (1.2-1.6 Ga) need f = 0.59-0.68; the "
              "older ones (2.46 and 3.22 Ga) need 0.43, and S4 or S4-high run backwards would bring the Moon to Earth before "
              "2.46 Ga. So average dissipation has risen towards the present, consistent with Tyler's (2021) argument that "
              f"today's is unusually high. For the future only the average matters, and S4 is therefore a range: low {m.S4_F['S4-low']}, central {m.S4_F['S4']} (median of the "
              f"primary points, {fit['f_median']:.3f}), high {m.S4_F['S4-high']}. Green et al. (2017) find dissipation 'far "
              "below present levels' for most of the last 252 Myr, consistent with f < 1.", "",
              f"**S1 backwards** (f = 1) reaches a = 0 {m.collapse_time_gyr(1.0):.2f} Gyr ago, younger than every point "
              "older than 1.5 Ga, so today's dissipation cannot be typical (the classic timescale problem). S1 is kept "
              "only as an upper bound on the future rate. **S2** is defined only for the future; after its curve ends it "
              "follows S4. **S3** is Tyler's own model, fitted by him to past records (his Figure 1); it is not refitted here.", ""]
    return lines


def future_section() -> list:
    lines = ["## Future distances", "",
             "| Scenario | Mean rate, first 250 Myr (cm/yr) | Mean rate, first Gyr (cm/yr) | Distance at +1 Gyr (km) | at +2 Gyr (km) |",
             "|---|---|---|---|---|"]
    for k in m.RECESSION_SCENARIOS:
        h = m.scenario_history(k)
        lines.append(f"| {NAMES[k]} | {h.mean_rate_cm_yr(0, 0.25):.2f} | {h.mean_rate_cm_yr(0, 1):.2f} | "
                     f"{float(h.a(1.0)):,.0f} | {float(h.a(2.0)):,.0f} |")
    return lines + [""]


def results_section(table) -> list:
    lines = ["## T1 and T2 by recession history (99% / 1%, Myr; solar stretching included)", "",
             "| Scenario | " + " | ".join(f"{e}: T1 / T2" for e in ECC) + " | Flickering ratio (E2) |",
             "|---|" + "---|" * (len(ECC) + 1)]
    for k in m.RECESSION_SCENARIOS:
        cells = [f"{table[(k, e)][0]:,.0f} / {table[(k, e)][1]:,.0f}" for e in ECC]
        t1, t2 = table[(k, "E2")]
        lines.append(f"| {NAMES[k]} | " + " | ".join(cells) + f" | {m.flickering_ratio(t1, t2):.2f} |")
    lines += ["", "With slow recession (S3, S4-low) the Moon's own tides outweigh the Earth-tide pumping, so the "
              "eccentricity falls and E2 or E2- can end totality *earlier* than no trend (E0).", ""]
    for key in ("S1-climate-low", "S1-climate-high"):
        t2 = m.t1_t2(setup(key), HEADLINE)[1]
        lines.append(f"- {key} (today's rate {'-' if key.endswith('low') else '+'}1 mm/yr, Kiani Shahvandi 2025): "
                     f"T2 = {t2:,.0f} Myr (S1: {table[('S1', 'E2')][1]:,.0f}).")
    return lines + [""]


def hypotheses_section(table) -> list:
    keys = m.RECESSION_SCENARIOS
    lines = ["## Hypothesis checks with physical histories (preliminary; M6 does the formal ranking)", ""]
    for e in ("E2", "E2-"):
        t2s = {k: table[(k, e)][1] for k in keys}
        lo, hi = min(t2s, key=t2s.get), max(t2s, key=t2s.get)
        lines.append(f"- **Recession swing ({e}):** T2 from {t2s[lo]:,.0f} Myr ({lo}) to {t2s[hi]:,.0f} Myr ({hi}): "
                     f"{t2s[hi] - t2s[lo]:,.0f} Myr; half is {(t2s[hi] - t2s[lo]) / 2:,.0f} Myr.")
    sw = {k: table[(k, "E2")][1] - table[(k, "E2-")][1] for k in keys}
    t2c = {k: table[(k, "E2")][1] for k in keys}
    thr = (max(t2c.values()) - min(t2c.values())) / 2
    lines.append(f"- **Eccentricity-trend swing (D8 range, E2- to E2):** {min(sw.values()):+,.0f} to {max(sw.values()):+,.0f} "
                 f"Myr across the scenarios ({sw['S4']:+,.0f} with S4). Largest magnitude {max(abs(v) for v in sw.values()):,.0f} "
                 f"Myr against a threshold of {thr:,.0f} Myr: H1 {'survives' if max(abs(v) for v in sw.values()) < thr else 'fails'}.")
    wide = {k: m.t1_t2(setup(k, "E2+"), HEADLINE)[1] - table[(k, "E0")][1] for k in ("S1", "S4", "S3")}
    lines.append(f"- **Sensitivity, widest range (E0 to E2+):** {', '.join(f'{k} {v:+,.0f}' for k, v in wide.items())} Myr; "
                 f"H1 {'survives even then' if max(abs(v) for v in wide.values()) < thr else 'fails with this range, as it did in M4'}.")
    lim = m.t1_t2(m.Setup("limit", recession_cm_yr=0.0), HEADLINE)[1]
    lines.append(f"- **H2:** the latest T2 in any scenario is {max(t2c.values()):,.0f} Myr, below the no-recession limit "
                 f"of {lim:,.0f} Myr (Bahcall Sun, 1%).")
    lines.append(f"- **D7 (ocean loss):** T2 exceeds 1 Gyr in every scenario (earliest {min(t2c.values()):,.0f} Myr), so the "
                 "ocean-loss cutoff can matter (candidate H3).")
    return lines + [""]


def figure(path, table):
    fig, ax = plt.subplots(figsize=(10, 4.6), facecolor=SURFACE)
    style(ax)
    fit = m.fit_s4()
    # past: S4 band and central, S1 collapse, rock-record points
    ages = np.linspace(0, 3.5, 351)
    lo = [fit["a_back"](a, m.S4_F["S4-low"]) for a in ages]
    hi = [fit["a_back"](a, m.S4_F["S4-high"]) for a in ages]
    ax.fill_between(-ages, np.array(lo) / 1e3, np.array(hi) / 1e3, color=COL["S4"], alpha=0.25, linewidth=0)
    ax.plot(-ages, [fit["a_back"](a, m.S4_F["S4"]) / 1e3 for a in ages], color=COL["S4"], linewidth=2)
    ages1 = np.linspace(0, m.collapse_time_gyr(1.0), 200)
    ax.plot(-ages1, [fit["a_back"](a, 1.0) / 1e3 for a in ages1], color=COL["S1"], linewidth=2)
    for age, a, sig, src, role, f in fit["points"]:
        ax.errorbar(-age, a / 1e3, yerr=(sig or 0) / 1e3, fmt="o" if role == "primary" else "s", color=INK,
                    markersize=5 if role == "primary" else 4, markerfacecolor=SURFACE if role != "primary" else INK,
                    elinewidth=1, capsize=2, zorder=5)
    # future
    t = np.linspace(0, 2.6, 521)
    for k in m.RECESSION_SCENARIOS:
        grp = k.split("-")[0]
        if k in ("S4-low", "S4-high"):
            continue
        h = m.scenario_history(k)
        ax.plot(t, h.a(t) / 1e3, color=COL[grp], linewidth=1.2 if grp == "S2" else 2)
        t2 = table[(k, "E2")][1] / 1e3
        ax.plot(t2, float(h.a(t2)) / 1e3, "o", color=COL[grp], markersize=6, markeredgecolor=SURFACE,
                markeredgewidth=1.5, zorder=6)
    a4lo, a4hi = m.scenario_history("S4-low").a(t), m.scenario_history("S4-high").a(t)
    ax.fill_between(t, a4lo / 1e3, a4hi / 1e3, color=COL["S4"], alpha=0.25, linewidth=0)
    ax.axvline(0, color=MUTED, linewidth=1)
    labels = [(2.62, float(m.scenario_history("S1").a(2.6)) / 1e3, "S1"),
              (2.62, float(m.scenario_history("S4").a(2.6)) / 1e3, "S2, S4"),
              (2.62, float(m.scenario_history("S3").a(2.6)) / 1e3, "S3")]
    for x, y, txt in labels:
        ax.text(x, y, txt, color=INK, fontsize=8, va="center")
    ax.text(-1.38, 256, "S1 run backwards reaches\nEarth 1.54 Gyr ago", color=INK2, fontsize=8, ha="left", va="center")
    ax.text(-0.05, 452, "past  |  future", color=INK2, fontsize=8, ha="right")
    ax.set_xlim(-3.5, 2.95); ax.set_ylim(240, 460)
    ax.set_xlabel("Time from now (billion years; negative = past)", color=INK2, fontsize=9)
    ax.set_ylabel("Earth-Moon distance (thousand km)", color=INK2, fontsize=9)
    ax.set_title("Recession histories with the rock record (points, 1 sigma); dots mark T2 (E2, 99% / 1%)",
                 color=INK, fontsize=10, loc="left")
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=COL[g], linewidth=2) for g in ("S1", "S2", "S3", "S4")]
    handles += [Line2D([], [], color=INK, marker="o", linestyle="none", markersize=5),
                Line2D([], [], color=INK, marker="s", linestyle="none", markersize=4, markerfacecolor=SURFACE)]
    ax.legend(handles, ["S1 today's dissipation", "S2 supercontinents (Davies 2020)", "S3 Tyler (2021)",
                        "S4 rock-record mean (band 0.43-0.68)", "rock record", "supporting point"],
              frameon=False, fontsize=8, loc="upper left", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    table = {(k, e): m.t1_t2(setup(k, e), HEADLINE) for k in m.RECESSION_SCENARIOS for e in ECC}
    fit = m.fit_s4()
    lines = ["# Results: model M5 (physical recession histories)", "",
             f"Generated by `run_m5.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             "Recession: da/dt = 3.83 cm/yr x f(t) x (a/a0)^(-11/2). T1 and T2 use the 99% / 1% definition (D3), "
             "Laskar's eccentricity statistics (M3), Bahcall's Sun, the solar stretching and the eccentricity "
             "scenarios of M4 (D8 range E2- to E2; E0 for reference).", ""]
    lines += inputs_section() + rock_section(fit) + future_section() + results_section(table) + hypotheses_section(table)
    lines += ["Figure: `results/m5_recession_histories.png`.", ""]
    figure(RESULTS / "m5_recession_histories.png", table)
    (RESULTS / "m5_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
