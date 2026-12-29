# TIC 161173780 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The median central contrast is **48.3 ppt** across the six full events. Two additional partial windows were excluded from the display and the local remeasurement. A separate timing table retains a non-robust estimate for cycle 1 alongside six robust fits. An unrelated drop near BTJD 1349.18 occurred on other stars too and was rejected as instrumental.

In a previous phase search, a possible secondary turned up near phase 0.542. About one in five sector rotations in one control experiment gave an equally strong or stronger result after searching phase. This feature provides weak evidence. All six full events favor the nominal source in the position comparison. An unresolved binary would also have this property.

For a host of 0.636 solar radii, the illustrative dark companion has a radius near 1.20 Jupiter radii. A 0.10-solar-mass stellar model costs only 1.25 more in the original fit statistic. Differences in stellar assumptions could easily affect the ordering. Without a companion mass measurement, a stellar eclipse is entirely plausible.

[Alternative center estimates](../results/tables/alternate_centers.csv)

### All displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2018-07-27 | 1 | 0 | 1326.800719 | 49.71 | 5.56 |
| 2023-08-07 | 68 | 70 | 3164.098805 | 47.21 | 3.67 |
| 2025-08-11 | 95 | 98 | 3899.020716 | 50.54 | 4.50 |
| 2026-04-04 | 102 | 107 | 4135.235110 | 49.11 | 3.59 |
| 2026-05-27 | 104 | 109 | 4187.736038 | 42.58 | 5.15 |
| 2026-06-22 | 105 | 110 | 4213.983791 | 47.51 | 3.91 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Where did the light disappear?

![Examples of the calibrated counts, corrected photometry and missing-light maps](../figures/localization.png)

The target has the highest spatial score in **6 of 6** usable windows. In 1 of 6, the fitted offset exceeds the corresponding 95% radial control scale. These numbers use all usable windows of the spatial test, including any later exclusions from the light-curve panel. The controls are correlated. The comparison does not resolve stars within a single point response.

[Two position models for each event](../results/tables/position_refits.csv) · [Pairwise source tests](../results/tables/two_source.csv) · [Profile and sky checks](../results/tables/profile_checks.csv)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 6 of 6 plotted windows. Median losses are 42.24 ppt in the nearest pixel and 38.94 ppt in the 3 × 3 box. Positive loss occurs in 6 and 6 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

The complete events are in Sectors 1, 68, 95, 102, 104 and 105. The working epoch is the intercept of the period fit. The individual centers and the centers from a different extraction differ by minutes. The reported scale is conditional on a common linear timing solution.

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 6 | 26.2471218 | 5.3 |
| 20% | 6 | 26.2470538 | 2.3 |
| 30% | 6 | 26.2470775 | 5.4 |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

The stellar example predicts a velocity semi-amplitude near 8.4 km/s. A set of spectra at opposite phases would be informative. The star is faint. For spatially resolved photometry in Western Australia, a useful test is **11 September 2027**, with predicted contacts at 13:55 and 18:39 UTC and a midpoint near 16:17.

Measure velocity changes at contrasting phases. Any claim for a secondary would benefit from a frozen phase and depth prediction tested on previously unused data.
