# Digitised figure data: provenance

## data/davies2020_fig3.csv
- **Source:** Davies, H. S., Green, J. A. M., & Duarte, J. C. 2020, *Earth System Dynamics*, 11, 291–299, Figure 3 ("Total" curves, solid lines). Image: https://esd.copernicus.org/articles/11/291/2020/esd-11-291-2020-f03-web.png (2067 × 848 px), viewed in a browser on 26 November 2026, not saved.
- **Quantity:** global M2 tidal dissipation, normalised by their present-day model value (2.2 TW; Sect. 3). The Moon's orbit was held at today's (Sect. 2.1), so these are dissipation at a fixed orbit: f(t) in the recession model.
- **Method:** the image's pixels were read in the browser. The axes were located from the frame and the 1.0 reference line (139 px per unit; 926 or 927 px for 250 or 200 Myr). At each 20 Myr time slice, plus 250 Myr for Pangea Ultima and Aurica, the dark-pixel runs in that pixel column were taken as candidates. The solid curve was then traced through them by maximising straight-line coverage between slices. The file holds the raw readings. The model rescales each scenario so that it starts at exactly 1, a correction of 0.4–1.4%.
- **Checks against the article's text:**
  - Aurica: the slice mean is 64.5%, against "64 % of PD on average" (Sect. 4); 15.5% at 250 Myr, against 15%.
  - Amasia: the slice mean is 72%, against "averaging around 70 %" (Sect. 3.4).
  - Pangea Ultima: 214% at 160 Myr (text 215%); 27% at 250 Myr (text 25%); 120% at 80 Myr and 130% at 120 Myr (text 120% and 130%).
  - Novopangea: 48% at 20 Myr (text about half), 106% at 40 Myr (text back to present-day levels), 15.5% at 100 Myr (text 15%), 55% at 160 Myr (text 50%).
- **Better source if needed:** the authors' data on OSF (doi:10.17605/OSF.IO/8NEQ4) was not opened.

## data/tyler2021_fig6b.csv
- **Source:** Tyler, R. H. 2021, *Planetary Science Journal*, 2, 70, Figure 6, panel B (Earth–Moon distance d0 over the next 4.5 Gyr, for his fitted parameters h = 2.3 km and T̃ = 40). Taken from the PDF in Articles/ by `digitise_tyler2021.py`.
- **Method:** the raster image on page 13 was extracted with pdfimages, and the blue curve traced column by column, using pixel positions measured from the axis frame and tick marks (about 180 km per pixel vertically).
- **Check:** the month implied by the digitised distance through Kepler's third law matches panel F (month length, digitised separately) to within 0.04 days (0.13%) from 0.5 to 3.5 Gyr.
- **Note:** Tyler's model is fitted to the geological record rather than to today's laser-ranging rate. His curve starts at about 1 cm/yr, not 3.83 cm/yr, consistent with his view that today's rate is a brief resonant peak.
