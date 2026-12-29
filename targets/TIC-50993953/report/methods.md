# TIC 50993953 · Methods

[Results](results.md) · [Data guide](../data/README.md) · [Reproduction](reproducibility.md)

## Sample and main measurement

This field was selected during a follow-up of the 411 single events in [Roth et al. (2026)](https://doi.org/10.3847/1538-4365/ae5b6c). Selection used the original event times and subsequent inspections. The released excerpts are conditional on that work. Counting apparent detections in these excerpts cannot estimate completeness or the rate of false positives in the parent sample.

The primary light curves come from an empirical field extraction with separate event times and local linear baselines fitted jointly with an exposure-integrated profile. The window extends about 1.5 durations each way. Nominal cadences are 30, 10 and 3⅓ minutes in Sectors 7, 33 and 87. The event table reports template losses with translated-window scatter. Display points in the figure average 30 minutes.

The data come from calibrated NASA TESS full-frame image cutouts. The TESSCut TIME column carries the archive's original barycentric correction. The main reduction uses target-specific timing. The [cadence index](../results/tables/cadence_index.csv) links the two clocks. Pixel indices are zero-based inside the cutout. Reusing the same TESS observations across extractions tests systematics but adds no new observations.

## Simple pixel check

[aperture.py](../scripts/aperture.py) rounds the nominal target to the nearest pixel, forms both that pixel and a centered 3 × 3 sum, and uses native timestamps for a check requiring no spacecraft ephemeris. Keep unflagged, finite frames within 1.5 durations. Fit the baseline in the flanks beyond 0.70 durations and a box inside 0.38 durations. Require at least two exposures and 60% of nominal sampling in each region. Estimate background at each time from the faintest quartile of outer pixels at least three pixels from the rounded center, ranked by the baseline median. Fit a constant, slope and core indicator to each pixel, with the same temporal weights.

Divide the total fitted loss in an aperture by its baseline intercept. Report positive values for dimming. These are direct aperture contrasts. Different masks, contamination and background estimates change the fractional loss. The saved detector maps use electrons per second, without motion corrections.

## Difference imaging and alternative sources

[localize.py](../scripts/localize.py) starts from the calibrated exposures and a saved field calibration. It performs the following computations.

1. Use the clean cadence indices and target-corrected times of the archived spatial extraction. Estimate a linear baseline on both sides at 0.64–1.55 event durations from center. Apply the out-minus-in contrast to the central 55% of the full duration. The two coefficients for a constant and a slope cancel in that contrast. The upstream cut required at least 50% of nominal core coverage, 35% of each flank, at least two samples in each region and core data on both sides of the center.
2. Estimate one noise scale per pixel from translated control contrasts with a floor of 0.75 times the single-exposure noise multiplied by the contrast weight norm. The single-exposure estimate uses first differences. Controls step by the greater of 0.18 durations and one cadence. They avoid selected events and reuse some of the same measurements.
3. Perform two spatial fits. One removes a weighted sky plane. The other adds two derivatives of the field image and a discrete Laplacian to approximate motion and focus changes. The TESS pixel response function (PRF) is interpolated from the detector grid and sampled at the trial location. The score for a star is a signed projection on its normalized, nuisance-subtracted response. Optimize a nonnegative deficit at a freely varying location from both the nominal position and the highest scoring catalog position.
4. Transform the fitted shift with the local TESS world-coordinate matrix. Calculate a descriptive radial scale by projecting the observed control contrasts onto the response and its two local position derivatives, then dividing the displacement coefficients by the fitted target amplitude. The 68% and 95% quantiles describe those lengths. A displacement count compares these linear estimates to a free-fit offset. This is neither a calibrated confidence region nor a false-alarm test.
5. Compare model sensitivity in [position_refits.csv](../results/tables/position_refits.csv). A control comparison cannot account for missing catalog sources, imperfect astrometry, an incorrect PRF or a common bias shared across a sector. Pixel scales are about 21″.

A separate [two-source table](../results/tables/two_source.csv) comes from fitting each selected neighbor and target simultaneously with projected nuisance terms and empirical covariance weights. The alternative sources were selected after residual inspection. Each row uses a different pair. Do not sum or multiply results across these rows. The executable spatial test fits a single source at a time. The covariance-weighted pair fits are included as results only.

The [fixed-aperture comparison](fixed-apertures.md) uses a separately defined sky mask and longer time series. It provides an additional check on blending.

The [ASAS-SN comparison](ground.md) uses derived archival ground photometry and a preselected set of TESS spacings.

## Local timing check

[retime.py](../scripts/retime.py) uses the detrended, displayed photometry. For fixed total duration it tests ingress fractions of 0.1, 0.2 and 0.3, with symmetric egress. Each exposure averages 11 substeps. At 351 possible shifts across ±0.35 durations, fit a constant, a slope and a nonnegative eclipse depth. Omit maxima at the boundary and zero-depth cases from an unweighted straight-line fit of center against adopted integer cycle. This tests the effect of profile choice inside a chosen window. The original measurements already used information about the interval and profile.

## Neighbor checks

The [field list](../results/tables/neighbors.csv) uses the approximate 150″ planning radius in the [TFOP SG1 guidance](https://astrodennis.com/TFOP_SG1_Guidelines_Latest.pdf#page=11). For a presumed target loss D and a T-magnitude difference ΔT, the comparison depth is approximately D × 10^(0.4 ΔT). The planning allowance subtracts 0.5 mag from ΔT. These values are first-pass estimates for equal throughput. Filter, detector response, unresolved light and the actual aperture change the calculation. A highlighted star has not been cleared.

For resolved follow-up, measure the nominal source and plausible neighbors separately with independent comparison stars. Document the clock convention, cadence, filter, image scale, seeing, aperture, baseline and per-star sensitivity. A flat neighbor with inadequate precision is inconclusive. Resolving the source still leaves stellar and substellar interpretations to test.
