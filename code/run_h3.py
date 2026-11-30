"""Hypothesis H3: losing the oceans delays the 1% totality threshold only if it happens early.
Writes results/h3_results.md and results/h3_ocean_loss.png.

Run:  python3 run_h3.py      (numpy, scipy, matplotlib; about a minute)
Outputs are regenerated on every run; do not edit them by hand.

After the oceans are lost, tidal friction falls to the solid Earth's share (F_SOLID_EARTH = 5% of today's;
Williams & Boggs 2016) and the Moon's recession almost stops. The test (research-plan.md, H3, set before these runs):
refuted if, in the central scenario (S4 at f = 0.60, E2), the latest ocean-loss time that still delays T2 by at least
50 Myr falls outside 1.25-1.75 Gyr; or if ocean loss within 1.1-2.2 Gyr moves T1 by 50 Myr or more; or if any case
pushes T2 past the H2 limit.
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
DELAY_MYR = 50.0                     # a delay of at least this much counts (H3 test)
T_STAR_RANGE = (1.25, 1.75)          # "about 1.5 Gyr", the recorded prediction (R8)
T_GRID = np.round(np.arange(0.6, 2.41, 0.05), 2)
TABLE_TIMES = (1.1, 1.3, 1.5, 1.7, 2.0, 2.2)
COL = {"S1": SERIES[0], "S2": SERIES[1], "S3": SERIES[2], "S4": SERIES[3]}


def setup(key, t_ocean=None, ecc="E2"):
    s = m.with_history(m.with_orbit_shape(m.Setup(key), ecc), key)
    if t_ocean is not None:
        s = m.replace(s, history=m.with_ocean_loss(s.history, t_ocean))
    return s


def delays(key):
    """T1, T2 without ocean loss, and arrays of (delta T1, delta T2) over T_GRID."""
    t1_0, t2_0 = m.t1_t2(setup(key), HEADLINE)
    d = np.array([[a - t1_0, b - t2_0] for a, b in (m.t1_t2(setup(key, tc), HEADLINE) for tc in T_GRID)])
    return t1_0, t2_0, d


def latest_time_with_delay(dt2, threshold=DELAY_MYR):
    """Latest ocean-loss time on T_GRID (interpolated) at which the T2 delay is still at least the threshold."""
    ok = np.nonzero(dt2 >= threshold)[0]
    if ok.size == 0:
        return float("nan")
    i = ok[-1]
    if i == len(T_GRID) - 1:
        return float(T_GRID[-1])
    return float(np.interp(threshold, [dt2[i + 1], dt2[i]], [T_GRID[i + 1], T_GRID[i]]))


def monte_carlo():
    rng = np.random.default_rng(run_m6.SEED)
    xs = run_m6.draw(run_m6.N_SAMPLES, rng)
    t_oc = rng.uniform(*m.OCEAN_LOSS_WINDOW_GYR, len(xs))
    base = np.array([run_m6.evaluate(x) for x in xs])
    lost = []
    for x, tc in zip(xs, t_oc):
        s = run_m6.setup_for(x)
        rate = m.RECESSION_CM_YR if x["group"] == "S3" else x["rate"]
        lost.append(m.t1_t2(m.replace(s, history=m.with_ocean_loss(s.history, tc, rate_cm_yr=rate)), HEADLINE))
    w = run_m6.sample_weights(xs, run_m6.WEIGHTS[run_m6.DEFAULT])
    return base, np.array(lost), t_oc, w


def figure(path, curves, base, lost, w):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2), facecolor=SURFACE)
    for ax in (ax1, ax2):
        style(ax)
    x0, x1 = 0.9, 2.4
    in_x = (T_GRID >= x0) & (T_GRID <= x1)
    ymax = 1.15 * max(float(d[in_x, 1].max()) for _, _, d in curves.values())
    ax1.axvspan(*m.OCEAN_LOSS_WINDOW_GYR, color=GRID, alpha=0.6, linewidth=0)
    ax1.text(np.mean(m.OCEAN_LOSS_WINDOW_GYR), ymax * 0.94, "expected ocean loss", color=INK2, fontsize=8, ha="center")
    ax1.axhline(DELAY_MYR, color=MUTED, linewidth=1, linestyle=(0, (3, 3)))
    ax1.text(x1 - 0.02, DELAY_MYR + ymax * 0.02, f"{DELAY_MYR:.0f} Myr", color=INK2, fontsize=8, ha="right")
    for key, (t1_0, t2_0, d) in curves.items():
        grp = key.split("-")[0]
        ax1.plot(T_GRID, d[:, 1], color=COL[grp], linewidth=1.2 if grp == "S2" else 2)
    for key, txt, level in (("S1", "S1", 100.0), ("S2-novopangea", "S2 (four)", 260.0), ("S4", "S4 (three)", 30.0),
                            ("S3", "S3", 30.0)):
        d = curves[key][2][:, 1]
        xc = float(np.interp(level, d[::-1], T_GRID[::-1]))          # where the delay falls through this level
        ax1.text(xc + 0.025, level + ymax * 0.015, txt, color=INK, fontsize=8)
    ax1.set_xlim(x0, x1); ax1.set_ylim(-5, ymax)
    ax1.set_xlabel("When the oceans are lost (billion years from now)", color=INK2, fontsize=9)
    ax1.set_ylabel("Delay to T2 (Myr)", color=INK2, fontsize=9)
    ax1.set_title("Delay to the 1% threshold (E2)", color=INK, fontsize=10, loc="left")
    for vals, col, lab, ls in ((base[:, 1], MUTED, "oceans kept (M6 headline)", (0, (4, 3))),
                               (lost[:, 1], SERIES[0], "oceans lost at 1.1-2.2 Gyr (uniform)", "-")):
        order = np.argsort(vals)
        ax2.plot(vals[order], np.cumsum(w[order]) * 100, color=col, linewidth=2, linestyle=ls, label=lab)
    ax2.set_xlim(1300, 2500); ax2.set_ylim(0, 101)
    ax2.set_xlabel("T2: total eclipse possible 1% of the time (Myr)", color=INK2, fontsize=9)
    ax2.set_ylabel("Cumulative share of samples (%)", color=INK2, fontsize=9)
    ax2.set_title("1% threshold with and without ocean loss", color=INK, fontsize=10, loc="left")
    ax2.legend(frameon=False, fontsize=8, loc="upper left", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, dpi=200, facecolor=SURFACE)
    plt.close(fig)


def main():
    RESULTS.mkdir(exist_ok=True)
    curves = {k: delays(k) for k in m.RECESSION_SCENARIOS}
    lim = m.t1_t2(m.Setup("limit", recession_cm_yr=0.0), HEADLINE)[1]
    lines = ["# Results: hypothesis H3 (ocean loss)", "",
             f"Generated by `run_h3.py` on {date.today().isoformat()}. Do not edit by hand.", "",
             f"After the oceans are lost, tidal friction is {m.F_SOLID_EARTH:.0%} of today's (solid Earth only; Williams & "
             f"Boggs 2016). Expected ocean loss: {m.OCEAN_LOSS_WINDOW_GYR[0]}-{m.OCEAN_LOSS_WINDOW_GYR[1]} Gyr from now "
             "(Leconte et al. 2013; Wolf & Toon 2015). T1 and T2 at 99% / 1%, eccentricity trend E2, solar stretching on.", "",
             "## Delay to T2 by ocean-loss time (Myr)", "",
             "| Scenario | T2, oceans kept | " + " | ".join(f"lost at {t} Gyr" for t in TABLE_TIMES)
             + f" | Latest loss time giving a {DELAY_MYR:.0f} Myr delay |", "|---|---|" + "---|" * (len(TABLE_TIMES) + 1)]
    t1_moves, t2_max = 0.0, 0.0
    for key, (t1_0, t2_0, d) in curves.items():
        cells = [f"{d[int(np.argmin(np.abs(T_GRID - t))), 1]:+,.0f}" for t in TABLE_TIMES]
        t_star = latest_time_with_delay(d[:, 1])
        in_window = (T_GRID >= m.OCEAN_LOSS_WINDOW_GYR[0]) & (T_GRID <= m.OCEAN_LOSS_WINDOW_GYR[1])
        t1_moves = max(t1_moves, float(np.max(np.abs(d[in_window, 0]))))
        t2_max = max(t2_max, t2_0 + float(d[:, 1].max()))
        lines.append(f"| {key} | {t2_0:,.0f} | " + " | ".join(cells) + f" | {t_star:.2f} Gyr |")
    t_star_c = latest_time_with_delay(curves["S4"][2][:, 1])
    t_stars = {k: latest_time_with_delay(v[2][:, 1]) for k, v in curves.items()}
    lead = {k: curves[k][1] - 1e3 * t_stars[k] for k in curves}           # Myr between the cut-off and T2
    i11 = int(np.argmin(np.abs(T_GRID - m.OCEAN_LOSS_WINDOW_GYR[0])))
    max_delay = max(v[2][i11, 1] for v in curves.values())
    lines += ["", "The delay shrinks to zero as the ocean-loss time approaches each scenario's own T2: once the oceans "
              f"are gone, only the Sun's growth keeps eroding the margin. The largest delay, {max_delay:,.0f} Myr, needs the "
              f"oceans gone by {m.OCEAN_LOSS_WINDOW_GYR[0]} Gyr. In S3 the delay is smaller for early loss, because Tyler's "
              "recession is already slow, but lasts longer, because its T2 is later.", ""]

    base, lost, t_oc, w = monte_carlo()
    q = [0.05, 0.16, 0.5, 0.84, 0.95]
    lines += ["## Monte Carlo with ocean loss (sensitivity case, outside the headline)", "",
              f"The M6 samples (D2 weights), each with an ocean-loss time drawn uniformly from "
              f"{m.OCEAN_LOSS_WINDOW_GYR[0]}-{m.OCEAN_LOSS_WINDOW_GYR[1]} Gyr.", "",
              "| Quantity | 5% | 16% | median | 84% | 95% |", "|---|---|---|---|---|---|"]
    for name, v in (("T1, oceans kept", base[:, 0]), ("T1, oceans lost", lost[:, 0]),
                    ("T2, oceans kept", base[:, 1]), ("T2, oceans lost", lost[:, 1]),
                    ("Delay to T2", lost[:, 1] - base[:, 1])):
        lines.append(f"| {name} | " + " | ".join(f"{x:,.0f}" for x in run_m6.wquantile(v, w, q)) + " |")
    before = w[t_oc * 1e3 < base[:, 1]].sum()
    lines += ["", f"The oceans are lost before T2 in {before:.0%} of the weighted samples. The latest T2 with ocean loss is "
              f"{lost[:, 1].max():,.0f} Myr.", ""]

    ok1 = T_STAR_RANGE[0] <= t_star_c <= T_STAR_RANGE[1]
    ok2 = t1_moves < DELAY_MYR
    ok3 = max(t2_max, lost[:, 1].max()) < lim
    lines += ["## Verdict", "",
              f"- Central scenario: the latest ocean-loss time that still delays T2 by {DELAY_MYR:.0f} Myr is {t_star_c:.2f} Gyr "
              f"({'inside' if ok1 else 'outside'} {T_STAR_RANGE[0]}-{T_STAR_RANGE[1]} Gyr).",
              f"- T1 moves by at most {t1_moves:.0f} Myr for ocean loss within the window ({'below' if ok2 else 'not below'} "
              f"{DELAY_MYR:.0f} Myr): every T1 comes before 1.1 Gyr.",
              f"- The latest T2 in any case is {max(t2_max, lost[:, 1].max()):,.0f} Myr, "
              f"{'below' if ok3 else 'above'} the H2 limit of {lim:,.0f} Myr.",
              "", f"H3 {'**survives**' if (ok1 and ok2 and ok3) else '**is refuted**'}. Across scenarios the cut-off time tracks "
              f"each scenario's own T2 (from {min(t_stars.values()):.2f} Gyr in {min(t_stars, key=t_stars.get)} to "
              f"{max(t_stars.values()):.2f} Gyr in {max(t_stars, key=t_stars.get)}), so the general statement is that "
              f"ocean loss matters only if it comes at least {min(lead.values()):,.0f}-{max(lead.values()):,.0f} Myr before "
              "that scenario's T2.", "",
              "Figure: `results/h3_ocean_loss.png`.", ""]
    figure(RESULTS / "h3_ocean_loss.png", curves, base, lost, w)
    (RESULTS / "h3_results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
