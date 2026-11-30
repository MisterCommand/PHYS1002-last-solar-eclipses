# Research Note: The End of Total Solar Eclipses on Earth

**Paper Title:** *The End of Total Solar Eclipses on Earth: Constraints from Earth–Moon Tidal Evolution, Solar Growth, and Orbital Chaos*  
**Author:** Anthony Tian Rui Hou  
**Student ID:** 20960165  
**Course:** PHYS1002 AI-Assisted Research Essay, The Hong Kong University of Science and Technology  
**Interactive findings:** <https://mistercommand.github.io/PHYS1002-last-solar-eclipses/>  
**Code and data:** <https://github.com/MisterCommand/PHYS1002-last-solar-eclipses>  
**Date:** 2026 November 30

---

## A. Scientific problem and contribution

### 1. Final research question, scope, and scientific significance

**Final research question:** *Over what range of future dates do total solar eclipses on Earth first become intermittent ($T_1$) and then geometrically impossible ($T_2$), and which physical uncertainty controls that range?*

**Scope:**
- *In scope:* (1) topocentric umbral geometry of the most favorable aphelion solar eclipse, including lunar limb roughness ($k = 0.272274$); (2) lunar orbital recession constrained by modern lunar laser ranging (LLR), Precambrian cyclostratigraphic and rhythmite archives, supercontinent ocean-tide simulations, and analytical ocean-resonance theory; (3) main-sequence solar radius and luminosity evolution across independent stellar-evolution codes; (4) chaotic gigayear probability distributions of Earth's orbital eccentricity; (5) secular tidal evolution and three-body solar perturbative stretching of the Moon's orbital eccentricity and aphelion perigee; and (6) sensitivity of $T_1$ and $T_2$ to future ocean loss under moist/runaway greenhouse warming.
- *Out of scope:* deterministic ephemeris predictions of individual future eclipses (impossible beyond the ~50–60 Myr Lyapunov horizon of the inner Solar System; Laskar et al. 2011; Hoang et al. 2021), local eclipse recurrence intervals at fixed geographic coordinates, lunar origin and early magma-ocean/evection resonances ($a < 20\,R_\oplus$), and post-main-sequence red-giant evolution.

**Scientific significance:** Total solar eclipses exist only because the Moon and the Sun currently appear almost the same size, and the date on which that coincidence ends is set by three open problems in Solar System science. First, Earth's orbital eccentricity evolves chaotically over $10^8$–$10^9\text{ yr}$ and cannot be integrated deterministically, so the end of totality can only be stated as a probability, derived here from Laskar's (2008) diffusion statistics. Second, today's lunar recession rate ($38.30 \pm 0.08\text{ mm yr}^{-1}$; Williams & Boggs 2016) is anomalously high (extrapolated backward, it would bring the Moon to Earth $1.54\text{ Gyr}$ ago), so projecting the end of totality tests how competing explanations of deep-time tidal dissipation, supercontinent basin resonances (Davies et al. 2020) and the decay of an ocean resonance (Tyler 2021), diverge in the future. Third, the dates quoted to scientists and the public span $246$ to $1,210\text{ Myr}$ with no error bars; resolving that factor-of-five spread places $T_2$ at $1.48$–$2.08\text{ Gyr}$, overlapping the $1.1$–$2.2\text{ Gyr}$ window in which Earth is expected to lose its oceans (Leconte et al. 2013; Wolf & Toon 2015), which links eclipse geometry to planetary habitability.

### 2. The gap in existing work and our original contribution

Systematic searches across Google Scholar, NASA ADS, and Crossref (14 and 26 November 2026) identified **no peer-reviewed research paper** deriving the extinction epoch of terrestrial total solar eclipses. All existing figures appear in non-refereed books, magazine features, blogs, web pages, or an April Fools preprint: Meeus (2002, Chap. 20: ~620 and ~1,210 Myr), Gonzalez (1999: ~300 Myr uninterrupted totality, ~250 Myr "perfect" eclipses), Fienberg (2006: $>600\text{ Myr}$), Holmes (undated: ~650 and ~1,170 Myr), Odenwald (2024: 246 Myr), and Popinchalk (2024: ~380 Myr).

Relative to the closest prior study—Meeus (2002), which assumed a constant $3.8\text{ cm yr}^{-1}$ recession rate, a static Sun, fixed lunar mean eccentricity, deterministic Earth eccentricity extremes, and no uncertainty bounds—this investigation delivers three original contributions (combining "a synthesis that resolves a specific inconsistency" and "a new constraint" under Guideline Section 1.2):
1. **Diagnostic reconciliation of all prior estimates (Model M1):** Every published figure ($246$–$3,537\text{ Myr}$) is reproduced to within $0.1\%$–$3.2\%$ from its stated assumptions and traced step by step ("waterfall" analysis) to our baseline, exposing previously undocumented internal errors and accidental cancellations (e.g., Odenwald's implied $4.5\text{ cm yr}^{-1}$ polynomial slope and $8.9\%\text{ Gyr}^{-1}$ solar growth; Gonzalez's canceling $-322\text{ Myr}$ extrapolated eccentricity decline and $+250\text{ Myr}$ oversized Moon; Fienberg's canceling geocentric observer and static Sun).
2. **Probabilistic constraints from coupled physical models (Models M2–M6):** Combining Bahcall et al. (2001) and MIST v1.2 (Choi et al. 2016) solar tracks, Laskar's (2008) chaotic eccentricity statistics, 11 three-body Sun–Earth–Moon integrations of aphelion perigee stretching combined with Williams & Boggs's (2016) tidal $\dot{e}_M$ split, and four geologically tested recession scenario families yields $T_1 = 840^{+238}_{-73}\text{ Myr}$ ($5\%$–$95\%$: $730$–$1,101\text{ Myr}$) and $T_2 = 1,664^{+378}_{-128}\text{ Myr}$ ($5\%$–$95\%$: $1,477$–$2,083\text{ Myr}$), bounded strictly above by a model-independent zero-recession limit of $2.60$–$3.02\text{ Gyr}$ (Hypothesis H2).
3. **Variance decomposition and ocean-loss coupling (Model M6 and H3):** Tornado sensitivity ranking proves that future ocean-tide dissipation ($540\text{ Myr}$ swing in $T_2$) dominates stellar-evolution uncertainty ($144\text{ Myr}$) and lunar tidal eccentricity pumping ($117\text{ Myr}$) (Hypothesis H1), while early ocean loss ($1.1$–$1.53\text{ Gyr}$) delays $T_2$ by up to $249\text{ Myr}$ without altering $T_1$ (Hypothesis H3).

### 3. Evolution of the research question

The question developed in four steps:
- **Choosing the topic:** The first AI suggestions were narrow data exercises. After I supplied the 30 course directions and asked for new or combined directions rather than copies, I chose "the last total solar eclipse", because searches found no peer-reviewed paper on it and its results can be checked against ephemerides and the geological record.
- **Splitting "the end" into two dates:** Early scoping (`scoping_calculation.py`) showed that Earth's eccentricity cycle separates the onset of intermittency ($T_1$) from final extinction ($T_2$), which explains much of the spread in published dates. I framed the problem around deep-time tidal dissipation and orbital chaos, and added a secondary test of the press claim that total and annular eclipses coexist for only ~5% of Earth's history (Hypothesis HW).
- **Adding ocean loss:** Once Model M5 placed $T_2$ at $1.38$–$2.08\text{ Gyr}$, overlapping the expected loss of Earth's oceans, I turned a recorded candidate idea into Hypothesis H3 (Decision D7).
- **Focusing the paper:** HW survived its test in Model M7, but the "5%" figure turned out to come from press coverage rather than from Gonzalez (1999). I dropped HW from the paper (Decision D4) to keep it focused on $T_1$, $T_2$ and their controlling uncertainties.

---

## B. Target journals and proposed length

### 1. Survey of leading scholarly journals in the field

Original research at the intersection of Earth–Moon tidal evolution, planetary dynamics, and solar-system evolution is published primarily across seven peer-reviewed journals (represented directly in our verified bibliography):
1. ***The Planetary Science Journal* (*PSJ*, AAS / IOP Publishing):** Flagship Gold Open Access journal of the AAS Division for Planetary Sciences covering all observational, theoretical, and modelling investigations of the Solar System. Publishes core analytical tidal-evolution modelling (e.g., Tyler 2021).
2. ***Astronomy & Astrophysics* (*A&A*, EDP Sciences):** Leading international astronomy journal with dedicated sections on *Planets, planetary systems, and small bodies* and *Celestial mechanics and astrometry* (e.g., Laskar et al. 2004, 2011; Hoang et al. 2021; Farhat et al. 2022; Kiani Shahvandi 2025).
3. ***Icarus* (Elsevier, affiliated with AAS DPS):** Long-established specialist journal for Solar System dynamics and planetary physics (e.g., Goldreich & Soter 1966; Laskar 2008).
4. ***Celestial Mechanics and Dynamical Astronomy* (*CeMDA*, Springer):** Specialist journal for analytical/numerical orbital mechanics, ephemerides, and LLR tidal theory (e.g., Williams & Boggs 2016).
5. ***Journal of Geophysical Research: Planets* (*JGR Planets*, AGU):** Premier journal for geophysical and paleotidal Earth–Moon reconstructions (e.g., Daher et al. 2021; Eulenfeld & Heubeck 2023).
6. ***The Astronomical Journal* (*AJ*) and *The Astrophysical Journal* (*ApJ*, AAS):** Publish foundational orbital evolution, nominal constants, and standard solar/stellar tracks (e.g., Touma & Wisdom 1994; Bahcall et al. 2001; Prša et al. 2016; Choi et al. 2016; Kiani Shahvandi 2026).
7. ***Earth System Dynamics* (*ESD*, Copernicus/EGU) and *Earth and Planetary Science Letters* (*EPSL*, Elsevier):** Publish paleogeographic and supercontinent numerical ocean-tide simulations (e.g., Green et al. 2017; Davies et al. 2020).

### 2. Justification of target journal (*PSJ*) and article type

Three target formats were systematically compared against their official 2025–2026 author instructions (Decision D5): a ***PSJ* Regular Research Article**, an ***A&A* Regular Paper**, and an ***A&A* Letter**.
- *Why A&A Letter was ruled out:* *A&A* Letters enforce a strict 4-page main-body cap (5 appendix pages; e.g., Farhat et al. 2022). A synthesis that reproduces eight published estimates, builds seven hierarchical models (M0–M6 + H3), validates against 12 independent observational/geological benchmarks, and decomposes uncertainty cannot fit in 4 pages without relegating core evidence to appendices.
- *Why PSJ Regular Research Article was selected over A&A Regular Paper:*
  1. **Direct scope and model-article alignment:** *PSJ* explicitly welcomes theoretical insights and numerical modelling of Solar System bodies (`https://journals.aas.org/psj-policies/`). One of our four primary tidal inputs, **Tyler (2021, *PSJ*, 2, 70)**, is a single-author *PSJ* modelling paper on the past and 4.5 Gyr future of the Earth–Moon system and provides a direct structural template. Two additional articles informed specific conventions: **Daher et al. (2021, *JGR Planets*, 126, e2021JE006875)** for presenting geological proxy comparisons alongside tidal integrations, and **Laskar (2008, *Icarus*, 196, 1–15)** for presenting Rice-distribution chaotic orbital statistics.
  2. **No artificial page cap:** Unlike *A&A* (12-page main-body cap before overlength charges), *PSJ* imposes no page limit (assessing Gold OA charges per 350-word digital quantum), allowing complete methodological transparency and in-text integration of figures and tables (`https://journals.aas.org/manuscript-preparation/`).
  3. **Scholarly conventions and AI disclosure alignment:** *PSJ* mandates an unstructured single-paragraph abstract ($\le 250$ words), Unified Astronomy Thesaurus (UAT) concepts (`https://astrothesaurus.org/`), formal software/data citations, full article titles in the reference list (adopted specifically for *PSJ* in August 2024), and an explicit AI/LLM disclosure statement under the September 2026 AAS policy (`https://doi.org/10.3847/25c2cfeb.c3619710`), harmonizing directly with PHYS1002 requirements.

### 3. Proposed length versus final length

Representative *PSJ* dynamical modelling papers—specifically Tyler (2021, 14 journal pages, 6 figures, ~8,500 words of main prose)—motivated our **proposed target length** of **7,000–8,500 words of main prose** (~10,000–12,000 words including in-text tables, equations, and figure captions, or ~13–15 formatted *PSJ* pages), with an **abstract strictly $\le 250$ words**, **6 figures**, and **7–8 tables**.

The **final manuscript (`research-paper.tex` / `research-paper.pdf`, also mirrored in `research-paper.md`)** was recounted on 30 November with `count_paper_words.py`, which counts every whitespace-separated token in `research-paper.md` that contains a letter or digit, inline math included (output: `results/paper_word_counts.md`). It meets the proposed targets for prose, abstract, figures and tables:
- **Abstract:** **213 words** (single unstructured paragraph, excluding UAT keywords; within the 250-word AAS limit).
- **Main text prose (Sections 1–7 headings, narrative text, and inline math, excluding displayed equations, tables, figure captions, back matter, and references):** **7,262 words** (within the proposed 7,000–8,500 word target; ~21 AAS 350-word text quanta).
- **Displayed equations (Equations 1–13):** **13 equations** (123 tokens).
- **Tables and table notes (Tables 1–8):** **8 `deluxetable*` tables** (1,923 words).
- **Figures and figure legends (Figures 1–6):** **6 two-column `figure*` plates** (545 caption words; 14 total display quanta combined with Tables 1–8).
- **Main body total (Sections 1–7 inclusive of prose, equations, tables, and captions):** **9,853 words**, just under the ~10,000–12,000 projected.
- **Back matter (Acknowledgments, Software and Data Availability, AI Disclosure):** **266 words**.
- **Reference list (63 verified `\bibitem` entries with full titles and DOIs in *PSJ* style):** **1,319 words**.
- **Complete document total (including the title block and UAT keywords):** **11,784 words**, compiling to **20 `AASTeX631` (`twocolumn,tighten`) preprint pages** (`research-paper.pdf`), corresponding to ~14–15 typeset *PSJ* journal pages (matching Tyler 2021's 14-page *PSJ* benchmark).

*(The 28 November figures—7,737 words of prose and 12,938 in total—were made with a different tokenizer, before the 29 November revisions; that tokenizer was not recorded, so the recount uses one stated rule that can be rerun.)*

---

## C. AI tools and prompts

### 1. AI tools, models, and roles

Two AI tools were used, both under my direction:
1. **Claude Code** (Anthropic's desktop coding agent), for the research and writing, with two models:
   - **Claude Fable 5.2** (14–26 November): topic ideation over three rounds, initial literature searches, `literature-review.md`, and the constant-rate scoping scripts (`scoping_calculation.py`, `window_calculation.py`).
   - **Claude Opus 5.5** (26–30 November): benchmarking the topic against the PHYS1002 rubric, Crossref DOI verification (`reading-list.md`), hypothesis design (`research-plan.md`, `hypothesis_scoping.py`), the model code (`eclipse_model.py`, `run_m0_m2.py`–`run_m7.py`, `run_h3.py`, the orbit integrations and validation checks), the `pytest` suite (121 checks), digitization of Davies et al. (2020) and Tyler (2021), MIST v1.2 data extraction, the figures, source-by-source verification audits, and drafting and revising the paper and this note.
2. **Codex** (OpenAI), running **GPT-6.2 Sol** at the Extra High thinking level, to verify and scrutinize the AI-generated content.

**My own checks:** Beyond directing and questioning the AI, I read the key source papers myself (for example Gonzalez 1999, which showed that the "5%" figure is not in his paper) and inspected the generated figures and result files, querying anything that looked wrong.

### 2. Key prompts and how they shaped the work

*(The most important prompts, quoted verbatim; related follow-ups are combined on one line.)*

#### Choosing and framing the topic
- **Prompt 1:** `"Investigate an astronomical problem with the support of AI… Please suggest research directions and potential topics."` *(with the PHYS1002 requirements and marking scheme)* · `"dont directly pick from it, prefer at least narrow, combine, or extend them. or even better, suggest other research directions"`
- **Prompt 2:** `"is this a good essay topic for this assignment?"` · `"compare this topic to the topics discussed above"`

*Outcome:* The first suggestions were narrow data projects; pushing beyond the 30 sample directions produced "the last total solar eclipse". Asked to judge it, the AI pointed out that its scientific significance could look slight unless it was tied to open problems in planetary dynamics, which led me to frame the study around deep-time tidal dissipation and orbital chaos (Paper Section 1).

#### References and hypotheses
- **Prompt 3:** `"give me a list of peer-reviewed articles for review"`
- **Prompt 4:** `"lets create a research plan"` · `"use version 1 and update the research plan, explain the three hypothesis"`
- **Prompt 5:** `"should the 0cm/yr case be mentioned in H2?"`
- **Prompt 6:** `"what about 'Ocean Evaporation Freezes Lunar Recession Before Totality Ends' replacing H3"` · `"lets keep H3 for now, and update H1 and 2"` *(here "H3" is the window hypothesis, later HW; the ocean-loss idea became today's H3)*

*Outcome:* Prompt 3 led to Crossref checks of 37 DOIs, which corrected seven entries and dropped one source that could not be found (R5; `reading-list.md`). Prompt 5 exposed a flaw in the first H1/H2 draft: it put $0\text{ cm yr}^{-1}$ inside H1's recession range and paired it with full Earth-tide eccentricity pumping in H2, although the same tides drive both (R7; Revision 2 below; Paper Sections 3.5 and 5.3). The idea in Prompt 6 was tested with `hypothesis_scoping.py` and became Hypothesis H3 (R8; Paper Section 5.4).

#### Building and checking the models
- **Prompt 7:** `"start code for model M0-M2"` · `"Download MIST track"` · `"Build M3"`
- **Prompt 8:** `"lets pause and review here…"` · `"D1: both, D3 as recommended, D4: leave it out for now, D6: explain the eclipse share check, D7: as recommended"` *(my answers on decisions D1–D8, followed by the M4–M7 and H3 runs)*

*Outcome:* Building M2 from Bahcall et al.'s (2001) tables caught a normalization slip in the scoping script, and checking the MIST track against Choi et al. (2016) revealed its composition offset, which led to matching it to the Sun three ways (R10; Revision 3 below; Paper Section 3.3). Building M3 from Laskar (2008) showed that $e_\oplus > 0.058$ occurs about 3% of the time, which set the 99%/1% definition of $T_1$ and $T_2$ (R11, Decision D3; Paper Section 3.4). The review at Prompt 8 produced decisions D1–D8 (Section D.1).

#### Checking and revising the paper
- **Prompt 9:** `"why cannot be reproduced?"` · `"apply these settings into code, update other code if necessary, and make sure the code and paper aligns"` *(after pasting a review of the code and two 2026 source papers, written in a separate Claude Code session)*
- **Prompt 10:** `"rename H4 to H3 since H3 is removed"`
- **Prompt 11:** `"Do you think we should have a table to list the data"` · `"Yes, shorten it"` · `"what about 2.3?"` · `"Yes, trim it"`
- **Prompt 12:** `"No need to state decision Dx in the paper"`

*Outcome:* Checking the review behind Prompt 9 found two numbers in the paper ($\chi^2 = 237.0$ and Holmes's $1,169\text{ Myr}$) that no saved code produced. The corrections were saved into `eclipse_model.py`, `paper_numbers.py` now generates every derived number, and all 121 tests pass (R23). Prompts 10–12 tightened the manuscript: the hypotheses were renumbered H1–H3 once HW left the paper, Background Sections 2.2 and 2.3 stopped repeating numbers already given in Tables 1, 2 and 4 and Section 3.3, and internal decision labels were removed from the paper and its figures.

---

## D. Iteration and research decisions

### 1. Preliminary approach and student research decisions (D1–D8)

Our preliminary model (`scoping_calculation.py`) evaluated $\theta_M(t) = \theta_\odot(t)$ along constant recession rates ($0$–$3.8\text{ cm yr}^{-1}$) at fixed terrestrial eccentricities ($0, 0.0167, 0.058$) with fixed lunar eccentricity and proportional perigee scaling. While sufficient to reproduce Meeus (2002) within 3% and show that solar growth ($-358\text{ Myr}$) and slower geological recession ($+280\text{ Myr}$) pull in opposite directions, it could not assign probabilities, model orbital shape changes, or reconcile geological tidal constraints.

Eight explicit research decisions governed the transition from scoping to final analysis:
- **D1 (Headline quantities):** Report both $T_1$ and $T_2$ (plus flickering ratio $\mathcal{F}$), as their ~820 Myr separation explains half the published disagreement.
- **D2 (Recession weighting):** Weight physically viable groups equally ($\text{S2} : \text{S3} : \text{S4} = 1/3 : 1/3 : 1/3$), treating S1 ($f=1$) as an unweighted upper-speed bound because S1 collapses the Moon onto Earth $1.54\text{ Ga}$ ago; report equal S1–S4 weights ($1/4$ each) as a sensitivity check (decided after comparing both ensembles: $T_2$ median $1,664$ vs. $1,600\text{ Myr}$).
- **D3 (Probabilistic thresholds):** Define $T_1, T_2$ at $P_{\text{tot}} = 99\%$ and $1\%$, avoiding Laskar's over-heavy Rice fit tail below $1\%$ while reporting $95\%/5\%$, $99.9\%/0.1\%$, and fixed extremes alongside.
- **D4 (Scope focus):** Drop the HW "narrow window" test (Model M7) from the paper, although HW survived it, while keeping Gonzalez's 250/300 Myr reproductions in M1.
- **D5 (Target journal):** *The Planetary Science Journal* (*PSJ*) regular research article, modeled on Tyler (2021).
- **D6 (Empirical eclipse-share validation):** Execute a 1,000-year three-body integration (`eclipse_share_check.py`) to test present-day central-eclipse proportions against the Five Millennium Canon (matching within $0.6$ percentage points).
- **D7 (Ocean-loss cutoff):** Model greenhouse ocean evaporation ($f_{\text{solid}} = 0.05$, $t_{\text{ocean}} \in [1.1, 2.2]\text{ Gyr}$) as sensitivity Hypothesis H3 outside the headline distribution.
- **D8 (Lunar eccentricity pumping domain):** Bound Earth-tide pumping within $K \in [2.375, 3.792]$ with measured solid-Moon damping ($\lambda_M = 1$, E2$-$ to E2) on physical grounds *prior* to running M6, reporting E0 and E2+ transparently as extreme bounds.

### 2. Three substantive, evidence-driven revisions

#### Substantive Revision 1 (R6 $\to$ R13 $\to$ R22): Reversing a Confounded Three-Body Orbit Test and Quantifying $e_\oplus$–Perigee Coupling
- **Issue identified:** Initially, AI suggested that stronger solar gravitational stretching as the Moon recedes would pull perigee closer and delay $T_2$. A first three-body test (`perigee_feasibility.py`, R6) moved the Moon $+6\%$ farther out at the same *initial osculating* eccentricity ($e_{\text{start}} = 0.076$) and found aphelion perigee growing slightly *faster* than time-averaged distance ($+5.99\%$ vs. $+5.86\%$), seemingly refuting the AI's sign! However, when building M4, we questioned whether holding *initial osculating* eccentricity fixed was physically consistent with how LLR defines recession and mean eccentricity.
- **AI exploration and empirical test:** In `m4_orbit_runs.py` (11 runs of 200 yr), we measured semimajor axis from mean motion $a_n = (\mu_{\text{EM}}/n^2)^{1/3}$ (matching LLR) and used secant iteration to hold *time-averaged* eccentricity $\bar{e}_M$ fixed. That revealed the hidden confounder in R6: solar evection depends on orbital radius, so holding osculating $e_{\text{start}}$ fixed at $+6\%$ distance had inadvertently *lowered* $\bar{e}_M$! With $\bar{e}_M$ held fixed, $q_{\text{aph}}/a_n$ **falls** with distance ($\gamma = -0.041$, $+30\text{ Myr}$ in $T_2$ at $\dot{a}_0$), and the eccentricity sensitivity $\beta = 1.19$ strengthens outward ($\delta = 0.45$). During final manuscript verification, we pushed this physical reasoning one step further: because solar stretching at aphelion scales as $[\text{au}(1 + e_\oplus)]^{-3}$, holding $e_\oplus = 0.0167$ fixed in `m4_orbit_runs.py` omits the weakening of solar stretching when $e_\oplus$ reaches $0.066$ at $T_2$. Running four supplementary 200-year three-body integrations across $e_\oplus \in [0.001, 0.066]$ at fixed $a_n$ and $\bar{e}_M$ revealed $\partial(q_{\text{aph}}/a_n)/\partial e_\oplus = +0.042$ ($+800\text{ km}$ at $T_2$).
- **Decision and reasoning:** Incorporate the three-coefficient three-body response ($\beta, \gamma, \delta$) into M4–M6 (`eclipse_model.py`, equation 10), document the R6 $\to$ R13 methodological lesson, and report the newly quantified $e_\oplus$–perigee shift ($+7\text{ Myr}$ in $T_1$, $-32\text{ Myr}$ in $T_2$ under S4/E2) explicitly in Discussion Section 6.2.
- **Impact on paper:** Ensured 0.025% three-body orbital accuracy in M4 and provided a transparent, quantitative bound on the primary unmodeled three-body coupling.

#### Substantive Revision 2 (R7, R14 & D8): Enforcing Physical Consistency in Hypotheses H1/H2 and Resolving Lunar Eccentricity Evolution
- **Issue identified:** Two weaknesses threatened the integrity of Hypotheses H1 and H2: (i) the initial H1 draft included $0\text{ cm yr}^{-1}$ in the recession swing and compared it against switching solar growth off completely, artificially guaranteeing H1's survival; and (ii) scoping estimated the lunar eccentricity trend's effect on $T_2$ at ~110–125 Myr, whereas full M4 runs with Williams & Boggs (2016, Table 11, solution D: $\dot{e}_{M,\oplus} = +20.74 \times 10^{-12}\text{ yr}^{-1}$, $\dot{e}_{M,\text{Moon}} = -5.72 \times 10^{-12}\text{ yr}^{-1}$) moved $T_2$ by up to $369\text{ Myr}$ across E0–E2+!
- **AI exploration and empirical test:** Prompt 5 triggered recomputation across plausible non-zero rates (`hypothesis_scoping.py`, R7) and verified monotonically $\partial T_2 / \partial \dot{a} < 0$ across all tidal scenarios, proving $\dot{a} = 0$ with E0 is a rigorous upper bound (since at $\dot{a} = 0$, Earth pumping vanishes while lunar damping shrinks $e_M$, lowering $T_2$ from $2,957$ to $2,620\text{ Myr}$). In M4 (`run_m4.py`, R14), integrating equation (9) backward to $2.46\text{ Ga}$ against Daher et al. (2021, Fig. 7b) showed that textbook constant-$Q$ pumping ($K = 19/8 = 2.375$, E2$-$) keeps past $e_M$ nearly constant ($0.0578$), whereas switching lunar damping off (E2+) halves past $e_M$ ($0.0280$) and setting $\dot{e}_M = 0$ today (E0) would require unphysically weak Earth pumping ($K = 1.05$).
- **Decision and reasoning:** Restrict H1 to physical recession scenarios (S2–S4) with a strict 50% refutation threshold; select E2$-$ to E2 ($K \in [2.375, 3.792], \lambda_M = 1$) as the physical domain (Decision D8) *before* running M6; and disclose explicitly that E0–E2+ is the one sensitivity range where lunar eccentricity reaches 67% of the S2–S4 recession swing.
- **Impact on paper:** Made H1 and H2 genuinely falsifiable, uncovered the physical $\dot{e}_M < 0$ reversal under slow recession (S3), and anchored Paper Sections 3.5, 5.1, 5.3, and 6.2.

#### Substantive Revision 3 (R9, R10 & R16): Auditing Stellar-Model Calibrations and Discovering Solar Growth's Second-Place Sensitivity Ranking
- **Issue identified:** Checking `scoping_calculation.py` against Bahcall et al. (2001) revealed that the scoping script started its table at $4.6\text{ Gyr}$ ($R = 1.001$), clipping present-day normalization and understating young-Sun contraction (`window_calculation.py` used $0.897$ instead of Table 1's $0.869$). Next, inspecting the downloaded $1.00\,M_\odot$ MIST v1.2 track (`00100M.track.eep`) against Choi et al. (2016, Table 2) showed that at $4.57\text{ Gyr}$ the grid star has $R = 1.025\,R_\odot$ and $L = 1.106\,L_\odot$ because MIST's grid uses protosolar AGSS09 $Y = 0.2703, Z = 0.0143$ rather than solar-calibrated $Y = 0.2612, Z = 0.0150$.
- **AI exploration and empirical test:** We transcribed all 41 rows ($0.0$–$8.0\text{ Gyr}$) of Bahcall's Tables 1 and 2, cross-checked against Schröder & Smith (2008) via Stefan–Boltzmann conversion ($0.61\%$ agreement at $7.13\text{ Gyr}$), and evaluated MIST three ways: matched at solar age ($4.570\text{ Gyr}$), today's radius ($3.913\text{ Gyr}$), and today's luminosity ($3.424\text{ Gyr}$). At constant $\dot{a}_0$ (M2), the solar-track spread in $T_2$ was only $42\text{ Myr}$ ($853$–$895\text{ Myr}$), leading us to expect lunar eccentricity to outrank solar physics. When M6's tornado chart was run around physical recession S4 ($T_2 \approx 1.58\text{ Gyr}$), however, the solar-model swing tripled to **$144\text{ Myr}$** ($27\%$ of recession), overtaking lunar eccentricity pumping ($117\text{ Myr}$, $22\%$; Revision R16)!
- **Decision and reasoning:** Weight Bahcall ($1/2$) and MIST ($3 \times 1/6 = 1/2$) equally in M6 so neither stellar code dominates, and revise our scientific narrative to report stellar-model physics—not lunar eccentricity—as the second largest source of uncertainty on gigayear eclipse timescales.
- **Impact on paper:** Eliminated a $2.5\%$ systematic radius offset in MIST and shaped the variance decomposition in Paper Section 5.3 (Table 7, Figure 5).

### 3. Ledger of key project revisions

The revisions that most changed the analysis; the full ledger is in `research-plan.md`.

| ID | Issue / Question | Test or Source Evidence | Outcome and Paper Link |
|---|---|---|---|
| R2 | Does peer-reviewed prior work exist? | Web, ADS, Crossref searches; Meeus scoping | Zero peer-reviewed papers; Meeus reproduced within 3% |
| R5 | Hallucinated / memory citations | Automated Crossref check of 37 DOIs | 7 entries corrected; unfindable `Mendillo & Hart 1974` dropped |
| R7 | Is $0\text{ cm yr}^{-1}$ valid inside H1 / H2? | `hypothesis_scoping.py` monotonicity & swing tests | Removed $0\text{ cm yr}^{-1}$ from H1; decoupled Earth pumping at $\dot{a}=0$ in H2 |
| R8 | Candidate replacements for HW | Tested flickering ratio & ocean-loss cutoff | Flickering threshold-dependent (result); ocean loss saved as H3 |
| R10 | Is MIST's $1.0\,M_\odot$ grid track the Sun? | Checked `00100M.track.eep` vs. Choi et al. Table 2 | Offset $+2.5\%$ in $R$, $+10.6\%$ in $L$; matched 3 ways (Sect. 3.3) |
| R11 | Is $e_\oplus = 0.058$ a true maximum? | Laskar (2008) Table 6 & Fig. 13 Rice tail check | Exceeded ~3% of time; adopted $99\%/1\%$ headline (D3, Sect. 3.4) |
| R13 | Confounded osculating $e_0$ in R6 | `m4_orbit_runs.py` (fixed $\bar{e}_M$, mean-motion $a_n$) | Sign reversed: $\gamma = -0.041$ delays $T_2$ by $+30\text{ Myr}$ (Sect. 3.5) |
| R14 | Magnitude of tidal lunar $\dot{e}_M$ | Williams & Boggs Table 11 split + 2 cross-runs ($\delta$) | Moves $T_2$ $+100$ to $+369\text{ Myr}$; D8 fixed $K \in [2.38, 3.79]$ (Sect. 3.5) |
| R15 | Single constant $f$ for rock record? | Backward WLS fit across Precambrian points | Rejected ($\chi^2 \gg 1$); S4 became $f \in [0.43, 0.68]$, S1 bound (Sect. 4.3) |
| R16 | Second largest uncertainty in M6? | `run_m6.py` tornado around physical S4 | Solar model ($144\text{ Myr}$, $27\%$) overtook lunar $K$ ($117\text{ Myr}$; Sect. 5.3) |
| R18 | Gonzalez (1999) primary text check | Read PDF; ran `gonzalez_waterfall` | Reproduced 307/256 Myr; exposed canceling $\dot{e}_M$ & $35'11''$ Moon; D4 drop |
| R19 | Solid-Earth friction after ocean loss | Sourced $f_{\text{solid}} = 0.05$ (Williams & Boggs 2016); `run_h3.py` | H3 survived ($1.53\text{ Gyr}$ cutoff in S4; median $T_2 \to 1,742\text{ Myr}$; Sect. 5.4) |
| R20 | Final audit: $1\sigma$ vs. $2\sigma$ rock errors & climate sign | Read Lantink (2022), Meyers & Malinverno (2018), Kiani Shahvandi (2025) | Standardized $2\sigma \to 1\sigma$ ($\chi^2 = 237.0$, forward S4 unchanged); noted post-1900 LLR asymmetry (Table 4, Sect. 6.2) |
| R23 | Review by a separate Claude Code session: do the code and paper agree? | Checked each review point against both 2026 PDFs; reran every script; found two paper values (χ² = 237.0, Holmes 1,169 Myr) produced by no saved code | Saved the 1σ rock errors, Holmes's $\dot{e}_M$ and the $e_\oplus$ coupling into `eclipse_model.py`; added `paper_numbers.py` for derived figures. Paper fixes: Fan, Q. et al. authors; solar-radius attribution (Brown & Christensen-Dalsgaard 1998, $695,508\text{ km}$; Takata & Gough 2024, $695,780\text{ km}$, via Rozelot & Kosovichev 2026); Table 4 residuals from code; Popinchalk's implied-Sun term ($+98\text{ Myr}$); $e_{\text{crit}} = 0.0034$; Holmes $1,173\text{ Myr}$; corrected the conclusion's tides-versus-Sun comparison. 121 tests pass |
