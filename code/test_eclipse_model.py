"""Validation checks for models M0-M7 (research-plan.md, Section 4).

Run:  python3 -m pytest -q
"""
import numpy as np
import pytest

import eclipse_model as m
from run_m0_m2 import CONVENTION


# ---- M0: geometry ---------------------------------------------------------
def test_present_margins_match_scoping():
    mg = m.present_margins()
    assert mg["surface"] == pytest.approx(0.0818, abs=5e-4)
    assert mg["centre"] == pytest.approx(0.0625, abs=5e-4)


def test_sun_diameter_at_aphelion_matches_meeus_2003():
    assert m.sun_diameter_arcsec(1 + m.E_EARTH_NOW) == pytest.approx(1887.7, rel=1e-3)


def test_end_time_is_where_the_margin_reaches_zero():
    s = m.baseline(m.E_EARTH_NOW)
    t = m.end_time_myr(s) / 1e3
    assert abs(float(m.margin(t, s))) < 1e-9


# ---- M1: published estimates ----------------------------------------------
REPRODUCIBLE = list(m.PUBLISHED)


@pytest.mark.parametrize("p", REPRODUCIBLE, ids=lambda p: p.key)
def test_published_estimate_reproduced_within_4_percent(p):
    assert m.end_time_myr(p.setup) == pytest.approx(p.reported_myr, rel=0.04)


def test_holmes_needs_his_lunar_eccentricity_rise():
    v = m.holmes_variants()
    assert v["no eccentricity rise"] == pytest.approx(979, abs=1)                     # 16% short without it
    assert v["Keplerian response (beta = 1, delta = 0)"] == pytest.approx(1133, abs=1)
    assert v["orbit-run response (beta = 1.19, delta = 0.45)"] == pytest.approx(1173, abs=1)


@pytest.mark.parametrize("key", list(CONVENTION), ids=str)
def test_waterfall_ends_at_our_baseline(key):
    final = m.waterfall(m.published(key).setup)[-1][1]
    assert final == pytest.approx(m.end_time_myr(m.baseline(CONVENTION[key])), abs=0.5)


def test_fitted_curve_that_turns_around_still_gives_first_crossing():
    # Odenwald's quadratic lunar curve turns upward after 1.35 Gyr; the first crossing is at ~246 Myr.
    assert m.end_time_myr(m.published("odenwald").setup) == pytest.approx(245.5, abs=1.0)


# ---- physics checks behind H2 ---------------------------------------------
RATES = [0.0, 0.5, 1.0, 1.65, 2.3, 3.0, 3.83, 5.0]


@pytest.mark.parametrize("e", [0.0, m.E_EARTH_MAX])
def test_more_recession_always_ends_totality_sooner(e):
    ends = [m.end_time_myr(m.Setup("r", recession_cm_yr=r, earth_e=e)) for r in RATES]
    assert all(np.diff(ends) < 0), ends


def test_zero_recession_limit_is_under_three_gyr_with_bahcall_sun():
    assert m.end_time_myr(m.Setup("limit", recession_cm_yr=0.0, earth_e=m.E_EARTH_MAX)) < 3000


# ---- M2: the Sun --------------------------------------------------------------
def test_bahcall_table_spot_values():
    i = {round(a, 1): k for k, a in enumerate(m.BP01_AGE_GYR)}
    assert m.BP01_RADIUS[i[0.0]] == 0.869 and m.BP01_RADIUS[i[4.6]] == 1.001 and m.BP01_RADIUS[i[8.0]] == 1.166
    assert m.BP01_LUMINOSITY[i[0.0]] == 0.677 and m.BP01_LUMINOSITY[i[8.0]] == 1.363


def test_sun_is_normalised_to_today():
    assert float(m.sun_bahcall2001(0.0)) == pytest.approx(1.0, abs=1e-12)


def test_bahcall_track_refuses_ages_beyond_the_table():
    with pytest.raises(ValueError):
        m.sun_bahcall2001(3.5)


def test_stefan_boltzmann_conversion_reproduces_ss08_stated_radius():
    assert m.ss08_radius(*m.SS08_POINTS[10.0]) == pytest.approx(m.SS08_STATED_RADIUS_10GYR, rel=5e-3)


@pytest.mark.parametrize("match", ["age", "radius", "luminosity"])
def test_mist_track_is_normalised_to_today(match):
    assert float(m.sun_mist(match)(0.0)) == pytest.approx(1.0, abs=1e-12)


def test_mist_track_covers_the_ages_the_model_needs():
    ages = m.mist_table()["age_gyr"]
    assert ages[0] < m.mist_start_age("luminosity") and ages[-1] > m.SUN_AGE_GYR + 3.5


def test_mist_grid_track_is_offset_from_the_real_sun_as_documented():
    # Grid composition (Y = 0.2703, Z = 0.0143) differs from MIST's solar calibration (Y = 0.2612, Z = 0.0150).
    tab = m.mist_table()
    assert float(np.interp(m.SUN_AGE_GYR, tab["age_gyr"], tab["radius_rsun"])) == pytest.approx(1.025, abs=0.005)
    assert float(np.interp(m.SUN_AGE_GYR, tab["age_gyr"], tab["luminosity_lsun"])) == pytest.approx(1.106, abs=0.01)


def test_state_matched_mist_start_has_todays_radius():
    tab = m.mist_table()
    assert float(np.interp(m.mist_start_age("radius"), tab["age_gyr"], tab["radius_rsun"])) == pytest.approx(1.0, abs=1e-3)


def test_solar_models_agree_within_one_percent_at_age_7_13_gyr():
    r_bp = float(m.sun_bahcall2001(7.13 - m.SS08_AGE_NOW_GYR))
    assert m.ss08_radius(*m.SS08_POINTS[7.13]) == pytest.approx(r_bp, rel=0.01)


# ---- M3: Earth's eccentricity statistics ------------------------------------
def test_laskar_table6_earth_values():
    assert m.LASKAR08_M == (0.01951, 0.00013)
    assert m.LASKAR08_SIGMA2 == (3.181e-4, 3.323e-6)


@pytest.mark.parametrize("t", [0.5, 2.5, 5.0])
def test_eccentricity_distribution_is_normalised(t):
    from scipy.integrate import quad
    assert quad(lambda e: float(m.earth_e_pdf(e, t)), 0, 0.3)[0] == pytest.approx(1.0, abs=1e-6)


@pytest.mark.parametrize("t, peak", [(0.5, 27.0), (2.5, 26.5), (5.0, 26.0)])
def test_rice_fit_matches_laskar_figure_13(t, peak):
    e = np.linspace(0, 0.1, 10001)
    pdf = m.earth_e_pdf(e, t)
    assert 0.021 <= e[pdf.argmax()] <= 0.027           # peak position read from Fig. 13
    assert pdf.max() == pytest.approx(peak, abs=1.5)    # peak height read from Fig. 13 (approximate)


@pytest.mark.parametrize("e", [0.0, m.E_EARTH_NOW, m.E_EARTH_MAX])
def test_critical_eccentricity_agrees_with_m2_end_dates(e):
    t_end = m.end_time_myr(m.baseline(e)) / 1e3
    assert float(m.critical_eccentricity(t_end, m.baseline(0.0))) == pytest.approx(e, abs=1e-6)


def test_probability_of_totality_never_rises_with_time():
    t = np.linspace(0, m.BP01_T_MAX_GYR, 2001)
    assert np.all(np.diff(m.p_total_possible(t, m.baseline(0.0))) <= 1e-12)


@pytest.mark.parametrize("definition", ["extremes", *m.THRESHOLDS])
def test_t1_comes_before_t2(definition):
    t1, t2 = m.t1_t2(m.baseline(0.0), definition)
    assert 0 < t1 < t2


def test_extremes_definition_matches_m2():
    t1, t2 = m.t1_t2(m.baseline(0.0), "extremes")
    assert t1 == pytest.approx(m.end_time_myr(m.baseline(0.0)))
    assert t2 == pytest.approx(m.end_time_myr(m.baseline(m.E_EARTH_MAX)))


# ---- M4: the shape of the Moon's orbit ---------------------------------------
def test_m4_terms_off_reproduce_the_m2_closest_moon():
    s, t = m.Setup("x"), np.array([0.0, 0.5, 2.0])
    expected = m.Q_APHELION_KM + m.Q_APHELION_KM / m.A_MOON_KM * m.RECESSION_CM_YR * 1e4 * t
    assert np.allclose(m.closest_moon_km(t, s), expected, rtol=0, atol=1e-6)


def test_tidal_trend_reproduces_todays_measured_eccentricity_rate():
    # Williams & Boggs (2016), Table 11, solution D: total de/dt = 15.02e-12 /yr
    s = m.with_orbit_shape(m.Setup("x"), "E2")
    assert float(m.moon_e_rate_per_yr(0.0, s)) == pytest.approx(15.02e-12, rel=2e-3)


def test_held_trend_adds_todays_rate_every_year():
    s = m.with_orbit_shape(m.Setup("x"), "E1")
    assert float(m.moon_e(1.0, s)) == pytest.approx(m.E_MOON_NOW + 0.015, abs=1e-12)


@pytest.mark.parametrize("key, rate", [("E2", 3.83), ("E2", 1.65), ("E2-", 3.83), ("E2", 0.0)])
def test_closed_form_eccentricity_matches_numerical_integration(key, rate):
    from scipy.integrate import solve_ivp
    s = m.with_orbit_shape(m.Setup("x", recession_cm_yr=rate), key)
    kw = m.ECC_SCENARIOS[key][1]
    k = kw.get("k_earth") or m.K_EARTH_LLR
    adot = rate * 1e4                                                  # km per Gyr

    def rhs(t, y):
        a = m.A_MOON_KM + adot * t
        earth = k * y[0] / a * adot
        moon = kw.get("lunar_tide_factor", 1.0) * m.EDOT_MOON_PER_YR * 1e9 * (y[0] / m.E_MOON_NOW) * (a / m.A_MOON_KM) ** -6.5
        return [earth + moon]
    sol = solve_ivp(rhs, (0, 2.0), [m.E_MOON_NOW], rtol=1e-11, atol=1e-14, dense_output=True)
    t = np.array([0.5, 1.0, 2.0])
    assert np.allclose(m.moon_e(t, s), sol.sol(t)[0], rtol=1e-8)


def test_without_recession_earth_tides_pump_nothing_and_the_moon_damps():
    s = m.with_orbit_shape(m.Setup("x", recession_cm_yr=0.0), "E2")
    assert float(m.moon_e(1.0, s)) < m.E_MOON_NOW
    assert float(m.moon_e(1.0, m.with_orbit_shape(m.Setup("x", recession_cm_yr=0.0), "E2+"))) == pytest.approx(m.E_MOON_NOW)


def test_m4_constants_match_the_orbit_runs():
    fit = m.fit_m4_orbit_runs()
    assert fit["beta"] == pytest.approx(m.M4_BETA, abs=0.01)
    assert fit["gamma"] == pytest.approx(m.M4_GAMMA, abs=0.002)
    assert fit["delta"] == pytest.approx(m.M4_DELTA, abs=0.03)


def test_orbit_shape_formula_reproduces_every_orbit_run():
    # The misfit comes from sampling a finite number of perigees near aphelion: 3e-4 of q/a is about 110 km;
    # delta = 0.35-0.55 from the two runs that change distance and eccentricity together moves T2 by +/-4 Myr.
    fit = m.fit_m4_orbit_runs()
    assert fit["n_combined"] >= 2
    assert fit["max_residual"] < 3e-4, fit["checks"]


def test_todays_orbit_run_matches_the_real_moon():
    t = m.fit_m4_orbit_runs()["today"]
    assert t["mean_e"] == pytest.approx(m.E_MOON_NOW, abs=1e-3)
    assert t["q_min_near_aphelion_km"] == pytest.approx(m.Q_APHELION_KM, rel=2e-3)


@pytest.mark.parametrize("key", ["E0", "E2-", "E2", "E2+"])
def test_more_recession_still_ends_totality_sooner_with_orbit_shape(key):
    ends = [m.end_time_myr(m.with_orbit_shape(m.Setup("r", recession_cm_yr=r, earth_e=m.E_EARTH_MAX), key)) for r in RATES]
    assert all(np.diff(ends) < 0), ends


@pytest.mark.parametrize("key", ["E2-", "E2", "E2+"])
def test_no_eccentricity_scenario_extends_the_h2_limit(key):
    limit = m.t1_t2(m.Setup("x", recession_cm_yr=0.0), "99% / 1%")[1]
    assert m.t1_t2(m.with_orbit_shape(m.Setup("x", recession_cm_yr=0.0), key), "99% / 1%")[1] <= limit + 1.0


def test_orbit_shape_terms_refuse_the_direct_perigee_convention():
    with pytest.raises(ValueError):
        m.Setup("x", perigee_growth="direct", moon_e_trend="tidal")


def test_d8_range_matches_its_scenarios():
    lo, hi = (m.ECC_SCENARIOS[k][1] for k in m.D8_PLAUSIBLE)
    assert lo.get("k_earth", m.K_EARTH_LLR) == m.K_EARTH_PLAUSIBLE[0]
    assert hi.get("k_earth", m.K_EARTH_LLR) == m.K_EARTH_PLAUSIBLE[1]
    assert lo.get("lunar_tide_factor", 1.0) == hi.get("lunar_tide_factor", 1.0) == 1.0


# ---- M5: recession histories --------------------------------------------------
def _analytic_a(t, f, rate=m.RECESSION_CM_YR):
    return m.A_MOON_KM * (1 + 6.5 * rate * 1e4 * f * t / m.A_MOON_KM) ** (1 / 6.5)


@pytest.mark.parametrize("f, t_end", [(1.0, 2.0), (0.6, 3.0), (0.6, -2.0)])
def test_power_law_history_matches_the_analytic_solution(f, t_end):
    h = m.history_from_dissipation("x", lambda t: f, t_end_gyr=t_end)
    t = np.array([t_end / 2, t_end])
    assert np.allclose(h.a(np.sort(t)), _analytic_a(np.sort(t), f), rtol=1e-7)


def test_today_dissipation_run_backwards_collapses_1_54_gyr_ago():
    assert m.collapse_time_gyr(1.0) == pytest.approx(1.544, abs=0.001)
    h = m.history_from_dissipation("back", lambda t: 1.0, t_end_gyr=-3.0)
    assert -1.544 < h.t_gyr[0] < -1.45                       # stops when the Moon is within 30% of today's distance


def test_constant_dissipation_through_the_two_original_rock_record_points():
    assert m.f_constant_through(2.46, 321_800.0) == pytest.approx(0.430, abs=0.002)
    assert m.f_constant_through(1.40, 340_900.0) == pytest.approx(0.598, abs=0.002)


def test_s4_levels_are_the_spread_of_the_rock_record():
    fit = m.fit_s4()
    assert m.S4_F["S4-low"] == pytest.approx(fit["f_min"], abs=0.006)
    assert m.S4_F["S4"] == pytest.approx(fit["f_median"], abs=0.006)
    assert m.S4_F["S4-high"] == pytest.approx(fit["f_max"], abs=0.006)


def test_a_single_constant_dissipation_does_not_fit_the_rock_record():
    fit = m.fit_s4()
    assert fit["n_wls"] == 5 and fit["chi2"] == pytest.approx(237.0, abs=0.1)   # 1-sigma errors, 4 degrees of freedom
    assert fit["f_wls"] == pytest.approx(0.528, abs=0.001)


def test_digitised_davies_curves_reproduce_the_stated_means():
    tab = m.davies_table()
    assert tab["aurica"][1].mean() == pytest.approx(0.64, abs=0.02)
    assert tab["amasia"][1].mean() == pytest.approx(0.70, abs=0.04)


@pytest.mark.parametrize("scenario, t, stated", [("pangea_ultima", 0.08, 1.20), ("pangea_ultima", 0.16, 2.15),
                                                ("pangea_ultima", 0.25, 0.25), ("novopangea", 0.10, 0.15),
                                                ("aurica", 0.08, 1.40), ("aurica", 0.25, 0.15), ("amasia", 0.12, 0.40),
                                                ("amasia", 0.16, 0.85)])
def test_digitised_davies_curves_match_the_values_in_their_text(scenario, t, stated):
    assert float(np.interp(t, *m.davies_table()[scenario])) == pytest.approx(stated, abs=0.06)


def test_tyler_history_starts_today_and_recedes_slowly():
    h = m.scenario_history("S3")
    assert float(h.a(0.0)) == pytest.approx(m.A_MOON_KM)
    assert np.all(np.diff(h.a_km) >= 0)
    assert 0.6 < h.mean_rate_cm_yr(0.0, 1.0) < 1.0
    with pytest.raises(ValueError):
        h.a(4.6)


def test_linear_history_reproduces_the_constant_rate_model():
    t = np.linspace(0, 3.5, 3501)
    lin = m.RecessionHistory("linear", t, m.A_MOON_KM + m.RECESSION_CM_YR * 1e4 * t)
    s_const = m.with_orbit_shape(m.Setup("c"), "E2")
    s_hist = m.replace(s_const, history=lin)
    tt = np.array([0.3, 1.0, 2.5])
    assert np.allclose(m.moon_e(tt, s_hist), m.moon_e(tt, s_const), rtol=1e-6)
    assert m.t1_t2(s_hist, "99% / 1%")[1] == pytest.approx(m.t1_t2(s_const, "99% / 1%")[1], abs=0.5)


def test_held_trend_refuses_a_recession_history():
    with pytest.raises(ValueError):
        m.moon_e(1.0, m.with_history(m.with_orbit_shape(m.Setup("x"), "E1"), "S4"))


def test_every_recession_history_ends_totality_before_the_h2_limit():
    limit = m.t1_t2(m.Setup("limit", recession_cm_yr=0.0), "99% / 1%")[1]
    for key in m.RECESSION_SCENARIOS:
        for e in m.D8_PLAUSIBLE:
            assert m.t1_t2(m.with_history(m.with_orbit_shape(m.Setup("x"), e), key), "99% / 1%")[1] < limit


def test_fastest_history_ends_totality_first_and_slowest_last():
    t2 = {k: m.t1_t2(m.with_history(m.with_orbit_shape(m.Setup("x"), "E2"), k), "99% / 1%")[1] for k in m.RECESSION_SCENARIOS}
    assert min(t2, key=t2.get) == "S1" and max(t2, key=t2.get) == "S3"


# ---- M6: Monte Carlo and sensitivity ranking --------------------------------
import run_m6


def test_weighted_quantile_of_equal_weights_is_the_ordinary_median():
    v = np.array([3.0, 1.0, 2.0, 5.0, 4.0])
    assert run_m6.wquantile(v, np.ones(5) / 5, 0.5) == pytest.approx(3.0)


def test_d2_weights_drop_s1_and_sum_to_one():
    xs = run_m6.draw(40, np.random.default_rng(1))
    w = run_m6.sample_weights(xs, run_m6.WEIGHTS[run_m6.DEFAULT])
    assert w.sum() == pytest.approx(1.0)
    assert all(wi == 0 for wi, x in zip(w, xs) if x["group"] == "S1")


def test_sampling_is_reproducible_and_stratified():
    a = run_m6.draw(80, np.random.default_rng(run_m6.SEED))
    b = run_m6.draw(80, np.random.default_rng(run_m6.SEED))
    assert a == b
    assert [x["group"] for x in a].count("S3") == 20


def test_monte_carlo_sample_matches_the_m5_scenario_run():
    x = dict(run_m6.CENTRAL, k=m.K_EARTH_LLR)                         # S4, f = 0.60, today's rate, Bahcall, E2
    direct = m.t1_t2(m.with_history(m.with_orbit_shape(m.Setup("x"), "E2"), "S4"), "99% / 1%")
    assert run_m6.evaluate(x) == pytest.approx(direct, abs=0.5)


def test_tyler_samples_ignore_todays_rate():
    x = dict(run_m6.CENTRAL, group="S3")
    assert run_m6.evaluate(dict(x, rate=3.73)) == pytest.approx(run_m6.evaluate(dict(x, rate=3.93)))


# ---- M7: the window (annular eclipses in the past) -----------------------------
def test_apogee_constants_match_the_orbit_runs():
    fit = m.fit_m7_apogee_runs()
    assert fit["beta"] == pytest.approx(m.M7_BETA_AP, abs=0.01)
    assert fit["gamma"] == pytest.approx(m.M7_GAMMA_AP, abs=0.002)
    assert fit["delta"] == pytest.approx(m.M7_DELTA_AP, abs=0.05)
    assert fit["n_combined"] >= 2 and fit["max_residual"] < 2e-4


def test_farthest_apogee_matches_the_run_corrected_to_the_real_eccentricity():
    t = m.fit_m7_apogee_runs()["today"]
    corrected = t["apogee_max_near_perihelion_km"] + m.M7_BETA_AP * t["a_n_km"] * (m.E_MOON_NOW - t["mean_e"])
    assert corrected == pytest.approx(m.Q_APOGEE_PERIHELION_KM, rel=2e-4)


def test_annular_eclipses_are_always_possible_today():
    assert float(m.p_annular_possible(0.0, m.with_orbit_shape(m.Setup("x"), "E2"))) == 1.0


def test_past_dissipation_levels_are_the_spread_of_the_1_2_to_1_6_ga_points():
    fs = sorted(m.f_constant_through(age, a) for age, a, *_ in m.ROCK_RECORD if 1.2 <= age <= 1.65)
    assert m.PAST_F["low"] == pytest.approx(fs[0], abs=0.006)
    assert m.PAST_F["central"] == pytest.approx(float(np.median(fs)), abs=0.006)
    assert m.PAST_F["high"] == pytest.approx(fs[-1], abs=0.006)


def _past(f, ecc="E2"):
    return m.replace(m.with_orbit_shape(m.Setup("p"), ecc), history=m.past_history(f))


def test_faster_past_recession_makes_annular_eclipses_start_more_recently():
    assert m.annular_start_myr(_past(0.68)) < m.annular_start_myr(_past(0.61)) < m.annular_start_myr(_past(0.59))


def test_rarer_thresholds_push_the_first_annular_eclipse_further_back():
    s = _past(0.61)
    assert m.annular_start_myr(s, "95% / 5%") < m.annular_start_myr(s, "99% / 1%") < m.annular_start_myr(s, "99.9% / 0.1%")


def test_mean_size_ratio_today():
    expected = np.arctan(m.K_MEAN * m.R_EARTH_KM / m.A_MOON_KM) / np.arctan(m.R_SUN_KM / m.AU_KM)
    assert float(m.mean_size_ratio(0.0, m.Setup("x"))) == pytest.approx(expected) == pytest.approx(0.9723, abs=1e-4)


def test_central_era_is_several_times_five_percent_of_earths_age():
    a1 = m.annular_start_myr(_past(m.PAST_F["central"]))
    t2 = m.t1_t2(m.with_history(m.with_orbit_shape(m.Setup("x"), "E2"), "S4"), "99% / 1%")[1]
    assert (a1 + t2) / 4540 > 3 * 0.05


# ---- M7: Gonzalez (1999) -----------------------------------------------------------
def test_gonzalez_inputs_reproduce_his_300_and_250_myr():
    t_total = m.end_time_myr(m.gonzalez_setup(0.0))
    t_perfect = m.end_time_myr(m.gonzalez_setup(m.GONZALEZ_PERFECT_EXCESS_ARCSEC))
    assert t_total == pytest.approx(300, rel=0.05)
    assert t_perfect == pytest.approx(250, rel=0.05)
    assert t_total - t_perfect == pytest.approx(50, abs=10)          # "reduces the visibility time by about 50 Myrs"


def test_gonzalez_solar_growth_is_six_cm_per_year_in_diameter():
    assert m.GONZALEZ_SUN_GROWTH_PCT_GYR == pytest.approx(2 * 3e-5 * 1e9 / (2 * m.R_SUN_KM) * 100)
    assert m.GONZALEZ_SUN_GROWTH_PCT_GYR == pytest.approx(4.31, abs=0.01)


def test_gonzalez_waterfall_ends_at_our_s4_t1():
    ours = m.t1_t2(m.with_history(m.with_orbit_shape(m.Setup("x", earth_e=0.0), "E2"), "S4"), "99% / 1%")[0]
    assert m.gonzalez_waterfall(0.0)[-1][1] == pytest.approx(ours, abs=0.5)


def test_requiring_a_30_arcsec_excess_ends_perfect_eclipses_before_totality():
    s = m.with_orbit_shape(m.Setup("x"), "E2")
    assert m.t1_t2(m.replace(s, excess_arcsec=30.0), "99% / 1%")[1] < m.t1_t2(s, "99% / 1%")[1]


def test_perfect_eclipses_start_before_annular_eclipses():
    s = _past(m.PAST_F["central"])
    assert m.annular_start_myr(s, excess_arcsec=45.0) > m.annular_start_myr(s)


def test_possible_99_percent_label():
    assert m.definition_fraction("possible 99%") == pytest.approx(0.99)


# ---- D6: today's split of central eclipses ------------------------------------
import eclipse_share_check as esc

CANON_SHARES = {c: v / sum(esc.CANON.values()) for c, v in esc.CANON.items()}


def test_model_reproduces_todays_split_of_central_eclipses():
    t, d, sun_d, lat = esc.load_new_moons()
    shares, n = esc.shares_central(d, sun_d, lat)
    assert n > 1000
    for c in esc.CANON:                       # within 2 percentage points (sampling uncertainty about 1.3)
        assert shares[c] == pytest.approx(CANON_SHARES[c], abs=0.02), (c, shares[c])


def test_weighting_by_the_eclipse_window_matches_the_central_sample():
    t, d, sun_d, lat = esc.load_new_moons()
    weighted = esc.shares_all(d, sun_d, weighted=True)
    for c in esc.CANON:
        assert weighted[c] == pytest.approx(CANON_SHARES[c], abs=0.02), (c, weighted[c])


def test_eclipse_classification_rules():
    sun_d = m.AU_KM
    assert esc.classify(356_500.0, sun_d, 0.0) == "total"
    assert esc.classify(400_000.0, sun_d, 0.0) == "annular"
    d_hybrid = 0.5 * (m.K_TOTALITY * m.R_EARTH_KM / np.tan(np.arctan(m.R_SUN_KM / sun_d)) * 2 + m.R_EARTH_KM)
    assert esc.classify(d_hybrid, sun_d, 0.0) == "hybrid"


# ---- H3: ocean loss ----------------------------------------------------------------
def test_ocean_loss_keeps_the_history_until_the_oceans_go_then_follows_solid_earth_friction():
    base = m.scenario_history("S4")
    h = m.with_ocean_loss(base, 1.3)
    t_before = np.array([0.5, 1.0, 1.29])
    assert np.allclose(h.a(t_before), base.a(t_before))
    a_oc = float(base.a(1.3))
    k = 6.5 * m.RECESSION_CM_YR * 1e4 * m.F_SOLID_EARTH / m.A_MOON_KM
    expected = m.A_MOON_KM * ((a_oc / m.A_MOON_KM) ** 6.5 + k * 0.5) ** (1 / 6.5)
    assert float(h.a(1.8)) == pytest.approx(expected, rel=1e-9)
    assert m.with_ocean_loss(base, 5.0) is base


def test_solid_earth_share_is_williams_and_boggs_table_6():
    assert m.F_SOLID_EARTH == pytest.approx(0.0013 / 0.0250, abs=0.005)       # M2: body / total Im k2


def _t12_ocean(key, t_oc=None):
    s = m.with_history(m.with_orbit_shape(m.Setup("x"), "E2"), key)
    if t_oc is not None:
        s = m.replace(s, history=m.with_ocean_loss(s.history, t_oc))
    return m.t1_t2(s, "99% / 1%")


@pytest.mark.parametrize("key", ["S1", "S3", "S4"])
def test_ocean_loss_never_ends_totality_sooner_nor_past_the_h2_limit(key):
    limit = m.t1_t2(m.Setup("limit", recession_cm_yr=0.0), "99% / 1%")[1]
    t2_0 = _t12_ocean(key)[1]
    for t_oc in (1.1, 1.5, 2.0):
        t2 = _t12_ocean(key, t_oc)[1]
        assert t2_0 - 0.5 <= t2 < limit


def test_h3_central_cut_off_and_unmoved_t1():
    import run_h3
    t1_0, t2_0, d = run_h3.delays("S4")
    assert 1.25 <= run_h3.latest_time_with_delay(d[:, 1]) <= 1.75
    window = (run_h3.T_GRID >= m.OCEAN_LOSS_WINDOW_GYR[0]) & (run_h3.T_GRID <= m.OCEAN_LOSS_WINDOW_GYR[1])
    assert np.max(np.abs(d[window, 0])) < 50



def test_rock_record_uses_one_sigma_errors_as_in_table_4():
    sig = {src.split(" (")[0]: sg for age, a, sg, src, role in m.ROCK_RECORD}
    assert sig["Meyers & Malinverno"] == 1300.0 and sig["Lantink et al."] == 3250.0      # published 2-sigma, halved
    fit = m.fit_s4()
    assert [round(fit["a_back"](1.787, f) - 330_512.0) for f in (0.43, 0.60, 0.68)] == [15256, -10196, -27497]


def test_earth_eccentricity_one_percent_quantile_at_one_gyr():
    from scipy.stats import rice
    mm, ss = m.rice_params(1.0)
    assert float(rice.isf(0.99, mm / ss, scale=ss)) == pytest.approx(0.0034, abs=5e-5)
    assert float(rice.isf(0.01, mm / ss, scale=ss)) == pytest.approx(0.0657, abs=5e-5)


# ---- paper alignment: Earth-eccentricity coupling and derived numbers --------------
def test_earth_eccentricity_coupling_matches_its_orbit_runs():
    fit = m.fit_earth_e_runs()
    assert fit["coeff"] == pytest.approx(m.PERIGEE_EARTH_E_COEFF, abs=0.002)
    assert fit["max_residual"] < 1e-4


def test_coupling_is_off_by_default_and_shifts_the_central_case_as_reported():
    s = m.with_history(m.with_orbit_shape(m.Setup("x"), "E2"), "S4")
    t0 = m.t1_t2(s, "99% / 1%")
    t = m.t1_t2(m.replace(s, perigee_earth_e_coeff=m.PERIGEE_EARTH_E_COEFF), "99% / 1%")
    assert round(t0[0]) == 826 and round(t0[1]) == 1642
    assert round(t[0]) == 833 and round(t[1]) == 1611


def test_popinchalk_implied_sun_and_true_one_au_result():
    p = m.published("popinchalk").setup
    assert p.sun_now_arcsec == pytest.approx(1900.7, abs=0.1)
    assert m.end_time_myr(m.replace(p, sun_now_arcsec=None)) == pytest.approx(291.0, abs=0.5)
