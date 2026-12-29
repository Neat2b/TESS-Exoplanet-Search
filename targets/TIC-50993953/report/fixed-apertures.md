# Fixed-aperture cross-check    /    TIC 50993953
29 December 2026    /    AI-assisted reanalysis of public TESSCut exposures

These measurements use the same TESS exposures as the source-profile fits. The selected event times were already known. This is a sensitivity test of extraction, with no refit of the period or times. It is not new observational evidence or a blind recovery.

The center pixel loses 11.10, 12.69 and 6.88 ppt in Sectors 7, 33 and 87. The corresponding 3 × 3 box losses are 4.79, 5.55 and 4.15 ppt. The light in a fixed aperture is shared by several stars. The fitted target-only estimate of roughly 19–20 ppt also uses a different shape and baseline. The difference between these measurements cannot all be attributed to a single contaminant without a light-throughput model. The faint 8″ neighbor cannot be isolated in an individual TESS pixel.

How to audit the measurements
------------------------------
[Aperture file inventory](../results/provenance/aperture_sources.csv) lists the original file names and SHA-256 values of uncompressed FITS products. For independent retrieval, the name gives sector, camera, CCD, stamp center and size. The TESSCut service is at https://mast.stsci.edu/tesscut/. Reprocessed products may differ. The files are excerpts of public observations, and the derived series are supplied here for review.

apertures.csv records each mask in zero-based cutout column/row and in physical FITS column/row. At local (0, 0), physical coordinates are (1CRV5P, 2CRV5P) in the PIXELS extension. For these files 1CRP5P and 2CRP5P both equal 1, with unit increments. Check the displayed field alignment before using these coordinates in any other package or newer stamp. A sky mask is not part of the flux aperture.

aperture_sums.csv contains the clean cadences of the listed sectors, in electrons per second after sky subtraction. fits_row_zero_based indexes rows of the PIXELS binary table. Times are the target-corrected barycentric exposure midpoints in TDB minus 2457000. Keep quality zero and finite calibrated fluxes. Sector sets 7, 33 and 87 additionally require positive error estimates. For the sky estimate use a fixed set of the faintest quartile by time-median count rate of pixels at least 3 pixels from the target and, for 879, the bright neighbor. Subtract the median across those sky pixels at each exposure before summing.

fixed_checks.csv contains retrospective box depths for preselected times. For each aperture regress the sky-subtracted count rate against a constant, time and a central box, using only samples within 0.38 duration of the center and baseline samples 0.70–1.50 durations away. Use 4.32 h as one duration. Require at least 60% of expected samples and at least two per region. The loss in ppt is −1000 times the box coefficient divided by the fitted baseline at the center. Blanks mean insufficient coverage. No brightness clipping was used.

control_boxes.csv repeats that calculation every half-duration, excluding centers within 2.1 durations of the selected events in that sector. The scatter in fixed_checks.csv is 1.4826 times the median absolute deviation of the valid control depths. These controls overlap. No p-value or survey false-positive rate follows from their count.

For TRICERATOPS, choose one matching aperture in each sector and make a folded light curve from those sums with an explicit detrending and noise model. Cross-check the neighbor list and coordinate convention in every sector. Account for competing periods and exclude other eclipse families consistently. The main photometry.csv is a separate reduction. Assigning the 3 × 3 mask to that file would misrepresent its dilution.
[TRICERATOPS example](https://triceratops.readthedocs.io/en/latest/tutorials/example.html)
