# The End of Total Solar Eclipses on Earth: Constraints from Earth–Moon Tidal Evolution, Solar Growth, and Orbital Chaos

**Short Title (Running Head):** `THE END OF TOTAL SOLAR ECLIPSES ON EARTH` *(40 characters)*  
**Author:** Anthony Tian Rui Hou  
**Student ID:** 20960165  
**Affiliation:** The Hong Kong University of Science and Technology, Clear Water Bay, Kowloon, Hong Kong  
**Code and data:** <https://github.com/MisterCommand/PHYS1002-last-solar-eclipses>  
**Target Journal and Article Type:** *The Planetary Science Journal* (*PSJ*), Regular Research Article *(prepared in accordance with AAS Journals Manuscript Preparation Guidelines; author and affiliation metadata are retained above per PHYS1002 submission rules and stripped automatically by the editorial office under PSJ Dual Anonymous Review)*  
**Date:** 2026 November 28

---

## ABSTRACT

Total solar eclipses occur on Earth today because, at Earth's present orbital eccentricity, the Moon's maximum apparent diameter at an aphelion conjunction exceeds the Sun's minimum apparent diameter by 8.18% for a sub-lunar observer. Lunar tidal recession and main-sequence solar expansion steadily erode this margin, while chaotic variations in Earth's orbital eccentricity modulate when totality can occur. Existing estimates of when total eclipses end—appearing in astronomical monographs, society magazines, outreach articles, and preprints rather than peer-reviewed dynamical studies—span a factor of five (246–1,210 Myr) and state no uncertainties. Here a seven-stage model combines umbral geometry, two stellar-evolution codes, Rice-distribution statistics of Earth's chaotic eccentricity, three-body integrations of lunar perigee stretching and tidal eccentricity evolution, and deep-time recession histories constrained by supercontinent ocean-tide simulations, ocean-resonance theory, and Precambrian cyclostratigraphy. Defining $T_1$ and $T_2$ as epochs when totality is geometrically possible 99% and 1% of the time, totality becomes intermittent at $T_1 = 840^{+238}_{-73}\text{ Myr}$ (5%–95%: 730–1,101 Myr) and geometric feasibility falls to 1% at $T_2 = 1,664^{+378}_{-128}\text{ Myr}$ (5%–95%: 1,477–2,083 Myr). Future ocean-tide dissipation dominates the uncertainty, exceeding solar-model and lunar-eccentricity uncertainties by more than threefold. Even without further recession, solar growth lowers geometric feasibility to 1% within 2.60–3.02 Gyr; early ocean loss (1.1–1.5 Gyr) delays $T_2$ by up to ~250 Myr while leaving $T_1$ unchanged.

**Unified Astronomy Thesaurus concepts:** Solar eclipses (1489); Total eclipses (1704); Earth-moon system (436); Ocean tides (1152); Tidal interaction (1699); Orbital evolution (1178); Solar evolution (1492)

---

## 1. INTRODUCTION

Among the natural satellites of the Solar System, Earth's Moon occupies a singular geometric regime: its physical radius is roughly 1/400 that of the Sun, while its orbital distance from Earth is roughly 1/400 of an astronomical unit (Gonzalez 1999). Because both Earth's heliocentric orbit and the Moon's geocentric orbit are eccentric, the Moon's apparent angular diameter currently spans $29.'4$–$34.'1$ for a surface observer, straddling the Sun's apparent angular diameter of $31.'5$–$32.'5$ (Meeus 2003; Espenak & Meeus 2006). The Five Millennium Canon records total eclipses (41.4%), annular eclipses (51.1%), and hybrid annular-total eclipses (7.5%) among 7,604 central solar eclipses from $-1999$ to $+3000\text{ CE}$ (Espenak & Meeus 2006).

This configuration is transient. Lunar laser ranging (LLR) over nearly five decades shows that tidal angular-momentum transfer from Earth's rotation to the lunar orbit drives the Moon's semimajor axis outward at $38.30 \pm 0.08\text{ mm yr}^{-1}$ (Dickey et al. 1994; Williams & Boggs 2016), steadily diminishing the Moon's apparent size. Concurrently, core hydrogen fusion on the main sequence gradually expands the solar photosphere by ~3.9% over the next gigayear (Gough 1981; Sackmann et al. 1993; Bahcall et al. 2001; Schröder & Smith 2008), increasing the angular size of the disk that the Moon must occult. Because Earth's orbital eccentricity oscillates quasi-periodically on $10^5\text{ yr}$ Milankovitch timescales and diffuses chaotically on $10^8$–$10^9\text{ yr}$ timescales (Berger & Loutre 1991; Laskar 2008; Laskar et al. 2011), totality will not terminate at a single sharp boundary. Instead, total solar eclipses will first fail during intervals when Earth's orbit is nearly circular—initiating an intermittent "flickering" regime at an onset epoch $T_1$—before the fraction of time for which totality is geometrically possible falls to 1% at $T_2$.

Despite widespread scientific and public interest in when Earth will witness its last total solar eclipse, literature searches across NASA ADS, Crossref, and scholarly databases reveal no peer-reviewed research article that derives $T_1$ or $T_2$ from modern tidal, stellar, and dynamical constraints. Existing quantitative estimates appear instead in computational astronomy monographs, non-refereed society magazines, outreach Q&As, blogs, and an unrefereed April Fools preprint, and they disagree by a factor of five without quoting uncertainties:

1. Gonzalez (1999), in *Astronomy & Geophysics* (the Royal Astronomical Society's non-refereed house magazine), combined a constant recession rate of $3.82\text{ cm yr}^{-1}$, linear solar diameter growth of $6\text{ cm yr}^{-1}$, a stated maximum lunar diameter of $35'11''$, and a secular decrease in lunar eccentricity of $-1.6 \times 10^{-8}\text{ cy}^{-1}$ extrapolated from short-term ephemeris polynomials (Simon et al. 1994) to conclude that uninterrupted totality persists for up to ~300 Myr and uninterrupted "perfect" eclipses (lunar diameter exceeding solar diameter by at least $30''$) last ~250 Myr.
2. Meeus (2002, Chapter 20), in the closest existing technical calculation, assumed a constant recession rate of $3.8\text{ cm yr}^{-1}$ and a static Sun while accounting for orbital perturbations, finding that totality becomes intermittent around 620 Myr and ceases altogether around 1,210 Myr (as summarized by Fienberg 2006 and Benningfield 2024).
3. Fienberg (2006) divided the angular margin between a $33.'5$ perigee Moon and a $31.'5$ aphelion Sun as viewed from Earth's center by $3.8\text{ cm yr}^{-1}$ to obtain "more than 600 million years."
4. Holmes (undated) critiqued Meeus's omission of solar expansion and constant recession rate on a technical web page, adopting an unreferenced future recession rate of $1.3\text{ cm yr}^{-1}$, linear solar growth of 10% per $1.1\text{ Gyr}$, and a lunar eccentricity rate of $+0.0143\text{ Gyr}^{-1}$ to obtain ~650 Myr for intermittent totality and ~1,170 Myr for final extinction (versus 3,537 Myr before adding solar growth).
5. Odenwald (2024) fitted quadratic and linear polynomials in time to perigee Moon and aphelion Sun angular diameters in a blog post, revising an earlier 700 Myr figure downward to 246 Myr.
6. Popinchalk (2024), in an arXiv April Fools manuscript, evolved mean lunar perigee linearly at $3.8\text{ cm yr}^{-1}$ against Earth at $1\text{ au}$ with a static Sun to obtain ~380 Myr.

Two major advances over the past decade motivate a rigorous re-examination of this problem. First, paleogeographic ocean-tide modelling (Green et al. 2017, 2018; Davies et al. 2020; Daher et al. 2021), analytical ocean-resonance theory (Tyler 2021; Farhat et al. 2022), and Precambrian cyclostratigraphy (Meyers & Malinverno 2018; Lantink et al. 2022; Wu et al. 2024; Zhou et al. 2024) have established that today's $38.30\text{ mm yr}^{-1}$ recession rate reflects near-resonance of the modern Atlantic basin and exceeds the multi-gigayear average by a factor of ~1.5–4. Extrapolating present-day tidal dissipation backward brings the Moon to Earth ~1.5 Gyr ago, violating its ~4.5 Gyr radiometric age (MacDonald 1964; Farhat et al. 2022). Second, dynamical ensembles over $5\text{ Gyr}$ demonstrate that chaotic secular resonances render deterministic terrestrial orbital solutions invalid beyond ~50–60 Myr (Laskar et al. 2011; Hoang et al. 2021), requiring Earth's future aphelion distance to be treated statistically via chaotic-diffusion probability distributions (Laskar 2008). Neglecting solar growth biases eclipse lifetimes upward, whereas extrapolating today's anomalously rapid recession biases them downward; no existing work treats both effects alongside chaotic terrestrial eccentricity and tidal lunar-eccentricity evolution with quantified uncertainties.

This study addresses the following question: *When does the fraction of time that permits totality on Earth fall to 99% ($T_1$) and 1% ($T_2$), and which physical uncertainty dominates the spread in those dates?* Three hypotheses were formulated prior to executing the combined physical runs:
- **Hypothesis H1 (Dominance of tidal recession):** Uncertainty in the Moon's future tidal recession history contributes more to the spread in both $T_1$ and $T_2$ than any other uncertain physical input (specifically stellar-evolution model selection or the tidal trend in lunar eccentricity), refuted if another input produces at least 50% of the recession swing in a one-at-a-time sensitivity analysis.
- **Hypothesis H2 (Solar-driven upper bound):** Even in the limiting case of zero further lunar recession, main-sequence solar expansion alone brings geometric feasibility down to 1% within ~3 Gyr (refuted if the zero-recession limit exceeds $3.5\text{ Gyr}$ for any realistic solar track).
- **Hypothesis H3 (Conditional sensitivity to ocean loss):** Complete loss of Earth's oceans to a runaway or moist greenhouse (Leconte et al. 2013; Wolf & Toon 2015), which collapses tidal dissipation to the solid-Earth body tide (~5% of modern dissipation; Ray et al. 2001; Williams & Boggs 2016), delays $T_2$ substantially ($\ge 50\text{ Myr}$) only if ocean loss occurs within ~1.25–1.75 Gyr in the central tidal scenario, leaves $T_1$ unchanged ($< 50\text{ Myr}$), and never exceeds the H2 bound.

Relative to the closest prior study (Meeus 2002), this work contributes (1) an exact diagnostic reproduction and assumption-by-assumption reconciliation of all published estimates, (2) a self-consistent synthesis of deep-time tidal scenarios, independent solar evolution tracks, 3-body lunar perigee perturbations, and chaotic terrestrial eccentricity statistics, and (3) probabilistic constraints on $T_1$ and $T_2$ together with a quantitative variance decomposition and habitability sensitivity analysis. Section 2 reviews the physical inputs; Section 3 formulates the hierarchical models M0–M6 and H3; Section 4 presents validation checks and reproduces prior estimates; Section 5 reports the deterministic and Monte Carlo results; Section 6 evaluates dynamical caveats and implications; and Section 7 summarizes the conclusions.

---

## 2. PHYSICAL BACKGROUND

### 2.1. Eclipse Geometry and Limb Profile

A total solar eclipse is geometrically possible at a given epoch if, in the most favorable syzygy configuration, the topocentric angular semi-diameter of the Moon's umbral silhouette equals or exceeds the angular semi-diameter of the solar photosphere. Maximum lunar apparent size and minimum solar apparent size require (i) Earth at aphelion, $r_\odot = a_\oplus(1 + e_\oplus)$, (ii) the Moon at perigee in conjunction with the Sun near a lunar node, and (iii) an observer situated at the sub-lunar point on Earth's surface (Moon at the zenith), reducing the observer–Moon distance by one equatorial Earth radius $R_\oplus = 6,378.137\text{ km}$ relative to a geocentric observer. This topocentric offset increases today's best-case angular margin from 6.24% (geocentric) to 8.18% (sub-lunar), shifting extinction dates by nearly 200 Myr.

Two subtle geometric effects enter present-day calibration (Meeus 2003). First, sunlight filtering through deep valleys along the rugged lunar limb (Baily's beads) prevents complete obscuration of the photosphere at the Moon's mean radius $k_{\text{mean}} = R_{M,\text{mean}}/R_\oplus = 0.272508$; standard umbral eclipse predictions adopt a smaller effective umbral radius ratio $k = 0.272274$ (Meeus 2003; cf. $k = 0.2722810$ in Espenak & Meeus 2006). Second, the Moon's absolute closest perigees (~$356,371\text{ km}$ over $1500$–$2500\text{ CE}$) cannot coincide with Earth's aphelion because solar gravitational perturbations stretch the lunar orbit more strongly at perihelion than at aphelion (Meeus 2003). During the record aphelion total eclipse of 2186 July 16 (duration $7^{\text{m}}29^{\text{s}}$, within $3\text{ s}$ of the theoretical $7^{\text{m}}32^{\text{s}}$ maximum), the geocentric lunar distance is $q_0 = 357,345\text{ km}$ (Meeus 2003). For the Sun, IAU 2015 Resolution B3 defines a nominal photospheric radius $R_{\odot,0} = 695,700\text{ km}$ (Prša et al. 2016), grounded in radiative-transfer limb calibrations ($695,660\text{ km}$; Haberreiter et al. 2008). Competing modern determinations span $695,500\text{ km}$ from helioseismic acoustic radii (Takata & Gough 2024; Rozelot & Kosovichev 2026) to $695,997\text{ km}$ ($959.''63$ at $1\text{ au}$, used in Espenak & Meeus 2006) and $696,342 \pm 65\text{ km}$ from space-based Mercury transits (Emilio et al. 2012).

### 2.2. Lunar Recession, Deep-Time Proxies, and Ocean-Resonance Models

Tidal bulges raised on Earth by the Moon are carried ahead of the Earth–Moon line by Earth's faster rotation ($\Omega_\oplus > n$), exerting a secular torque that decelerates Earth's spin and expands the lunar semimajor axis $a$ (Darwin 1880; MacDonald 1964). Under the JPL DE430/LLR tidal model (Williams & Boggs 2016, Table 11, solution D), terrestrial tides drive $(da/dt)_\oplus = +38.71\text{ mm yr}^{-1}$ while radial and librational tides within the Moon extract $-0.41\text{ mm yr}^{-1}$, yielding a net recession rate $\dot{a}_0 = 38.30 \pm 0.08\text{ mm yr}^{-1}$ ($\dot{n} = -25.97 \pm 0.05\text{ arcsec cy}^{-2}$). Tides extract $3.78\text{ TW}$ from Earth's rotation and deposit $0.14\text{ TW}$ into orbital energy; of the $3.64\text{ TW}$ dissipated, ~95% occurs in the oceans via bottom friction on shallow shelves and internal-tide conversion over abyssal topography, and ~5% ($5.2\%$ of $\operatorname{Im} k_2$ for $\text{M}_2$) occurs anelastically within the solid Earth (Ray et al. 2001; Williams & Boggs 2016). Recent analyses of length-of-day residuals further indicate that post-1900 ocean warming (enhanced stratification) and ice-sheet melt have contributed an anthropogenic increment of $+0.96\text{ mm yr}^{-1}$ ($\sim 1\text{ mm yr}^{-1}$) to modern tidal recession (Kiani Shahvandi 2025), while eustatic sea-level fluctuations contributed ~0.84 mm yr$^{-1}$ over the past gigayear (Kiani Shahvandi 2026).

Because tidal torque scales as $a^{-6}$ and orbital energy scales as $a^{-1}$, constant-phase-lag (constant-$Q$) tidal theory gives $da/dt \propto a^{-11/2}$, so $a^{13/2}$ evolves linearly in time for fixed tidal dissipation efficiency (MacDonald 1964; Murray & Dermott 1999, Section 4.9, Eq. 4.160). Integrating backward from $a_0 = 384,400\text{ km}$ at today's efficiency collapses the Moon to $a = 0$ at $t_{\text{coll}} = a_0 / (6.5\,\dot{a}_0) = 1.544\text{ Gyr}$ ago. Stratigraphic archives directly refute such rapid long-term recession. Cyclostratigraphic inversions of Milankovitch cycles place the Moon at $321,800$–$341,370\text{ km}$ between $1.2$ and $2.5\text{ Ga}$ (Meyers & Malinverno 2018; Lantink et al. 2022; Zhou et al. 2024; Fan et al. 2026), and Archean tidal rhythmites in the $3.22\text{ Ga}$ Moodies Group put it near $0.70\,a_0 \approx 269,000\text{ km}$ (Eulenfeld & Heubeck 2023); Table 4 lists each constraint with its uncertainty. Phanerozoic cyclostratigraphy across the past 650 Myr reveals a pronounced dissipation peak around 200–400 Ma (Wu et al. 2024; cf. Williams 2000).

Ocean-tide models explain this history through basin-scale normal-mode resonances (Webb 1982; Bills & Ray 1999). Explicit paleotidal simulations show that global tidal dissipation remained well below modern levels across most of the past 252 Myr (Green et al. 2017) and across 4.5 Gyr Monte Carlo reconstructions (Daher et al. 2021). Looking forward, two distinct modelling paradigms exist:
1. *Tectonic supercontinent simulations:* Davies et al. (2020) simulated global $\text{M}_2$ ocean dissipation at 20 Myr intervals over the next 200–250 Myr across four candidate supercontinent assembly pathways—Pangaea Ultima, Novopangaea, Aurica, and Amasia—holding the lunar orbit fixed. Normalized to their degenerate present-day control ($2.2\text{ TW}$), dissipation fluctuates between 0.15 and 2.15 as basins cross half-wavelength resonance, but time-averaged dissipation falls below unity in every scenario (0.50–0.93).
2. *Spin-controlled resonance theory:* Parameterizing continentality through effective ocean depth $h = 2.3\text{ km}$ and dissipation timescale $\tilde{T} = 40$, Tyler (2021) demonstrated that Earth's despinning governs the nondimensional Lamb wave speed $\tilde{c}_e$, driving the system through a major subharmonic resonance ~400 Myr ago and into a prolonged post-resonant decline over the next ~2–3 Gyr (receding at only ~0.8–0.9 cm yr$^{-1}$ before encountering the primary resonance near 4 Gyr; see also Farhat et al. 2022).

### 2.3. Main-Sequence Solar Evolution

Core hydrogen burning raises the mean molecular weight $\mu$ in the solar core, which contracts and heats to stay in hydrostatic equilibrium; the rising nuclear energy generation brightens the Sun by ~9%–10% per gigayear and expands its envelope (Gough 1981; Sackmann et al. 1993). In the helioseismologically calibrated standard solar model BP2000 (Bahcall et al. 2001), $R_\odot(t)/R_{\odot,0}$ rises from $0.869$ at the zero-age main sequence to $1.0387$ at $+1\text{ Gyr}$, $1.0836$ at $+2\text{ Gyr}$, and $1.166$ at the end of the model's table (solar age $8.0\text{ Gyr}$, $+3.43\text{ Gyr}$). Independent calculations by Schröder & Smith (2008) agree to within 0.6% in radius (Table 2), and stellar tracks from the MESA Isochrones and Stellar Tracks project (MIST v1.2; Paxton et al. 2011; Choi et al. 2016; Dotter 2016) provide a second, modern code comparison (Sections 3.3 and 4.3).

### 2.4. Planetary Chaos and Lunar Orbital Shape

Earth's orbital eccentricity is $e_{\oplus,0} = 0.0167$ today and will drop to $0.0023$ near $29,500\text{ CE}$ (Meeus 2003). Over recent Myr timescales, planetary secular perturbations drive $e_\oplus$ between ~0.0034 and ~0.058 (Berger & Loutre 1991), and up to $0.0679$ over $\pm 250\text{ Myr}$ in numerical integrations (Laskar et al. 2004, 2011). Because Lyapunov times of the inner Solar System are ~5 Myr, deterministic orbital ephemerides diverge exponentially beyond ~50–60 Myr (Laskar et al. 2011; Hoang et al. 2021). However, from an ensemble of 1,001 secular integrations spanning 5 Gyr, Laskar (2008) showed that the probability density function (PDF) of $e_\oplus$ in 250 Myr windows is accurately described by a two-parameter Rice distribution whose variance grows slowly and linearly via chaotic diffusion.

Concurrently, the Moon's own mean orbital eccentricity ($e_{M,0} = 0.0549$) evolves tidally: terrestrial tides—dominated today by the $\text{N}_2$ ocean constituent—pump $e_M$ at $+20.74 \times 10^{-12}\text{ yr}^{-1}$, whereas solid-body tides raised within the Moon damp $e_M$ at $-5.72 \times 10^{-12}\text{ yr}^{-1}$, yielding a net LLR-measured rate $\dot{e}_{M,0} = (+15.02 \pm 1.0) \times 10^{-12}\text{ yr}^{-1}$ (Williams & Boggs 2016, Table 11, solution D; cf. Goldreich 1963; Touma & Wisdom 1994; Murray & Dermott 1999). During eras of weak ocean dissipation, lunar damping can outweigh terrestrial pumping, rendering $\dot{e}_M < 0$ (Williams & Boggs 2016; Daher et al. 2021).

---

## 3. METHODS

To isolate how each physical mechanism alters eclipse lifetimes and to prevent compensating errors from masking defects, the analysis is structured as a sequence of nested models (M0 through M6, plus sensitivity model H3). Every constant and literature input is cataloged with its primary source in Table 1.

**Table 1.** Physical Constants, Astronomical Calibrations, and Dynamical/Geological Inputs

| Quantity | Symbol | Adopted Value | Uncertainty / Tested Range | Source |
|---|---|---|---|---|
| Astronomical unit | $\text{au}$ | $149,597,870.7\text{ km}$ | Exact by definition | IAU 2012 Res. B2 |
| Earth equatorial radius | $R_\oplus$ | $6,378.137\text{ km}$ | WGS84 standard | WGS84; cf. Williams & Boggs (2016) |
| Nominal solar radius | $R_{\odot,0}$ | $695,700\text{ km}$ | $695,508$–$696,342\text{ km}$ | Prša et al. (2016); Brown & Christensen-Dalsgaard (1998); Emilio et al. (2012); Takata & Gough (2024); Rozelot & Kosovichev (2026) |
| Lunar umbral radius ratio | $k$ | $0.272274$ | $0.272281$ (NASA Canon) | Meeus (2003, Remark 1); Espenak & Meeus (2006) |
| Lunar mean radius ratio | $k_{\text{mean}}$ | $0.272508$ | IAU 1982 standard | Meeus (2003, Remark 1) |
| Mean Earth–Moon distance | $a_0$ | $384,400\text{ km}$ | Scale reference | Williams & Boggs (2016) ($384,399\text{ km}$) |
| Closest Moon at aphelion | $q_0$ | $357,345\text{ km}$ | $\pm 50\text{ km}$ illustrative; $e_\oplus$-shift tested | Meeus (2003, Remark 3; 2186 Jul 16 eclipse) |
| Present lunar recession rate | $\dot{a}_0$ | $38.30\text{ mm yr}^{-1}$ | $\pm 0.08\text{ mm yr}^{-1}$ (LLR); $\pm 1.0\text{ mm yr}^{-1}$ (climate) | Williams & Boggs (2016); Kiani Shahvandi (2025) |
| Present lunar mean eccentricity | $e_{M,0}$ | $0.0549$ | $0.0546$ in 3-body calibration | Williams & Boggs (2016, Table 2) |
| Terrestrial tidal $\dot{e}_M$ | $\dot{e}_{M,\oplus,0}$ | $+20.74 \times 10^{-12}\text{ yr}^{-1}$ | $K \in [2.375, 3.792]$ | Williams & Boggs (2016, Table 11, sol. D); Goldreich (1963) |
| Lunar-body tidal $\dot{e}_M$ | $\dot{e}_{M,\text{Moon},0}$ | $-5.72 \times 10^{-12}\text{ yr}^{-1}$ | $100\%$ of modern ($0\%$ in E2+) | Williams & Boggs (2016, Table 11, sol. D) |
| Perigee shape coefficients | $\beta, \gamma, \delta$ | $1.19, -0.041, 0.45$ | $\delta \in [0.35, 0.55]$ | 11 Sun-perturbed 3-body integrations (this work) |
| Present solar age | $t_{\odot,0}$ | $4.57\text{ Gyr}$ | $4.567\text{ Gyr}$ (CAIs) | Bahcall et al. (2001); Connelly et al. (2012) |
| Solar radius evolution | $R_\odot(t)/R_{\odot,0}$ | Tabulated ($0$–$8\text{ Gyr}$) | Bahcall BP2000 vs. MIST v1.2 (3 matchings) | Bahcall et al. (2001, Table 1); Choi et al. (2016) |
| Earth eccentricity today / ref. | $e_{\oplus,0}, e_{\oplus,\text{ref}}$ | $0.0167, 0.058$ | $0.0679$ (250 Myr max) | Berger & Loutre (1991); Laskar et al. (2004, 2011) |
| Earth Rice PDF parameters | $m(t), \sigma^2(t)$ | $0.01951 + 1.3\times 10^{-4}t$; $3.181\times 10^{-4} + 3.323\times 10^{-6}t$ | $t$ in Gyr from J2000 | Laskar (2008, Table 6, row $N=3$) |
| Solid-Earth dissipation share | $f_{\text{solid}}$ | $0.05$ | $5.2\%$ for $\text{M}_2$ $\operatorname{Im} k_2$ | Ray et al. (2001); Williams & Boggs (2016, Sect. 5.3) |
| Ocean-loss timing window | $t_{\text{ocean}}$ | $1.1$–$2.2\text{ Gyr}$ | $+10\%$ to $+21\%$ solar flux | Leconte et al. (2013); Wolf & Toon (2015) |

### 3.1. Present-Day Umbral Geometry (Model M0)

Let $t$ denote time in gigayears from the present. For a sub-lunar observer ($\eta = 1$; geocentric observer $\eta = 0$) when the Moon is at its closest aphelion-compatible geocentric distance $q(t)$ and Earth is at aphelion $r_\odot = \text{au}(1 + e_\oplus)$, the apparent angular semi-diameters of the lunar umbral silhouette and solar disk are modeled as

$$\theta_M(t) = \arctan\!\left(\frac{k R_\oplus}{q(t) - \eta R_\oplus}\right) - \frac{\Delta\theta_{\text{req}}}{2}, \tag{1}$$

$$\theta_\odot(t, e_\oplus) = \arctan\!\left(\frac{R_{\odot,0}\,\mathcal{R}_\odot(t)}{\text{au}(1 + e_\oplus)}\right), \tag{2}$$

where $\mathcal{R}_\odot(t) \equiv R_\odot(t)/R_{\odot,0}$ is the normalized solar radius and $\Delta\theta_{\text{req}}$ is any required angular diameter excess ($\Delta\theta_{\text{req}} = 0$ for standard totality; $\Delta\theta_{\text{req}} = 30''$ when reproducing Gonzalez 1999). Strictly, the limb of a sphere of radius $R$ at center distance $d$ subtends $\arcsin(R/d)$ rather than $\arctan(R/d)$; because $k R_\oplus / d \approx 4.95 \times 10^{-3}\text{ rad}$ and $R_\odot / r_\odot \approx 4.57 \times 10^{-3}\text{ rad}$ are small and nearly equal at eclipse threshold, $\arcsin x - \arctan x \approx x^3/2$ alters $\theta_M/\theta_\odot$ by $< 2 \times 10^{-6}$ ($< 0.05\text{ Myr}$ in $T_2$), well below numerical grid tolerances. The dimensionless totality margin is

$$\mathcal{M}(t, e_\oplus) = \frac{\theta_M(t)}{\theta_\odot(t, e_\oplus)} - 1, \tag{3}$$

and for fixed $e_\oplus$, totality becomes impossible at the earliest root $\mathcal{M}(t, e_\oplus) = 0$, refined via Brent's root-finding algorithm (`brentq`) to $10^{-9}\text{ Gyr}$ precision after scanning on a $1\text{ Myr}$ grid.

### 3.2. Reproducing and Tracing Prior Estimates (Model M1)

Each published estimate (Meeus 2002; Gonzalez 1999; Fienberg 2006; Holmes, undated; Odenwald 2024; Popinchalk 2024) is encoded in `eclipse_model.py` using its exact reported geometry, observer location ($\eta = 0$ or $1$), lunar radius ($k_{\text{mean}}$ or $k$), perigee growth rule ("direct" $q(t) = q_0 + \dot{a} t$ versus "proportional" $q(t) = q_0\,a(t)/a_0$), solar growth law, and terrestrial eccentricity convention ($e_\oplus = 0$, $0.0167$, or $0.058$). Each setup is then transformed one assumption at a time ("waterfall" decomposition) into our M2 baseline under the same $e_\oplus$ convention to measure the signed Myr contribution of each modelling choice.

### 3.3. Main-Sequence Solar Expansion (Model M2)

Our primary solar track interpolates $\mathcal{R}_\odot(t)$ and normalized luminosity $\mathcal{L}_\odot(t) \equiv L_\odot(t)/L_{\odot,0}$ piecewise linearly across the 41 rows ($0.0$–$8.0\text{ Gyr}$ in $0.2\text{ Gyr}$ steps) of Bahcall et al. (2001, Tables 1 and 2), normalized to $1.0$ at $t_{\odot,0} = 4.57\text{ Gyr}$. Because Bahcall's table terminates at solar age $8.0\text{ Gyr}$ ($t_{\max} = 3.43\text{ Gyr}$), calculations are bounded cleanly within main-sequence evolution. To test sensitivity to stellar-evolution physics and solar composition, we extract the $1.00\,M_\odot$, $[\text{Fe/H}] = 0$, non-rotating MIST v1.2 track (`00100M.track.eep`; Choi et al. 2016). Because the MIST grid track uses protosolar AGSS09-scaled abundances ($Y_{\text{init}} = 0.2703, Z_{\text{init}} = 0.01429$) rather than MIST's helioseismically calibrated solar abundances ($Y_{\text{init}} = 0.2612, Z_{\text{init}} = 0.0150$), it exhibits $R = 1.025\,R_\odot$ and $L = 1.106\,L_\odot$ at $4.57\text{ Gyr}$. We therefore evaluate MIST under three distinct evolutionary matchings—matched by age ($t_0 = 4.570\text{ Gyr}$), matched at $1.0\,R_\odot$ ($t_0 = 3.913\text{ Gyr}$), and matched at $1.0\,L_\odot$ ($t_0 = 3.424\text{ Gyr}$)—normalizing $R(t_0 + t)/R(t_0)$ in each case.

### 3.4. Statistical Treatment of Earth's Chaotic Eccentricity (Model M3)

Setting $\theta_\odot(t, e_{\text{crit}}) = \theta_M(t)$ in equation (2) yields the critical terrestrial eccentricity required for totality at epoch $t$:

$$e_{\text{crit}}(t) = \frac{R_{\odot,0}\,\mathcal{R}_\odot(t)}{\text{au}\,\tan\theta_M(t)} - 1. \tag{4}$$

Whenever $e_\oplus > e_{\text{crit}}(t)$, an aphelion conjunction at extreme lunar perigee produces a total eclipse; if $e_{\text{crit}}(t) \le 0$, totality is possible at every phase of Earth's eccentricity cycle. Adopting Laskar's (2008, equation (2) and Table 6, row $N=3$) Rice PDF for Earth's eccentricity,

$$f_{\sigma,m}(e_\oplus; t) = \frac{e_\oplus}{\sigma(t)^2} \exp\!\left(-\frac{e_\oplus^2 + m(t)^2}{2\sigma(t)^2}\right) I_0\!\left(\frac{e_\oplus m(t)}{\sigma(t)^2}\right), \tag{5}$$

where $I_0$ is the modified Bessel function of the first kind and

$$m(t) = 0.01951 + 0.00013\,t, \qquad \sigma^2(t) = 3.181 \times 10^{-4} + 3.323 \times 10^{-6}\,t \tag{6}$$

($t$ in Gyr), the fraction of time during secular orbital cycles around epoch $t$ in which totality is geometrically possible is the Rice survival function:

$$P_{\text{tot}}(t) = \begin{cases} 1, & e_{\text{crit}}(t) \le 0, \\[4pt] \displaystyle\int_{e_{\text{crit}}(t)}^{\infty} f_{\sigma,m}(e; t)\,de, & e_{\text{crit}}(t) > 0. \end{cases} \tag{7}$$

Because chaotic diffusion in Earth's eccentricity variance is very weak ($\sigma^2$ grows by only ~1% per Gyr), the width of $f_{\sigma,m}$ reflects primarily quasi-periodic Milankovitch cycling ($95$–$405\text{ kyr}$) within individual trajectories rather than divergence across trajectories. However, Laskar (2008, Fig. 13) shows that above $e_\oplus \approx 0.06$ the analytic Rice tail slightly overpredicts the simulated histogram. We therefore adopt $P_{\text{tot}}(T_1) = 0.99$ and $P_{\text{tot}}(T_2) = 0.01$ as our headline probabilistic definitions of $T_1$ and $T_2$ (corresponding to $e_{\text{crit}} \approx 0.0034$ and $0.0657$ at $1\text{ Gyr}$), while reporting $95\%/5\%$, $99.9\%/0.1\%$, and fixed-extreme ($e_\oplus = 0$ and $0.058$ or $0.0679$) definitions as sensitivity cases. We also define the dimensionless flickering ratio $\mathcal{F} \equiv (T_2 - T_1)/T_1$.

### 3.5. Lunar Eccentricity Evolution and Solar Perturbative Stretching (Model M4)

As the Moon recedes, $q(t)$ departs from simple proportionality $q_0\,a(t)/a_0$ for two reasons: secular tidal evolution of the Moon's mean eccentricity $e_M(t)$, and stronger three-body solar gravitational stretching (evection and variation) as the ratio $n/n_\oplus$ decreases.

First, following Goldreich (1963), Murray & Dermott (1999, Section 4.10, Eq. 4.198), and Williams & Boggs (2016, Table 11), we decompose $\dot{e}_M$ into Earth-tide pumping proportional to lunar recession and lunar-body damping scaling as $e_M a^{-13/2}$:

$$\frac{de_M}{dt} = K \frac{e_M}{a}\frac{da}{dt} + \lambda_M \dot{e}_{M,\text{Moon},0} \left(\frac{e_M}{e_{M,0}}\right) \left(\frac{a}{a_0}\right)^{-13/2}, \tag{8}$$

where $\lambda_M$ scales solid-Moon tidal damping relative to today ($\lambda_M = 1$ default). Because equation (8) is linear in $\ln e_M$, it integrates exactly for any distance trajectory $a(t)$:

$$e_M(t) = e_{M,0} \left(\frac{a(t)}{a_0}\right)^{K} \exp\!\left[\frac{\lambda_M \dot{e}_{M,\text{Moon},0}}{e_{M,0}} \int_0^t \left(\frac{a(t')}{a_0}\right)^{-13/2} dt'\right]. \tag{9}$$

Calibrating $K$ to reproduce today's LLR Earth-tide rate $\dot{e}_{M,\oplus,0} = +20.74 \times 10^{-12}\text{ yr}^{-1}$ at $\dot{a}_0 = 38.30\text{ mm yr}^{-1}$ gives $K_{\text{LLR}} = 3.792$ (scenario E2; note that calibrating against the Earth-only $\dot{a}_\oplus = 38.71\text{ mm yr}^{-1}$ gives $3.751$, a 1% difference). For a low-eccentricity orbit around a rapidly rotating planet, Goldreich & Sari (2009, Eqs. 21–22) give the constant-$Q$ relations $\dot{e}_{M,\oplus}/e_M = (57/8) n (k_2/Q)_\oplus (M_M/M_\oplus)(R_\oplus/a)^5$ and $\dot{a}_\oplus/a = 3 n (k_2/Q)_\oplus (M_M/M_\oplus)(R_\oplus/a)^5$, giving $K_{\text{CPL}} = (57/8)/3 = 19/8 = 2.375$ (scenario E2$-$). Because today's elevated $K_{\text{LLR}}$ arises from near-resonance of the oceanic $\text{N}_2$ constituent, which need not persist across tectonic cycles, we take $K \in [2.375, 3.792]$ with $\lambda_M = 1$ (E2$-$ to E2) as the physically plausible range, while evaluating E0 ($e_M = e_{M,0}$ fixed), E1 ($\dot{e}_M = +1.50 \times 10^{-11}\text{ yr}^{-1}$ held constant at $\dot{a}_0$), and E2+ ($K = 3.792, \lambda_M = 0$) as sensitivity cases.

Second, to determine how $q(t)/a(t)$ responds to changes in $e_M$ and $a$, we performed 11 direct 200-year three-body Sun–Earth–Moon integrations using an eighth-order Dormand–Prince Runge–Kutta integrator (`DOP853`, relative tolerance $10^{-10}$; `m4_orbit_runs.py`). In each run, semimajor axis $a_n = (\mu_{\text{EM}}/n^2)^{1/3}$ is measured from the fitted mean motion $n$—matching the LLR definition of $\dot{a}_0$—and initial osculating eccentricity is iteratively adjusted via the secant method until time-averaged osculating eccentricity matches the target $e_M$ to $< 2 \times 10^{-5}$. Parabolic interpolation refines all perigees occurring near Earth's aphelion ($r_\odot > 0.9995\,\text{au}[1 + e_{\oplus,0}]$; ~180–217 perigees per run). Fitting least squares through the present-day calibration run yields

$$\frac{q(t)}{a(t)} = \left[\frac{q_0}{a_0} - \beta\bigl(1 + \delta x(t)\bigr)\bigl(e_M(t) - e_{M,0}\bigr)\right]\bigl(1 + \gamma x(t)\bigr), \qquad x(t) \equiv \frac{a(t)}{a_0} - 1, \tag{10}$$

with $\beta = 1.19$ (fitted $\beta = 1.193$), $\gamma = -0.041$ ($-0.0410$), and $\delta = 0.45$ ($0.44$). Equation (10) reproduces all 11 three-body runs to within $0.025$ percentage points in $q/a$ (~$97\text{ km}$). Notably, $\gamma = -0.041 < 0$ shows that at fixed mean eccentricity, stronger solar perturbation farther out stretches aphelion perigee slightly closer than strict proportionality, delaying $T_2$ by ~30 Myr at $\dot{a}_0$.

### 3.6. Physical Lunar Recession Histories and Geological Calibration (Model M5)

For scenarios driven by normalized terrestrial tidal dissipation $f(t)$ at fixed lunar orbit ($f(0) = 1$ for modern oceans), orbital expansion obeys

$$\frac{da}{dt} = \dot{a}_0\,f(t)\left(\frac{a}{a_0}\right)^{-11/2}, \tag{11}$$

which separates and integrates analytically on a $1\text{ Myr}$ trapezoidal grid:

$$a(t) = a_0 \left[1 + \frac{13}{2}\frac{\dot{a}_0}{a_0}\int_0^t f(t')\,dt'\right]^{2/13}. \tag{12}$$

Four scenario families span current geophysical theory:
- **S1 (Modern dissipation upper bound):** $f(t) = 1$ indefinitely. Because S1 run backward ($t < 0$) collapses the Moon to $a = 0$ at $1.544\text{ Ga}$—violating every Precambrian datum older than $1.5\text{ Ga}$—it is treated strictly as a fast-recession bound rather than a weighted forecast.
- **S2 (Supercontinent ocean-tide trajectories):** $f(t)$ follows the four digitized global $\text{M}_2$ dissipation curves of Davies et al. (2020, Fig. 3)—Pangaea Ultima ($0$–$250\text{ Myr}$), Novopangaea ($0$–$200\text{ Myr}$), Aurica ($0$–$250\text{ Myr}$), and Amasia ($0$–$200\text{ Myr}$)—rescaled by $0.4\%$–$1.4\%$ so $f(0) = 1$, and transitions thereafter to the geological long-term mean $f_{\text{after}}$ (S4).
- **S3 (Analytical ocean-resonance trajectory):** $a(t)$ follows the $4.5\text{ Gyr}$ forward integration of Tyler (2021, Fig. 6B, $h = 2.3\text{ km}, \tilde{T} = 40$), digitized at pixel resolution from the published vector/raster plate and anchored to $a(0) = a_0$.
- **S4 (Deep-time geological mean):** Constant $f$ calibrated by inverting equation (12) through each of six primary Precambrian sedimentary distance constraints ($1.215$–$3.22\text{ Ga}$):

$$f_{\text{const}}(t_{\text{age}}, a_{\text{obs}}) = \frac{1 - (a_{\text{obs}}/a_0)^{13/2}}{(13/2)(\dot{a}_0 / a_0)\,t_{\text{age}}}. \tag{13}$$

Because the Mesoproterozoic points ($1.215$–$1.634\text{ Ga}$) require $f = 0.592$–$0.683$ whereas Paleoproterozoic and Archean points ($2.46$–$3.22\text{ Ga}$) require $f = 0.430$–$0.432$, S4 spans three benchmark levels: S4-low ($f = 0.43$), S4 central ($f = 0.60$, median $0.595$), and S4-high ($f = 0.68$).

### 3.7. Monte Carlo Propagation, Sensitivity Ranking, and Ocean-Loss Cutoff (Model M6 and H3)

In Model M6 (`run_m6.py`), $N = 4,000$ stratified Monte Carlo realizations (fixed seed `20261126`, 1,000 per group S1–S4) sample: (i) scenario family, weighted equally across the three physically viable groups ($\text{S2} : \text{S3} : \text{S4} = 1/3 : 1/3 : 1/3$, $\text{S1} = 0$), with equal S1–S4 weighting ($1/4$ each) reported as a sensitivity test; (ii) supercontinent realization uniformly among the four S2 configurations; (iii) long-term dissipation $f \sim \mathcal{U}(0.43, 0.68)$ for S4 and post-supercontinent S2; (iv) present-day recession rate $\dot{a}_0 \sim \mathcal{U}(37.3, 39.3)\text{ mm yr}^{-1}$ ($\pm 1\text{ mm yr}^{-1}$ climate sensitivity; Kiani Shahvandi 2025), unused in S3; (v) solar track, assigning weight $1/2$ to Bahcall et al. (2001) and $1/6$ to each of the three MIST matchings so the two stellar codes carry equal total weight; and (vi) terrestrial eccentricity pumping $K \sim \mathcal{U}(2.375, 3.792)$ with $\lambda_M = 1$. One-at-a-time sensitivity swings ("tornado" decomposition) perturb each input across its full range around the central physical baseline (S4 with $f = 0.60$, $\dot{a}_0 = 38.30\text{ mm yr}^{-1}$, Bahcall Sun, $K = 3.083$).

In Model H3 (`run_h3.py`), abrupt ocean loss at epoch $t_{\text{ocean}}$ switches $f(t)$ for $t > t_{\text{ocean}}$ to the solid-Earth body-tide fraction $f_{\text{solid}} = 0.05$ (Williams & Boggs 2016, Section 5.3 and Table 6). Using Bahcall's Table 2 luminosity track, the 3D global climate model runaway-greenhouse threshold of Leconte et al. (2013; $375\text{ W m}^{-2} \approx +10\%$ insolation above modern $340\text{ W m}^{-2}$) occurs at $t_{\text{ocean}} \approx 1.1\text{ Gyr}$, whereas the rapid moist-greenhouse water-loss regime of Wolf & Toon (2015; $+19\%$ to $+21\%$ solar constant) occurs at $t_{\text{ocean}} \approx 2.0$–$2.2\text{ Gyr}$. We evaluate deterministic delays across $t_{\text{ocean}} \in [0.6, 2.4]\text{ Gyr}$ and rerun the 4,000-sample Monte Carlo drawing $t_{\text{ocean}} \sim \mathcal{U}(1.1, 2.2)\text{ Gyr}$ independently of the solar-track draw (the window itself comes from Bahcall's luminosity track).

---

## 4. VALIDATION AND REPRODUCTION OF PREVIOUS ESTIMATES

### 4.1. Present-Day Calibration and Five-Millennium Central Eclipse Proportions

Before projecting into the deep future, every component of the model was subjected to 121 automated unit and physical validation tests (`test_eclipse_model.py`), all passing. Table 2 summarizes the primary validation benchmarks.

**Table 2.** Summary of Model Validation Checks Against Independent Observational, Ephemeris, and Geological Benchmarks

| Validation Test | Model Result | Benchmark Target | Reference |
|---|---|---|---|
| Aphelion solar diameter ($e_{\oplus,0} = 0.0167$) | $1,886.''9$ | $1,887.''7$ ($-0.04\%$; Auwers $R_\odot$) | Meeus (2003) |
| Present best-case margin (sub-lunar / geocentric) | $+8.18\%$ / $+6.24\%$ | $+8.2\%$ / $+6.25\%$ | Meeus (2003); Fienberg (2006) |
| Central-eclipse split: total / hybrid / annular | $41.6\% / 6.7\% / 51.6\%$ | $41.4\% / 7.5\% / 51.1\%$ ($N=7,604$) | Espenak & Meeus (2006) |
| Published estimates reproduced (8 values) | All 8 within $3.2\%$ | Stated dates ($246$–$3,537\text{ Myr}$) | Table 3 (Holmes: note a) |
| Solar radius at age $7.13\text{ Gyr}$ (BP2000 vs. SS08) | $1.1117$ vs. $1.1048\,R_{\odot,0}$ | Agreement within $0.61\%$ | Bahcall et al. (2001); Schröder & Smith (2008) |
| Rice PDF peaks at $0.5, 2.5, 5.0\text{ Gyr}$ | $27.1, 26.8, 26.4$ at $e \approx 0.025$ | $\approx 27, 26.5, 26$ | Laskar (2008, Fig. 13) |
| 3-body run: mean $e_M$ and $q_{\text{aph}}$ today | $0.0546$; $357,593\text{ km}$ | $0.0549$; $357,345\text{ km}$ ($+0.07\%$) | Williams & Boggs (2016); Meeus (2003) |
| Analytic shape formula vs. 11 three-body runs | Max residual $0.025\%$ ($97\text{ km}$) | Exact 3-body perigees | `m4_orbit_runs.py` |
| Present lunar eccentricity rate (scenario E2) | $+15.02 \times 10^{-12}\text{ yr}^{-1}$ | $(+15.0 \pm 1.0) \times 10^{-12}\text{ yr}^{-1}$ | Williams & Boggs (2016, Table 11) |
| Past lunar $e_M$ at $2.46\text{ Ga}$ (scenario E2$-$) | $0.0578$ (vs. $0.0549$ today) | "Relatively constant" to $3\text{ Ga}$ | Daher et al. (2021, Fig. 7b) |
| Digitized Davies Fig. 3 means (Aurica / Amasia) | $0.648$ / $0.733$ (15 pts $\le 0.06$) | $0.64$ / $\sim 0.70$ stated in text | Davies et al. (2020, Sects. 3–4) |
| Digitized Tyler Fig. 6B synodic/sidereal month | Within $0.04\text{ days}$ ($0.13\%$) | Panel F month curve ($0.5$–$3.5\text{ Gyr}$) | Tyler (2021, Fig. 6F) |

A particularly stringent end-to-end test of present-day calibration is reproducing the observed partitioning of central solar eclipses without adjustable parameters (`eclipse_share_check.py`). Integrating the Sun-perturbed lunar orbit over $1,000\text{ yr}$ ($12,355$ conjunctions in ecliptic longitude, mean conjunction distance $381,581\text{ km}$, range $357,128$–$406,667\text{ km}$) yields $1,571$ central eclipses ($|\gamma| = |d \sin\beta_M / R_\oplus| < 1$). Classifying each central eclipse with $k = 0.272274$ and $R_{\odot,0} = 695,700\text{ km}$—total if the umbral cone reaches Earth's limb ($\sqrt{d^2 - R_\oplus^2}$), annular if it falls short even at mid-eclipse ($d - R_\oplus\sqrt{1 - \gamma^2}$), and hybrid otherwise—yields $41.6\%$ total, $6.7\%$ hybrid, and $51.6\%$ annular. The largest difference from the 7,604 central eclipses of the Five Millennium Canon ($41.4\%$, $7.5\%$, and $51.1\%$; Espenak & Meeus 2006) is about $0.7$ percentage points, within the $\pm 1.3$ percentage point multinomial sampling error. Notably, an unweighted average across all $12,355$ new Moons underpredicts total eclipses ($39.7\%$) because closer lunar distances subtend a wider central-eclipse latitude window $\arcsin(R_\oplus/d)$; weighting by $\arcsin(R_\oplus/d)$ restores $41.6\%$ total, $6.9\%$ hybrid, and $51.5\%$ annular.

### 4.2. Resolving the Factor-of-Five Disagreement Among Existing Estimates

Table 3 and Figure 1 compare all published eclipse-extinction dates with our reproductions from each author's stated inputs. All eight estimates are reproduced in Model M1 to within $3.2\%$; Holmes's (undated) $1,170\text{ Myr}$ is matched ($1,173\text{ Myr}$, $+0.2\%$) only once his secular lunar eccentricity rise is included ($979\text{ Myr}$, $-16.3\%$, without it), showing that the published factor-of-five spread stems from differing physical assumptions and definitions.

**Table 3.** Diagnostic Reproduction of Published Eclipse-Extinction Estimates and Reconciliation of Their Assumptions

| Source and Kind | Quantity Quoted | Reported (Myr) | Reproduced (Myr) | Diff. (%) | Dominant Reason for Departure from Physical Constraints |
|---|---|---|---|---|---|
| Odenwald (2024), blog | Last total eclipse | 246 | 246 | $-0.2$ | Quadratic Moon fit implies $\sim 4.5\text{ cm yr}^{-1}$ perigee retreat (text says $\sim 3$); aphelion Sun $1.1\%$ oversized; solar slope $8.9\%\text{ Gyr}^{-1}$ ($2.3\times$ BP2000); geocentric |
| Gonzalez (1999), RAS feature | Uninterrupted "perfect" ($\ge 30''$) | ~250 | 256 | $+2.4$ | Two large errors nearly cancel: extrapolating Simon et al. (1994) $\dot{e}_M = -1.6\times 10^{-8}\text{ cy}^{-1}$ cuts $322\text{ Myr}$, while oversized $35'11''$ Moon adds $250\text{ Myr}$ |
| Gonzalez (1999), RAS feature | Uninterrupted totality ($T_1$-like) | ~300 | 307 | $+2.2$ | Same cancellation ($-383\text{ Myr}$ from $\dot{e}_M < 0$ vs. $+252\text{ Myr}$ from $35'11''$ Moon), plus constant $3.82\text{ cm yr}^{-1}$ recession |
| Popinchalk (2024), preprint | Last total eclipse | ~380 | 388 | $+2.1$ | Uses mean lunar perigee ($e_M = 0.0549$, $-174\text{ Myr}$), geocentric observer ($-179\text{ Myr}$), a Sun $1,900.''7$ across implied by his rounded $234,400$-mile threshold ($0.9\%$ smaller than at $1\text{ au}$, $+98\text{ Myr}$; with the true $1$-au Sun his setup gives $291\text{ Myr}$), static Sun ($+175\text{ Myr}$), and smaller terms (recession rule $+3$, lunar radius $+9\text{ Myr}$) ($T_1$-like) |
| Fienberg (2006), magazine | Simple total-eclipse end | $> 600$ | 596 | $-0.7$ | Accidental cancellation: geocentric observer ($-179\text{ Myr}$) nearly offsets omitted solar expansion ($+223\text{ Myr}$) at $e_{\oplus,0} = 0.0167$ and $3.8\text{ cm yr}^{-1}$ |
| Meeus (2002), book | Onset of intermittency ($T_1$) | ~620 | 636 | $+2.5$ | Circular Earth orbit ($e_\oplus = 0$), constant $3.8\text{ cm yr}^{-1}$, static Sun ($+175\text{ Myr}$ vs. growing Sun), fixed lunar $e_M$ |
| Meeus (2002), book | Final total eclipse ($T_2$) | ~1,210 | 1,249 | $+3.2$ | Extreme Earth orbit ($e_\oplus \approx 0.058$), constant $3.8\text{ cm yr}^{-1}$ (too fast), static Sun ($+358\text{ Myr}$); fast recession and static Sun partially cancel |
| Holmes (undated), web page | Meeus rescaled to $1.3\text{ cm yr}^{-1}$ | 3,537 | 3,651 | $+3.2$ | Illustrative step before adding solar growth; violates H2 solar-expansion bound |
| Holmes (undated), web page | Final total eclipse ($T_2$) | ~1,170 | 1,173$^{\text{a}}$ | $+0.2$ | Adopts unreferenced $1.3\text{ cm yr}^{-1}$ and linear $9.1\%\text{ Gyr}^{-1}$ solar growth ($>2\times$ BP2000), plus $\dot{e}_M = +0.0143\text{ Gyr}^{-1}$ |

*Note.* $^{\text{a}}$Model M1 (`eclipse_model.py`) includes Holmes's stated secular eccentricity rate $\dot{e}_M = +0.0143\text{ Gyr}^{-1}$, mapped to the closest approach with the orbit-run response ($\beta = 1.19$, $\delta = 0.45$), giving $1,173\text{ Myr}$ ($+0.2\%$). With a Keplerian response ($\beta = 1$, $\delta = 0$) it gives $1,133\text{ Myr}$ ($-3.2\%$), and without the eccentricity rise $979\text{ Myr}$ ($-16.3\%$) (`holmes_variants`).

![Figure 1](results/paper_fig1_published_reproductions.png)

**Figure 1.** Comparison of published eclipse-extinction dates (filled black circles) with values reproduced from each source's stated assumptions (green diamonds), alongside the probabilistic 5%–95% intervals and medians for intermittency onset $T_1$ (blue shaded band and dashed line) and the 1% threshold $T_2$ (orange shaded band and dashed line) derived in Model M6. For Holmes (undated), the open gray square shows the Model M1 partial reproduction without lunar eccentricity growth ($979\text{ Myr}$), connected by a dotted line to the full reproduction incorporating his stated $\dot{e}_M = +0.0143\text{ Gyr}^{-1}$ ($1,173\text{ Myr}$).

Step-by-step waterfall traces reveal four systematic sources of divergence:
1. *Conflating $T_1$ and $T_2$:* Meeus's two dates ($620$ and $1,210\text{ Myr}$) correspond closely to $e_\oplus = 0$ ($636\text{ Myr}$) and $e_\oplus = 0.058$ ($1,249\text{ Myr}$), yielding a flickering ratio $\mathcal{F} = 0.95$ (reproduced: $0.96$). Authors quoting ~250–620 Myr (Gonzalez, Popinchalk, Fienberg, Meeus's first date) describe $T_1$ or present-$e_\oplus$ crossings, whereas Meeus's $1,210\text{ Myr}$ and Holmes's $1,170\text{ Myr}$ describe $T_2$.
2. *Internal inconsistencies in polynomial fits and short-term ephemerides:* Starting from Odenwald's $246\text{ Myr}$ (`T^2 - 27T + 2010` vs. `17T + 1908` arcsec, $T$ in $100\text{ Myr}$), replacing his lunar polynomial with $\dot{a}_0 = 38.30\text{ mm yr}^{-1}$ adds $+34\text{ Myr}$, Meeus's $q_0$ and $k$ shift by $-15\text{ Myr}$, moving the observer to Earth's surface adds $+95\text{ Myr}$, correcting his oversized present aphelion Sun ($1,908''$ vs. $1,886.''9$) adds $+60\text{ Myr}$, and replacing his $8.9\%\text{ Gyr}^{-1}$ linear solar growth with Bahcall's solar model adds $+162\text{ Myr}$, reaching our M2 $e_{\oplus,0}$ baseline of $583\text{ Myr}$. Similarly, Gonzalez's $256\text{ Myr}$ perfect-eclipse reproduction rests on extrapolating Simon et al.'s (1994) millennial polynomial term $\dot{e}_M = -1.6 \times 10^{-8}\text{ cy}^{-1}$ over $10^8\text{ yr}$, which drives lunar perigee outward at $61,504\text{ km Gyr}^{-1}$—nearly double the $33,753\text{ km Gyr}^{-1}$ tidal recession and opposite in sign to LLR's measured $+1.50 \times 10^{-11}\text{ yr}^{-1}$! Removing that unphysical decline jumps his perfect-eclipse date by $+322\text{ Myr}$ (to $578\text{ Myr}$), which was masked in his calculation because his stated maximum Moon ($35'11''$) exceeds the largest angular diameter the Moon ever attains even at extreme perihelion perigee ($34.'14$ at $356,371\text{ km}$; $34.'02$ at aphelion perigee $357,345\text{ km}$), inflating his baseline by $+250\text{ Myr}$.
3. *Compensating omissions:* In Fienberg (2006), placing the observer at Earth's center shortens totality by $179\text{ Myr}$ while omitting solar growth extends it by $223\text{ Myr}$, yielding $596\text{ Myr}$ vs. our M2 baseline of $583\text{ Myr}$ by coincidence. In Meeus (2002), omitting solar growth inflates $T_2$ by $+358\text{ Myr}$ ($1,239$ vs. $881\text{ Myr}$), which accidentally masks much of the downward bias from extrapolating today's rapid $3.8\text{ cm yr}^{-1}$ recession rate!

### 4.3. Solar Track Cross-Checks, Orbit-Integration Fidelity, and Deep-Time Geological Consistency

Across the four full solar tracks (Bahcall BP2000 and MIST matched by age, radius, and luminosity), solar radius at $+1\text{ Gyr}$ spans $1.0361$–$1.0430\,R_{\odot,0}$, moving constant-rate $T_2$ across only $853$–$895\text{ Myr}$ (a $42\text{ Myr}$ spread). Input-constant swaps (`check_constants.py`) likewise confirm insensitivity to modern metrological debates: adopting Emilio et al.'s (2012) transit solar radius ($696,342\text{ km}$) shifts M3 $T_2$ by $-6.8\text{ Myr}$, Brown & Christensen-Dalsgaard's (1998) photospheric radius ($695,508\text{ km}$) by $+2.0\text{ Myr}$, Takata & Gough's (2024) acoustic radius ($695,780\text{ km}$, as quoted by Rozelot & Kosovichev 2026) by $-0.8\text{ Myr}$, NASA's $k = 0.272281$ by $+0.2\text{ Myr}$, and meteoritic solar age $4.567\text{ Gyr}$ by $+0.2\text{ Myr}$.

In contrast, backward integration of equation (12) against the seven Precambrian geological distance proxies (Table 4 and Figure 2) demonstrates why constant modern dissipation (S1) is untenable and why S4 must be treated as a distribution rather than a single constant.

**Table 4.** Precambrian Earth–Moon Distance Constraints and Constant-Dissipation Backward Residuals

| Age (Ga) | Geological Unit and Method | $a_{\text{obs}}$ (km) | Published Error$^{\text{a}}$ (km) | Adopted $1\sigma$ (km) | Exact $f_{\text{const}}$ | Residual: S4-low ($f=0.43$) | Residual: S4 ($f=0.60$) | Residual: S4-high ($f=0.68$) | Source |
|---|---|---|---|---|---|---|---|---|---|
| $1.215$ | Yemahe Fm., cyclostratigraphy | $341,370$ | $\pm 1,700$ ($1\sigma$) | $1,700$ | $0.683$ | $+19,364\text{ km}$ ($+11.4\sigma$) | $+7,044\text{ km}$ ($+4.1\sigma$) | $+304\text{ km}$ ($+0.2\sigma$) | Zhou et al. (2024) |
| $1.400$ | Xiamaling Fm., cyclostratigraphy | $340,900$ | $\pm 2,600$ ($2\sigma$) | $1,300$ | $0.598$ | $+15,363\text{ km}$ ($+11.8\sigma$) | $-245\text{ km}$ ($-0.2\sigma$) | $-9,205\text{ km}$ ($-7.1\sigma$) | Meyers & Malinverno (2018) |
| $1.480$ | Wumishan Fm., cyclostratigraphy | $333,560$ | $\pm 2,100$ ($1\sigma$) | $2,100$ | $0.628$ | $+20,670\text{ km}$ ($+9.8\sigma$) | $+3,415\text{ km}$ ($+1.6\sigma$) | $-6,747\text{ km}$ ($-3.2\sigma$) | Zhou et al. (2024) |
| $1.634$ | Chuanlinggou Fm., cyclostratigraphy | $330,290$ | $\pm 1,640$ ($1\sigma$) | $1,640$ | $0.592$ | $+19,836\text{ km}$ ($+12.1\sigma$) | $-1,094\text{ km}$ ($-0.7\sigma$) | $-14,188\text{ km}$ ($-8.7\sigma$) | Zhou et al. (2024) |
| $1.787^{\text{b}}$ | Paleoproterozoic cyclostratigraphy | $330,512$ | $+1,446/-877$ | $\sim 1,150$ | $0.540$ | $+15,256\text{ km}$ ($+13.3\sigma$) | $-10,196\text{ km}$ ($-8.9\sigma$) | $-27,497\text{ km}$ ($-23.9\sigma$) | Fan et al. (2026) |
| $2.460$ | Joffre BIF, cyclostratigraphy | $321,800$ | $\pm 6,500$ ($2\sigma$) | $3,250$ | $0.430$ | $+0\text{ km}$ ($+0.0\sigma$) | $-83,992\text{ km}$ ($-25.8\sigma$) | Collapses at $2.27\text{ Ga}$ | Lantink et al. (2022) |
| $3.220$ | Moodies Group, tidal rhythmites | $269,080$ | $\sim 0.70\,a_0$ | $\dots$ | $0.432$ | $+2,001\text{ km}$ | Collapses at $2.57\text{ Ga}$ | Collapses at $2.27\text{ Ga}$ | Eulenfeld & Heubeck (2023) |

*Notes.* $^{\text{a}}$Zhou et al. (2024) report $1\sigma$ uncertainties, whereas Meyers & Malinverno (2018) and Lantink et al. (2022) report $2\sigma$ uncertainties in their published abstracts and figures. Both are halved to $1\sigma$ here, as in `eclipse_model.py` (`ROCK_RECORD`), and residuals are computed by `run_m5.py`. The weighted least-squares fit to the five primary points with uncertainties gives $f_{\text{WLS}} = 0.528$ ($\chi^2 = 237.0$, $4\text{ d.o.f.}$); because `S4` levels ($0.43, 0.60, 0.68$) are defined from the minimum, median ($0.595$), and maximum of $f_{\text{const}}$ across the six primary central values, all forward trajectories are unaffected.  
$^{\text{b}}$Supporting datum: mean of two non-independent methods ($329,732^{+888}_{-877}\text{ km}$ and $331,292^{+1,446}_{-1,418}\text{ km}$) on the same section.

No single constant $f$ fits the geological archive ($\chi^2 = 237.0$ for $4\text{ d.o.f.}$ with $1\sigma$ uncertainties; `m5_results.md`). Time-averaged tidal dissipation rose from $f \approx 0.43$ prior to $2.46\text{ Ga}$ to $f \approx 0.59$–$0.68$ over the past $1.6\text{ Gyr}$, and to $f = 1.0$ in today's resonant Atlantic, confirming that future constant-mean baselines must span $f \in [0.43, 0.68]$. Likewise, running lunar eccentricity equation (9) backward to $2.46\text{ Ga}$ at the average recession rate shows that $K_{\text{CPL}} = 2.375$ (E2$-$) keeps $e_M = 0.0578$ nearly invariant—matching the explicit ocean-tide result of Daher et al. (2021, Fig. 7b)—whereas E2 lowers past $e_M$ by 18% ($0.0450$) and omitting lunar damping (E2+) halves it ($0.0280$).

![Figure 2](results/m5_recession_histories.png)

**Figure 2.** Past and future Earth–Moon semimajor axis trajectories across recession scenarios S1–S4 compared with Precambrian geological constraints (filled circles: primary data; open square: supporting Fan et al. 2026 datum; note that the plotted error bar on the $2.46\text{ Ga}$ Lantink et al. 2022 point shows the published $\pm 6,500\text{ km}$ $2\sigma$ range). In the past ($t < 0$), constant modern dissipation S1 (blue) collapses to $a = 0$ at $1.54\text{ Gyr}$ ago, whereas the S4 band ($f = 0.43$–$0.68$, gold shading; $f = 0.60$ solid gold curve) brackets the Mesoproterozoic and Paleoproterozoic–Archean regimes. In the future ($t > 0$), colored dots mark the 1% threshold $T_2$ ($99\%/1\%$ definition, scenario E2) along S1, S2 (four supercontinents, orange), S4 (gold), and S3 (Tyler 2021 ocean-resonance curve, green).

---

## 5. RESULTS

### 5.1. Progression Across Hierarchical Models (M0–M5)

Tracing a single benchmark trajectory from M0 through M5 illustrates how competing physical effects reshape eclipse lifetimes:
- **Static Sun vs. Growing Sun (M0 $\to$ M2):** At constant $\dot{a}_0 = 38.30\text{ mm yr}^{-1}$ and fixed $e_M$, adding Bahcall's solar expansion brings $e_\oplus = 0$ ($T_1$) forward by $175\text{ Myr}$ ($631 \to 456\text{ Myr}$) and $e_\oplus = 0.058$ ($T_2$) forward by $358\text{ Myr}$ ($1,239 \to 881\text{ Myr}$), cutting lifetimes by 28%–29%.
- **Fixed Extremes vs. Chaotic Eccentricity Statistics (M2 $\to$ M3):** Replacing $e_\oplus \in \{0, 0.058\}$ with Laskar's (2008) Rice survival thresholds ($99\%/1\%$) shifts $(T_1, T_2)$ at $\dot{a}_0$ from $(456, 881)\text{ Myr}$ to $(482, 934)\text{ Myr}$ ($\mathcal{F} = 0.94$), because $e_\oplus$ exceeds $0.058$ roughly 3.0%–3.2% of the time ($e_{0.01} = 0.0657$ at $1\text{ Gyr}$).
- **Static Lunar Orbit Shape vs. Three-Body Stretching and Tidal $\dot{e}_M$ (M3 $\to$ M4):** At constant $\dot{a}_0$, solar perigee stretching ($\gamma = -0.041$) delays $(T_1, T_2)$ slightly to $(498, 964)\text{ Myr}$ (E0). Adding tidal lunar eccentricity pumping delays $(T_1, T_2)$ substantially to $(544, 1,064)\text{ Myr}$ under constant-$Q$ pumping (E2$-$) and $(606, 1,212)\text{ Myr}$ under modern LLR ratios (E2), because each $+0.01$ rise in $e_M$ brings aphelion perigee $1.28\%$ closer.
- **Constant $\dot{a}_0$ vs. Physical Recession Histories (M4 $\to$ M5):** Incorporating the $a^{-11/2}$ weakening of tidal torque and sub-modern future ocean dissipation pushes both dates into the $0.7$–$2.1\text{ Gyr}$ regime (Table 5 and Figure 3).

**Table 5.** Deterministic Threshold Dates ($T_1$ and $T_2$) Across Physical Recession Histories (Model M5; $99\%/1\%$ Thresholds, Bahcall Sun)

| Scenario | Mean $\dot{a}$, $0$–$0.25\text{ Gyr}$ ($\text{cm yr}^{-1}$) | Mean $\dot{a}$, $0$–$1\text{ Gyr}$ ($\text{cm yr}^{-1}$) | $a(+1\text{ Gyr})$ (km) | $a(+2\text{ Gyr})$ (km) | E0: $T_1 / T_2$ (Myr) | E2$-$: $T_1 / T_2$ (Myr) | E2: $T_1 / T_2$ (Myr) | Flickering Ratio $\mathcal{F}$ (E2) |
|---|---|---|---|---|---|---|---|---|
| S1: Modern dissipation ($f = 1$, bound) | $3.59$ | $3.07$ | $415,094$ | $436,814$ | $547 / 1,134$ | $595 / 1,237$ | $661 / 1,383$ | $1.09$ |
| S2: Pangaea Ultima (Davies et al. 2020) | $3.35$ | $2.23$ | $406,665$ | $421,871$ | $672 / 1,418$ | $709 / 1,477$ | $774 / 1,603$ | $1.07$ |
| S2: Novopangaea (Davies et al. 2020) | $1.92$ | $1.93$ | $403,731$ | $419,484$ | $763 / 1,497$ | $782 / 1,537$ | $838 / 1,652$ | $0.97$ |
| S2: Aurica (Davies et al. 2020) | $2.45$ | $2.04$ | $404,808$ | $420,357$ | $730 / 1,468$ | $756 / 1,515$ | $815 / 1,634$ | $1.01$ |
| S2: Amasia (Davies et al. 2020) | $2.55$ | $2.06$ | $405,012$ | $420,523$ | $724 / 1,463$ | $750 / 1,511$ | $810 / 1,631$ | $1.01$ |
| S3: Ocean-resonance model (Tyler 2021) | $0.93$ | $0.81$ | $392,517$ | $399,624$ | $1,119 / 2,122$ | $1,058 / 2,021$ | $1,097 / 2,083$ | $0.90$ |
| S4-low: Geological low ($f = 0.43$) | $1.60$ | $1.48$ | $399,207$ | $411,495$ | $877 / 1,713$ | $876 / 1,709$ | $924 / 1,807$ | $0.96$ |
| S4: Geological central ($f = 0.60$) | $2.21$ | $1.99$ | $404,313$ | $419,955$ | $745 / 1,482$ | $768 / 1,525$ | $826 / 1,642$ | $0.99$ |
| S4-high: Geological high ($f = 0.68$) | $2.49$ | $2.22$ | $406,598$ | $423,632$ | $696 / 1,396$ | $725 / 1,455$ | $785 / 1,579$ | $1.01$ |

An instructive physical reversal emerges in Table 5 under slow recession (S3, $\bar{\dot{a}} = 0.81\text{ cm yr}^{-1}$, and S4-low under E2$-$): because terrestrial eccentricity pumping scales with $da/dt$ whereas solid-Moon eccentricity damping persists independently of ocean tides, lunar damping outweighs terrestrial pumping during slow-recession epochs ($\dot{e}_M < 0$, confirming Williams & Boggs 2016). Consequently, $e_M$ shrinks over time in S3, causing E2 ($2,083\text{ Myr}$) and E2$-$ ($2,021\text{ Myr}$) to terminate totality *earlier* than the fixed-eccentricity E0 model ($2,122\text{ Myr}$). Across all physical scenarios, the intermittent flickering era lasts almost exactly as long as the continuous era preceding it ($\mathcal{F} = 0.90$–$1.09$ under $99\%/1\%$).

![Figure 3](results/paper_fig2_probability_physical.png)

**Figure 3.** Evolution of eclipse geometry and totality probability across physical recession scenarios (with lunar orbital shape E2 and Bahcall et al. 2001 solar evolution). (a) Topocentric umbral diameter of the closest aphelion Moon along S1 (blue solid), S2 Amasia (orange dashed), S4 central (purple solid), and S3 Tyler (green solid), plotted against the expanding aphelion Sun angular-diameter band spanning circular Earth orbit ($e_\oplus = 0$, upper gold dashed boundary) to the 1% high-eccentricity tail ($e_\oplus = 0.066$, lower gold dotted boundary). (b) Corresponding percentage of time $P_{\text{tot}}(t)$ that totality is geometrically possible, alongside the zero-recession solar-only upper bound (H2, gray dashed curve). Horizontal dotted lines mark the $99\%$ ($T_1$) and $1\%$ ($T_2$) thresholds.

### 5.2. Probabilistic Constraints on the 99% and 1% Thresholds ($T_1$ and $T_2$)

Propagating all parameter uncertainties simultaneously in the 4,000-sample Monte Carlo ensemble (Model M6; Table 6 and Figure 4) yields our headline constraints:
- **Onset of intermittent totality ($T_1$):** median $840\text{ Myr}$, $16\%$–$84\%$ ($1\sigma$-equivalent) interval $767$–$1,078\text{ Myr}$, and $5\%$–$95\%$ interval $730$–$1,101\text{ Myr}$.
- **1% geometric feasibility threshold ($T_2$):** median $1,664\text{ Myr}$, $16\%$–$84\%$ interval $1,536$–$2,042\text{ Myr}$, and $5\%$–$95\%$ interval $1,477$–$2,083\text{ Myr}$.

Under the headline weighting, the cumulative probability of reaching the geometric feasibility threshold ($T_2$) is $0\%$ by $1.0\text{ Gyr}$, $8\%$ by $1.5\text{ Gyr}$, $73\%$ by $2.0\text{ Gyr}$, and $100\%$ by $2.5\text{ Gyr}$ (maximum $T_2$ across all 4,000 realizations: $2,142\text{ Myr}$). Including the unphysical S1 upper-speed bound with equal $25\%$ weight shifts the medians modestly downward to $T_1 = 803\text{ Myr}$ and $T_2 = 1,600\text{ Myr}$, pulling the 5th percentile of $T_2$ down to $1,254\text{ Myr}$ while leaving the 84th and 95th percentiles virtually unchanged ($2,027$ and $2,078\text{ Myr}$).

**Table 6.** Monte Carlo Probability Distributions for $T_1$ and $T_2$ ($N = 4,000$, $99\%/1\%$ Thresholds)

| Ensemble / Recession Sub-Group | Quantity | 5th Pct. (Myr) | 16th Pct. (Myr) | Median (Myr) | 84th Pct. (Myr) | 95th Pct. (Myr) |
|---|---|---|---|---|---|---|
| **Headline (S2, S3, S4 equal; S1 bound)** | **$T_1$** | **730** | **767** | **840** | **1,078** | **1,101** |
| **Headline (S2, S3, S4 equal; S1 bound)** | **$T_2$** | **1,477** | **1,536** | **1,664** | **2,042** | **2,083** |
| Sensitivity: S1, S2, S3, S4 equal ($1/4$ each) | $T_1$ | 603 | 634 | 803 | 1,066 | 1,096 |
| Sensitivity: S1, S2, S3, S4 equal ($1/4$ each) | $T_2$ | 1,254 | 1,323 | 1,600 | 2,027 | 2,078 |
| Sub-group S1 only ($n = 1,000$, upper bound) | $T_1 / T_2$ | $\dots$ / 1,206 | $\dots$ | 625 / 1,301 | $\dots$ | $\dots$ / 1,383 |
| Sub-group S2 only ($n = 1,000$, supercontinents) | $T_1 / T_2$ | $\dots$ / 1,456 | $\dots$ | 791 / 1,591 | $\dots$ | $\dots$ / 1,729 |
| Sub-group S4 only ($n = 1,000$, rock-record mean) | $T_1 / T_2$ | $\dots$ / 1,471 | $\dots$ | 817 / 1,609 | $\dots$ | $\dots$ / 1,757 |
| Sub-group S3 only ($n = 1,000$, Tyler resonance) | $T_1 / T_2$ | $\dots$ / 1,876 | $\dots$ | 1,076 / 2,037 | $\dots$ | $\dots$ / 2,122 |

As Figure 4 reveals, both $T_1$ and $T_2$ are distinctly bimodal: tectonic supercontinent scenarios (S2, median $T_2 = 1,591\text{ Myr}$) and rock-record mean scenarios (S4, median $T_2 = 1,609\text{ Myr}$) form a dominant lower-time mode around $1.55$–$1.65\text{ Gyr}$, whereas Tyler's (2021) analytical post-resonance trajectory (S3, median $T_2 = 2,037\text{ Myr}$) forms a secondary mode near $2.04\text{ Gyr}$. Resolving whether Earth's oceans follow basin-opening supercontinent resonances ($\sim 2\text{ cm yr}^{-1}$) or global spin-controlled post-resonance decay ($\sim 0.8\text{ cm yr}^{-1}$) is therefore the single question that separates a 1% threshold near 1.6 Gyr from one near 2.0 Gyr.

![Figure 4](results/m6_distributions.png)

**Figure 4.** Weighted Monte Carlo probability distributions ($50\text{ Myr}$ bins, $N = 4,000$, headline weights) for the onset of totality intermittency $T_1$ (blue histogram; median $840\text{ Myr}$) and the 1% threshold $T_2$ (orange histogram; median $1,664\text{ Myr}$), compared with the zero-recession solar-growth upper limit for the Bahcall et al. (2001) Sun ($2,957\text{ Myr}$, vertical gray line). Bimodality in both distributions reflects the divergence between tectonic/geological-mean recession (~$2\text{ cm yr}^{-1}$, S2 and S4) and spin-controlled post-resonance recession (~$0.8\text{ cm yr}^{-1}$, S3).

### 5.3. Controlling Uncertainties and Hypothesis Verdicts (H1 and H2)

Table 7 and Figure 5 report the one-at-a-time tornado sensitivity decomposition around the central setup ($T_{1,\text{cen}} = 795\text{ Myr}$, $T_{2,\text{cen}} = 1,580\text{ Myr}$).

**Table 7.** One-at-a-Time Tornado Sensitivity Ranking Around Central Physical Setup (S4 $f=0.60$, Bahcall Sun, $K=3.08$)

| Parameter / Modelling Choice | Category | $T_1$ Low–High (Myr) | $T_1$ Swing (Myr) | $T_2$ Low–High (Myr) | $T_2$ Swing (Myr) | Share of Recession $T_2$ Swing |
|---|---|---|---|---|---|---|
| Future recession history (S2–S4) | Physical input | $739$–$1,078$ | $339$ | $1,512$–$2,052$ | $540$ | $100\%$ |
| Solar evolution model (BP2000, MIST $\times 3$) | Physical input | $751$–$813$ | $62$ | $1,481$–$1,625$ | $144$ | $27\%$ |
| Lunar eccentricity pumping $K$ ($2.38$–$3.79$) | Physical input | $768$–$826$ | $58$ | $1,525$–$1,642$ | $117$ | $22\%$ |
| Present recession $\dot{a}_0 \pm 1\text{ mm yr}^{-1}$ (climate) | Physical input | $787$–$804$ | $17$ | $1,566$–$1,594$ | $28$ | $5\%$ |
| Three-body cross-term $\delta$ ($0.35$–$0.55$) | Fit uncertainty | $795$–$795$ | $0$ | $1,579$–$1,581$ | $2$ | $0.4\%$ |
| Recession including S1 upper bound | Bound | $626$–$1,078$ | $452$ | $1,303$–$2,052$ | $749$ | ($139\%$) |
| Lunar eccentricity widest (E0 to E2+) | Extreme bound | $745$–$912$ | $167$ | $1,482$–$1,842$ | $361$ | ($67\%$) |
| Threshold definition ($95\%/5\%$ to $99.9\%/0.1\%$) | Convention | $765$–$849$ | $83$ | $1,432$–$1,749$ | $317$ | ($59\%$) |

![Figure 5](results/m6_tornado.png)

**Figure 5.** Tornado sensitivity ranking for (left) intermittency onset $T_1$ (central $795\text{ Myr}$) and (right) the 1% threshold $T_2$ (central $1,580\text{ Myr}$). Solid blue bars show genuine physical input uncertainties within the pre-specified plausible domain; gray hatched bars show bounding scenarios (including S1 and E0–E2+) and threshold-definition conventions for scale.

These results yield clear verdicts on Hypotheses H1 and H2:
1. **Verdict on H1 (Survives):** Within the physically plausible input domain, future ocean-tide recession swings $T_2$ by $540\text{ Myr}$ ($1,512$–$2,052\text{ Myr}$) and $T_1$ by $339\text{ Myr}$ ($739$–$1,078\text{ Myr}$). Interestingly, under realistic slow recession, stellar-model selection rises from a $42\text{ Myr}$ effect at constant $\dot{a}_0$ (M2) to second place at $144\text{ Myr}$ in $T_2$ ($27\%$ of the recession swing) and $62\text{ Myr}$ in $T_1$ ($18\%$), because slower lunar retreat gives main-sequence solar expansion nearly twice as long to act. Lunar eccentricity pumping $K$ ranks third ($117\text{ Myr}$, $22\%$), followed by $\dot{a}_0 \pm 1\text{ mm yr}^{-1}$ ($28\text{ Myr}$, $5\%$). Because no secondary input reaches the $50\%$ refutation threshold ($270\text{ Myr}$ for $T_2$, $170\text{ Myr}$ for $T_1$), H1 survives. (As Table 7 notes, H1's survival relies on retaining measured solid-Moon tidal damping: allowing the unphysical E0–E2+ extreme range would swing $T_2$ by $361\text{ Myr}$, or $67\%$ of the S2–S4 recession swing.)
2. **Verdict on H2 (Survives):** Setting $\dot{a}_0 = 0$ disables Earth-tide eccentricity pumping while leaving solid-Moon damping active, which shrinks $e_M$ and lowers $T_2$ to $2,620\text{ Myr}$ (Bahcall Sun, E2/E2$-$); hence, fixed lunar eccentricity (E0) provides the most generous upper bound, and $\partial T_2 / \partial \dot{a} < 0$ holds strictly across all tidal scenarios. Across the four solar tracks, the generous zero-recession $T_2$ limit at $99\%/1\%$ is $2,957\text{ Myr}$ (Bahcall BP2000), $2,601\text{ Myr}$ (MIST same age), $2,836\text{ Myr}$ (MIST same radius), and $3,020\text{ Myr}$ (MIST same luminosity)—and at most $3,251\text{ Myr}$ even at the $0.1\%$ Rice tail. Every track lies well below the $3.5\text{ Gyr}$ refutation threshold.

### 5.4. Sensitivity to Future Ocean Loss (Hypothesis H3)

Because $T_2$ ($1.48$–$2.08\text{ Gyr}$) overlaps the $1.1$–$2.2\text{ Gyr}$ window in which brightening solar insolation is projected to evaporate or photodissociate Earth's oceans, Table 8 and Figure 6 quantify the impact of collapsing tidal dissipation to solid-Earth body friction ($f_{\text{solid}} = 0.05$) at epoch $t_{\text{ocean}}$.

**Table 8.** Delay in $T_2$ ($\Delta T_2$, Myr) as a Function of Ocean-Loss Epoch $t_{\text{ocean}}$ ($99\%/1\%$, Scenario E2, Bahcall Sun)

| Scenario | $T_2$, Oceans Kept (Myr) | $\Delta T_2$: Lost at $1.1\text{ Gyr}$ | Lost at $1.3\text{ Gyr}$ | Lost at $1.5\text{ Gyr}$ | Lost at $1.7\text{ Gyr}$ | Lost at $2.0\text{ Gyr}$ | Lost at $2.2\text{ Gyr}$ | Latest $t_{\text{ocean}}$ for $\Delta T_2 \ge 50\text{ Myr}$ |
|---|---|---|---|---|---|---|---|---|
| S1 (bound) | $1,383$ | $+176$ | $+50$ | $+0$ | $+0$ | $+0$ | $+0$ | $1.30\text{ Gyr}$ |
| S2: Pangaea Ultima | $1,603$ | $+221$ | $+130$ | $+43$ | $+0$ | $+0$ | $+0$ | $1.48\text{ Gyr}$ |
| S2: Novopangaea | $1,652$ | $+249$ | $+159$ | $+67$ | $+0$ | $+0$ | $+0$ | $1.54\text{ Gyr}$ |
| S2: Aurica | $1,634$ | $+239$ | $+148$ | $+58$ | $+0$ | $+0$ | $+0$ | $1.52\text{ Gyr}$ |
| S2: Amasia | $1,631$ | $+237$ | $+146$ | $+56$ | $+0$ | $+0$ | $+0$ | $1.51\text{ Gyr}$ |
| S3: Tyler (2021) | $2,083$ | $+171$ | $+140$ | $+109$ | $+75$ | $+17$ | $+0$ | $1.83\text{ Gyr}$ |
| S4-low ($f = 0.43$) | $1,807$ | $+234$ | $+166$ | $+99$ | $+35$ | $+0$ | $+0$ | $1.65\text{ Gyr}$ |
| S4 central ($f = 0.60$) | $1,642$ | $+244$ | $+153$ | $+62$ | $+0$ | $+0$ | $+0$ | $1.53\text{ Gyr}$ |
| S4-high ($f = 0.68$) | $1,579$ | $+239$ | $+135$ | $+37$ | $+0$ | $+0$ | $+0$ | $1.47\text{ Gyr}$ |

![Figure 6](results/h3_ocean_loss.png)

**Figure 6.** Effect of future ocean loss ($f \to f_{\text{solid}} = 0.05$) on when geometric feasibility falls to 1%. (Left) Delay $\Delta T_2$ relative to the oceans-kept baseline as a function of ocean-loss time $t_{\text{ocean}}$ across S1 (blue), S2 (four curves, orange), S4 (three curves, gold), and S3 (green); gray shading marks the expected $1.1$–$2.2\text{ Gyr}$ climate-model window and the horizontal dashed line marks the $50\text{ Myr}$ threshold. (Right) Cumulative distribution of $T_2$ across the 4,000-sample Monte Carlo ensemble (headline weights) with oceans kept (gray dashed curve) versus $t_{\text{ocean}} \sim \mathcal{U}(1.1, 2.2)\text{ Gyr}$ (blue solid curve).

Hypothesis H3 **survives** all three pre-specified criteria:
1. In central scenario S4 ($f = 0.60$, E2), the latest ocean-loss date yielding $\Delta T_2 \ge 50\text{ Myr}$ is $1.53\text{ Gyr}$ (inside $1.25$–$1.75\text{ Gyr}$). Across all scenarios, ocean loss must precede that scenario's unperturbed $T_2$ by $84$–$254\text{ Myr}$ to produce a $50\text{ Myr}$ delay; the maximum delay for $t_{\text{ocean}} \ge 1.1\text{ Gyr}$ is $+249\text{ Myr}$ (S2 Novopangaea).
2. Because every realization reaches $T_1 \le 1,101\text{ Myr}$ (95th percentile), ocean loss within $1.1$–$2.2\text{ Gyr}$ shifts $T_1$ by $0\text{ Myr}$ everywhere.
3. In the coupled Monte Carlo ($t_{\text{ocean}} \sim \mathcal{U}[1.1, 2.2]\text{ Gyr}$), oceans vanish prior to $T_2$ in $58\%$ of weighted realizations, shifting median $T_2$ by $+78\text{ Myr}$ (from $1,664$ to $1,742\text{ Myr}$; 5%–95%: $1,487$–$2,209\text{ Myr}$; maximum $2,312\text{ Myr}$, safely below the H2 bound of $2,957\text{ Myr}$).

---

## 6. DISCUSSION

### 6.1. Why Prior Estimates Disagreed and What Controls the Forecast

Our synthesis resolves the longstanding $246$–$1,210\text{ Myr}$ scatter in public eclipse-extinction dates into two structural causes. First, total solar eclipses do not end abruptly: chaotic Milankovitch oscillations in Earth's eccentricity create an intermittent flickering epoch $T_2 - T_1 \approx 825\text{ Myr}$ (difference of the medians) that is nearly equal in duration to the time to the 99% threshold ($T_1 = 840\text{ Myr}$; $\mathcal{F} \approx 0.98$). Second, the two largest physical corrections omitted in Meeus's (2002) classic calculation push in opposite directions, and both are large: at constant modern recession, main-sequence solar expansion brings $T_2$ $1,134\text{ Myr}$ earlier (E2), whereas sub-modern ocean-tide dissipation puts $T_2$ $370$–$870\text{ Myr}$ later than constant modern recession (S2–S4). Without solar growth, totality in these physical histories would outlast the $3.4\text{ Gyr}$ span of the solar-model table, so solar growth drives the crossing of the 1% threshold once the tides weaken (`paper_numbers.md`). Consequently, both $T_1$ ($730$–$1,101\text{ Myr}$) and $T_2$ ($1,477$–$2,083\text{ Myr}$) occur *later* than constant-rate models that include solar growth ($482$ and $934\text{ Myr}$ in M3), and $T_2$ occurs $270$–$870\text{ Myr}$ later even than Meeus's static-Sun $1,210\text{ Myr}$ figure.

### 6.2. Dynamical and Physical Caveats

Rigorous self-critique requires bounding simplifying assumptions in Models M0–M6 that were not varied in the headline Monte Carlo:

1. *Coupling between Earth's eccentricity $e_\oplus$ and lunar aphelion perigee $q_{\text{aph}}$:* Model M4 calibrates $q_0 = 357,345\text{ km}$ at present-day $e_{\oplus,0} \approx 0.0167$ and treats $q(t)/a(t)$ in equation (10) as independent of $e_\oplus$. Physically, however, aphelion perigee ($357,345\text{ km}$) exceeds extreme perihelion perigee ($356,371\text{ km}$) precisely because solar tidal forcing of lunar evection and variation scales as $r_\odot^{-3} = [\text{au}(1 \pm e_\oplus)]^{-3}$. At $T_2$, when totality requires $e_\oplus \approx 0.066$, Earth at aphelion is $4.8\%$ farther from the Sun than today, weakening solar stretching of the lunar orbit by $\sim 13\%$. To quantify this unmodeled coupling, we executed supplementary 200-year three-body integrations (`m4_earth_e_runs.py`) holding the lunar mean eccentricity fixed across $e_\oplus \in \{0.001, 0.0167, 0.058, 0.066\}$. $q_{\text{aph}}/a_n$ increases linearly at $\partial(q_{\text{aph}}/a_n)/\partial e_\oplus = +0.041$: $q_{\text{aph}}$ is ~210 km closer near $e_\oplus \approx 0.0034$ ($T_1$) and ~780 km farther near $e_\oplus \approx 0.066$ ($T_2$). Propagating this shift into our central setup (S4, E2; option `perigee_earth_e_coeff`) moves $T_1$ by $+8\text{ Myr}$ ($826 \to 833\text{ Myr}$) and $T_2$ by $-32\text{ Myr}$ ($1,642 \to 1,611\text{ Myr}$, $-1.9\%$). This systematic $-32\text{ Myr}$ offset is an order of magnitude smaller than the $540\text{ Myr}$ tidal-recession spread and alters no hypothesis verdict, though future coupled ephemerides should include it explicitly.
2. *Tectonic simulation horizon and spin–resonance feedback in S2 and S4:* Davies et al.'s (2020) supercontinent simulations end at $200$–$250\text{ Myr}$—only ~15% of the way to $T_2$—after which S2 reverts to S4's geological distribution $f \in [0.43, 0.68]$. This shared tail explains why the M6 medians of S2 ($1,591\text{ Myr}$) and S4 ($1,609\text{ Myr}$) agree so closely; their agreement should not be over-interpreted as two fully independent $1.6\text{ Gyr}$ forecasts. Moreover, equation (11) scales $da/dt$ via $(a/a_0)^{-11/2}$ at fixed $f(t)$, omitting the shift in ocean normal-mode resonances caused by Earth's lengthening day (~24 h today to ~28–31 h at $T_2$). Because S3 (Tyler 2021) explicitly models this spin-controlled resonance drift, combining S2/S4 with S3 brackets both tectonic-dominated and spin-dominated tidal regimes.
3. *Dependence of H1 on solid-Moon tidal damping and threshold conventions:* While H1 holds robustly across the plausible range ($K \in [2.38, 3.79]$, $\lambda_M = 1$), lunar eccentricity damping depends on the Moon's deep interior temperature and viscoelastic rheology (Williams & Boggs 2015, 2016). If lunar damping vanished completely ($\lambda_M = 0$, E2+) or if $K$ fell to $1.05$ ($\dot{e}_M = 0$, E0), the lunar-eccentricity swing would widen to $361\text{ Myr}$ ($67\%$ of S2–S4). Likewise, choosing $95\%/5\%$ versus $99.9\%/0.1\%$ for $T_1/T_2$ shifts $T_2$ by $317\text{ Myr}$; this represents a definitional convention rather than physical uncertainty.
4. *Chaotic tail instabilities and geometric possibility versus observed occurrence:* Above $e_\oplus \approx 0.06$, Laskar's (2008) Rice fit has a slightly heavier tail than his secular simulations, making $T_2$ at $1\%$ mildly conservative (shifting from $1\%$ to $5\%$ lowers central $T_2$ by $148\text{ Myr}$). Conversely, in ~1% of $5\text{ Gyr}$ integrations, secular resonance $g_1 = g_5$ excites Mercury's eccentricity beyond $0.6$, risking inner-planet destabilization mostly after ~3 Gyr (Laskar 2008; Laskar & Gastineau 2009). At $T_2$, totality remains geometrically possible for 1% of the time under the modeled distribution of Earth's eccentricity. Estimating the date of the last actual total eclipse would also require modelling when new Moon occurs near a lunar node and the positions of Earth and the Moon in their orbits.
5. *Minor neglected effects:* Switching $K$ from $3.79$ to the solid-Earth constant-$Q$ ratio $2.375$ after ocean loss in H3 alters $e_M$ by $< 2.4 \times 10^{-4}$ ($\Delta T_2 < 2\text{ Myr}$). Main-sequence solar mass loss via nuclear fusion and the solar wind ($\dot{M}_\odot/M_\odot \approx -7 \times 10^{-14}\text{ yr}^{-1}$) expands $1\text{ au}$ by ~0.014% over $2\text{ Gyr}$ ($\Delta T_2 < +2\text{ Myr}$). Treating Kiani Shahvandi's (2025) $+0.96\text{ mm yr}^{-1}$ post-1900 climate signal asymmetrically as a $-1\text{ mm yr}^{-1}$ subtraction from modern LLR (yielding a $37.3\text{ mm yr}^{-1}$ pre-industrial background) rather than symmetrically ($\pm 1\text{ mm yr}^{-1}$) shifts central $T_2$ by only $+14\text{ Myr}$. Earth's $4,671\text{ km}$ reflex motion around the Earth–Moon barycenter ($< 0.5\text{ Myr}$), secular lunar inclination drift ($-0.5\,\mu\text{as yr}^{-1}$; Williams & Boggs 2016), and differential zenith atmospheric refraction ($0''$ at zenith) are all negligible.

### 6.3. Implications for Planetary Habitability and Deep-Time Tidal Modelling

The projected $T_2$ range of $1.48$–$2.08\text{ Gyr}$ overlaps the $1.1$–$2.2\text{ Gyr}$ window for the moist or runaway greenhouse transition (Leconte et al. 2013; Wolf & Toon 2015; cf. Gómez-Leal et al. 2018). Ocean loss precedes $T_2$ in $58\%$ of coupled realizations. If the surface oceans are lost at $1.1\text{ Gyr}$, lunar recession slows sharply near $a \approx 406,000\text{ km}$ (S4) and solar expansion drives geometric feasibility down to 1% at $1.8$–$2.3\text{ Gyr}$.

---

## 7. CONCLUSIONS

By combining calibrated umbral geometry, two independent stellar-evolution codes, chaotic planetary eccentricity statistics, three-body lunar orbit integrations, and geologically constrained ocean-tide histories, we establish the first probabilistic constraints on the end of total solar eclipses on Earth:

1. **Resolution of prior disagreements:** Reproducing prior estimates ($246$–$1,210\text{ Myr}$) from their stated inputs shows that their factor-of-five spread reflects conflation of early intermittency with the epoch when totality is rare, geocentric or mean-orbit approximations, extrapolated short-term lunar eccentricity polynomials, and opposing biases from neglected solar expansion versus constant modern recession.
2. **Geometric feasibility thresholds:** Defining $T_1$ and $T_2$ as the epochs when totality is geometrically possible $99\%$ and $1\%$ of the time over secular cycles, the model reaches the upper threshold at $T_1 = 840^{+238}_{-73}\text{ Myr}$ ($5\%$–$95\%$: $730$–$1,101\text{ Myr}$) and the lower threshold at $T_2 = 1,664^{+378}_{-128}\text{ Myr}$ ($5\%$–$95\%$: $1,477$–$2,083\text{ Myr}$), with a flickering duration $T_2 - T_1$ nearly equal to $T_1$ ($\mathcal{F} = 0.90$–$1.09$).
3. **Controlling physical uncertainty (H1) and solar-only upper bound on $T_2$ (H2):** Future ocean-tide dissipation dominates the forecast variance, swinging $T_2$ by $540\text{ Myr}$ ($1,591\text{ Myr}$ median for tectonic supercontinents versus $2,037\text{ Myr}$ for spin-controlled ocean-resonance decay), compared with $144\text{ Myr}$ from solar-model choice and $117\text{ Myr}$ from lunar tidal eccentricity pumping. Even if lunar recession ceased entirely today, solar expansion lowers geometric feasibility to 1% within $2,601$–$3,020\text{ Myr}$ ($< 3,251\text{ Myr}$ at the $0.1\%$ tail).
4. **Coupling to ocean loss (H3):** Evaporating Earth's oceans within $1.1$–$2.2\text{ Gyr}$ leaves $T_1$ unchanged ($< 1.1\text{ Gyr}$) and delays $T_2$ by $\ge 50\text{ Myr}$ only if oceans vanish before $1.47$–$1.83\text{ Gyr}$ ($1.53\text{ Gyr}$ in central S4), shifting the ensemble median $T_2$ to $1,742\text{ Myr}$ ($5\%$–$95\%$: $1,487$–$2,209\text{ Myr}$).

Three specific avenues remain for future work: (i) coupled three-dimensional ocean-tide and plate-tectonic simulations extending beyond $250\text{ Myr}$ that evolve Earth's rotation rate $\Omega_\oplus(t)$, ocean stratification, and the eccentricity-pumping $\text{N}_2$ constituent simultaneously; (ii) long-term viscoelastic models of solid-Moon tidal and core–mantle boundary dissipation; and (iii) secularly evolving four-body Sun–Earth–Moon–planet integrations incorporating the $e_\oplus$-dependence of aphelion perigee and nodal eclipse-occurrence statistics.

---

## ACKNOWLEDGMENTS

This work was completed for the PHYS1002 AI-Assisted Research Essay at The Hong Kong University of Science and Technology. This research made use of the MIST stellar evolutionary tracks, NASA's Astrophysics Data System Bibliographic Services, and Crossref metadata services.

## SOFTWARE AND DATA AVAILABILITY

All model source code (`eclipse_model.py`, `run_m0_m2.py`–`run_m7.py`, `run_h3.py`, `m4_orbit_runs.py`, `eclipse_share_check.py`, `check_constants.py`, `make_paper_figures.py`), automated validation tests (`test_eclipse_model.py`), digitized literature trajectories (`data/davies2020_fig3.csv`, `data/tyler2021_fig6b.csv`, `data/README_digitised.md`), three-body integration outputs (`data/m4_orbit_runs.csv`, `data/eclipse_share_newmoons.csv`), and extracted MIST solar tracks (`data/mist_sun_track.csv`) are included in the supplementary archive submitted with this paper (code in `code/`, data in `data/`, outputs in `results/`; its `README.md` explains how to rerun them). An interactive version of the findings, built from the same model, is online at <https://mistercommand.github.io/PHYS1002-last-solar-eclipses/> (the archive's `index.html`). Original supercontinent tidal simulation data from Davies et al. (2020) are archived on OSF (`doi:10.17605/OSF.IO/8NEQ4`).

**Software:** `NumPy` (Harris et al. 2020), `SciPy` (Virtanen et al. 2020), `Matplotlib` (Hunter 2007), `MESA` / `MIST` (Paxton et al. 2011; Choi et al. 2016; Dotter 2016), `pytest`.

## AI DISCLOSURE STATEMENT

In accordance with the American Astronomical Society Policy on the Use of Artificial Intelligence and Large Language Models in Manuscript Preparation (2026 September), the author discloses the following AI assistance: Claude Code (Anthropic; models Claude Fable 5.2 and Claude Opus 5.5) was used for exploratory topic scoping, literature discovery alongside Crossref verification, Python simulation and test-suite implementation, figure digitization and generation, audits of the source PDFs, mathematical derivations, uncertainty conventions, and code assumptions, supplementary three-body sensitivity checks, and drafting and editing the manuscript text. All scientific decisions, hypothesis specifications, verification checks, and final claims remain the sole responsibility of the author.

---

## REFERENCES

Bahcall, J. N., Pinsonneault, M. H., & Basu, S. 2001, "Solar Models: Current Epoch and Time Dependences, Neutrinos, and Helioseismological Properties," *ApJ*, 555, 990, doi:10.1086/321493

Benningfield, D. 2024, "The End of the Eclipse," *Eos*, 105 (2024 March 26), https://eos.org/features/the-end-of-the-eclipse

Berger, A., & Loutre, M. F. 1991, "Insolation Values for the Climate of the Last 10 Million Years," *Quat. Sci. Rev.*, 10, 297, doi:10.1016/0277-3791(91)90033-Q

Bills, B. G., & Ray, R. D. 1999, "Lunar Orbital Evolution: A Synthesis of Recent Results," *GeoRL*, 26, 3045, doi:10.1029/1999GL008348

Brown, T. M., & Christensen-Dalsgaard, J. 1998, "Accurate Determination of the Solar Photospheric Radius," *ApJL*, 500, L195, doi:10.1086/311416

Choi, J., Dotter, A., Conroy, C., et al. 2016, "MESA Isochrones and Stellar Tracks (MIST). I. Solar-scaled Models," *ApJ*, 823, 102, doi:10.3847/0004-637X/823/2/102

Connelly, J. N., Bizzarro, M., Krot, A. N., et al. 2012, "The Absolute Chronology and Thermal Processing of Solids in the Solar Protoplanetary Disk," *Science*, 338, 651, doi:10.1126/science.1226919

Daher, H., Arbic, B. K., Williams, J. G., et al. 2021, "Long-Term Earth–Moon Evolution With High-Level Orbit and Ocean Tide Models," *JGR Planets*, 126, e2021JE006875, doi:10.1029/2021JE006875

Darwin, G. H. 1880, "On the Secular Changes in the Elements of the Orbit of a Satellite Revolving about a Tidally Distorted Planet," *RSPT*, 171, 713, doi:10.1098/rstl.1880.0020

Davies, H. S., Green, J. A. M., & Duarte, J. C. 2020, "Back to the Future II: Tidal Evolution of Four Supercontinent Scenarios," *Earth Syst. Dynam.*, 11, 291, doi:10.5194/esd-11-291-2020

Dickey, J. O., Bender, P. L., Faller, J. E., et al. 1994, "Lunar Laser Ranging: A Continuing Legacy of the Apollo Program," *Science*, 265, 482, doi:10.1126/science.265.5171.482

Dotter, A. 2016, "MESA Isochrones and Stellar Tracks (MIST) 0: Methods for the Construction of Stellar Isochrones," *ApJS*, 222, 8, doi:10.3847/0067-0049/222/1/8

Emilio, M., Kuhn, J. R., Bush, R. I., & Scholl, I. F. 2012, "Measuring the Solar Radius from Space during the 2003 and 2006 Mercury Transits," *ApJ*, 750, 135, doi:10.1088/0004-637X/750/2/135

Espenak, F., & Meeus, J. 2006, *Five Millennium Canon of Solar Eclipses: −1999 to +3000 (2000 BCE to 3000 CE)*, NASA/TP-2006-214141 (Greenbelt, MD: NASA Goddard Space Flight Center)

Eulenfeld, T., & Heubeck, C. 2023, "Constraints on Moon's Orbit 3.2 Billion Years Ago From Tidal Bundle Data," *JGR Planets*, 128, e2022JE007466, doi:10.1029/2022JE007466

Fan, Q., Zheng, D., Sun, F., Li, Y., & Li, T. 2026, "Cyclostratigraphy of Paleoproterozoic Sedimentary Records and Reconstruction of Earth–Moon System Parameters," *Symmetry*, 18, 778, doi:10.3390/sym18050778

Farhat, M., Auclair-Desrotour, P., Boué, G., & Laskar, J. 2022, "The Resonant Tidal Evolution of the Earth–Moon Distance," *A&A*, 665, L1, doi:10.1051/0004-6361/202243445

Fienberg, R. T. 2006, "When Will the Last Total Solar Eclipse Occur?," *Sky & Telescope* (2006 July 24), https://skyandtelescope.org/astronomy-resources/astronomy-questions-answers/when-will-the-last-total-solar-eclipse-occur/

Goldreich, P. 1963, "On the Eccentricity of Satellite Orbits in the Solar System," *MNRAS*, 126, 257, doi:10.1093/mnras/126.3.257

Goldreich, P., & Sari, R. 2009, "Tidal Evolution of Rubble Piles," *ApJ*, 691, 54, doi:10.1088/0004-637X/691/1/54

Gómez-Leal, I., Kaltenegger, L., Lucarini, V., & Lunkeit, F. 2018, "Climate Sensitivity to Carbon Dioxide and the Moist Greenhouse Threshold of Earth-like Planets under an Increasing Solar Forcing," *ApJ*, 869, 129, doi:10.3847/1538-4357/aaea5f

Gonzalez, G. 1999, "Wonderful Eclipses," *Astron. Geophys.*, 40, 3.18, doi:10.1093/astrog/40.3.3.18

Gough, D. O. 1981, "Solar Interior Structure and Luminosity Variations," *SoPh*, 74, 21, doi:10.1007/BF00151270

Green, J. A. M., Huber, M., Waltham, D., Buzan, J., & Wells, M. 2017, "Explicitly Modelled Deep-Time Tidal Dissipation and Its Implication for Lunar History," *EPSL*, 461, 46, doi:10.1016/j.epsl.2016.12.038

Green, J. A. M., Molloy, J. L., Davies, H. S., & Duarte, J. C. 2018, "Is There a Tectonically Driven Supertidal Cycle?," *GeoRL*, 45, 3568, doi:10.1002/2017GL076695

Haberreiter, M., Schmutz, W., & Kosovichev, A. G. 2008, "Solving the Discrepancy between the Seismic and Photospheric Solar Radius," *ApJL*, 675, L53, doi:10.1086/529492

Harris, C. R., Millman, K. J., van der Walt, S. J., et al. 2020, "Array Programming with NumPy," *Nature*, 585, 357, doi:10.1038/s41586-020-2649-2

Hoang, N. H., Mogavero, F., & Laskar, J. 2021, "Chaotic Diffusion of the Fundamental Frequencies in the Solar System," *A&A*, 654, A156, doi:10.1051/0004-6361/202140989

Holmes, S. undated, "The Extinction of Total Solar Eclipses," https://www.drivehq.com/web/FreeHostSpace/steveholmes/dwrntm/recess/tides4a.htm

Hunter, J. D. 2007, "Matplotlib: A 2D Graphics Environment," *CSE*, 9, 90, doi:10.1109/MCSE.2007.55

Kiani Shahvandi, M. 2025, "Detection of a Climate-Induced Increase in the Lunar Recession Rate," *A&A*, 700, L18, doi:10.1051/0004-6361/202555498

Kiani Shahvandi, M. 2026, "A Method for Quantifying Paleoenvironmental Impacts on Lunar Recession and the Moon's Age," *ApJ*, 997, 248, doi:10.3847/1538-4357/ae274f

Lantink, M. L., Davies, J. H. F. L., Ovtcharova, M., & Hilgen, F. J. 2022, "Milankovitch Cycles in Banded Iron Formations Constrain the Earth–Moon System 2.46 Billion Years Ago," *PNAS*, 119, e2117146119, doi:10.1073/pnas.2117146119

Laskar, J. 2008, "Chaotic Diffusion in the Solar System," *Icarus*, 196, 1, doi:10.1016/j.icarus.2008.02.017

Laskar, J., Fienga, A., Gastineau, M., & Manche, H. 2011, "La2010: A New Orbital Solution for the Long-Term Motion of the Earth," *A&A*, 532, A89, doi:10.1051/0004-6361/201116836

Laskar, J., & Gastineau, M. 2009, "Existence of Collisional Trajectories of Mercury, Mars and Venus with the Earth," *Nature*, 459, 817, doi:10.1038/nature08096

Laskar, J., Robutel, P., Joutel, F., et al. 2004, "A Long-Term Numerical Solution for the Insolation Quantities of the Earth," *A&A*, 428, 261, doi:10.1051/0004-6361:20041335

Leconte, J., Forget, F., Charnay, B., Wordsworth, R., & Pottier, A. 2013, "Increased Insolation Threshold for Runaway Greenhouse Processes on Earth-like Planets," *Nature*, 504, 268, doi:10.1038/nature12827

MacDonald, G. J. F. 1964, "Tidal Friction," *RvGeo*, 2, 467, doi:10.1029/RG002i003p00467

Meeus, J. 2002, *More Mathematical Astronomy Morsels* (Richmond, VA: Willmann-Bell), Chap. 20

Meeus, J. 2003, "The Maximum Possible Duration of a Total Solar Eclipse," *JBAA*, 113, 343

Meyers, S. R., & Malinverno, A. 2018, "Proterozoic Milankovitch Cycles and the History of the Solar System," *PNAS*, 115, 6363, doi:10.1073/pnas.1717689115

Murray, C. D., & Dermott, S. F. 1999, *Solar System Dynamics* (Cambridge: Cambridge Univ. Press), doi:10.1017/CBO9781139174817

Odenwald, S. 2024, "The Last Total Solar Eclipse…Ever — Updated," *Astronomy Cafe* (2024 February 28), https://sten.astronomycafe.net/lasttotaleclipseupdate/

Paxton, B., Bildsten, L., Dotter, A., et al. 2011, "Modules for Experiments in Stellar Astrophysics (MESA)," *ApJS*, 192, 3, doi:10.1088/0067-0049/192/1/3

Popinchalk, M. 2024, "Species Syzygy: Which Animal Has Seen the Most Total Solar Eclipses?," arXiv:2403.20175

Prša, A., Harmanec, P., Torres, G., et al. 2016, "Nominal Values for Selected Solar and Planetary Quantities: IAU 2015 Resolution B3," *AJ*, 152, 41, doi:10.3847/0004-6256/152/2/41

Ray, R. D., Eanes, R. J., & Lemoine, F. G. 2001, "Constraints on Energy Dissipation in the Earth's Body Tide from Satellite Tracking and Altimetry," *GeoJI*, 144, 471, doi:10.1046/j.1365-246x.2001.00356.x

Rozelot, J.-P., & Kosovichev, A. 2026, "Sharper Than Ever: Do Modern Observations Pin Down the Solar Radius to Converge on New Standards?," arXiv:2605.23794

Sackmann, I.-J., Boothroyd, A. I., & Kraemer, K. E. 1993, "Our Sun. III. Present and Future," *ApJ*, 418, 457, doi:10.1086/173407

Schröder, K.-P., & Smith, R. C. 2008, "Distant Future of the Sun and Earth Revisited," *MNRAS*, 386, 155, doi:10.1111/j.1365-2966.2008.13022.x

Simon, J. L., Bretagnon, P., Chapront, J., et al. 1994, "Numerical Expressions for Precession Formulae and Mean Elements for the Moon and the Planets," *A&A*, 282, 663

Takata, M., & Gough, D. O. 2024, "The Acoustic Size of the Sun," *MNRAS*, 527, 1283, doi:10.1093/mnras/stad3206

Touma, J., & Wisdom, J. 1994, "Evolution of the Earth–Moon System," *AJ*, 108, 1943, doi:10.1086/117209

Tyler, R. H. 2021, "On the Tidal History and Future of the Earth–Moon Orbital System," *PSJ*, 2, 70, doi:10.3847/PSJ/abe53f

Virtanen, P., Gommers, R., Oliphant, T. E., et al. 2020, "SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python," *NatMe*, 17, 261, doi:10.1038/s41592-019-0686-2

Webb, D. J. 1982, "Tides and the Evolution of the Earth–Moon System," *GeoJI*, 70, 261, doi:10.1111/j.1365-246X.1982.tb06404.x

Williams, G. E. 2000, "Geological Constraints on the Precambrian History of Earth's Rotation and the Moon's Orbit," *RvGeo*, 38, 37, doi:10.1029/1999RG900016

Williams, J. G., & Boggs, D. H. 2015, "Tides on the Moon: Theory and Determination of Dissipation," *JGR Planets*, 120, 689, doi:10.1002/2014JE004755

Williams, J. G., & Boggs, D. H. 2016, "Secular Tidal Changes in Lunar Orbit and Earth Rotation," *CeMDA*, 126, 89, doi:10.1007/s10569-016-9702-3

Wolf, E. T., & Toon, O. B. 2015, "The Evolution of Habitable Climates under the Brightening Sun," *JGRD*, 120, 5775, doi:10.1002/2015JD023302

Wu, Y., Malinverno, A., Meyers, S. R., & Hinnov, L. A. 2024, "A 650-Myr History of Earth's Axial Precession Frequency and the Evolution of the Earth–Moon System Derived from Cyclostratigraphy," *Sci. Adv.*, 10, eado2412, doi:10.1126/sciadv.ado2412

Zhou, M., Wu, H., Hinnov, L. A., et al. 2024, "Earth–Moon Dynamics from Cyclostratigraphy Reveals Possible Ocean Tide Resonance in the Mesoproterozoic Era," *Sci. Adv.*, 10, eadn7674, doi:10.1126/sciadv.adn7674
