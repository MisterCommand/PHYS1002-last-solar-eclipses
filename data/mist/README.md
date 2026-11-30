# MIST solar-mass track: provenance

- **Source:** MIST (MESA Isochrones and Stellar Tracks), version 1.2. The link on https://waps.cfa.harvard.edu/MIST/model_grids.html redirects to https://mist.science/data/tarballs_v1.2/
- **Downloaded:** 26 November 2026, as `MIST_v1.2_feh_p0.00_afe_p0.0_vvcrit0.0_EEPS.txz` (100,050,704 bytes, SHA-256 `a445d926c1765e951eb1bf6811dbfb14635725efcf63aaaa883d02f36cc58741`).
  - The MIST single-track interpolator (`track_form.php`) returned HTTP 500 for every request, so the full archive was used instead.
- **Kept:** only `00100M.track.eep`, the 1.00 solar-mass track (4,222,480 bytes, SHA-256 `a962600501741588e17ac133d60040ca686c62a2e5f07100f9eeeec3be1bc4f3`). The archive was then deleted.
- **Track header:** initial Y = 0.2703, Z = 0.0143 ([Fe/H] = 0, [α/Fe] = 0), v/v_crit = 0, MESA revision 7503.
- **Derived file:** `../mist_sun_track.csv`, written by `extract_mist_track.py`, run with `python3 -I`. It holds main-sequence and early-subgiant rows, ages 0.04–11 Gyr: age, radius, luminosity, effective temperature, central hydrogen and phase.

## Caution

This grid track does not use the composition of MIST's own solar-calibrated model, which starts with Y = 0.2612 and Z = 0.0150 (Choi et al. 2016, Table 2). At 4.57 Gyr the track is 2.5% larger and 11% brighter than the Sun.

The model therefore compares it with Bahcall et al. (2001) both at the same age and at the same evolutionary state (`sun_mist(match=...)` in `eclipse_model.py`).

## Cite

- Choi, J., Dotter, A., Conroy, C., et al. 2016, ApJ, 823, 102. doi:10.3847/0004-637X/823/2/102
- Dotter, A. 2016, "MESA Isochrones and Stellar Tracks (MIST) 0: methods for the construction of stellar isochrones", ApJS, 222, 8. doi:10.3847/0067-0049/222/1/8 (the EEP format). Checked against Crossref.
- Paxton, B., et al. 2011, "Modules for Experiments in Stellar Astrophysics (MESA)", ApJS, 192, 3. doi:10.1088/0067-0049/192/1/3. Checked against Crossref, which lists the online date as 2010; the issue date is January 2011.
