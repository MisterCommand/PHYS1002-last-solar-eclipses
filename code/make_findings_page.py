"""Write the model numbers into interactive-findings.html, the findings as an interactive web page.

The page is one self-contained HTML file: its charts read the numbers from a JSON block inside it
(<script type="application/json" id="page-data">). This script recomputes those numbers from the model
(eclipse_model.py, and run_m6.py for the Monte Carlo) and rewrites only that block.

Run after any change to the model:  python3 make_findings_page.py      (about ten seconds)
"""
import json
import re
import time
from pathlib import Path

import numpy as np

import eclipse_model as m
import run_m6

HERE = Path(__file__).resolve().parent.parent
PAGE = HERE / "interactive-findings.html"
BLOCK = re.compile(r'(<script type="application/json" id="page-data">)(.*?)(</script>)', re.S)

HEAD = "99% / 1%"
TREND_KEYS = ("E0", "E2-", "E2")
T = np.round(np.arange(0.0, 3.4001, 0.01), 3)          # Gyr, 10 Myr steps
ARCMIN = m.ARCSEC * 60


def setup(key, ecc="E2", t_ocean=None):
    s = m.with_history(m.with_orbit_shape(m.Setup(key), ecc), key)
    if t_ocean is not None:
        s = m.replace(s, history=m.with_ocean_loss(s.history, t_ocean))
    return s


def r(x, n):
    return None if x is None or not np.isfinite(x) else round(float(x), n)


def page_data(t0):
    out = {"t_gyr": T.tolist()}

    # The Sun's smallest diameter (Earth at aphelion, today's e); the same in every scenario (Bahcall Sun)
    out["sun_arcmin"] = [r(2 * x / ARCMIN, 3) for x in m.sun_angle(T, setup("S4"))]

    # Scenario curves: chance that totality is possible, the Moon's largest diameter, the Moon's distance
    scen = {}
    for key in m.RECESSION_SCENARIOS:
        h = m.scenario_history(key)
        tt = T[T <= h.t_gyr[-1] + 1e-9]
        d = {"a_km": [r(x, 0) for x in h.a(tt)], "trends": {}}
        for ecc in TREND_KEYS:
            s = setup(key, ecc)
            p = m.p_total_possible(tt, s)
            moon = 2 * m.moon_angle(tt, s) / ARCMIN
            t1, t2 = m.t1_t2(s, HEAD)
            d["trends"][ecc] = {"p": [r(x, 4) for x in p], "moon_arcmin": [r(x, 3) for x in moon],
                                "T1": r(t1, 0), "T2": r(t2, 0)}
        scen[key] = d
    out["scenarios"] = scen
    print(f"scenarios  {time.time() - t0:.0f}s", flush=True)

    # Model progression (one benchmark trajectory at the constant modern rate until M5)
    b0 = m.baseline(0.0, sun_growth=m.sun_fixed)
    b = m.baseline(0.0)
    steps = [("M0", "Static Sun, constant 38.3 mm/yr", m.t1_t2(b0, "extremes")),
             ("M2", "Add the Sun's growth", m.t1_t2(b, "extremes")),
             ("M3", "Earth's chaotic orbit as statistics (99% / 1%)", m.t1_t2(b, HEAD)),
             ("M4a", "Sun stretches the Moon's orbit", m.t1_t2(m.with_orbit_shape(b, "E0"), HEAD)),
             ("M4b", "Tides change the Moon's eccentricity (E2)", m.t1_t2(m.with_orbit_shape(b, "E2"), HEAD)),
             ("M5", "Realistic, slower future tides (S4)", m.t1_t2(setup("S4"), HEAD))]
    out["steps"] = [{"key": k, "text": t, "T1": r(a, 0), "T2": r(c, 0)} for k, t, (a, c) in steps]

    # Monte Carlo samples: the same draw as run_m6.py; the page reweights them in the browser
    rng = np.random.default_rng(run_m6.SEED)
    xs = run_m6.draw(run_m6.N_SAMPLES, rng)
    tt = np.array([run_m6.evaluate(x) for x in xs])
    solar_names = list(run_m6.SOLAR)
    out["mc"] = {"t1": [r(x, 1) for x in tt[:, 0]], "t2": [r(x, 1) for x in tt[:, 1]],
                 "group": [run_m6.GROUPS.index(x["group"]) for x in xs],
                 "solar": [solar_names.index(x["solar"]) for x in xs],
                 "groups": list(run_m6.GROUPS), "solar_names": solar_names,
                 "solar_weights": [run_m6.SOLAR_WEIGHTS[n] for n in solar_names]}
    w = run_m6.sample_weights(xs, run_m6.WEIGHTS[run_m6.DEFAULT])
    qs = [0.05, 0.16, 0.5, 0.84, 0.95]
    out["mc"]["check"] = {"T1": [r(x, 0) for x in run_m6.wquantile(tt[:, 0], w, qs)],
                          "T2": [r(x, 0) for x in run_m6.wquantile(tt[:, 1], w, qs)]}
    print(f"monte carlo  T1 {out['mc']['check']['T1']}  T2 {out['mc']['check']['T2']}  {time.time() - t0:.0f}s",
          flush=True)

    # Sensitivity ranking
    out["tornado"] = {}
    for i, lab in enumerate(("T1", "T2")):
        base, bars = run_m6.tornado(i)
        out["tornado"][lab] = {"base": r(base, 0), "bars": [{"name": n, "lo": r(lo, 0), "hi": r(hi, 0), "kind": k}
                                                            for n, lo, hi, k in bars]}

    # H2: limits with no recession at all
    out["h2"] = [{"solar": n, "T2": r(a, 0), "T2_01": r(b_, 0), "e058": r(c, 0)} for n, a, b_, c in run_m6.h2_limits()]

    # H3: oceans lost at time t_ocean (E2 trend)
    oc = np.round(np.arange(1.0, 2.4001, 0.05), 2)
    ocean = {"t_ocean": oc.tolist(), "scen": {}}
    for key in m.RECESSION_SCENARIOS:
        base = m.t1_t2(setup(key), HEAD)
        vals = [m.t1_t2(setup(key, t_ocean=tc), HEAD) for tc in oc]
        ocean["scen"][key] = {"T1": r(base[0], 1), "T2": r(base[1], 1),
                              "T1_lost": [r(a, 1) for a, _ in vals], "T2_lost": [r(c, 1) for _, c in vals],
                              "dT1": [r(a - base[0], 0) for a, _ in vals],
                              "dT2": [r(c - base[1], 0) for _, c in vals]}
    out["ocean"] = ocean
    print(f"ocean loss  {time.time() - t0:.0f}s", flush=True)
    return out


def main():
    t0 = time.time()
    html = PAGE.read_text(encoding="utf-8")
    if len(BLOCK.findall(html)) != 1:
        raise SystemExit(f"{PAGE.name}: expected exactly one page-data block")
    data = json.dumps(page_data(t0), separators=(",", ":")).replace("</", "<\\/")
    PAGE.write_text(BLOCK.sub(lambda mt: mt.group(1) + data + mt.group(3), html), encoding="utf-8")
    print(f"wrote {PAGE.name} ({PAGE.stat().st_size / 1e3:.0f} kB)")


if __name__ == "__main__":
    main()
