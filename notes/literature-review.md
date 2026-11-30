# Literature review: when will Earth see its last total solar eclipse?

First pass, 14 November 2026. Every source in the reference list carries a tag showing how well it was checked. Numbers marked "my calculation" come from `scoping_calculation.py` in this folder.

## 1. Working title and question

**Working title.** When will Earth see its last total solar eclipse? An estimate with uncertainties from lunar recession, solar evolution and orbital chaos.

**Question.** Over what range of future dates does a total solar eclipse stop being possible anywhere on Earth, and which physical uncertainty controls that range?

**Two dates, not one.** Earth's orbit changes shape over roughly 100,000-year cycles, so totality will not end on a single day. It will first fail during the part of the cycle when Earth's orbit is nearly circular, return when the orbit is more elongated, and finally fail for good. I call these the *flicker date* (T1) and the *final date* (T2). Much of the disagreement in the literature comes from not saying which is meant.

**In scope.** The geometric condition for totality in the most favourable configuration; the Moon's recession, past and future; the Sun's growth on the main sequence; the range of Earth's orbital eccentricity; the shape of the Moon's orbit.

**Out of scope.** Predicting individual eclipses; eclipse frequency or duration at a given place; how the Moon formed; the Sun's red-giant phase.

## 2. Why the question is worth answering

1. The number quoted to the public ranges from 246 million to 1.2 billion years, with no error bars and no peer-reviewed source (Section 3).
2. The answer depends on two active research areas: how ocean tides dissipate energy as continents move, and how the Sun evolves. The eclipse date is a simple, concrete quantity that shows how much those uncertainties matter.
3. It bears on the old "coincidence" debate about why the Sun and Moon appear the same size during the era when observers exist (Gonzalez 1999). That argument needs the length of the total-eclipse window, which needs its end date.

## 3. Existing estimates

| Source | Kind of source | Result | Main assumptions | Limitation |
|---|---|---|---|---|
| Meeus (2002) | Book for advanced amateurs | Totals become intermittent from about 620 Myr; last one about 1,210 Myr | Constant recession of 3.8 cm/yr; perturbations of both orbits | No solar growth, according to Holmes's critique; constant rate; no uncertainty. I have not seen the book itself |
| Fienberg (2006) | Magazine Q&A | "More than 600 million years" for the simple version; cites Meeus for the rest | Closest Moon 33.5′ across, smallest Sun 31.5′; perigee must grow about 23,000 km at 3.8 cm/yr | Observer at Earth's centre |
| Holmes (undated) | Personal web page | Totals "endangered" after about 650 Myr, impossible after about 1,170 Myr | Future recession 1.3 cm/yr; Sun 10% larger in 1.1 Gyr; lunar eccentricity rising 0.0143 per Gyr | Not reviewed; the 1.3 cm/yr figure is not traceable |
| Odenwald (2024) | Blog | 246 Myr, revised from 700 Myr once solar growth was added | About 3 cm/yr; Yonsei–Yale solar models; polynomial fits | The fitted solar slope is 8.9% per Gyr, roughly double the 5% per Gyr quoted in the same post (my calculation) |
| Popinchalk (2024) | arXiv preprint labelled "April Fools Day" | About 380 Myr | Linear 3.8 cm/yr; mean eccentricities 0.017 and 0.0549 | The method evolves only the Moon's orbit and uses average rather than extreme configurations |
| Gonzalez (1999) | *Astronomy & Geophysics* feature (RAS magazine) | Total eclipses without interruption for up to about 300 Myr; "perfect" eclipses (Moon at least 30″ larger than the Sun) for about 250 Myr; intermittent totality after that | Recession 3.82 cm/yr, constant; Sun's diameter +6 cm/yr; Moon's maximum size 35′11″; the Moon's mean eccentricity falling by 1.6×10⁻⁸ per century, extrapolated | The eccentricity decline is a short-term fit, extrapolated over 10⁸ yr; the maximum Moon is about 1′ too large. The two nearly cancel (M7 reproduces his dates within 3%). The "5% of Earth's age" often attributed to him is not in the paper |
| Benningfield (2024) | *Eos* feature with expert interviews | Repeats Meeus's 620 Myr and 1.2 Gyr | None new | Experts stress that the recession rate varies; no new estimate |

**Result of the search.** I found no peer-reviewed journal article that derives this date. Three web searches, one of them extended, returned only the sources above and news articles that repeat them. Popinchalk (2024) states that the effect of the changing lunar orbit on total eclipses "has not been studied thoroughly". This is not yet proof of absence: a citation search on ADS or Google Scholar is still needed (Section 9).

## 4. The physics behind the answer

### 4.1 What totality requires

A total eclipse needs the Moon to look larger than the Sun. The most favourable case combines the Moon at its closest, Earth at its farthest from the Sun, and an observer with the Moon overhead, who is one Earth radius closer to it.

- Seen from Earth's centre, the closest Moon is about 6% wider than the smallest Sun (33.5′ against 31.5′; Fienberg 2006). For an observer under the Moon the margin is about 8% (my calculation). Whether an estimate includes that extra 2% moves the answer by well over 100 Myr.
- Meeus (2003) computed today's most favourable configuration rigorously and obtained a maximum totality of 7 min 32 s. He also showed that the Moon's very closest approaches (356,371 km) occur when Earth is near the Sun, so they cannot coincide with the smallest Sun. The closest Moon at the record aphelion eclipse of 2186 will be 357,345 km.
- The Moon's edge is rough. Because sunlight leaks through lunar valleys, eclipse calculations use a slightly smaller lunar radius for totality (k = 0.272274 rather than 0.272508; Meeus 2003).
- Over 5,000 years of computed eclipses, 26.7% are total, 33.2% annular, 4.8% hybrid and 35.3% partial (Espenak & Meeus 2006). Any model of the future should reproduce these present-day proportions.
- The exact radius of the Sun is debated at the level of a few parts in 10,000 (IAU 2015 Resolution B3; Quaglia et al. 2021). That is negligible beside the other uncertainties here.

### 4.2 The Moon's recession

**Measurement.** Laser ranging to reflectors left on the Moon gives a recession of 38.2 ± 0.7 mm/yr (Dickey et al. 1994), refined to about 38.3 mm/yr (Williams & Boggs 2016; Tyler 2021 quotes 3.830 ± 0.008 cm/yr). Kiani Shahvandi (2025) reports that climate change has added about 1 mm/yr since 1900, which shows how sensitive the rate is to the state of the oceans.

**The rate cannot be constant.** Run backwards at today's rate, the Moon would have been at Earth about 1.4–1.5 billion years ago, far less than its 4.5-billion-year age (Farhat et al. 2022; press coverage of Lantink et al. 2022). Today's rate must therefore be unusually high.

**Geological record.** Sediments that record astronomical cycles give the Earth–Moon distance at earlier times: 340,900 km at 1.4 billion years ago (Meyers & Malinverno 2018) and 321,800 ± 6,500 km at 2.46 billion years ago (Lantink et al. 2022). These imply average rates of 3.1 and 2.5 cm/yr since then (my arithmetic), both below today's. Wu et al. (2024) extend the record across the last 650 Myr.

**Models.** Ocean tides do most of the work, and they are strongest when an ocean basin resonates with the tidal period.
- Green et al. (2017) found tidal dissipation "far below present levels" for most of the last 252 Myr.
- Daher et al. (2021) integrated the system back 4.5 billion years using realistic ocean tide models for several past continental layouts.
- Tyler (2021) argued that resonance in the ocean response has controlled the whole history.
- Farhat et al. (2022) built a physical model that matches both the Moon's age and today's rate, through a series of resonance crossings.

**The future.** Davies, Green & Duarte (2020) simulated tides for four possible future supercontinents over the next 250 Myr. Global dissipation ranged from about 15% to 215% of today's and was mostly below it; the Amasia scenario averaged about 70%. They held the Moon's orbit fixed and did not convert their results into a recession history. In Benningfield (2024), Green expects dissipation to fall within 5–10 Myr, Tyler's model predicts at least one more major resonance, and Waltham calls forecasts beyond a few tens of Myr speculative.

**What is contested.** The models agree that resonances control the rate but differ on when they occurred. For the future the answer depends on which supercontinent forms.

### 4.3 The Sun's growth

Standard solar models show the Sun slowly brightening and expanding as it converts hydrogen to helium (Sackmann et al. 1993). The table in Bahcall et al. (2001) gives a radius 3.9% larger in 1 Gyr and 8.4% larger in 2 Gyr (my interpolation; corrected 26 Nov from 3.8% and 8.2%, which came from a normalisation slip in the scoping script). Meeus appears to have left this out; Odenwald and Holmes included it with different rates. Differences between solar models should be small compared with the tidal uncertainty, but that needs checking against a second model.

### 4.4 Orbital shapes and chaos

- Earth's eccentricity is 0.0167 today, will fall to 0.0023 around AD 29,500 (Meeus 2003), and ranges up to about 0.06 over long cycles (Laskar et al. 2004).
- The Solar System is chaotic. Orbital solutions cannot be trusted as predictions beyond about 50–60 Myr (Laskar et al. 2011; Hoang et al. 2021), so on the timescale of this question only statistical statements are possible. Laskar (2008) provides probability distributions for the eccentricities of the terrestrial planets over 5 Gyr.
- The Moon's eccentricity averages 0.0549 but is pushed between about 0.026 and 0.0775 by the Sun, and tides change it slowly. I have only a secondary source for the size of that trend (Holmes).

### 4.5 The far-future Earth

Climate models place the loss of Earth's oceans between roughly 1 and 3 billion years from now, depending on assumptions (Gómez-Leal et al. 2018 discuss the water-loss timescales; a search summary of that paper quoted 2.84 Gyr for complete loss, which I have not confirmed in the text). Benningfield (2024) notes that Earth is likely to be uninhabitable before Meeus's final date. Without oceans, most tidal friction stops. This matters only if the final date turns out to exceed about 1 Gyr.

## 5. Critical synthesis: why the estimates disagree

1. **They answer different questions.** Popinchalk uses average orbits, Fienberg an observer at Earth's centre, Meeus the true extremes. Only Meeus separates the flicker date from the final date.
2. **Two neglected effects pull in opposite directions.** Solar growth brings the date forward. A recession slower than today's, which both the geological record and the future-tide simulations suggest, pushes it back. No estimate treats both with traceable inputs.
3. **None gives an uncertainty,** and none uses the tidal modelling published since 2017 or the statistics of orbital chaos.
4. **Some contain internal inconsistencies,** such as the solar slope in Odenwald (2024).

**A reconstruction of Meeus's numbers.** A one-line geometric model with his reported assumptions (3.8 cm/yr, no solar growth, observer under the Moon) gives 636 Myr when Earth's orbit is circular and 1,249 Myr when its eccentricity is 0.058. Meeus's figures are 620 and 1,210 Myr. Agreement within 3% suggests his two dates simply bracket the range of Earth's eccentricity. This is my inference and must be confirmed against the book.

## 6. The gap and the proposed contribution

**Gap.** There is no peer-reviewed estimate of the flicker and final dates that (a) combines lunar recession, solar growth and eccentricity statistics, (b) uses the future-tide scenarios, and (c) states uncertainties.

**Proposed contribution.** Probability distributions for both dates, from a Monte Carlo over:
- future recession histories built from the Davies et al. scenarios and the geological mean rates;
- at least two solar models;
- the statistical range of Earth's eccentricity;
- the extremes of the Moon's orbit.

The second output is a ranking of which input contributes most to the spread.

**Closest existing work.** Meeus (2002). The proposed work differs by adding solar growth, a variable recession rate, stated uncertainties and a sensitivity ranking, and by being reproducible from published inputs.

## 7. Scoping calculation (preliminary, not a result)

Million years until totality becomes impossible, for an observer under the Moon:

| Recession rate | Sun | Circular orbit (flicker date) | Today's eccentricity | Eccentricity 0.058 (final date) |
|---|---|---|---|---|
| 3.8 cm/yr | Fixed | 636 | 812 | 1,249 |
| 3.8 cm/yr | Grows | 467 | 594 | 893 |
| 2.5 cm/yr | Grows | 624 | 786 | 1,172 |
| 1.9 cm/yr | Grows | 733 | 919 | 1,368 |
| None | Grows | 1,609 | 1,987 | 2,827 |

What this suggests:
- Adding solar growth to Meeus's assumptions moves his window from roughly 620–1,210 Myr to roughly 470–890 Myr.
- Using the 2.5 cm/yr geological average instead of today's rate moves it back to roughly 620–1,170 Myr, close to where Meeus started. The two corrections nearly cancel, which may be why his figure has survived.
- Even if recession stopped today, the Sun alone would end totality within about 1.6–2.8 Gyr. The answer is therefore bounded above.
- The recession history is the largest unknown.

Simplifications: constant recession rate within each row; the Moon's closest distance grows in proportion to its mean distance; maximum eccentricity fixed at 0.058; no trend in the Moon's eccentricity. With the textbook assumptions (observer at Earth's centre, 3.8 cm/yr, fixed Sun) the model gives 632 Myr, matching Fienberg's "more than 600".

## 8. Validation targets drawn from the literature

- Reproduce Meeus's 620 and 1,210 Myr under his assumptions (done to within 3%).
- Reproduce today's proportions of total, annular and hybrid eclipses (Espenak & Meeus 2006) and the maximum totality of 7 min 32 s (Meeus 2003).
- Any recession history used must pass through 340,900 km at 1.4 billion years ago and 321,800 ± 6,500 km at 2.46 billion years ago.
- Compare solar growth between Bahcall et al. (2001) and one independent model.

## 9. Still to check

- Read the relevant chapter of Meeus (2002) in a library copy. Everything attributed to it here is second-hand.
- Run a citation search on ADS and Google Scholar for papers citing Meeus (2002) and Davies et al. (2020), to confirm no journal article has done this.
- Read the full texts of Tyler (2021), Farhat et al. (2022) and Daher et al. (2021) for any forward projections. I saw abstracts only.
- Extract Earth's eccentricity distribution from Laskar (2008).
- Find a primary source for the long-term trend in the Moon's eccentricity (start with Williams & Boggs 2016).
- Confirm page and article numbers for references tagged [memory].

## References

Bibliographic details of every DOI-bearing reference were checked against Crossref on 26 November 2026; see reading-list.md for the verified list. Tags: **[read]** I read the source text. **[abstract]** I saw the abstract, record or a search summary of the paper. **[secondary]** known only through another source. **[memory]** bibliographic detail recalled, not checked.

**Direct estimates**
- Benningfield, D. 2024, "The End of the Eclipse", *Eos*, 26 March 2024. https://eos.org/features/the-end-of-the-eclipse [read]
- Fienberg, R. T. 2006, "When will the last total solar eclipse occur?", *Sky & Telescope*, 24 July 2006. https://skyandtelescope.com/astronomy-resources/astronomy-questions-answers/when-will-the-last-total-solar-eclipse-occur [read]
- Holmes, S. undated, "The Extinction of Total Solar Eclipses". https://www.drivehq.com/web/FreeHostSpace/steveholmes/dwrntm/recess/tides4a.htm [read]
- Meeus, J. 2002, *More Mathematical Astronomy Morsels* (Richmond, VA: Willmann-Bell). [secondary: Fienberg 2006; Benningfield 2024; Holmes]
- Odenwald, S. 2024, "The Last Total Solar Eclipse…Ever — Updated", Astronomy Cafe blog, 28 February 2024. https://sten.astronomycafe.net/lasttotaleclipseupdate/ [read]
- Popinchalk, M. 2024, "Species Syzygy: Which Animal Has Seen the Most Total Solar Eclipses?", arXiv:2403.20175. Not peer reviewed. [read]

**Eclipse geometry**
- Espenak, F., & Meeus, J. 2006, *Five Millennium Canon of Solar Eclipses: −1999 to +3000*, NASA/TP-2006-214141. Statistics from https://eclipse.gsfc.nasa.gov/SEcat5/SEcatalog.html [abstract; report number from memory]
- IAU 2015 Resolution B3 on nominal solar and planetary values. https://www.pas.rochester.edu/~emamajek/IAU/IAUres_B3.pdf [abstract]
- Meeus, J. 1982, J. Br. Astron. Assoc., 92, 124. [secondary: Popinchalk 2024]
- Meeus, J. 2003, "The maximum possible duration of a total solar eclipse", J. Br. Astron. Assoc., 113, 343. https://articles.adsabs.harvard.edu/pdf/2003JBAA..113..343M [read]
- Quaglia, L., et al. 2021, "Estimation of the Eclipse Solar Radius by Flash Spectrum Video Analysis", arXiv:2107.09416. [abstract]

**Lunar recession: measurement and record**
- Dickey, J. O., Bender, P. L., Faller, J. E., et al. 1994, "Lunar laser ranging: a continuing legacy of the Apollo program", Science, 265, 482–490. doi:10.1126/science.265.5171.482 [secondary]
- Kiani Shahvandi, M. 2025, "Detection of a climate-induced increase in the lunar recession rate", A&A, 700, L18. [abstract]
- Lantink, M. L., et al. 2022, PNAS, 119, e2117146119. [abstract]
- Meyers, S. R., & Malinverno, A. 2018, "Proterozoic Milankovitch cycles and the history of the solar system", PNAS, 115, 6363–6368. doi:10.1073/pnas.1717689115 [abstract]
- Williams, J. G., & Boggs, D. H. 2016, "Secular tidal changes in lunar orbit and Earth rotation", Celest. Mech. Dyn. Astron., 126, 89. [abstract]
- Wu, H., Malinverno, A., Meyers, S. R., et al. 2024, "A 650-Myr history of Earth's axial precession frequency and the evolution of the Earth-Moon system derived from cyclostratigraphy", Science Advances, 10, eado2412. doi:10.1126/sciadv.ado2412 [secondary]

**Lunar recession: models and the future**
- Daher, H., et al. 2021, "Long-term Earth–Moon evolution with high-level orbit and ocean tide models", JGR Planets, 126, e2021JE006875. [abstract]
- Davies, H. S., Green, J. A. M., & Duarte, J. C. 2020, "Back to the future II: tidal evolution of four supercontinent scenarios", Earth Syst. Dynam., 11, 291. https://doi.org/10.5194/esd-11-291-2020 [read]
- Farhat, M., Auclair-Desrotour, P., Boué, G., & Laskar, J. 2022, "The resonant tidal evolution of the Earth–Moon distance", A&A, 665, L1. arXiv:2207.00438 [abstract]
- Green, J. A. M., Huber, M., Waltham, D., et al. 2017, "Explicitly modelled deep-time tidal dissipation and its implication for Lunar history", Earth Planet. Sci. Lett., 461, 46–53. doi:10.1016/j.epsl.2016.12.038 [abstract]
- Tyler, R. H. 2021, "On the tidal history and future of the Earth–Moon orbital system", Planet. Sci. J., 2, 70. [abstract]

**The Sun and the far-future Earth**
- Bahcall, J. N., Pinsonneault, M. H., & Basu, S. 2001, ApJ, 555, 990. arXiv:astro-ph/0010346 [read: Table 1]
- Sackmann, I.-J., Boothroyd, A. I., & Kraemer, K. E. 1993, "Our Sun. III. Present and future", ApJ, 418, 457. [abstract]
- Gómez-Leal, I., Kaltenegger, L., Lucarini, V., & Lunkeit, F. 2018, "Climate sensitivity to carbon dioxide and the moist greenhouse threshold of Earth-like planets under an increasing solar forcing", ApJ, 869, 129. doi:10.3847/1538-4357/aaea5f [abstract]

**Orbital dynamics**
- Hoang, N. H., Mogavero, F., & Laskar, J. 2021, "Chaotic diffusion of the fundamental frequencies in the Solar System", A&A, 654, A156. doi:10.1051/0004-6361/202140989 [abstract]
- Laskar, J. 2008, "Chaotic diffusion in the Solar System", Icarus, 196, 1. arXiv:0802.3371 [abstract]
- Laskar, J., Fienga, A., Gastineau, M., & Manche, H. 2011, "La2010: a new orbital solution for the long-term motion of the Earth", A&A, 532, A89. arXiv:1103.1084 [abstract]
- Laskar, J., Robutel, P., Joutel, F., et al. 2004, A&A, 428, 261. [secondary: Popinchalk 2024]

**Context**
- Gonzalez, G. 1999, "Wonderful eclipses", Astron. Geophys., 40, 3.18. https://doi.org/10.1093/astrog/40.3.3.18 [read: PDF in Articles/]
