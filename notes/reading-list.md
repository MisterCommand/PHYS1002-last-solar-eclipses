# Peer-reviewed reading list: the end of total solar eclipses

Compiled 26 November 2026, and updated the same day with a check for newer data on the model's input constants (eight entries added, one of them a preprint; six updated; effects in `results/constants_check.md`). **Every DOI below was checked against Crossref on that date**, confirming that the article exists and that its authors, title, journal, volume, pages and year are as listed. That covers half of guideline Section 1.4. The other half, confirming that each paper supports the claim you cite it for, depends on reading it, so each entry shows how much of it has been read so far:

- **Read**: full text or the relevant table read in this project.
- **Abstract**: only the abstract or a summary seen.
- **Not yet**: the "Use for" note comes from general knowledge of the paper and must be confirmed when you read it.

PDFs of nine of these papers are in `Articles/`. Priority: start with the 12 core papers. They supply every model input and validation target in the plan.

---

## 1. Core papers (read in full first)

**Present recession rate**
1. Williams, J. G., & Boggs, D. H. 2016, "Secular tidal changes in lunar orbit and Earth rotation", *Celestial Mechanics and Dynamical Astronomy*, 126, 89–129. doi:10.1007/s10569-016-9702-3
   *Use for:* the laser-measured recession rate (38.30 ± 0.08 mm/yr) and the tidal eccentricity rate ((1.50 ± 0.10)×10⁻¹¹ per year, which can be negative during slow-recession eras). M4 uses Table 11, solution D: the eccentricity rate splits into +20.74×10⁻¹² per year from Earth tides and −5.72×10⁻¹² from tides in the Moon. Section 9 ("Comments") says the Moon's negative part is about a quarter of the Earth's positive part, and the lunar eccentricity is 0.0549 (constants table). *Content:* abstract, Table 11 and the discussion of the eccentricity rate read from the PDF.

**Why today's rate is unusual, and the tidal history**

2. Farhat, M., Auclair-Desrotour, P., Boué, G., & Laskar, J. 2022, "The resonant tidal evolution of the Earth–Moon distance", *A&A*, 665, L1. doi:10.1051/0004-6361/202243445
   *Use for:* a physical tidal history that matches both the Moon's age and today's rate through ocean resonances. It is also a model for the A&A Letter article type. *Content:* abstract.
3. Tyler, R. H. 2021, "On the tidal history and future of the Earth–Moon orbital system", *Planetary Science Journal*, 2, 70. doi:10.3847/PSJ/abe53f
   *Use for:* resonance control of the recession rate, plus a 4.5 Gyr forward integration (Fig. 6): dissipation keeps declining for the next couple of billion years. Recession scenario S3, using Figure 6B (distance) digitised by digitise_tyler2021.py. The model is fitted to the geological record and says today's rate (about 3.8 cm/yr) "must, however, be high in comparison with the average" (Sect. 1). It is also a model for a PSJ article. *Content:* read (introduction and future section).
4. Green, J. A. M., Huber, M., Waltham, D., et al. 2017, "Explicitly modelled deep-time tidal dissipation and its implication for Lunar history", *Earth and Planetary Science Letters*, 461, 46–53. doi:10.1016/j.epsl.2016.12.038
   *Use for:* dissipation well below today's for most of the last 252 Myr, which supports a lower long-term rate. *Content:* abstract.

**Future tides: the inputs for Model D**

5. Davies, H. S., Green, J. A. M., & Duarte, J. C. 2020, "Back to the future II: tidal evolution of four supercontinent scenarios", *Earth System Dynamics*, 11, 291–299. doi:10.5194/esd-11-291-2020
   *Use for:* global tidal dissipation relative to today for four future supercontinents over 250 Myr. The Moon's orbit was held fixed, so these numbers can be combined with the distance scaling. Figure 3 "Total" curves (M2 only, relative to their 2.2 TW present-day model) digitised for scenario S2 (data/davies2020_fig3.csv). *Content:* read (HTML full text; Figure 3 digitised).

**Validation points from the rock record**

6. Lantink, M. L., Davies, J. H. F. L., Ovtcharova, M., et al. 2022, "Milankovitch cycles in banded iron formations constrain the Earth–Moon system 2.46 billion years ago", *PNAS*, 119, e2117146119. doi:10.1073/pnas.2117146119
   *Use for:* Earth–Moon distance of 321,800 ± 6,500 km at 2.46 billion years ago, which the backward model run must match. *Content:* abstract.
7. Meyers, S. R., & Malinverno, A. 2018, "Proterozoic Milankovitch cycles and the history of the solar system", *PNAS*, 115, 6363–6368. doi:10.1073/pnas.1717689115
   *Use for:* Earth–Moon distance of about 340,900 km at 1.4 billion years ago, a second validation point. *Content:* abstract (the distance was seen only in press coverage, so confirm it in the paper).

**The Sun's growth**

8. Bahcall, J. N., Pinsonneault, M. H., & Basu, S. 2001, "Solar models: current epoch and time dependences, neutrinos, and helioseismological properties", *ApJ*, 555, 990–1012. doi:10.1086/321493
   *Use for:* solar radius against age, 3.9% larger in 1 Gyr and 8.4% in 2 Gyr (its Table 1; full table, ages 0–8 Gyr, transcribed into eclipse_model.py). *Content:* read (Table 1).
9. Choi, J., Dotter, A., Conroy, C., et al. 2016, "MESA Isochrones and Stellar Tracks (MIST). I. Solar-scaled models", *ApJ*, 823, 102. doi:10.3847/0004-637X/823/2/102
   *Use for:* an independent solar track to test sensitivity to the choice of solar model. The 1.0 solar-mass v1.2 track is in `data/mist/`. Note that its grid composition (Y = 0.2703, Z = 0.0143) differs from the solar-calibrated model in their Table 2 (Y = 0.2612, Z = 0.0150). *Content:* read (Section 4.1 and Table 2).

**Earth's orbital eccentricity over billions of years**

10. Laskar, J. 2008, "Chaotic diffusion in the Solar System", *Icarus*, 196, 1–15. doi:10.1016/j.icarus.2008.02.017
    *Use for:* the Rice-distribution fit to Earth's eccentricity over 5 Gyr (Table 6, row N = 3), used in Model M3. *Content:* read (Table 6 and Section 5.1).

**Eclipse geometry**

11. Meeus, J. 2003, "The maximum possible duration of a total solar eclipse", *Journal of the British Astronomical Association*, 113, 343–348. ADS 2003JBAA..113..343M (no DOI; not in Crossref)
    *Use for:* the closest Moon possible when Earth is at aphelion (357,345 km), the lunar radius used for totality (k = 0.272274), and the incompatibility of extreme perigee with aphelion. *Content:* read. *Note:* a society journal; confirm that its papers are refereed before calling it peer-reviewed.

**The "narrow window" claim (for the window test)**

12. Gonzalez, G. 1999, "Wonderful eclipses", *Astronomy & Geophysics*, 40, 3.18–3.20. doi:10.1093/astrog/40.3.3.18
    *Use for:* the "narrow window" claim and its definition, paraphrased here:
    - **Definition:** a "perfect eclipse" has the Moon at least 30″ larger than the Sun (p. 3.20), hiding the photosphere but not the chromosphere. His example, 24 October 1995, was 45″ larger (p. 3.18).
    - **His dates:** total eclipses without interruption for up to about 300 Myr; perfect eclipses for about 250 Myr; intermittent totality afterwards, when Earth's orbit is more eccentric. Mean sizes become equal in about 150 Myr.
    - **His inputs:** recession 3.82 cm/yr; the Sun's diameter +6 cm/yr (Sackmann et al. 1993); the Moon's maximum size 35′11″; the Moon's mean eccentricity falling by 1.6×10⁻⁸ per century (Simon et al. 1994).
    - **Not in the paper:** the "5% of Earth's age" figure comes from press coverage only.
    - **Reproduced in M7** within 3%.

    *Content:* read (full text, PDF in Articles/). An RAS magazine feature rather than a refereed research paper.

---

## 2. Supporting papers

**Recession: measurement and synthesis**
- Dickey, J. O., Bender, P. L., Faller, J. E., et al. 1994, "Lunar laser ranging: a continuing legacy of the Apollo program", *Science*, 265, 482–490. doi:10.1126/science.265.5171.482. *Use for:* the classic laser-ranging rate (38.2 ± 0.7 mm/yr). *Content:* not yet.
- Williams, J. G., Turyshev, S. G., & Boggs, D. H. 2014, "The past and present Earth–Moon system: the speed of light stays steady as tides evolve", *Planetary Science*, 3, 2. doi:10.1186/s13535-014-0002-5. *Use for:* recession rate and tidal parameters; reports an earlier fit of 38.08 ± 0.19 mm/yr for the DE430 ephemeris, older than Williams & Boggs (2016). *Content:* not yet (the value seen in a search snippet).
- Ray, R. D., Eanes, R. J., & Lemoine, F. G. 2001, "Constraints on energy dissipation in the Earth's body tide from satellite tracking and altimetry", *Geophysical Journal International*, 144, 471–480. doi:10.1046/j.1365-246x.2001.00356.x (checked against Crossref).
  - *Use for:* the observational basis for tidal dissipation in the solid Earth, the friction that would remain after the oceans are lost (H3). Williams & Boggs (2016) cite it.
  - Their Table 6 gives the solid body 5.2% of the M2 tide's imaginary Love number (0.0013 of 0.0250). Their Section 5.3 puts "~5 %" of today's 3.64 TW dissipation in the solid Earth.
  - *Content:* not yet (the numbers above come from Williams & Boggs).
- Bills, B. G., & Ray, R. D. 1999, "Lunar orbital evolution: a synthesis of recent results", *Geophysical Research Letters*, 26, 3045–3048. doi:10.1029/1999GL008348. *Use for:* combining laser-ranging, satellite and geological constraints. *Content:* not yet.
- Kiani Shahvandi, M. 2025, "Detection of a climate-induced increase in the lunar recession rate", *A&A*, 700, L18. doi:10.1051/0004-6361/202555498. *Use for:* evidence that the rate responds to the state of the oceans. The abstract attributes "an additional lunar recession of ∼1 millimeter per year" since 1900 to climate change, on top of a background of about 38.3 mm/yr. Whether that 1 mm/yr is inside the laser-measured 38.30 is not clear from the abstract, so the model treats it as ±1 mm/yr: ±17 Myr in T2 at a constant rate. *Content:* abstract (full text refused to automated access; read it yourself).
- Kiani Shahvandi, M. 2026, "A method for quantifying paleoenvironmental impacts on lunar recession and the Moon's age", *ApJ*, 997, 248. doi:10.3847/1538-4357/ae274f. *Use for:* sea-level change added a long-term recession of about 0.84 mm/yr over the past 1 Gyr (about 808 km in all); still cites 38.3 mm/yr (Williams & Boggs 2016) as the current value. Relevant to the recession scenarios in M5. *Content:* abstract and introduction read.

**Recession: the geological record**
- Williams, G. E. 2000, "Geological constraints on the Precambrian history of Earth's rotation and the Moon's orbit", *Reviews of Geophysics*, 38, 37–59. doi:10.1029/1999RG900016. *Use for:* tidal-rhythmite review, including the 620 Myr data point. *Content:* not yet.
- Wu, H., Malinverno, A., Meyers, S. R., et al. 2024, "A 650-Myr history of Earth's axial precession frequency and the evolution of the Earth–Moon system derived from cyclostratigraphy", *Science Advances*, 10, eado2412. doi:10.1126/sciadv.ado2412. *Use for:* recession across the last 650 Myr, the period closest to the forecast. *Content:* not yet.
- Zhou, M., Wu, H., Hinnov, L. A., et al. 2024, "Earth-Moon dynamics from cyclostratigraphy reveals possible ocean tide resonance in the Mesoproterozoic era", *Science Advances*, 10, eadn7674. doi:10.1126/sciadv.adn7674. *Use for:* three new backward-check points (1σ): 341,370 ± 1,700 km at 1215 Ma (Yemahe Formation), 333,560 ± 2,100 km at about 1480 Ma (Wumishan) and 330,290 ± 1,640 km at about 1634 Ma (Chuanlinggou), plus an updated distance curve since 2.5 Ga. The paper prints the distances in units of 10⁶ m. *Content:* read (Results section, via the Europe PMC full text, PMC11296329).
- Fan et al. 2026, "Cyclostratigraphy of Paleoproterozoic sedimentary records and reconstruction of Earth-Moon system parameters", *Symmetry*, 18, 778. doi:10.3390/sym18050778. *Use for:* a supporting point at about 1787 Ma: 329,732 (+888/−877) km or 331,292 (+1,446/−1,418) km, depending on the method. *Symmetry* is a general MDPI journal rather than a specialist one, so use it only alongside the others. *Content:* abstract.
- Eulenfeld, T., & Heubeck, C. 2023, "Constraints on Moon's orbit 3.2 billion years ago from tidal bundle data", *JGR Planets*, 128, e2022JE007466. doi:10.1029/2022JE007466. *Use for:* the oldest data point: an Earth–Moon distance "about 70% of today's value" 3.22 billion years ago, and a solar day of about 13 hours, from tidal layers in the Moodies Group, South Africa. The abstract notes that a 21-hour atmospheric resonance could change the estimate. *Content:* abstract.
- de Winter, N. J., Goderis, S., Van Malderen, S. J. M., et al. 2020, "Subdaily-scale chemical variability in a *Torreites sanchezi* rudist shell: implications for rudist paleobiology and the Cretaceous day–night cycle", *Paleoceanography and Paleoclimatology*, 35, e2019PA003723. doi:10.1029/2019PA003723. *Use for:* day length 70 million years ago, a young data point. *Content:* not yet.

**Tidal models**
- Daher, H., Arbic, B. K., Williams, J. G., et al. 2021, "Long-term Earth–Moon evolution with high-level orbit and ocean tide models", *JGR Planets*, 126, e2021JE006875. doi:10.1029/2021JE006875. *Use for:* an alternative model built from explicit ocean-tide simulations; a contrast with Farhat et al. Also the M4 backward check: going back in time, the Moon's eccentricity "is relatively constant" to about 3 Ga (Section 7, Figure 7b). If tides in the Moon are left out, the eccentricity instead falls going back. *Content:* abstract and the eccentricity passages read from the PDF.
- Green, J. A. M., Molloy, J. L., Davies, H. S., & Duarte, J. C. 2018, "Is there a tectonically driven supertidal cycle?", *Geophysical Research Letters*, 45, 3568–3576. doi:10.1002/2017GL076695. *Use for:* the link between the supercontinent cycle and tidal strength (the companion to Davies et al. 2020). *Content:* not yet.
- Webb, D. J. 1982, "Tides and the evolution of the Earth–Moon system", *Geophysical Journal International*, 70, 261–271. doi:10.1111/j.1365-246X.1982.tb06404.x. *Use for:* an early ocean-resonance model that explains the paradox. *Content:* not yet.
- Touma, J., & Wisdom, J. 1994, "Evolution of the Earth–Moon system", *AJ*, 108, 1943. doi:10.1086/117209. *Use for:* coupled evolution of the Moon's distance, eccentricity and inclination. *Content:* not yet.

**Eclipse statistics (validation, D6)**
- Espenak, F., & Meeus, J. 2006, *Five Millennium Canon of Solar Eclipses: −1999 to +3000*, NASA Technical Publication NASA/TP-2006-214141 (NASA Technical Reports Server 20070003587; https://eclipse.gsfc.nasa.gov/SEpubs/5MCSE.html).
  - *Use for:* today's split of eclipses: 11,898 in all, of which 3,173 total, 569 hybrid, 3,956 annular and 4,200 partial. These are the targets of eclipse_share_check.py, and the counts are also listed on NASA's eclipse site.
  - *Also:* the Canon's solar semi-diameter at 1 au is 959.63″.
  - *Content:* counts confirmed on NASA's pages; read the Canon's statistics section yourself before citing.

**Tidal theory (M4)**
- Goldreich, P. 1963, "On the eccentricity of satellite orbits in the solar system", *MNRAS*, 126, 257–268. doi:10.1093/mnras/126.3.257. *Use for:* the constant-Q ratio of eccentricity pumping to recession from tides on Earth, de/dt = (19/8)(e/a) da/dt, used for scenario E2−. Crossref lists a second author ("Gold"); check the author list on the paper itself. *Content:* not yet; the ratio is quoted from memory and must be checked.
- Murray, C. D., & Dermott, S. F. 1999, *Solar System Dynamics* (Cambridge University Press). doi:10.1017/CBO9781139174817 (Crossref gives the online date, 2000). *Use for:* the standard constant-Q tidal rates, including the damping of eccentricity by tides in the satellite, which scales as e·a^(−13/2) (Section 4.9). *Content:* not yet; check the section and equation numbers.

**Orbital dynamics and chaos**
- Laskar, J., Robutel, P., Joutel, F., et al. 2004, "A long-term numerical solution for the insolation quantities of the Earth", *A&A*, 428, 261–285. doi:10.1051/0004-6361:20041335. *Use for:* the source cited for the model's eccentricity extreme of 0.058. **Not confirmed:** secondary sources quote this paper's range over ±250 Myr as 0.000055–0.0679, and with 0.0679 the "extremes" T2 is 68 Myr later (the 99% / 1% headline does not use it). Automated access to the paper was refused, so open the PDF on the A&A site (it is free) and record the figure or section that gives the range. *Content:* not yet.
- Laskar, J., Fienga, A., Gastineau, M., & Manche, H. 2011, "La2010: a new orbital solution for the long-term motion of the Earth", *A&A*, 532, A89. doi:10.1051/0004-6361/201116836. *Use for:* the limit of about 50 Myr beyond which orbital solutions cannot predict. *Content:* abstract.
- Hoang, N. H., Mogavero, F., & Laskar, J. 2021, "Chaotic diffusion of the fundamental frequencies in the Solar System", *A&A*, 654, A156. doi:10.1051/0004-6361/202140989. *Use for:* statistical behaviour over Gyr timescales, and the conclusion that a deterministic view fails beyond about 60 Myr. *Content:* abstract.

**The Sun**
- Sackmann, I.-J., Boothroyd, A. I., & Kraemer, K. E. 1993, "Our Sun. III. Present and future", *ApJ*, 418, 457. doi:10.1086/173407. *Use for:* a second classic solar-evolution track. *Content:* abstract.
- Schröder, K.-P., & Smith, R. C. 2008, "Distant future of the Sun and Earth revisited", *MNRAS*, 386, 155–163. doi:10.1111/j.1365-2966.2008.13022.x. *Use for:* a third solar-evolution check (luminosity +10% per Gyr; radius 37% larger than today at 10 Gyr; zero-age radius 11% smaller). *Content:* read (relevant passages). *Bibliographic details from the paper's own header, not Crossref.*
- Prša, A., Harmanec, P., Torres, G., et al. 2016, "Nominal values for selected solar and planetary quantities: IAU 2015 Resolution B3", *AJ*, 152, 41. doi:10.3847/0004-6256/152/2/41. *Use for:* the solar radius adopted in the model (695,700 km). This is a nominal value, a unit agreed for convenience, not a new measurement. *Content:* not yet.
- Haberreiter, M., Schmutz, W., & Kosovichev, A. G. 2008, "Solving the discrepancy between the seismic and photospheric solar radius", *ApJ*, 675, L53–L56. doi:10.1086/529492. *Use for:* the measured photospheric radius (695.66 Mm) on which the nominal value is based, and why limb and seismic methods differ by about 0.3 Mm. *Content:* abstract.
- Emilio, M., Kuhn, J. R., Bush, R. I., & Scholl, I. F. 2012, "Measuring the solar radius from space during the 2003 and 2006 Mercury transits", *ApJ*, 750, 135. doi:10.1088/0004-637X/750/2/135. *Use for:* the largest modern measurement, 960.12″ ± 0.09″ (696,342 ± 65 km); T2 6.8 Myr earlier. *Content:* not yet (value from the arXiv abstract as quoted in search results).
- Takata, M., & Gough, D. O. 2024, "The acoustic size of the Sun", *MNRAS*, 527, 1283–1300. doi:10.1093/mnras/stad3206. *Use for:* the seismic radius, a few hundredths of a percent smaller than the optical one (100–200 km); T2 about 2 Myr later. *Content:* abstract (search summary).
- Connelly, J. N., Bizzarro, M., Krot, A. N., et al. 2012, "The absolute chronology and thermal processing of solids in the solar protoplanetary disk", *Science*, 338, 651–655. doi:10.1126/science.1226919. *Use for:* the Solar System's age from meteorites, 4.567 Gyr. The model keeps 4.57 Gyr because Bahcall et al.'s table is normalised to it; the difference moves T2 by 0.2 Myr. *Content:* abstract (editor's summary).

**Selection effects and the eclipse coincidence**
- Waltham, D. 2004, "Anthropic selection for the Moon's mass", *Astrobiology*, 4, 460–468. doi:10.1089/ast.2004.4.460. *Use for:* a peer-reviewed treatment of observer-selection arguments about the Earth–Moon system, a counterpoint for the window test. *Content:* not yet.

---

## 3. Foundational papers (for the introduction)

- Darwin, G. H. 1880, "On the secular changes in the elements of the orbit of a satellite revolving about a tidally distorted planet", *Philosophical Transactions of the Royal Society of London*, 171, 713–891. doi:10.1098/rstl.1880.0020. *Use for:* the origin of tidal-evolution theory. *Content:* not yet.
- MacDonald, G. J. F. 1964, "Tidal friction", *Reviews of Geophysics*, 2, 467–541. doi:10.1029/RG002i003p00467. *Use for:* the constant-Q tidal law and the "Moon at Earth 1.5 billion years ago" paradox. *Content:* not yet.
- Goldreich, P. 1966, "History of the lunar orbit", *Reviews of Geophysics*, 4, 411–439. doi:10.1029/RG004i004p00411. *Use for:* classic lunar orbital evolution, including the inclination. *Content:* not yet.
- Gough, D. O. 1981, "Solar interior structure and luminosity variations", *Solar Physics*, 74, 21–34. doi:10.1007/BF00151270. *Use for:* the standard formula for how the Sun brightens over time. *Content:* not yet.

---

## 4. Context: the far-future Earth and the link to direction 10

- Leconte, J., Forget, F., Charnay, B., et al. 2013, "Increased insolation threshold for runaway greenhouse processes on Earth-like planets", *Nature*, 504, 268–271. doi:10.1038/nature12827. *Use for:* when Earth's oceans could be lost, after which most tidal friction would stop.
  - Its 3D climate model puts the runaway-greenhouse threshold at about 375 W m⁻² of insolation. That is about 10% above today's mean of about 340 W m⁻² *(my arithmetic, assuming the figure is the global mean; check the paper)*, which Bahcall's Sun reaches in about 1.1 Gyr.
  - *Content:* the threshold, from search summaries of the paper. Read the Nature letter (also on arXiv) to confirm its basis.
- Wolf, E. T., & Toon, O. B. 2015, "The evolution of habitable climates under the brightening Sun", *JGR Atmospheres*, 120, 5775–5794. doi:10.1002/2015JD023302. *Use for:* the timing of ocean loss.
  - Significant water loss to space begins at +19% of today's solar flux, and becomes rapid at +21%. A moist greenhouse may remove the oceans before any thermal runaway.
  - With Bahcall's Sun those thresholds fall about 2.0 and 2.2 Gyr from now *(my arithmetic)*.
  - *Content:* abstract (via Crossref).
- Gómez-Leal, I., Kaltenegger, L., Lucarini, V., & Lunkeit, F. 2018, "Climate sensitivity to carbon dioxide and the moist greenhouse threshold of Earth-like planets under an increasing solar forcing", *ApJ*, 869, 129. doi:10.3847/1538-4357/aaea5f. *Use for:* water-loss timescales; confirm the 2.84 Gyr figure before citing it. *Content:* abstract.
- Laskar, J., & Gastineau, M. 2009, "Existence of collisional trajectories of Mercury, Mars and Venus with the Earth", *Nature*, 459, 817–819. doi:10.1038/nature08096. *Use for:* framing the essay within direction 10 (long-term stability of the Solar System). *Content:* not yet.

---

## 5. Not peer-reviewed: cite only as the estimates being compared

These are the conflicting estimates the paper sets out to resolve. Cite them as such, never as sources for model inputs or validation targets.

- Meeus, J. 2002, *More Mathematical Astronomy Morsels* (Willmann-Bell). A book; the closest existing work, so read it in a library copy.
- Espenak, F., & Meeus, J. 2006, *Five Millennium Canon of Solar Eclipses*, NASA Technical Publication (NASA/TP-2006-214141). Acceptable as a data source for present-day eclipse statistics, and for the lunar radius NASA uses for total eclipses, k = 0.2722810 (the model uses Meeus's 0.272274; the difference moves T2 by 0.2 Myr).
- Rozelot, J.-P., & Kosovichev, A. 2026, "Sharper than ever: do modern observations pin down the solar radius to converge on new standards?", arXiv:2605.23794. A preprint review: measurements of the solar radius still disagree, and the seismic radius is the most reliable. Cite only as context for the spread of radius values. *Content:* abstract (search summary).
- Fienberg, R. T. 2006, *Sky & Telescope* Q&A. Magazine.
- Odenwald, S. 2024, Astronomy Cafe blog. Contains the internal inconsistency in its solar growth slope.
- Holmes, S., undated personal web page.
- Popinchalk, M. 2024, arXiv:2403.20175. Labelled an April Fools paper.
- Benningfield, D. 2024, *Eos* feature. Useful for expert quotations.

---

## Search record

A Crossref search for peer-reviewed papers on the end of total solar eclipses, run on 26 November 2026, returned nothing relevant, which agrees with the earlier web searches. One planned reference, Mendillo & Hart (1974) on the Sun–Moon coincidence, could not be found in Crossref and has been dropped until verified.

**Journals represented**, a starting point for part B of the note: *A&A*, *Planetary Science Journal*, *Icarus*, *ApJ*, *AJ*, *MNRAS*, *Science*, *Symmetry*, *Celestial Mechanics and Dynamical Astronomy*, *JGR Planets*, *Earth and Planetary Science Letters*, *Geophysical Research Letters*, *PNAS*, *Science Advances*, *Reviews of Geophysics*, *Astrobiology*.
