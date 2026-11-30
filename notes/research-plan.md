# Research plan: the end of total solar eclipses on Earth

PHYS1002 AI-Assisted Research Essay. Draft plan, 26 November 2026.

How to read this plan: every model input names its source, and every check names its target. Choices that are yours to make are marked **[Decision Dn]**, collected in Section 6 with my recommendation. Numbers marked *(my arithmetic)* or *(feasibility run)* come from scripts in this folder and still need your review.

---

## 1. Question, scope and significance

**Title (chosen 26 November 2026):** *The end of total solar eclipses on Earth: constraints from Earth–Moon tidal evolution, solar growth and orbital chaos*

- "The end" covers both dates: totality becoming intermittent (T1) and becoming impossible (T2).
- The subtitle names the three main inputs.
- "Orbital chaos" signals the statistical treatment of Earth's eccentricity, which links to direction 10.
- Sentence case follows *A&A*; switch to Title Case if the target becomes *PSJ*.

**Main question.** Over what range of future dates do total solar eclipses first become intermittent (T1) and then impossible (T2), and which physical uncertainty controls that range?

**Secondary question: dropped from the paper (D4, 28 Nov).** It asked how long total and annular eclipses coexist, and whether that is the "narrow window" of about 5% attributed to Gonzalez (1999). It was tested as HW (the window hypothesis, numbered H3 until 29 Nov) in M7 and the hypothesis survived, but it was set aside to keep the paper on the main question. Gonzalez's own dates stay in the paper as a reproduced published estimate (M1). They are T1-like: total eclipses "without interruption" for about 300 Myr, perfect eclipses for about 250 Myr. HW's record goes in the note.

**In scope:**
- the geometry of the most favourable eclipse;
- the Moon's recession: present rate, rock-record history, future scenarios;
- the Sun's growth on the main sequence;
- the statistics of Earth's orbital eccentricity;
- the shape of the Moon's orbit.

**Out of scope:** forecasting individual eclipses, eclipse duration and frequency at a given place, the Moon's formation, and the Sun's red-giant phase.

**Why it matters.** This answers the guideline that a new direction must have "comparable scientific significance":
1. It extends direction 10, the long-term evolution of the Solar System, through Earth's chaotic eccentricity.
2. It builds on the Earth–Moon tidal history behind direction 6: today's recession rate is too fast to be typical, so the past and future rates are open questions.
3. It resolves a factor-of-five disagreement between the published estimates (246 million to 1.2 billion years, including Gonzalez's 250 Myr), none of which states an uncertainty.

### Hypotheses (recorded 26 November 2026, before any full results)

These are predictions to test, not targets to match. Recording them before the full models exist lets the note show that the results could have proved them wrong. All numbers below come from the scoping scripts and will change.

**H1. The Moon's recession history is the main source of uncertainty.**
- *Claim:* of the uncertain inputs, the recession history contributes most to the spread in T1 and T2. The inputs are: future recession within its plausible range, the choice of solar model, and the Moon's eccentricity trend.
- *Why we expect it* (scoping runs with the Sun growing):
  - **Recession:** across the plausible range, from 1.65 cm/yr (the rock-record average) to 3.83 cm/yr (today's rate), T2 moves by about 580 Myr (1,470 to 889) and T1 by about 330 Myr (791 to 464).
  - **The Moon's eccentricity trend:** the scoping estimate was 110–125 Myr. **M4 update:** it moves T2 much more than that. At today's recession rate, T2 is 964 Myr with no trend and 1,064–1,333 Myr across the tidal scenarios (results/m4_results.md, 99% / 1%). The refutation threshold is half the recession swing, which is 246 Myr with the central scenario. Against it, the trend's swing at constant rates is:
    - 102–148 Myr if the plausible range is E2− to E2: H1 survives;
    - 269–298 Myr if the range extends to E2+: H1 fails;
    - 319–369 Myr if it also includes no trend at all: H1 fails.
    **M5 update (physical recession histories):** the recession swing in T2 is 699 Myr, from S1 (1,383) to S3 (2,083) with E2, so the threshold is 350 Myr. The eccentricity trend's swing across D8's range is 61–147 Myr, so H1 survives. With the widest range (no trend to E2+) it reaches 409 Myr under S1 and would fail. M6 makes the formal ranking.
    **M6 verdict: H1 survives.** In the tornado chart the recession history swings T2 by 540 Myr and T1 by 339 Myr. The next largest input is the solar model (144 and 62 Myr: 27% and 18% of the recession swing), below the 50% refutation threshold. The eccentricity trend comes third (117 and 58 Myr). Outside D8, the widest eccentricity range would reach 67% of the T2 recession swing (results/m6_results.md).
    **D8 decided 26 Nov: range (a), E2− to E2.** H1 survives the preliminary check (102–148 Myr against 246 Myr); E2+ and no trend are reported as sensitivity cases. M6 gives the verdict with the physical recession histories of M5 (revision R14). Say in the note that this range was chosen on physical grounds before M6, and that it is the only one of the three under which H1 survives.
  - **Choice of solar model:** measured in M2 (results/m0_m2_results.md). Across Bahcall et al. (2001) and the MIST track (matched three ways), T2 spans 853–895 Myr: a spread of 42 Myr at today's recession rate, far below the 290 Myr refutation threshold. Early support for H1, to be re-checked with the full tidal scenarios in M6. The only firm bound before this was that switching the Sun's growth off entirely moves T2 by about 830 Myr at 2.3 cm/yr. That is why H1 needed the solar models to agree closely, and so far they do.
- *Left out on purpose:*
  - The 0 cm/yr case. It is not a plausible future but the limit tested in H2. Including it would inflate the recession swing to about 1,940 Myr.
  - Earth's eccentricity. Its statistics are known (Laskar 2008), and it is what separates T1 from T2.
- *Test:* the tornado chart in M6, which swings each input across its range with the others held fixed.
- *Refuted if:* another input produces a swing more than half as wide as the recession swing. For example, if two realistic solar models move T2 by more than about 290 Myr.
- *Why it matters:* it shows where better knowledge would sharpen the answer: future ocean tides (direction 6), not solar models.
- *Revision note (26 Nov):* the first version of H1 used 0–3.8 cm/yr as the recession range and compared it with switching the Sun off at the fastest recession rate. Both choices flattered H1 (revision R7).

**H2. Even with no further recession, totality ends within about 3 billion years.**
- *Claim:* T2 has an upper limit that does not depend on the tidal future.
- *The 0 cm/yr case is a limit, not a forecast.* It is run separately from scenarios S1–S4 and gets no weight in the Monte Carlo. Exactly zero is not physical, since tides in the solid Earth continue even after the oceans are gone, but that only makes the limit more generous.
- *Why it is an upper limit:*
  - Tides can slow the Moon's retreat but cannot reverse it, as long as Earth spins faster than the Moon orbits, which will stay true.
  - More recession always ends totality sooner. This holds even with the Moon's eccentricity growth tied to the tides: the Moon's closest approach still moves out about 0.71 km for every km of recession with today's tidal ratios and the Sun's stretching, against 0.93 km without them (M4, using Williams & Boggs 2016). M4 confirms that more recession ends totality sooner in every tidal scenario. No tidal future can push T2 past the zero-recession date.
- *Why we expect a limit near 3 Gyr:*
  - Today's best-case margin is about 8%. The Sun grows about 3.9% in the next billion years and 8.4% in two (Bahcall et al. 2001), so the margin runs out even with the Moon frozen in place.
  - Scoping values at 0 cm/yr: 2,827 Myr using Earth's eccentricity extreme of 0.058; 2,977 Myr if T2 is when totality is possible 1% of the time; 3,201 Myr at 0.1% (Laskar's distribution). The limit depends on how rare an eccentricity counts as "possible" (D3).
  - **M2 update:** at the 0.058 extreme the limit is 2,805 Myr with Bahcall's Sun and 2,467–2,869 Myr with MIST. Here the choice of solar model matters (a spread of about 400 Myr), because with no recession the Sun alone sets the date. Every solar track still gives a limit below 3.5 Gyr.
  - **M3 update:** with Laskar's eccentricity statistics, the no-recession limit is 2,957 Myr with Bahcall's Sun at the 1% threshold, and 2,601–3,020 Myr with MIST. At 0.1% it is 3,183 Myr (Bahcall) and up to 3,251 Myr (MIST). All are below 3.5 Gyr (results/m3_results.md).
  - **M4 update:** with the Moon's eccentricity tied to the tides, the no-recession limit is unchanged (2,957 Myr at 1% with no trend or with E2+) or earlier (2,620 Myr with E2 or E2−). With no Earth tides only the Moon's own tidal damping remains, and it lowers the eccentricity. So the no-trend value stays the generous upper limit (results/m4_results.md).
  - **M5 update:** with physical recession histories the latest T2 is 2,083 Myr (S3), well below the 2,957 Myr limit (results/m5_results.md).
  - **M6 verdict: H2 survives.** With no recession and no eccentricity trend (the generous case), the limit is 2,601–3,020 Myr across the four solar tracks at 99% / 1%, and at most 3,251 Myr even at 0.1%. All are below 3.5 Gyr. The latest T2 among the 4,000 Monte Carlo samples is 2,142 Myr.
- *Test:* M2–M4 at 0 cm/yr. The Moon's eccentricity trend is also zero here, because the same tides drive both. Vary only what can still favour totality: the high tail of Earth's eccentricity distribution and the choice of solar model.
- *Refuted if:* the limit exceeds about 3.5 Gyr under the chosen D3 threshold with any realistic solar model, or no limit appears before the end of the Sun's main-sequence life. This threshold was set after the scoping runs above; say so in the note.
- *Why it matters:*
  - It gives the paper one conclusion that survives the biggest uncertainty.
  - It rules out estimates that ignore the Sun's growth, such as the 3.5 Gyr figure Holmes reaches before adding it.
  - It sets the end-point that Earth approaches if the oceans are lost and tidal friction nearly stops (the candidate H3 idea).
- *Revision note (26 Nov):* the first version paired zero recession with the largest growth in the Moon's eccentricity, which is impossible because the same tides drive both. It also left the 0 cm/yr case implicit (revision R7).

**HW (the window hypothesis; numbered H3 until 29 Nov). The era of total-plus-annular eclipses is far longer than a "narrow window".** *(Set aside 28 Nov, D4: dropped from the paper to keep it on the main question. It was recorded before the results and survived its tests below; report that in part D of the note.)*
- *Claim:* the era in which both total and annular eclipses are possible spans several times 5% of Earth's age.
- *Background:* Gonzalez (1999), as reported in press coverage, argued that near-perfect eclipses are possible for only about 5% of Earth's history and end in about 250 Myr. Read the paper to confirm both figures and the definition behind them.
  - **Paper read (27 Nov).** The 250 Myr is there: perfect eclipses without interruption for about 250 Myr, where "perfect" means the Moon at least 30″ larger than the Sun. The 5% is *not* in the paper; it comes from press coverage only, so attribute it that way. The paper also says totality continues intermittently after about 300 Myr.
- *Why we expect it:* scoping puts the first possible annular eclipse 740–1,290 Myr ago and the end of totality 470–2,830 Myr from now. That is an era of 1.2–4.1 Gyr, or 27–90% of Earth's 4.54 Gyr.
- *Test:* M7, using Gonzalez's own definition of a "perfect" eclipse.
- *Refuted if:* under his definition the era really is close to 5%. That outcome would still be a finding: the claim would then rest on a narrow definition, which the paper can show.
- *Why it matters:* it checks a numerical premise behind a widely repeated coincidence argument, without engaging the philosophical argument itself.
- **M7 verdict: HW survives under both definitions.**
  - **Our definition** (total and annular both possible): annular eclipses first became possible 1,132–1,280 Myr ago (5–95%), and the era lasts 2.66–3.31 Gyr, 59–73% of Earth's age.
  - **Gonzalez's definition** (the Moon at least 30″ larger than the Sun, and at most 45″ larger, as in his example eclipse): perfect eclipses are possible at least 1% of the time for 2.59–3.22 Gyr (median 62%). Without interruption (99% of the time) they last 1.46–1.82 Gyr, at least 32% of Earth's age, or 6.4 times 5%.
  - A 5% window appears only if "perfect" means the Moon's *average* size within ±1% of the Sun's, centred 113–280 Myr in the past.
  - **His 250 Myr reproduced** from his own inputs within 3% (results/m7_results.md). Two inputs nearly cancel: an extrapolated decline in the Moon's eccentricity (removing it adds about 320 Myr) and an oversized maximum Moon (correcting it removes about 250 Myr) (revision R18).

---
**H3 (numbered H4 until 29 Nov, when it took the number of the dropped window hypothesis). Losing the oceans delays the end of totality only if it happens early.** *(Candidate recorded 26 Nov as R8; made a full hypothesis by D7 on 27 Nov. The numerical test below was set on 27 Nov before the ocean-loss runs, but after the M5 and M6 results were known.)*
- *Claim:* ocean loss affects T2 only if the oceans are gone within about 1.5 Gyr, and it leaves T1 essentially unchanged.
- *Physics:* after the oceans go, tidal friction falls to the solid Earth's share, about 5% of today's (Williams & Boggs 2016). Recession almost stops, and only the Sun's growth keeps eroding the margin. That slows the approach to T2, which can then be no later than the H2 limit.
- *Inputs:* friction after ocean loss f = 0.05 of today's; ocean loss between 1.1 Gyr (Leconte et al. 2013) and 2.2 Gyr (Wolf & Toon 2015), with dates from Bahcall's luminosity table.
- *Test:* recompute T1 and T2 with ocean loss at times from 0.6 to 2.4 Gyr, for every recession scenario. Then rerun the Monte Carlo with an ocean-loss time drawn uniformly from 1.1–2.2 Gyr, as a sensitivity case outside the headline.
- *Refuted if* any of the following holds:
  - In the central scenario (S4 at f = 0.60, E2), the latest ocean-loss time that still delays T2 by at least 50 Myr falls outside 1.25–1.75 Gyr.
  - Ocean loss within the 1.1–2.2 Gyr window moves T1 by 50 Myr or more.
  - Any case pushes T2 past the H2 limit.
- *Why it matters:* it links the end of eclipses to the end of Earth's oceans, through planetary habitability, and it tests whether the headline needs a climate caveat.
- **Verdict (27 Nov): H3 survives** (run_h3.py, results/h3_results.md, results/h3_ocean_loss.png).
  - In the central scenario, the latest ocean-loss time that still delays T2 by 50 Myr is 1.53 Gyr, inside 1.25–1.75 Gyr.
  - T1 never moves: every T1 comes before 1.1 Gyr.
  - The latest T2 in any case is 2,342 Myr, below the H2 limit of 2,957 Myr.
  - Across scenarios the cut-off tracks each scenario's own T2, from 1.30 Gyr (S1) to 1.83 Gyr (S3). Ocean loss matters only if it comes at least 84–254 Myr before T2, and the largest delay (about 250 Myr) needs the oceans gone by 1.1 Gyr.
  - **Monte Carlo** with ocean loss drawn across 1.1–2.2 Gyr: the T2 median moves from 1,664 to 1,742 Myr, and the 5–95% range from 1,477–2,083 to 1,487–2,209 Myr. T1 is unchanged, and the oceans are lost before T2 in 58% of the samples. This is a sensitivity case, not the headline (D7).


## 2. Contribution and closest work

| | Closest existing work | This project |
|---|---|---|
| Source | Meeus (2002), a book; plus several informal estimates | Peer-reviewed inputs throughout, with code |
| Recession | Constant 3.8 cm/yr | Physical scenarios checked against the rock record |
| Sun | Not included (reportedly) | Two independent solar models |
| Earth's eccentricity | Fixed extremes | Probability distributions (Laskar 2008) |
| Uncertainty | None stated | Distributions for T1 and T2, plus a ranking of which input matters most |
| Disagreement between estimates | Unexplained | Each estimate reproduced and traced to its assumptions |

**Type of contribution, in the guidelines' terms:** "a synthesis that resolves a specific inconsistency" plus "a new constraint". The window test adds "a new interpretation" of a published claim.

---

## 3. Method: one effect at a time

Each model adds one effect to the one before. Each has a check that must pass before moving on.

### M0. Geometry and present-day calibration
- **Condition for totality:** the closest Moon looks larger than the smallest Sun, for an observer with the Moon overhead.
- **Inputs:**
  - closest Moon possible when Earth is farthest from the Sun: 357,345 km (Meeus 2003);
  - lunar radius used for totality: k = 0.272274 Earth radii (Meeus 2003);
  - Sun's radius: 695,700 km (Prša et al. 2016). This is the IAU's nominal value, a unit agreed for convenience. Measurements range from about 695,500 km (seismic; Takata & Gough 2024) to 696,342 km (Mercury transits; Emilio et al. 2012), and eclipse predictors use 959.63″ (about 695,997 km). Across that range T2 moves by −7 to +2 Myr (results/constants_check.md), so keep 695,700 km and state the range.
- **Check:** today's margin is +8.2% for an observer under the Moon and +6.25% from Earth's centre. Done in eclipse_model.py: 8.18% and 6.24%; the Sun's aphelion diameter is 1886.9" against Meeus's 1887.7".

### M1. Reproduce every published estimate
- *Also:* Gonzalez (1999) is one of the published estimates. It is reproduced within 3% (307 and 256 Myr against his "up to 300" and "about 250"), with a step-by-step trace like those below (code in eclipse_model.py, `gonzalez_setup` and `gonzalez_waterfall`; currently reported in results/m7_results.md). Two inputs nearly cancel: an extrapolated decline in the Moon's eccentricity, and an oversized maximum Moon. It goes in the paper with the other reproductions, even though HW does not.
- **Meeus:** constant 38.30 mm/yr (Williams & Boggs 2016: 38.30 ± 0.08 mm/yr), fixed Sun, Earth's eccentricity at 0 and at 0.058.
  - Check: about 620 and 1,210 Myr. Done: 636 and 1,249 Myr, within 3%.
- **The others:** reproduce Fienberg's 600 (measured from Earth's centre), Odenwald's 246 (with his solar slope of 8.9% per Gyr), Popinchalk's 380 (average rather than extreme geometry) and Holmes's 1,170 (1.3 cm/yr).
  - Deliverable: a table tracing each estimate to its assumptions. This is the core of the "resolves an inconsistency" contribution.

### M2. Add the Sun's growth
- **Input:** Bahcall et al. (2001), Table 1 (3.9% larger over the next Gyr; full table checked against the PDF).
- **Checks:**
  - compare with the MIST track (Choi et al. 2016, downloadable);
  - compare with Schröder & Smith (2008): luminosity rises about 10% per Gyr, and the radius is 37% larger than today at an age of 10 Gyr.

### M3. Add the statistics of Earth's eccentricity
- **Input:** Laskar (2008), Table 6, the probability fit for Earth's eccentricity over 5 Gyr.
  - The fit is a Rice distribution with parameters ν = 0.01951 + 0.00013 T and σ² = 3.181×10⁻⁴ + 3.323×10⁻⁶ T, where T is in Gyr.
  - Confirm this reading of the table (Earth is row N = 3).
- **Output:** the fraction of time a total eclipse is geometrically possible, as a function of time from now. T1 and T2 are then defined as thresholds on that fraction **[Decision D3]**.
- **Also report the flickering ratio (T2 − T1)/T1:** how long the intermittent era lasts compared with the remaining continuous era.
  - M3 result (constant recession rates; M5 adds physical histories): 0.89–0.94 at the 99% / 1% thresholds for rates from 1.65 to 3.83 cm/yr, and 0.78 with no recession. It barely depends on the rate, because it is set mainly by Earth's eccentricity range relative to today's margin. It does depend on the threshold: 0.62–0.66 at 95% / 5% and 1.14–1.21 at 99.9% / 0.1%.
  - Under Meeus's assumptions the model gives 0.96, against 0.95 from his own dates (620 and 1,210 Myr). This explains part of the disagreement between published estimates: some quote the start of the end, others the end itself.
  - It was considered as a replacement for HW and rejected, because its verdict depends on the threshold (0.65–1.39 across threshold choices). It is reported as a result instead.
- **Check:** sampling the fitted distribution reproduces Laskar's Figure 13. **Done:** most likely eccentricity about 0.025; peak densities 27.1, 26.8 and 26.4 at 0.5, 2.5 and 5 Gyr, against about 27, 26.5 and 26 read from the figure. The model's critical eccentricity also agrees exactly with M2's end dates.
- **Finding:** Earth's eccentricity exceeds 0.058 about 3% of the time in Laskar's statistics, so 0.058 is not a true maximum. Figure 13 shows the fit's tail is heavier than the simulations above about 0.06, so thresholds rarer than about 1% rest on the least reliable part of the fit.
- **Source of 0.058 to confirm:** the model attributes it to Laskar et al. (2004), but secondary sources quote that paper's range over ±250 Myr as 0.000055–0.0679. With 0.0679 the "extremes" T2 is 68 Myr later (949 against 881 Myr); the 99% / 1% headline is unaffected. Check the paper itself before citing either figure.
- **Status:** built (eclipse_model.py, run_m3.py, results/m3_results.md, results/m3_probability.png).

### M4. Add the shape of the Moon's orbit
- **Status:** built (eclipse_model.py, m4_orbit_runs.py, run_m4.py, results/m4_results.md, results/m4_moon_eccentricity.png).
- **(a) Tidal eccentricity trend.** Today the Moon's eccentricity is rising by (1.50 ± 0.10)×10⁻¹¹ per year (Williams & Boggs 2016). Their Table 11 (solution D) splits this into two parts:
  - Earth tides: +20.74×10⁻¹² per year;
  - tides in the Moon: −5.72×10⁻¹² per year.

  Their abstract also notes that "the eccentricity rate can be negative" during eras of slow recession.
  - **Model:** Earth tides pump the eccentricity in step with the recession (d ln e = K d ln a). Tides in the Moon damp it as e·a^(−13/2), whatever the recession.
  - **Scenarios:**

    | Key | Scenario | Earth pumping K | Moon-tide damping |
    |---|---|---|---|
    | E0 | No trend (the M2–M3 assumption) | – | – |
    | E1 | Today's 1.50×10⁻¹¹ per year held; used only with today's recession rate | – | – |
    | E2 | Today's ratios (central); reproduces today's measured rate | 3.79 | today's |
    | E2− | Textbook constant-Q pumping (low) | 2.38 | today's |
    | E2+ | No lunar damping (high) | 3.79 | none |

  - **Source caveat:** the constant-Q ratio 19/8 and the a^(−13/2) scaling are standard results (Goldreich 1963; Murray & Dermott 1999). Neither has been checked against those texts yet.
- **(b) The Sun's stretching of the orbit.** New orbit runs (m4_orbit_runs.py, 11 runs of 200 years) hold the Moon's mean eccentricity fixed and measure its distance from its mean motion. That is how the laser-ranging recession rate is defined.
  - **Match to the real Moon:** mean eccentricity 0.0546 (real 0.0549); closest perigee near aphelion 357,593 km (Meeus: 357,345 km, +0.07%).
  - **β = 1.19:** each +0.01 in mean eccentricity brings the closest approach 1.28% closer.
  - **γ = −0.041:** each 10% of recession leaves the closest approach 0.41% closer than proportional. So the stretching slightly *delays* the end. This reverses R6 (revision R13).
  - **δ = 0.45:** β grows 4.5% per 10% of recession.
  - **Fit quality:** the formula reproduces all 11 runs to within 0.023% of the distance, about 90 km.
- **Results at today's recession rate** (99% / 1%, T1 / T2 in Myr):

  | Model | T1 | T2 |
  |---|---|---|
  | M3 | 482 | 934 |
  | Stretching alone | 498 | 964 |
  | Stretching + E2− | 544 | 1,064 |
  | Stretching + E1 | 592 | 1,152 |
  | Stretching + E2 | 606 | 1,212 |
  | Stretching + E2+ | 657 | 1,333 |

  - So the eccentricity trend moves T2 later by 100–370 Myr. The scoping estimate was 110–125 Myr (revision R14).
  - The flickering ratio is 0.94–1.03.
- **Checks:**
  - E2 reproduces today's measured rate of 15.0×10⁻¹² per year.
  - The closed-form eccentricity matches a numerical integration.
  - More recession still always ends totality sooner in every tidal scenario.
  - No scenario extends the H2 limit.
- **Backward look:**
  - E2− keeps the past eccentricity nearly constant back to 2.46 Ga, as Daher et al. (2021) find in their ocean-tide model.
  - E2 lowers it by about a fifth, and E2+ halves it.
- **D8 decided (26 Nov):** the plausible range is E2− to E2 (Earth pumping K = 2.38–3.79, with today's lunar damping). E2+ and E0 are sensitivity cases only.

### M5. Physical recession histories
- **Equation:** recession rate = 38.30 mm/yr × f(t) × (a/a₀)^(−11/2).
  - f(t) is tidal dissipation relative to today, at fixed orbit.
  - The power law is the standard weakening of the tidal torque with the Moon's distance a.
- **Status:** built (eclipse_model.py, run_m5.py, results/m5_results.md, results/m5_recession_histories.png). The curves were digitised for this work; provenance and checks are in data/README_digitised.md. **Spot-check a few values against the figures yourself before submitting.**
- **Scenarios** **[Decision D2]:**

| | Scenario | f(t) | Source | Mean rate, first Gyr |
|---|---|---|---|---|
| S1 | Today's dissipation continues | 1 | Upper bound on speed | 3.07 cm/yr |
| S2 | Supercontinent futures (four) | Digitised Figure 3 "Total" curves for 0–200 or 0–250 Myr, then S4 | Davies et al. (2020) | 1.93–2.23 cm/yr |
| S3 | Ocean-resonance model | Tyler's own distance curve (digitised Figure 6B), used as published | Tyler (2021) | 0.81 cm/yr |
| S4 | Rock-record mean | Constant: 0.43 (low), 0.60 (central), 0.68 (high) | Spread of the rock-record points | 1.48–2.22 cm/yr |

- **How the inputs were digitised:**
  - **Davies et al. (2020), Figure 3:** the image's pixels were read at full resolution (2067 × 848) and the solid "Total" curve traced through the 20 Myr time slices. The digitised slices reproduce the article's stated means: Aurica 64.8% (stated 64%), Amasia 73% (stated "around 70%"). They also match all 15 values quoted in its text to within 0.06.
  - **Tyler (2021), Figure 6B:** extracted from the PDF and traced (digitise_tyler2021.py). The month length implied by the digitised distance matches his panel F to within 0.04 days.
  - **Note on S3:** Tyler's model is fitted to the geological record, not to today's laser rate. Its future recedes at only about 0.8–0.9 cm/yr, in line with his view that today's 3.83 cm/yr is a brief resonant peak.
- **Rock-record finding (revision R15):** no single constant dissipation fits the record. A weighted fit gives f = 0.56, with χ² = 114 for 3 degrees of freedom.
  - The points at 1.2–1.6 Ga need f = 0.59–0.68; those at 2.46 and 3.22 Ga need 0.43.
  - S4 at 0.60 or 0.68, run backwards, brings the Moon to Earth before 2.46 Ga.
  - So average dissipation has risen towards the present, and S4 is a range rather than one value.
  - S1 run backwards reaches Earth 1.54 Gyr ago, so today's dissipation cannot be typical. S1 is an upper bound only.
- **Results** (99% / 1%, T2 in Myr, solar stretching included):

  | Scenario | No trend (E0) | E2− | E2 |
  |---|---|---|---|
  | S1 | 1,134 | 1,237 | 1,383 |
  | S2 (four) | 1,418–1,497 | 1,477–1,537 | 1,603–1,652 |
  | S3 | 2,122 | 2,021 | 2,083 |
  | S4 (low–high) | 1,396–1,713 | 1,455–1,709 | 1,579–1,807 |

  - With slow recession (S3), the Moon's own tides outweigh the Earth-tide pumping, so the eccentricity falls and E2 ends totality slightly *earlier* than no trend.
  - Today's rate ±1 mm/yr (the possible climate part) moves S1's T2 by ∓14 Myr.
  - The flickering ratio is 0.90–1.09.

The 0 cm/yr case used for H2 is a limit, not a scenario: it is run separately and gets no weight in M6.

- **Today's rate:** 38.30 ± 0.08 mm/yr is still the latest laser-ranging value (a January 2026 paper still cites it). Kiani Shahvandi (2025) attributes about 1 mm/yr of today's recession to climate change since 1900. That part may not last, so run S1 at 37.3 and 39.3 mm/yr as well: ±17 Myr in T2 at a constant rate, far more than the quoted ±0.08.
- **Checks:**
  - every scenario run backwards must be consistent with the rock-record distances (1σ where given):

    | Age | Earth–Moon distance | Source |
    |---|---|---|
    | 1215 Ma | 341,370 ± 1,700 km | Zhou et al. (2024) |
    | 1.4 Ga | about 340,900 km | Meyers & Malinverno (2018) |
    | about 1480 Ma | 333,560 ± 2,100 km | Zhou et al. (2024) |
    | about 1634 Ma | 330,290 ± 1,640 km | Zhou et al. (2024) |
    | about 1787 Ma | 329,732–331,292 km | Fan et al. (2026); supporting point only |
    | 2.46 Ga | 321,800 ± 6,500 km | Lantink et al. (2022) |
    | 3.22 Ga | about 70% of today's (about 270,000 km) | Eulenfeld & Heubeck (2023); oldest point |

  - S4's dissipation level should be fitted to all of these points, not only the two original ones, and the fit's scatter reported;
  - S3 must reproduce Tyler's own curve;
  - S4's dissipation of 43–60% of today's should be compared with Green et al. (2017), who found dissipation "far below present levels" for most of the last 252 Myr.

### M6. Combine and rank
- Monte Carlo over the scenarios S1–S4 (weights **[Decision D2]**), the solar model, the eccentricity trend (D8: Earth pumping K sampled between 2.38 and 3.79, with today's lunar damping; E2+ and E0 as sensitivity runs) and Earth's eccentricity distribution.
- **Outputs:**
  - probability distributions for T1 and T2;
  - a sensitivity ranking: swing each input across its range with the others fixed, and draw the result as a "tornado" chart.
- **Test:** this is where H1 and H2 are tested.
- **Status:** built (run_m6.py, results/m6_results.md, results/m6_distributions.png, results/m6_tornado.png). It uses 4,000 samples, a fixed seed, and runs in about 10 seconds.
  - The recession groups are drawn evenly and then re-weighted, so any D2 weighting reuses the same samples.
  - The solar model gives Bahcall and MIST equal weight, with MIST's three matchings sharing its half. This is a modelling choice; say so in the paper.
- **D2 decided (26 Nov):** S2, S3 and S4 have equal weights, with S1 as an unweighted bound. The alternative, with S1–S4 equal, is reported as a sensitivity case.
- **Results** (99% / 1%, Myr from now):

  | Weighting | T1 median (16–84%) | T2 median (16–84%) | T2 5–95% |
  |---|---|---|---|
  | D2 (decided) | 840 (767–1,078) | 1,664 (1,536–2,042) | 1,477–2,083 |
  | S1–S4 equal (sensitivity) | 803 (634–1,066) | 1,600 (1,323–2,027) | 1,254–2,078 |

  - With the D2 weights, totality has ended by 1.5 Gyr in 8% of cases, by 2.0 Gyr in 73%, and by 2.5 Gyr in all of them.
  - The distribution has two peaks: S2 and S4 around 1.6 Gyr, and S3 (Tyler) around 2.0 Gyr. So "which tidal future" is the main question.
- **Sensitivity ranking** (central case: S4 at f = 0.60, Bahcall Sun, K = 3.08; T2 swings in Myr):

  | Input | T2 swing (Myr) |
  |---|---|
  | Recession history (S2–S4) | 540 |
  | Solar model | 144 |
  | Eccentricity pumping K | 117 |
  | Today's rate ±1 mm/yr | 28 |
  | Orbit-run fit (δ) | 2 |

  - For scale only: recession including the S1 bound swings T2 by 749 Myr, the widest eccentricity range (E0 to E2+) by 361, and the T1/T2 definition (D3) by 317.
  - The T1 swings are 339, 62, 58, 17 and 0 Myr.

### M7. Window test (secondary result) **[Decision D4]**
- **Past side:** find when annular eclipses first became possible, using the rock-record-constrained recession and the smaller past Sun. Bahcall et al. (2001) gives the early ages; Schröder & Smith (2008) say the Sun was 11% smaller at the start of its main-sequence life.
  - Scoping value: 740–1,290 million years ago (window_calculation.py).
- **First, read Gonzalez (1999)** to get his exact definition of a "perfect" eclipse, and apply that definition, not ours.
- **Test:** this is where HW is tested.
- **Status:** built (eclipse_model.py, run_m7.py, results/m7_results.md, results/m7_window.png). Gonzalez's definition has been applied from the full paper (Articles/Wonderful eclipses.pdf, read 27 Nov).
- **Best case for an annular eclipse:**
  - the Moon at its farthest, an apogee near perihelion;
  - seen from Earth's limb, against the Sun at perihelion;
  - using the Moon's mean radius.
- **Farthest apogee:**
  - **Value:** 406,710 km. It comes from the extended orbit runs: 406,525 km in today's run, corrected to the real mean eccentricity. It agrees with the scoping value of 406,720 km to 11 km.
  - **Response to eccentricity and distance:** β = 1.22, γ = −0.011, δ = 0.32. The formula fits all 12 relevant runs to within 0.009%.
  - **New runs closer than today** (a −3%, −6%, −10%) supply the past side. The M4 constants were unchanged by the refit.
- **The past Moon:** constant dissipation fitted to the 1.2–1.6 Ga rock-record points, f = 0.59–0.68 (median 0.61). The eccentricity trend is run backwards, and Laskar's T = 0 statistics are used for Earth's eccentricity.
- **Results:**

  | Quantity | Range | Notes |
  |---|---|---|
  | A1, annular first possible (1% threshold) | 1,111–1,332 Myr ago | Across f and the eccentricity trend; the solar model moves it by 37 Myr. Scoping gave 740–1,290 |
  | Era (A1 + T2, paired with the M6 samples) | median 2.88 Gyr (5–95%: 2.66–3.31) | 63% of Earth's age (59–73%) |
  | Narrow window, ±1% on the average sizes | 192–199 Myr (4.2–4.4%) | Centred 113–280 Myr ago |
  | Narrow window, ±2% | about 400 Myr (8.6–8.8%) | |
  | Gonzalez's definition, possible at least 1% of the time | median 2.80 Gyr (2.59–3.22) | 62% of Earth's age |
  | Gonzalez's definition, without interruption (99%) | median 1.59 Gyr (1.46–1.82) | 35% (at least 32%) |

- **Gonzalez (1999) reproduced** from his stated inputs: 307 Myr for totality without interruption (his "up to 300") and 256 Myr for perfect eclipses (his "about 250"). Tracing one input at a time to ours (perfect eclipses, Myr):

  | Step | Change (Myr) |
  |---|---|
  | Remove the extrapolated eccentricity decline | +322 |
  | Our closest Moon and observer, instead of his 35′11″ | −250 |
  | Bahcall's Sun | +15 |
  | Laskar's statistics | +25 |
  | Orbit shape (M4) | +88 |
  | Physical recession history S4 (M5) | +172 |

  The result, 627 Myr, is our perfect-eclipse T1 under S4.


---

## 4. Validation checks

| Check | Target | Source | Status |
|---|---|---|---|
| Reproduce Meeus | About 620 / 1,210 Myr | Meeus 2002 (second-hand) | Done: 636 / 1,249 |
| Reproduce the other published estimates | 600 / 246 / 380 / 3,537 / 1,170 Myr | Fienberg; Odenwald; Popinchalk; Holmes | Done: all within 4% except Holmes's 1,170 (979; partial, as he models extra effects). Each also traced step by step to our baseline |
| Integrated orbit matches the real Moon | Perigee range and closest Moon near aphelion | Meeus 2003 | Done (within about 0.2%). The 200-year M4 runs give mean eccentricity 0.0546 against 0.0549, and the closest perigee near aphelion within 0.07% |
| Orbit-shape formula reproduces the orbit runs | All 11 M4 runs | m4_orbit_runs.py | Done: within 0.023% of the distance (about 90 km) |
| Eccentricity trend reproduces today's rate | (1.50 ± 0.10)×10⁻¹¹ per year | Williams & Boggs 2016 | Done: 1.50 for E2 (by construction); the closed form matches a numerical integration |
| Backward eccentricity agrees with an ocean-tide model | Eccentricity "relatively constant" back to about 3 Ga | Daher et al. 2021 | Done: E2− agrees; at 2.46 Ga, E2 is 18% lower and E2+ 49% lower |
| Recession scenarios agree with the rock record | Seven points from 1.2 to 3.2 Ga, including 340,900 km at 1.4 Ga and 321,800 ± 6,500 km at 2.46 Ga (table in M5) | Zhou et al. 2024; Meyers & Malinverno; Fan et al. 2026; Lantink et al.; Eulenfeld & Heubeck 2023 | Done: S4-low fits the 2.46 and 3.22 Ga points, and S4 and S4-high fit the 1.2–1.6 Ga points, but no constant level fits all of them (χ² = 114 for 3 degrees of freedom; R15). S1 fails (it reaches Earth 1.54 Ga ago). S3 is Tyler's own fit to past data. S2 is defined only for the future |
| Digitised curves reproduce the authors' own numbers | Stated means and values in the text; panel F | Davies et al. 2020; Tyler 2021 | Done: Aurica 64.8% (stated 64%), Amasia 73% (stated about 70%), 15 text values within 0.06; Tyler's month from Kepler's law within 0.04 days of panel F |
| Monte Carlo reproduces the single runs | A sample at the central inputs gives the M5 result; sampling is reproducible | run_m6.py, tests | Done |
| Farthest Moon (annular best case) | The 406,720 km scoping value; the formula against the orbit runs | m4_orbit_runs.py | Done: 406,710 km (11 km apart); the formula fits all 12 runs within 0.009% |
| Reproduce Gonzalez (1999) | Up to about 300 Myr (totality) and about 250 Myr (perfect eclipses), without interruption | His paper, p. 3.20 | Done: 307 and 256 Myr from his stated inputs (within 3%) |
| Solar models agree | Bahcall vs. MIST vs. Schröder & Smith | Papers in Articles/; data/mist/ | Done: radius within 0.6% (Schröder & Smith, solar age 7.13 Gyr); MIST matched by age, radius or luminosity gives T2 of 853–895 Myr against Bahcall's 881. The MIST grid track is not MIST's solar-calibrated model (see R10) |
| Earth's eccentricity sampling | Reproduces Figure 13 | Laskar 2008 | Done: peak position and heights match within the reading precision of the figure |
| Today's split of central eclipses (D6) | Central eclipses: 41.2% total, 7.4% hybrid, 51.4% annular (3,173 / 569 / 3,956; Five Millennium Canon, −1999 to +3000) | Espenak & Meeus 2006 (NASA/TP-2006-214141) | Done 27 Nov: the 1,571 central eclipses in a 1,000-year orbit run give 41.6% / 6.7% / 51.6%, within 0.7 percentage points in every class (sampling uncertainty ±1.3). Real central eclipses favour a close Moon, because its latitude window is wider; weighting all new Moons by that window gives the same result (results/eclipse_share_check.md) |

Published estimates appear only in the second row, as claims to *explain*. None of them is a target the model is tuned to match.

---

## 5. Uncertainties and alternatives to address in the paper

- **Recession history.** Expected to dominate; this is H1. In M5 it moves T2 by about 700 Myr (1.38–2.08 Gyr with E2), against 61–147 Myr for the eccentricity trend across D8's range.
- **Choice of solar model.**
- **Earth's eccentricity.** Chaos limits any prediction beyond about 50 Myr (Laskar et al. 2011), which is why M3 uses statistics.
- **The Moon's eccentricity trend.** Its size and even its sign are uncertain over hundreds of Myr. In M4 it moves T2 by 100–370 Myr at today's rate, comparable to the recession history (H1). Today's pumping comes mostly from the N2 tide (Williams & Boggs 2016), so it may not last. Daher et al. (2021) find the eccentricity nearly constant over the past 3 Gyr.
- **Loss of the oceans** in about 1–3 Gyr (Leconte et al. 2013; Wolf & Toon 2015) would largely stop tidal friction. This matters only if T2 exceeds about 1 Gyr **[Decision D7]**. *Inputs for H3, sourced 27 Nov:*
  - *Friction left after ocean loss:* f = 0.05 of today's. Williams & Boggs (2016), Section 5.3, put "~5 %" of today's 3.64 TW tidal dissipation in the solid Earth, and their Table 6 gives the solid body 5.2% of the M2 tide's imaginary Love number (0.0013 of 0.0250). Ray, Eanes & Lemoine (2001) is the observational source. This replaces the 3% assumed in hypothesis_scoping.py.
  - *When the oceans go:* about 1.1 Gyr if the runaway greenhouse sets in at about +10% solar flux (Leconte et al. 2013, 375 W m⁻²). About 2.0–2.2 Gyr if water loss follows Wolf & Toon (2015): significant at +19%, rapid at +21%. Dates use Bahcall's luminosity table *(my arithmetic)*.
  - *Caveats:* the oceans are lost over time, not instantly; the solid-Earth lag may change as Earth's spin slows; ocean tides may weaken as the oceans warm.
  - *Result (H3):* T2 is delayed by up to about 250 Myr if the oceans are gone by 1.1 Gyr, and by nothing if they last until that scenario's T2. The median T2 moves from 1,664 to 1,742 Myr..
- **"Possible" versus "observed".** T2 is when totality becomes geometrically impossible. The last eclipse that actually happens will come somewhat earlier, because it also needs the Moon to cross the Sun's path at the right moment. State this definition explicitly.
- **Input constants (checked against newer data, 26 Nov).** Swapping in each newer or competing value moves T2 by at most 17 Myr: the Sun's radius −7 to +2 Myr; k, the closest Moon, the mean distance and the Sun's age 1 Myr or less; the possible climate part of today's recession rate ±17 Myr. The recession history moves T2 by about 600 Myr, so the constants are not where the uncertainty lies (check_constants.py, results/constants_check.md). The one input still unconfirmed is the source of the 0.058 extreme (see M3).
- **Smaller effects:** the irregular edge of the Moon, refraction, and the offset between Earth and the Earth–Moon centre of mass. Bound each one with a quick estimate.

---

## 6. Decisions for you

These are research decisions, and the collaboration mark rewards making them yourself. Record each one and your reasoning in part D of the note.

| | Decision | Options | My recommendation |
|---|---|---|---|
| D1 | Headline result | Both T1 and T2, or T2 only | **Decided 27 Nov: both T1 and T2.** Both: the gap between them explains much of the disagreement |
| D2 | Recession uncertainty | Named scenarios with weights, or a continuous distribution | **Decided 26 Nov** (see below). Named scenarios. Suggestion after M5: S2, S3 and S4 equal weights, with S2's four supercontinents and S4's three levels sharing their group's weight. Report S1 as an upper bound with no weight, like the 0 cm/yr limit, because run backwards it reaches Earth 1.54 Ga ago and Davies et al. find every future average below today's. Report each scenario on its own as well *M6 (26 Nov): with this suggestion T2 has median 1,664 Myr (5–95%: 1,477–2,083); with S1–S4 equal, 1,600 Myr (1,254–2,078). The headline moves little, but the lower tail does.* |
| D3 | Defining T1 and T2 from the eccentricity statistics | E.g. T1 = totality impossible ≥1% of the time; T2 = possible ≤1% of the time | **Decided 27 Nov: 99% / 1% headline**, with the other definitions as sensitivity cases. 99% / 1% as the headline, with 95% / 5% and the 0 / 0.058 extremes as sensitivity cases. Thresholds rarer than 1% rely on the fit's tail, which Figure 13 shows is heavier than Laskar's simulations (M3, 26 Nov) |
| D4 | Include the window test? | Yes as a secondary result, or no | **Decided 28 Nov: dropped from the paper** (replaces the 27 Nov "for now"). Gonzalez (1999) stays as a reproduced published estimate; HW's record goes in the note. Yes. *Gonzalez's definition has now been applied (27 Nov). HW survives under both definitions, and reproducing his 250 Myr shows why it is short. Your call* |
| D5 | Target journal and article type (title already decided) | *Planetary Science Journal* article; *A&A* regular paper; *A&A* Letter | **Decided 27 Nov: *PSJ* article** (see below). *PSJ* article, with an *A&A* regular paper as the alternative; the *A&A* Letter is ruled out (4-page main body). Comparison from the journals' own pages, 27 Nov: see "Journal comparison" under Section 8 |
| D6 | Stretch work | Eclipse-share check, MIST check, Monte Carlo depth | **Decided 27 Nov: eclipse-share check run (done, see validation).** Do the MIST check; treat the eclipse-share check as optional *27 Nov: the MIST check and Monte Carlo depth are done. Eclipse-share check explained: classify today's eclipses as total, hybrid or annular from the orbit runs' Moon distances at new Moon and the Sun's distance through the year, then compare with the Five Millennium Canon (Espenak & Meeus 2006): 3,173 total, 569 hybrid and 3,956 annular among 11,898 eclipses, i.e. 41% total, 7% hybrid and 51% annular among central eclipses.* |
| D7 | Ocean-loss cutoff | Ignore it, or apply a cutoff scenario | **Decided 27 Nov: model it as H3**, a sensitivity scenario outside the headline, once the tidal friction left in the solid Earth has a source; until then, discuss it and lean on the H2 bound. Discuss it; model it only if T2 exceeds 1 Gyr. *Scoping on 26 Nov: with tides weakening with distance, T2 is 1.03–1.59 Gyr in every plausible scenario, so this condition is met. Losing the oceans by 1.0 Gyr would move T2 later by up to about 400 Myr (candidate H3)* *M5 (26 Nov): T2 is 1.38–2.08 Gyr in every recession history, so the condition is met.* *Sourced 27 Nov: friction after ocean loss 5% of today's (Williams & Boggs 2016); ocean loss at about 1.1–2.2 Gyr (Leconte et al. 2013; Wolf & Toon 2015). H3 can now be built.* *H3 built 27 Nov and survives (see H3).* |
| D8 | Plausible range of the Moon's eccentricity trend (M4) | (a) E2− to E2: Earth pumping between the textbook constant-Q ratio and today's measured ratio, with today's lunar damping; (b) E2− to E2+: the Moon's own tides may also fade away; (c) E0 to E2+: no net trend is also possible | **Decided 26 Nov: (a)** (see below). (a), with E2+ and E0 reported as sensitivity cases.<br>Reasons:<br>• the Moon's tidal damping is measured today, and switching it off would need the Moon to stop dissipating;<br>• no net trend needs pumping of K = 1.05, far below standard tidal theory (2.4–3.8);<br>• the backward look favours the lower half of the range.<br>**Caution:** (a) is the only range under which H1 survives. Decide on physical grounds, record your reasons before M6, and report the other ranges alongside |

**Decisions made so far**

| Date | Decision | Options considered | Reasons from the comparison (add your own for the note) |
|---|---|---|---|
| 26 Nov | Title: *The end of total solar eclipses on Earth: constraints from Earth–Moon tidal evolution, solar growth and orbital chaos* | (a) "When will Earth see its last total solar eclipse? Constraints from the tidal evolution of the Earth–Moon system and the evolving Sun"; (b) "Constraining the Final Epoch of Terrestrial Total Solar Eclipses: A Coupled Model of …", from the pasted plan; (c) two other variants | Covers both T1 and T2; names all three drivers, including Earth's eccentricity, which (a) omitted; avoids (b)'s "coupled model", which misdescribes a method whose effects are combined, not coupled; plainer than (b) |
| 26 Nov | D8: the plausible range of the Moon's eccentricity trend is E2− to E2 (Earth pumping K = 2.38–3.79, with today's lunar damping); E2+ and E0 are reported as sensitivity cases | (a) E2− to E2; (b) E2− to E2+; (c) E0 to E2+ | Today's lunar damping is measured, so removing it (E2+) is an extreme; no net trend (E0) needs pumping of K = 1.05, far below standard tidal theory (2.4–3.8); run backwards, E2− matches Daher et al.'s (2021) nearly constant past eccentricity. Chosen before M6. H1 survives only under (a), so the note must give the physical reasons and show (b) and (c) alongside |
| 26 Nov | D2: recession scenario weights. S2, S3 and S4 equal (S2's four supercontinents and S4's dissipation range share their group's weight); S1 reported as an upper bound with no weight; S1–S4 equal shown as a sensitivity case | Suggested weights; S1–S4 equal; a continuous distribution | Run backwards, S1 brings the Moon to Earth 1.54 Ga ago, and Davies et al. find every supercontinent future below today's dissipation, so S1 is a bound, like the 0 cm/yr limit. Headline T2: median 1,664 Myr (5–95%: 1,477–2,083). With S1–S4 equal, 1,600 Myr (1,254–2,078): the choice mainly moves the lower tail. Decided after seeing M6's results for both options; say so in the note |
| 27 Nov | D5: target journal and article type: *Planetary Science Journal* article | *PSJ* article; *A&A* regular paper; *A&A* Letter | Scope covers solar-system modelling. Tyler (2021), a core source, is a *PSJ* article and serves as the model for structure and length. No page limit, so M0–M7 and the validation fit in the main text. The AAS AI guidelines require a disclosure statement in the article, matching the note's collaboration record. The *A&A* Letter's 4-page main body is too small; an *A&A* regular paper was the alternative |
| 27 Nov | D1: headline gives both T1 and T2 | Both; T2 only | The published estimates split into the start of the end (T1-like: Meeus's 620 Myr, Gonzalez's 300) and the end itself (T2-like: Meeus's 1,210); the intermittent era is about as long as the continuous era before it |
| 27 Nov | D3: T1 and T2 defined at 99% / 1%, with 95% / 5%, 99.9% / 0.1% and the 0 / 0.058 extremes as sensitivity cases | 99% / 1%; 95% / 5%; 99.9% / 0.1%; eccentricity extremes | 0.058 is not a true maximum and its source is unconfirmed; thresholds rarer than 1% rest on the fit's tail, which is heavier than Laskar's simulations; the definition swings T2 by 317 Myr, which the paper must present as a choice, not an uncertainty |
| 27 Nov | D4: the window test (HW, M7) is left out of the paper for now | Include as a secondary result; leave out | Your choice; the results are kept in results/m7_results.md and can be added back after the draft. Revisions R17 and R18 can still appear in the note |
| 28 Nov | D4 (final): HW and the window test are dropped from the paper; Gonzalez's 250 Myr stays as a reproduced published estimate | Keep a short mention; drop | Keeps the paper on one question (T1, T2 and what controls them). The 5% figure is from press coverage, not the paper. The coincidence argument sits in a debate outside science. Three significance reasons remain (directions 10 and 6, the factor-of-five disagreement). HW was recorded before the results and survived, so the note reports that rather than leaving it out |
| 27 Nov | D7: ocean loss modelled as candidate H3 (sensitivity scenario), once the solid-Earth tidal friction has a source | Discuss only; model it | T2 (1.4–2.1 Gyr) overlaps the expected ocean-loss window (1–3 Gyr); the plan's own condition (T2 above 1 Gyr) is met; H3 was recorded before M5 and M6 (R8). Until the input is sourced, the Discussion uses the H2 bound |
| 27 Nov | D6: run the eclipse-share check; the MIST check and Monte Carlo depth were already done | Run it; skip it | It is the only check against today's real eclipses rather than extreme configurations. Result: within 0.7 percentage points of the Five Millennium Canon in every class |

---

## 7. Reading status

**Already in Articles/ (9):**
- Williams & Boggs 2016
- Farhat et al. 2022
- Tyler 2021
- Green et al. 2017
- Daher et al. 2021
- Bahcall et al. 2001
- Choi et al. 2016 (MIST)
- Laskar 2008
- Schröder & Smith 2008 (*MNRAS* 386, 155; added to the reading list)
- Gonzalez 1999 (PDF supplied 27 Nov; read and applied in M7)

**Still to obtain:**
- Davies et al. 2020 (open access)
- Lantink et al. 2022
- Meyers & Malinverno 2018
- Meeus 2003 (on ADS)
- Meeus 2002, the book (library copy)
- Laskar et al. 2004 (free on the A&A site; automated download was refused): confirm the eccentricity range
- Zhou et al. 2024 (open access): the PDF, for the tables and figures not in the full-text version already read
- Kiani Shahvandi 2025 (A&A Letter; automated access refused): whether its 1 mm/yr is inside the laser-measured rate

**For each core paper, record:** the values you use, with page or table numbers (they become Table 1 of the paper); any statement that supports or contradicts the plan; and whether it confirms its "Use for" note in reading-list.md.

**Citation search:** on ADS, list the papers citing Davies et al. (2020) and Tyler (2021), to confirm that nobody has already done this calculation.

---

## 8. Paper outline (target: *PSJ* article, D5)

1. **Abstract.** One paragraph, at most 250 words (AAS rule), plus 1–12 Unified Astronomy Thesaurus concepts. Candidates: Earth–moon system; Tidal interaction; Solar evolution; Solar eclipses; Orbital evolution. Check each against the thesaurus before use.
2. **Introduction.** The coincidence of the Sun's and Moon's sizes (as motivation only; the window test is not in the paper); the published estimates, including Gonzalez (1999), and why they disagree; links to directions 6 and 10; the contribution.
3. **Background.** Lunar recession (measurement, rock record, ocean-resonance models); the Sun's growth; orbital chaos.
4. **Methods.** Models M0–M6 (M7 only if D4 is revisited); Table 1 of inputs and sources.
5. **Validation.** Table 2 of checks, including today's eclipse split (D6); the figure reproducing published estimates, Gonzalez included.
6. **Results.** T1 and T2 under each scenario and combined; sensitivity ranking; ocean-loss scenario (H3, D7).
7. **Discussion.** Uncertainties, limitations, the "possible versus observed" distinction, and ocean loss bounded by H2.
8. **Conclusions.** The answer, its significance, and remaining questions.
9. **Back matter (AAS conventions).**
   - *Software:* numpy, scipy, matplotlib, cited per the AAS software policy. Archive this folder's code with a DOI (for example on Zenodo), and cite it.
   - *Data:* the digitised curves and result tables as machine-readable tables.
   - *AI disclosure statement* (required by the AAS guidelines, September 2026): name the tool and what it was used for (literature search, code, figures, drafting). Keep it consistent with part D of the note.
   - *Formatting:* AASTeX (Word also accepted), with line numbers in the submitted version.

**Planned figures:**
1. Geometry schematic.
2. Apparent sizes of the closest Moon and smallest Sun over time, for each scenario.
3. Recession scenarios through past and future, with the rock-record points.
4. Probability that totality is possible, over time, with T1 and T2 marked.
5. Tornado sensitivity chart.
6. Published estimates reproduced, labelled with their assumptions, including Gonzalez (1999).
7. ~~Window timeline compared with Gonzalez's claim~~ (dropped with HW, D4; results/m7_window.png stays in the folder).
8. Ocean loss: delay to T2 by ocean-loss time, and T2 with and without ocean loss (H3; results/h3_ocean_loss.png).

**Length:** *PSJ* sets no page limit (charges are per 350 words), so justify the length from representative *PSJ* articles. Tyler (2021) runs to 14 pages; pick one or two more *PSJ* modelling papers on the Earth–Moon system or solar-system dynamics to compare. Report proposed versus final length in part B of the note.

**Journal comparison (D5), 27 Nov.** These facts come from the journals' own pages: the *A&A* author guide and page-charges page, and the AAS *PSJ* scope, policy, charges and AI-guideline pages.

| | *PSJ* article | *A&A* regular paper | *A&A* Letter |
|---|---|---|---|
| Scope fit | "All aspects of investigation of the solar system", including modelling | Sections "Planets, planetary systems, and small bodies" and "Celestial mechanics and astrometry" | "A significant result or idea", fast-tracked |
| Length | No page limit; charged per 350 words. Tyler (2021) is 14 pages | Main body 12 pages, appendices 8 (from April 2025); extra pages €150–200 each | Main body strictly 4 pages, appendices 5. Farhat et al. (2022) uses 4 pages plus long appendices |
| Abstract | Unstructured, at most 250 words | Structured abstract encouraged (Aims, Methods, Results required if used; Context and Conclusions optional) | As for regular papers |
| Keywords | 1–12 Unified Astronomy Thesaurus concepts | At most 6, from the journals' common list | Same |
| Data | Data and software citation (AAS policy) | Data needed to reproduce results must be published, usually at the CDS | Same |
| AI use | A disclosure statement is required, naming the tool and what it did (AAS guidelines, September 2026) | Disclose at submission any use beyond language, coding or searching, naming the tool and its role (A&A statement, June 2026) | Same |
| Cost if submitted | Gold open access: $69.51 per 350 words plus $61.40 per figure or table (2026) | Free within the caps for first authors in A&A-sponsoring countries; otherwise €100–150 per page | Same |
| Fit for this paper | Good: room for M0–M7 and validation; Tyler (2021), a core source, is the model article; the AI disclosure matches the note's collaboration record | Good: the 12-page cap forces concision, with the orbit runs, digitisation and Gonzalez trace in appendices; the structured abstract shows the conventions clearly | Poor: a synthesis with seven models and validation does not fit 4 pages |


---

## 9. The research note

Use the four required headings (A–D). Keep these records as you go; they are hard to rebuild afterwards:
- **Prompt log.** Every prompt, verbatim, including follow-ups, grouped by stage. That includes every Claude Code and Codex session.
- **Revision log.** For each revision: the issue, how AI was used, the evidence or test, what you accepted or rejected, and how the analysis changed.
- **Hypotheses not in the paper.** HW was recorded on 26 Nov, before any results. It was tested in M7 and survived under both definitions (R17, R18), then set aside for focus (D4, 28 Nov). Say so in part D, so a reader does not take its absence as a hidden failure.

**Revisions that have already happened** (choose which to present; each needs *your* reasoning):

| # | Date | Issue | Evidence or test | Outcome |
|---|---|---|---|---|
| R1 | 14 Nov | Topic choice | Comparison against the marking scheme and sample directions | You redirected the list twice and chose the last eclipse |
| R2 | 14 Nov | Is there a gap? | Literature search; Meeus reproduced within 3% | No peer-reviewed estimate exists; adding the Sun's growth and a slower recession change the answer in opposite directions |
| R3 | 26 Nov | "Comparable significance" requirement | Guidelines, Section 1.1 | Topic tied to directions 6 and 10; window test added |
| R4 | 26 Nov | A pasted five-phase plan | Its Models A and B run: 633 and 466 Myr against its expected 570–600 and 250–380 | Structure kept; benchmark-based validation and untraceable inputs rejected |
| R5 | 26 Nov | Are the references real? | Crossref check of every DOI | Seven entries corrected; one unfindable reference dropped |
| R6 | 26 Nov | AI claim that the Sun's extra stretching pushes the dates later | Orbit integration | The effect is about 0.1% and in the opposite direction, so it was dropped; the tidal eccentricity trend took its place |
| R7 | 26 Nov | Your question: should the 0 cm/yr case appear in H2? | Recomputed the input swings over the plausible recession range; checked that more recession always ends totality sooner | H1's evidence had used an implausible endpoint and a flattering comparison; H1 now depends on the solar models agreeing. H2's 0 cm/yr limit made explicit, and its test made physically consistent |
| R8 | 26 Nov | Two proposed replacements for HW | Ocean-loss switch added to the recession model; flickering ratio computed with Laskar's distribution | Ocean loss affects only T2, and only if the oceans are gone within about 1.5 Gyr: kept as a candidate H3. The flickering claim's verdict depends on the threshold: moved to the results. HW kept for now |
| R9 | 26 Nov | Are the scoping scripts' solar inputs right? | Bahcall et al.'s Tables 1 and 2 read directly from the PDF while building M2 | The scoping scripts took the Sun's size at today's age from the 4.6 Gyr row: growth corrected to 3.9% / 8.4% (from 3.8% / 8.2%). The young Sun is 0.869 of today's size, not the 0.897 window_calculation.py used; M7 must use the full table |
| R10 | 26 Nov | Is the downloaded MIST track the Sun? | Compared the track header and its 4.57 Gyr values with Choi et al. (2016), Table 2 | No: the grid track starts with Y = 0.2703, Z = 0.0143, while MIST's calibrated Sun starts with Y = 0.2612, Z = 0.0150, and at 4.57 Gyr the track is 2.5% larger and 11% brighter. So it is compared at the same age and at the same evolutionary state. The solar-model spread is 42 Myr in T2 at today's rate, but about 400 Myr in H2's zero-recession limit |
| R11 | 26 Nov | Is 0.058 really Earth's maximum eccentricity, and which thresholds can be trusted? | M3: Laskar's (2008) fitted distribution checked against his Figure 13 | Eccentricity exceeds 0.058 about 3% of the time, and the fit's tail is heavier than his simulations above about 0.06. Recommendation for D3 changed to 99% / 1% as the headline, with rarer thresholds as sensitivity cases only |
| R12 | 26 Nov | Your question: are there newer values for the input constants? | Searched for newer sources for each constant; reran T1 and T2 with each one (check_constants.py) | No constant needs changing: the largest shift is ±17 Myr, from a possible climate part of today's recession rate (Kiani Shahvandi 2025). The Sun's radius is labelled as a nominal value with a measured range. Five newer rock-record points (Zhou et al. 2024; Fan et al. 2026; Eulenfeld & Heubeck 2023) added to M5's backward checks. The source of the 0.058 extreme could not be confirmed and is flagged |
| R13 | 26 Nov | Was R6's reversal itself right? | New orbit runs that hold the mean eccentricity fixed and measure distance by the mean motion (m4_orbit_runs.py) | No. R6's test held the *starting* eccentricity fixed, but the Sun's forcing of the eccentricity grows as the Moon recedes. With the mean eccentricity fixed, the stretching slightly *delays* the end (γ = −0.041; +30 Myr in T2 at today's rate). The original AI claim had the right direction. The effect is small, and it is now in the model |
| R14 | 26 Nov | How much does the Moon's eccentricity trend matter? | M4: today's rate split into Earth and Moon parts (Williams & Boggs 2016, Table 11) and tied to the tides; the closest approach's response taken from the orbit runs; a combined run showed the two orbit effects interact, so a third coefficient (δ) was added and fitted to two such runs | It moves T2 100–370 Myr later at today's rate, against 110–125 Myr in the scoping. H1 now survives only if the plausible range is E2− to E2. New decision D8 |
| R15 | 26 Nov | Can one constant dissipation level (S4) describe the past? | Backward runs fitted to all seven rock-record points, not just the original two | No: χ² = 114 for 3 degrees of freedom. The 1.2–1.6 Ga points need f = 0.59–0.68 and the 2.46–3.22 Ga points need 0.43, so dissipation has risen towards the present. S4 became a range (0.43 / 0.60 / 0.68). S1 is reported as an upper bound only |
| R16 | 26 Nov | With every input combined, which comes second after the recession history? | M6 tornado chart around a physical central case (S4), instead of M4's constant 3.83 cm/yr | The solar model, not the eccentricity trend. Its T2 swing grew from 42 Myr at today's rate (M2) to 144 Myr, because slower recession gives the Sun's growth longer to act. H1 still survives (27% against the 50% threshold). The paper's "where would better knowledge help" message should name solar models second |
| R17 | 26 Nov | Is the "5% window" about the same thing as HW's era? | M7: the window under our definition, and under a family of narrow definitions (average Moon and Sun sizes within ±X%) | No. Our era (total and annular both possible) is 59–73% of Earth's age. A window near 5% needs a ±1% match of the average sizes, and is centred 113–280 Myr in the past. At the time only the abstract was available; see R18 for the full paper |
| R18 | 27 Nov | What does Gonzalez (1999) actually claim, and why is his date short? | You supplied the PDF; his inputs were run through our model, then changed to ours one at a time | "Perfect" means the Moon at least 30″ larger than the Sun. The paper gives about 250 Myr of perfect eclipses without interruption, and no 5% figure (that is press coverage). His inputs reproduce his dates within 3%. Two errors nearly cancel: an extrapolated decline in the Moon's eccentricity (+322 Myr when removed) and an oversized maximum Moon (−250). Under his definition the window is still 32–40% of Earth's age even without interruption, so HW survives |
| R19 | 27 Nov | What tidal friction is left after the oceans are lost? | Searched the sources already held; Williams & Boggs (2016), Section 5.3 and Table 6 | The scoping had assumed 3% with no source. Williams & Boggs put about 5% of today's dissipation in the solid Earth (5.2% for the M2 tide), so H3 uses 5%. Ocean-loss timing (1.1–2.2 Gyr) taken from Leconte et al. (2013) and Wolf & Toon (2015). H3 then survived its pre-set test |
| R20–R22 | 28 Nov | Final audits: 1σ rock errors, Holmes's eccentricity rise, bibliography, Earth-eccentricity coupling | Reread the primary sources (Lantink et al. 2022; Meyers & Malinverno 2018); reran Holmes's setup; four orbit runs across Earth's eccentricity | Their numbers entered the paper but not the code |
| R23 | 29 Nov | Review by a separate Claude Code session: do the code and paper agree? | Checked each point against the two 2026 PDFs and reran every script | Saved R20–R22 into the code (1σ errors, Holmes 1,173 Myr, coupling 0.041 from new runs); added paper_numbers.py; fixed Fan, Q. et al., the solar-radius attribution, Table 4 residuals, Popinchalk's implied-Sun term, e_crit 0.0034, and the conclusion's tides-versus-Sun comparison. 121 tests pass |
| R24 | 29 Nov | Rebuild the PDF from the corrected LaTeX | Installed tectonic 0.17.0 (Homebrew); compiled research-paper.tex and checked every page | PDF rebuilt (20 pages, no TeX warnings). Tables 1–4 had run past the text margins: narrowed their text columns, split Table 3's last header over two rows, tightened Tables 2 and 4's column spacing, and moved the Holmes clause in Table 2 to Table 3's note a (also in the .md). Stopped one citation link splitting across pages and the last reference being stretched by column balancing |
| R25 | 29 Nov | Renumber the hypotheses now that the window hypothesis is out of the paper | Renamed H4 to H3 in the paper, code, outputs, plan and note; the old H3 is now HW (the window hypothesis) | The paper's hypotheses are H1–H3. run_h4.py is now run_h3.py (outputs results/h3_results.md and results/h3_ocean_loss.png, identical apart from the name); run_m7.py and results/m7_results.md call the old H3 the window hypothesis. The verbatim prompts keep their original wording, with a numbering note. 121 tests pass |
| R26 | 29 Nov | Background sections repeated numbers given elsewhere in the paper | Read Sections 2.2 and 2.3 against Tables 1, 2 and 4 and Sections 3.3 and 4.3; checked the BP2000 radii against `sun_bahcall2001` | Section 2.2's list of rock-record distances replaced by a summary pointing to Table 4. Section 2.3 cut from about 195 to 137 words: kept the BP2000 radius track (0.869 at the ZAMS, 1.0387 at +1 Gyr, 1.0836 at +2 Gyr, 1.166 at 8.0 Gyr), dropped the MIST compositions (given in Section 3.3, where Z was 0.01429 against 0.0143 here), the Schröder & Smith radii (Table 2) and their 1.37 R⊙ at 10 Gyr (beyond the solar table, used nowhere). Table 2's 'BP01' label is now 'BP2000', and Table 5's column spacing was narrowed so its caption stays inside the margins. No numbers or results changed |
| R27 | 29 Nov | The paper cited the plan's decision numbers (D2, D3, D8), which readers of the paper cannot look up | Found all 16 mentions in the text, tables and captions, and the figure labels written by run_m6.py and run_h3.py | Each mention removed or replaced by what the decision says ("headline weighting", "the plausible range"); the M6 and H3 figure titles and tornado labels no longer carry D numbers, and results/m6_results.md's tornado labels follow. The decision log in this plan keeps its numbers. No numbers changed; 121 tests pass |
| R28 | 29 Nov | Assemble the work for submission | Read the course guidelines: two documents (paper and note) with name, student ID and title, plus the supporting calculations, data or code | Added make_submission.py, which builds PHYS1002-submission/ (research-paper.pdf, research-note.pdf, paper/, notes/, code/, data/, results/, README.md) and its zip. The copied scripts look one folder up for data/ and results/; the 121 tests pass there, and scripts rerun there reproduce the submitted results. The paper's data statement now points to this archive. Published article PDFs and the 26 Nov review slides are left out |
| R29 | 30 Nov | The research note had fallen behind the 29 Nov changes | Read the note against the paper, the code and the test suite | Fixed K's upper bound (3.791 to 3.792, two places), four cross-references to Section D, the test count (121), the Claude Code dates (to 30 Nov) and the note's date. Recounted the paper with the new count_paper_words.py (prose 7,262 words; 63 references; 20 pages); the 28 Nov counts used an unrecorded tokenizer, so all counts were redone by one stated rule |
| R30 | 30 Nov | The note had no LaTeX source, unlike the paper | Converted research-note.md with pandoc into a standalone, hand-editable research-note.tex (article class, A4, Latin Modern); compared the old and new PDFs' text word by word | research-note.pdf is now built from research-note.tex with tectonic (15 A4 pages, no LaTeX warnings), and make_submission.py no longer needs pandoc. Edit the .md and .tex together, as for the paper |
| R31 | 30 Nov | The note was longer and more detailed than needed | Author's review of the note | Shortened at the author's direction: a plain summary of the topic's significance; the question's evolution without dates; PSJ justification without the conventions/AI-disclosure point; Claude Code recorded as the only AI tool; eight key prompts instead of twenty; three substantive revisions (formerly 2–4); the HW record and Appendix A removed; the note's ledger cut to 14 key rows without dates (this plan keeps the full ledger). Note now 9 pages |
| R32 | 30 Nov | Make the documents consistent on AI use | Author's direction: Claude Code was the only AI tool | Restored the PSJ conventions/AI-disclosure point in the note; the paper's AI disclosure now names Claude Code only; the plan's R4, R20–R22, R23 and file-list wording now match |
| R33 | 30 Nov | Gaps in the note found by asking the author | Four questions: writing prompts, who wrote the R23 review, ownership of D1–D8, the author's own checks | Added the writing-and-revision prompts (9–12) and the D1–D8 answer prompt, verbatim from the session log; R23 credited to a separate Claude Code session; a line on the author's own checks (reading key papers, inspecting figures and results). D1–D8 confirmed as the author's |
| R34 | 30 Nov | A second AI tool to disclose | Author's statement: Codex (OpenAI, GPT-6.2 Sol at the Extra High thinking level) was used to verify and scrutinize the AI-generated content | The note's Section C.1 now lists two tools, Claude Code for the research and writing and Codex for verification, replacing 'the only AI tool' (R32) |
| R35 | 30 Nov | Point readers to the interactive page and the code | Author's direction | The paper's Software and Data Availability section and the note's title block now link https://mistercommand.github.io/PHYS1002-last-solar-eclipses/ (the archive's index.html); the page's navigation bar and footer link the GitHub repository. Back matter recounted: 266 words, 11,780 in total |
| R36 | 30 Nov | Put the code repository at the top of both documents | Author's direction | The paper's page-1 header now reads 'PHYS1002 AI-Assisted Research Essay' and 'Code and data: https://github.com/MisterCommand/PHYS1002-last-solar-eclipses', replacing 'Formatted for The Planetary Science Journal' and AASTeX's 'Typeset using LaTeX twocolumn style' line; the note's title block adds the same link. Paper total recounted: 11,784 words |

---

## 10. Work sequence (fill in dates once you know the deadline)

| Phase | Work | Done when | Target date |
|---|---|---|---|
| P1 | Read the core papers; build the input table with page references; run the citation search | Every model input has a primary source and page | |
| P2 | Models M0–M4 and their checks | All M0–M4 checks pass, or each failure is explained | |
| P3 | Digitise the Davies and Tyler curves (e.g. with WebPlotDigitizer); scenarios M5 and backward checks | Every scenario agrees with the rock record or is rejected with reasons | Done 26 Nov (digitised by Claude; spot-check them) |
| P4 | Monte Carlo and sensitivity (M6); window test (M7) | Distributions of T1 and T2; tornado chart; window length | M6 and M7 done (Gonzalez's definition applied 27 Nov) |
| P5 | Journal survey (D5); draft the paper with figures | Full draft at the proposed length | |
| P6 | Note A–D; check that every reference supports its claim; final check of results | Every reference read for its claim; all checks re-run from a clean copy of the code | |

**Risks and fallbacks:**
- **Digitising fails.** No longer a risk: both curves were digitised and checked against the authors' own numbers (M5). If a spot-check disagrees, use Davies et al.'s OSF data (doi:10.17605/OSF.IO/8NEQ4).
- **The citation search finds prior work.** Reposition as an independent check, adding the uncertainty analysis and the window test.
- **Gonzalez's definition is stricter.** Apply it, and report the window under both definitions.
- **Time runs short.** The core result is M1–M6. M7 and the eclipse-share check are the first to cut.

---

## Files in this folder

| File | What it is |
|---|---|
| literature-review.md | First-pass literature review |
| reading-list.md | Peer-reviewed sources, verified against Crossref |
| scoping_calculation.py | Constant-rate scoping model; reproduces Meeus |
| window_calculation.py | When annular eclipses first became possible (scoping) |
| plan_check.py | Test of the pasted five-phase plan |
| perigee_feasibility.py | Orbit integrator and closest-Moon calibration; its +6% stretching test is superseded by m4_orbit_runs.py (R13) |
| hypothesis_scoping.py | Scoping numbers for H1 and H2, the flickering ratio and ocean loss |
| eclipse_model.py | **Models M0–M5 and M7** (M6 in run_m6.py): geometry, published-estimate reproductions and step-by-step traces, solar tracks, Earth's eccentricity statistics, the Moon's eccentricity trend and the Sun's stretching of its orbit, recession histories |
| run_m0_m2.py | Runs M0–M2 and writes results/m0_m2_results.md |
| test_eclipse_model.py | Validation checks for M0–M7 (`python3 -m pytest -q`) |
| results/m0_m2_results.md | Generated results report for M0–M2 |
| extract_mist_track.py | Extracts the solar track table from the MIST file (run with `python3 -I`) |
| data/mist/ | MIST 1.0 solar-mass track and its provenance (README.md) |
| data/mist_sun_track.csv | Solar radius and luminosity against age from MIST, used by M2 |
| run_m3.py | Runs M3 and writes results/m3_results.md plus two figures |
| results/m3_results.md | Generated results for M3: Figure 13 check, T1, T2 and flickering ratios |
| results/m3_eccentricity_pdf.png, results/m3_probability.png | M3 figures (eccentricity distribution; how often totality is possible) |
| m4_orbit_runs.py | Orbit runs: how the closest perigee (M4) and the farthest apogee (M7) depend on the Moon's mean eccentricity and distance (about 5 minutes) |
| data/m4_orbit_runs.csv | Results of the orbit runs; the model's beta, gamma and delta are fitted from it |
| run_m4.py | Runs M4 and writes results/m4_results.md plus a figure |
| results/m4_results.md | Generated results for M4: orbit-run fits, eccentricity scenarios, T1 and T2, H1 and H2 checks |
| results/m4_moon_eccentricity.png | M4 figure: the Moon's eccentricity by scenario; T2 against recession rate |
| digitise_tyler2021.py | Extracts and digitises Tyler (2021) Figure 6 (distance; month as a check) |
| data/davies2020_fig3.csv, data/tyler2021_fig6b.csv | Digitised dissipation (Davies et al. 2020) and distance (Tyler 2021) curves |
| data/README_digitised.md | How the two curves were digitised, and the checks against the papers' own numbers |
| run_m5.py | Runs M5 and writes results/m5_results.md plus a figure |
| results/m5_results.md | Generated results for M5: digitisation checks, rock-record fits, T1 and T2 by recession history, H1/H2/D7 checks |
| results/m5_recession_histories.png | M5 figure: recession histories with the rock record and T2 markers |
| run_m6.py | M6: Monte Carlo, tornado sensitivity ranking, H1 and H2 tests (about 10 seconds) |
| results/m6_results.md | Generated results for M6: distributions of T1 and T2, sensitivity ranking, H1 and H2 verdicts |
| results/m6_distributions.png, results/m6_tornado.png | M6 figures: distributions of T1 and T2; tornado chart |
| run_m7.py | M7: when annular eclipses began, the era of total and annular eclipses, narrow-definition windows, HW |
| results/m7_results.md | Generated results for M7 |
| results/m7_window.png | M7 figure: best-case and average Moon/Sun size ratios over time, with the era shaded |
| eclipse_share_check.py | Validation (D6): today's split of central eclipses into total, hybrid and annular, against the Five Millennium Canon |
| data/eclipse_share_newmoons.csv | Every new Moon in a 1,000-year orbit run: Moon and Sun distances, Moon's latitude |
| results/eclipse_share_check.md | Generated result of the eclipse-share check |
| run_h3.py | H3: ocean loss. T2 delay by ocean-loss time for every scenario, and a Monte Carlo with ocean loss (about 20 seconds) |
| results/h3_results.md, results/h3_ocean_loss.png | Generated H3 results and figure |
| m4_earth_e_runs.py, data/m4_earth_e_runs.csv | Orbit runs at four values of Earth's eccentricity: how the closest Moon at an aphelion eclipse depends on it (paper's limitations section; coefficient 0.041) |
| paper_numbers.py, results/paper_numbers.md | Every derived number the paper quotes that no model report prints (quantiles, K, Holmes and Popinchalk breakdowns, tides versus the Sun, coupling, ocean-loss figures) |
| make_paper_figures.py | Paper figures 1 and 2 (published estimates reproduced; probability over time) |
| research-paper.md, research-paper.tex, research-paper.pdf | The paper (PSJ format). The .md and .tex are the sources; rebuild the PDF after edits with `tectonic research-paper.tex` (R24) |
| research-note.md, research-note.tex, PHYS1002-submission/research-note.pdf | The research note (A–D), with the full revision ledger R1–R30. The .tex is the source of the PDF; the .md holds the same text (R30) |
| count_paper_words.py, results/paper_word_counts.md | Word counts of the paper by the categories in the note's Section B.3 (R29) |
| make_submission.py, PHYS1002-submission/, PHYS1002-submission.zip | Builds the submission: both PDFs, the paper source, the notes, the code, data and results in separate folders, a README, and a zip. Rerun after any edit (R28) |
| review-presentation.html | Step-by-step progress review (29 slides), 26 November 2026; slide 15 updated with the newer-data check |
| check_constants.py | Newer-data check: how much each input constant's alternative values move T1 and T2 |
| results/constants_check.md | Generated results of the newer-data check |
| Articles/ | Downloaded PDFs |
