<!-- written by make_submission.py -->
# PHYS1002 AI-Assisted Research Essay

**The End of Total Solar Eclipses on Earth: Constraints from Earth–Moon Tidal Evolution, Solar Growth, and Orbital Chaos**
Anthony Tian Rui Hou

[![The End of Total Solar Eclipses on Earth: totality starts to flicker out at 840 Myr (T1) and the last total eclipses come at 1,664 Myr (T2)](assets/featured.png)](https://mistercommand.github.io/PHYS1002-last-solar-eclipses/)

**Explore the findings online:** <https://mistercommand.github.io/PHYS1002-last-solar-eclipses/>

## Abstract

Total solar eclipses occur on Earth today because, at Earth's present orbital eccentricity, the Moon's maximum apparent diameter at an aphelion conjunction exceeds the Sun's minimum apparent diameter by 8.18% for a sub-lunar observer. Lunar tidal recession and main-sequence solar expansion steadily erode this margin, while chaotic variations in Earth's orbital eccentricity modulate when totality can occur. Existing estimates of when total eclipses end—appearing in astronomical monographs, society magazines, outreach articles, and preprints rather than peer-reviewed dynamical studies—span a factor of five (246–1,210 Myr) and state no uncertainties. Here a seven-stage model combines umbral geometry, two stellar-evolution codes, Rice-distribution statistics of Earth's chaotic eccentricity, three-body integrations of lunar perigee stretching and tidal eccentricity evolution, and deep-time recession histories constrained by supercontinent ocean-tide simulations, ocean-resonance theory, and Precambrian cyclostratigraphy. Defining T₁ and T₂ as epochs when totality is geometrically possible 99% and 1% of the time, totality becomes intermittent at T₁ = 840 (+238/−73) Myr (5%–95%: 730–1,101 Myr) and geometric feasibility falls to 1% at T₂ = 1,664 (+378/−128) Myr (5%–95%: 1,477–2,083 Myr). Future ocean-tide dissipation dominates the uncertainty, exceeding solar-model and lunar-eccentricity uncertainties by more than threefold. Even without further recession, solar growth lowers geometric feasibility to 1% within 2.60–3.02 Gyr; early ocean loss (1.1–1.5 Gyr) delays T₂ by up to ~250 Myr while leaving T₁ unchanged.

## The two documents

| File | What it is |
|---|---|
| `research-paper.pdf` | The research paper, in the format of *The Planetary Science Journal* (AASTeX). |
| `research-note.pdf` | The research note, sections A–D: the question, the target journal and length, the AI tools and prompts, and the revisions. |

## Interactive page

`index.html` presents the paper's findings as a web page you can explore: the Sun and Moon at their
best alignment for any date, the chance of totality over time, the Monte Carlo with adjustable weights for each tide
history, the sensitivity ranking and the ocean-loss test. Open it in a web browser, or online at
<https://mistercommand.github.io/PHYS1002-last-solar-eclipses/>. Its numbers are built into the file, written by
`code/make_findings_page.py` (as `interactive-findings.html`) from the same model as the paper. The 3D eclipse view (Three.js) and the
fonts load from the internet; without a connection the page still works, with a flat drawing in place of the 3D view.

## Supporting material

| Folder | Contents |
|---|---|
| `paper/` | `research-paper.tex`, the LaTeX source of the paper, and `research-paper.md`, the same text in Markdown. |
| `notes/` | `research-note.tex`, the LaTeX source of the note, and `research-note.md`, the same text in Markdown. `research-plan.md`: the working plan, with the models, the hypotheses, the decision log (D1–D8) and the revision ledger. `literature-review.md`: the first literature review (14 Nov). `reading-list.md`: every source and how it was checked. |
| `code/` | The model, the scripts that produce every number and figure in the paper, and the tests. |
| `data/` | Inputs: the digitised literature curves, the orbit-integration outputs and the MIST solar track, each with a provenance note (`data/README_digitised.md`, `data/mist/README.md`). |
| `assets/` | The featured image at the top of this README (`featured.png`) and its source (`featured.html`, in the interactive page's style; the render command is in its header). |
| `results/` | Everything the scripts write: one report per model (Markdown) and every figure. |

## What each script does

| Script | Role | Paper | Writes (in `results/` unless stated) |
|---|---|---|---|
| `eclipse_model.py` | The model: eclipse geometry, recession histories, solar tracks, eccentricity statistics. Every other script imports it | Section 3 | – |
| `run_m0_m2.py` | M0–M2: today's geometry, the published estimates, solar growth | Sections 3.1–3.3, 4.2 | `m0_m2_results.md` |
| `run_m3.py` | M3: Earth's chaotic eccentricity | Section 3.4 | `m3_results.md`, two figures |
| `run_m4.py` | M4: the Moon's eccentricity and solar stretching | Section 3.5 | `m4_results.md`, one figure |
| `m4_orbit_runs.py`, `m4_earth_e_runs.py`, `perigee_feasibility.py` | Three-body orbit integrations behind M4 | Sections 3.5, 6.2 | `data/m4_orbit_runs.csv`, `data/m4_earth_e_runs.csv` |
| `run_m5.py` | M5: physical recession histories | Sections 3.6, 4.3, 5.1; Tables 4–5, Figure 2 | `m5_results.md`, `m5_recession_histories.png` |
| `run_m6.py` | M6: Monte Carlo and sensitivity ranking | Sections 3.7, 5.2–5.3; Tables 6–7, Figures 4–5 | `m6_results.md`, `m6_distributions.png`, `m6_tornado.png` |
| `run_h3.py` | H3: future ocean loss | Section 5.4; Table 8, Figure 6 | `h3_results.md`, `h3_ocean_loss.png` |
| `run_m7.py` | M7: the window test (hypothesis HW, dropped from the paper; see the note, Section D) | – | `m7_results.md`, `m7_window.png` |
| `make_paper_figures.py` | Figures 1 and 3 | Sections 4.2, 5.1 | `paper_fig1_published_reproductions.png`, `paper_fig2_probability_physical.png` |
| `paper_numbers.py` | Derived numbers quoted in the paper | throughout | `paper_numbers.md` |
| `count_paper_words.py` | Word counts of the paper, as reported in the note (Section B.3) | – | `paper_word_counts.md` |
| `make_findings_page.py` | Writes the model's numbers into the interactive page (about ten seconds) | – | `interactive-findings.html`, published at the top of this folder as `index.html` |
| `eclipse_share_check.py` | Validation: today's split of central eclipses into total, annular and hybrid | Section 4.1 | `eclipse_share_check.md`, `data/eclipse_share_newmoons.csv` |
| `check_constants.py` | Validation: newer values of the input constants | Section 4.3 | `constants_check.md` |
| `test_eclipse_model.py` | Automated checks of models M0–M7 | Section 4 | – |
| `extract_mist_track.py` | Cuts the MIST solar track down to a small table | Section 3.3 | `data/mist_sun_track.csv` |
| `digitise_tyler2021.py` | Digitises Tyler (2021), Figure 6 | Section 3.6 | `data/tyler2021_fig6b.csv` |
| `scoping_calculation.py`, `plan_check.py`, `hypothesis_scoping.py`, `window_calculation.py` | Early scoping calculations (14–26 Nov), cited in the note; preliminary, not results | – | printed only |

## Rerunning the code

Built and tested with Python 3.13.5 (numpy 2.1.3, scipy 1.15.3, matplotlib 3.10.0, pytest 8.3.4, Pillow 11.1.0).

```
cd code
python3 -m pip install -r requirements.txt
python3 -m pytest -q                 # 121 passed
python3 run_m0_m2.py                 # likewise run_m3.py to run_m7.py, run_h3.py, make_paper_figures.py,
                                     # paper_numbers.py and count_paper_words.py: about a minute each
```

The orbit integrations (`m4_orbit_runs.py`, about five minutes on 8 cores, and `m4_earth_e_runs.py`, about two) only
need rerunning to regenerate `data/`; their outputs are included. `extract_mist_track.py` is run from this folder as
`python3 -I code/extract_mist_track.py data/mist/00100M.track.eep data/mist_sun_track.csv`.
`digitise_tyler2021.py` needs a copy of Tyler (2021, *PSJ*, 2, 70) saved as
`Articles/On the tidal history and future of the Earth–Moon orbital system.pdf` in this folder; copies of published
articles are not included.

To rebuild the PDFs: `cd paper && tectonic research-paper.tex`, and `cd notes && tectonic research-note.tex`.

Folder built by `make_submission.py`; rerun it after any edit.
