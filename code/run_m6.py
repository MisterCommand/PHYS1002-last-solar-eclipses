"""Run model M6 (combine and rank): a Monte Carlo over the uncertain inputs, a tornado-chart sensitivity
ranking, and the tests of hypotheses H1 and H2. Writes results/m6_results.md and two figures.

Run:  python3 run_m6.py      (numpy, scipy, matplotlib; about a minute)
Outputs are regenerated on every run; do not edit them by hand.

Sampling. Each sample draws: a recession group (S1-S4, drawn evenly and then re-weighted, so any choice of
weights for decision D2 reuses the same samples); within S2, one of the four supercontinents; the dissipation
level after the digitised curves end (S2) or throughout (S4), uniform over the rock-record spread 0.43-0.68;
today's recession rate, uniform over 38.30 +/- 1 mm/yr (the possible climate part; not used by S3, which is
Tyler's absolute trajectory); the solar track; and the Earth-tide eccentricity pumping K, uniform over the D8
range with today's lunar damping. Earth's eccentricity enters through the 99% / 1% definition (D3).
"""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import eclipse_model as m
from run_m3 import INK, INK2, MUTED, GRID, AXIS, SURFACE, SERIES, style

RESULTS = Path(__file__).resolve().parent.parent / "results"
HEADLINE = "99% / 1%"
N_SAMPLES, SEED = 4000, 20261126
GROUPS = ("S1", "S2", "S3", "S4")
# Decision D2 (26 Nov 2026): S2, S3 and S4 equal, S1 reported as a bound only. S1-S4 equal is a sensitivity case.
WEIGHTS = {"D2: S2, S3, S4 equal; S1 as a bound only": {"S1": 0.0, "S2": 1 / 3, "S3": 1 / 3, "S4": 1 / 3},
           "Sensitivity: S1-S4 equal": {"S1": 0.25, "S2": 0.25, "S3": 0.25, "S4": 0.25}}
DEFAULT = next(iter(WEIGHTS))
F_RANGE = (m.S4_F["S4-low"], m.S4_F["S4-high"])
RATE_RANGE = (m.RECESSION_CM_YR - 0.1, m.RECESSION_CM_YR + 0.1)
K_RANGE = m.K_EARTH_PLAUSIBLE
SOLAR = {"Bahcall et al. (2001)": m.sun_bahcall2001, "MIST, same age": m.sun_mist("age"),
         "MIST, same radius": m.sun_mist("radius"), "MIST, same luminosity": m.sun_mist("luminosity")}
SOLAR_WEIGHTS = {"Bahcall et al. (2001)": 0.5, "MIST, same age": 1 / 6, "MIST, same radius": 1 / 6,
                 "MIST, same luminosity": 1 / 6}            # modelling choice: the two solar models equally
CENTRAL = dict(group="S4", sc=None, f=m.S4_F["S4"], rate=m.RECESSION_CM_YR, solar="Bahcall et al. (2001)",
               k=0.5 * (K_RANGE[0] + K_RANGE[1]))


def history_for(x: dict) -> m.RecessionHistory:
    g = x["group"]
    if g == "S1":
        return m.history_from_dissipation("S1", lambda t: 1.0, rate_cm_yr=x["rate"])
    if g == "S2":
        return m.history_from_dissipation(f"S2-{x['sc']}", m.f_davies(x["sc"], x["f"]), rate_cm_yr=x["rate"])
    if g == "S3":
        return m.scenario_history("S3")
    return m.history_from_dissipation("S4", lambda t, f=x["f"]: f, rate_cm_yr=x["rate"])


def setup_for(x: dict, trend: dict = None) -> m.Setup:
    trend = trend or dict(moon_e_trend="tidal", k_earth=x["k"])
    return m.Setup("mc", solar_stretch=m.M4_GAMMA, sun_growth=SOLAR[x["solar"]], history=history_for(x), **trend)


def evaluate(x: dict, definition: str = HEADLINE, trend: dict = None) -> tuple:
    return m.t1_t2(setup_for(x, trend), definition)


def draw(n: int, rng: np.random.Generator) -> list:
    out = []
    for i in range(n):
        g = GROUPS[i % 4]                                            # stratified: each group a quarter
        out.append(dict(group=g, sc=rng.choice(m.DAVIES_SCENARIOS) if g == "S2" else None,
                        f=rng.uniform(*F_RANGE), rate=rng.uniform(*RATE_RANGE),
                        solar=list(SOLAR)[rng.integers(4)], k=rng.uniform(*K_RANGE)))
    return out


def sample_weights(xs: list, group_w: dict) -> np.ndarray:
    w = np.array([group_w[x["group"]] / 0.25 * SOLAR_WEIGHTS[x["solar"]] / 0.25 for x in xs])
    return w / w.sum()


def wquantile(v: np.ndarray, w: np.ndarray, q) -> np.ndarray:
    order = np.argsort(v)
    cw = np.cumsum(w[order]) - 0.5 * w[order]
    return np.interp(q, cw / w.sum(), v[order])


def tornado(index: int) -> tuple:
    """(central value, [(input, low, high, kind)]) for T1 (index 0) or T2 (index 1)."""
    base = evaluate(CENTRAL)[index]
    rec = [dict(CENTRAL, group="S2", sc=sc) for sc in m.DAVIES_SCENARIOS]
    rec += [dict(CENTRAL, group="S3"), dict(CENTRAL, f=F_RANGE[0]), dict(CENTRAL, f=F_RANGE[1])]
    rec_vals = [evaluate(x)[index] for x in rec]
    s1 = evaluate(dict(CENTRAL, group="S1"))[index]
    bars = [("Recession history (S2-S4)", min(rec_vals), max(rec_vals), "input"),
            ("Solar model (Bahcall, MIST x3)", *minmax(evaluate(dict(CENTRAL, solar=k))[index] for k in SOLAR), "input"),
            ("Eccentricity pumping K (2.38-3.79)", *minmax(evaluate(dict(CENTRAL, k=k))[index] for k in K_RANGE), "input"),
            ("Today's rate +/- 1 mm/yr", *minmax(evaluate(dict(CENTRAL, rate=r))[index] for r in RATE_RANGE), "input"),
            ("Orbit-run fit, delta 0.35-0.55", *minmax(with_delta(d, index) for d in (0.35, 0.55)), "input"),
            ("Recession incl. S1 (upper bound)", min(rec_vals + [s1]), max(rec_vals + [s1]), "bound"),
            ("Eccentricity trend, widest (E0 to E2+)",
             *minmax(evaluate(CENTRAL, trend=tr)[index] for tr in (dict(moon_e_trend="none"),
                                                                   dict(moon_e_trend="tidal", lunar_tide_factor=0.0))),
             "outside range"),
            ("Definition of T1/T2 (95/5 to 99.9/0.1)",
             *minmax(evaluate(CENTRAL, definition=d)[index] for d in ("95% / 5%", "99.9% / 0.1%")), "definition")]
    return base, bars


def minmax(vals):
    vals = list(vals)
    return min(vals), max(vals)


def with_delta(delta: float, index: int) -> float:
    saved, m.M4_DELTA = m.M4_DELTA, delta
    try:
        return evaluate(CENTRAL)[index]
    finally:
        m.M4_DELTA = saved


def h2_limits() -> list:
    rows = []
    for name, track in SOLAR.items():
        s = m.Setup("limit", recession_cm_yr=0.0, sun_growth=track)
        rows.append((name, m.t1_t2(s, HEADLINE)[1], m.t1_t2(s, "99.9% / 0.1%")[1],
                     m.end_time_myr(m.replace(s, earth_e=m.E_EARTH_MAX))))
    return rows


def figure_distributions(path, t1, t2, w, limit):
    fig, ax = plt.subplots(figsize=(9, 3.9), facecolor=SURFACE)
    style(ax)
    bins = np.arange(300, 2601, 50)
    for vals, col, name in ((t1, SERIES[0], "T1: total eclipse no longer possible 99% of the time"),
                            (t2, SERIES[1], "T2: possible only 1% of the time")):
        h, edges = np.histogram(vals, bins=bins, weights=w)
        ax.bar(edges[:-1], h / h.sum() * 100, width=46, align="edge", color=col, alpha=0.85, label=name)
        ax.axvline(wquantile(vals, w, 0.5), color=col, linewidth=1.5, linestyle=(0, (4, 2)))
    ymax = ax.get_ylim()[1] * 1.12
    ax.set_ylim(0, ymax)
    for vals, col in ((t1, SERIES[0]), (t2, SERIES[1])):
        med = wquantile(vals, w, 0.5)
        ax.text(med + 12, ymax * 0.96, f"median {med:,.0f}", color=INK, fontsize=8, va="top")
    ax.axvline(limit, color=MUTED, linewidth=1)
    ax.text(limit - 12, ymax * 0.6, f"H2 limit\n(Bahcall Sun)\n{limit:,.0f}", color=INK2, fontsize=8, ha="right")
    ax.set_xlim(300, 3100)
    ax.set_xlabel("Million years from now", color=INK2, fontsize=9)
    ax.set_ylabel("Share of the weighted samples (%)", color=INK2, fontsize=9)
    ax.set_title("When total eclipses end: Monte Carlo over recession, Sun and eccentricity trend",
                 color=INK, fontsize=10, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper right", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def figure_tornado(path, results):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), facecolor=SURFACE, sharey=True)
    colours = {"input": SERIES[0], "bound": GRID, "outside range": GRID, "definition": GRID}
    for ax, (label, (base, bars)) in zip(axes, results.items()):
        style(ax)
        ax.grid(True, axis="x", color=GRID, linewidth=0.6); ax.grid(False, axis="y")
        for i, (name, lo, hi, kind) in enumerate(bars):
            y = len(bars) - 1 - i
            ax.barh(y, hi - lo, left=lo - base, height=0.62, color=colours[kind],
                    hatch=None if kind == "input" else "///", edgecolor=AXIS if kind != "input" else colours[kind],
                    linewidth=0.6)
            ax.text(hi - base + 15, y, f"{hi - lo:,.0f}", color=INK, fontsize=8, va="center")
        ax.axvline(0, color=INK2, linewidth=1)
        ax.set_title(f"{label}: central {base:,.0f} Myr", color=INK, fontsize=10, loc="left")
        ax.set_xlabel("Change from the central case (Myr)", color=INK2, fontsize=9)
        ax.set_yticks(range(len(bars)))
        ax.set_yticklabels([b[0] for b in bars][::-1], fontsize=8, color=INK2)
        lim = max(max(abs(lo - base), abs(hi - base)) for _, lo, hi, _ in bars) * 1.25
        ax.set_xlim(-lim, lim)
    fig.suptitle("Sensitivity ranking (tornado): each input swung across its range, others central. "
                 "Hatched bars (bounds, out-of-range cases, definitions) are not uncertainties",
                 color=INK, fontsize=9, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    rng = np.random.default_rng(SEED)
    xs = draw(N_SAMPLES, rng)
    tt = np.array([evaluate(x) for x in xs])
    t1, t2 = tt[:, 0], tt[:, 1]
    qs = [0.05, 0.16, 0.5, 0.84, 0.95]

    lines = ["# Results: model M6 (Monte Carlo, sensitivity ranking, H1 and H2)", "",
             f"Generated by `run_m6.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             f"{N_SAMPLES:,} samples (seed {SEED}). T1 and T2 use the 99% / 1% definition (D3). Inputs: recession group "
             f"(re-weighted, D2); supercontinent (S2); dissipation level {F_RANGE[0]}-{F_RANGE[1]} (S2 after its curve, "
             f"S4); today's rate {RATE_RANGE[0]:.2f}-{RATE_RANGE[1]:.2f} cm/yr; solar track (Bahcall 1/2, each MIST "
             f"matching 1/6); Earth-tide eccentricity pumping K {K_RANGE[0]:.2f}-{K_RANGE[1]:.2f} with today's lunar "
             "damping (D8); solar stretching from M4.", "",
             "Weights (decision D2, 26 Nov): S2, S3 and S4 equal; S1 reported as an upper bound only. S1-S4 equal is shown "
             "as a sensitivity case.", "",
             "## Distributions", "",
             "| Weighting | Quantity | 5% | 16% | median | 84% | 95% |", "|---|---|---|---|---|---|---|"]
    for name, gw in WEIGHTS.items():
        w = sample_weights(xs, gw)
        for q, vals in (("T1", t1), ("T2", t2)):
            v = wquantile(vals, w, qs)
            lines.append(f"| {name} | {q} | " + " | ".join(f"{x:,.0f}" for x in v) + " |")
    w = sample_weights(xs, WEIGHTS[DEFAULT])
    lines += ["", "Probability (D2 weights) that totality has ended (T2) within:", ""]
    lines += [f"- {g:,} Myr: {w[t2 < g].sum():.0%}" for g in (1000, 1500, 2000, 2500)]
    lines += ["", "| Recession group | Samples | T1 median | T2 median | T2 5-95% |", "|---|---|---|---|---|"]
    for g in GROUPS:
        sel = np.array([x["group"] == g for x in xs])
        ws = sample_weights([x for x in xs if x["group"] == g], {k: 0.25 for k in GROUPS})
        lo, med, hi = wquantile(t2[sel], ws, [0.05, 0.5, 0.95])
        lines.append(f"| {g} | {sel.sum():,} | {wquantile(t1[sel], ws, 0.5):,.0f} | {med:,.0f} | {lo:,.0f}-{hi:,.0f} |")

    results = {"T1": tornado(0), "T2": tornado(1)}
    lines += ["", "## Sensitivity ranking (tornado)", "",
              f"Central case: S4 with f = {CENTRAL['f']}, today's rate, Bahcall's Sun, K = {CENTRAL['k']:.2f}. Each row swings one "
              "input across its range with the others central.", ""]
    verdicts = {}
    for label, (base, bars) in results.items():
        lines += [f"**{label}** (central {base:,.0f} Myr)", "", "| Input | Low | High | Swing | Kind |", "|---|---|---|---|---|"]
        for name, lo, hi, kind in bars:
            lines.append(f"| {name} | {lo:,.0f} | {hi:,.0f} | {hi - lo:,.0f} | {kind} |")
        rec = bars[0][2] - bars[0][1]
        others = [(n, hi - lo) for n, lo, hi, kind in bars[1:] if kind == "input"]
        top = max(others, key=lambda o: o[1])
        verdicts[label] = (rec, top)
        lines += ["", f"Recession swing {rec:,.0f} Myr; largest other input: {top[0]}, {top[1]:,.0f} Myr "
                  f"({top[1] / rec:.0%} of the recession swing; refutation threshold 50%).", ""]

    lim = h2_limits()
    lines += ["## Hypothesis H1", ""]
    ok = all(top[1] < 0.5 * rec for rec, top in verdicts.values())
    lines += [f"H1 {'**survives**' if ok else '**is refuted**'}: for both T1 and T2 the recession history gives the widest "
              "swing, and no other input within the D8 range reaches half of it. "
              + "; ".join(f"{k}: {top[0].split(' (')[0].lower()} is {top[1] / rec:.0%} of the recession swing" for k, (rec, top) in verdicts.items())
              + ". Outside D8, the widest eccentricity range (E0 to E2+) would reach "
              f"{(results['T2'][1][6][2] - results['T2'][1][6][1]) / verdicts['T2'][0]:.0%} of the T2 recession swing. "
              "The definition of T1 and T2 (D3) is a choice, not an uncertainty, and is shown for scale.", "",
              "## Hypothesis H2", "",
              "No-recession limit (no eccentricity trend, the generous case), T2 in Myr:", "",
              "| Solar track | 99% / 1% (headline) | 99.9% / 0.1% | Earth e = 0.058 |", "|---|---|---|---|"]
    lines += [f"| {n} | {a:,.0f} | {b:,.0f} | {c:,.0f} |" for n, a, b, c in lim]
    worst = max(r[1] for r in lim)
    lines += ["", f"H2 {'**survives**' if worst < 3500 else '**is refuted**'}: the limit is at most {worst:,.0f} Myr with any solar "
              f"track at the headline definition (below the 3.5 Gyr refutation threshold), and at most {max(r[2] for r in lim):,.0f} "
              f"Myr even at 0.1%. The latest T2 in the Monte Carlo is {t2.max():,.0f} Myr.", "",
              "Figures: `results/m6_distributions.png`, `results/m6_tornado.png`.", ""]

    figure_distributions(RESULTS / "m6_distributions.png", t1, t2, w, lim[0][1])
    figure_tornado(RESULTS / "m6_tornado.png", results)
    (RESULTS / "m6_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
