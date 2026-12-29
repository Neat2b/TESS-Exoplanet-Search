# TIC 38683089 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The central contrast is about **23.1 ppt**. The second extraction drops cycle 105 in Sector 89 for insufficient baseline and cycle 117 in Sector 98 because the sign of the loss changes with sky correction. Their pixel excerpts remain available. A more conservative completeness test applied to the simple aperture check drops additional windows. These cuts apply to different measurements.

At a host radius of 0.916 solar radii, an illustrative dark companion has a radius near 1.29 Jupiter radii. The 9.45-hour duration implies a projected crossing speed about 57% of the circular value for the adopted density. A model with a light companion yielded a median minimum eccentricity near 0.51. That inference depends strongly on density, dilution and impact parameter.

TIC 38683090, slightly brighter and about 25″ away, deserves a separate light curve. An eccentric stellar binary can fit the broad profile. Similar odd and even mean depths cannot exclude that alternative. Several position fits favor other catalog stars, so assigning every event to one source is also an assumption.

[Conditional fit intervals](../results/tables/fit_intervals.csv) · [All windows including exclusions](../data/windows.csv)

### First, published and last displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2018-08-12 | 1 | -1 | 1342.645522 | 32.04 | 4.41 |
| 2018-09-03 | 2 | 0 | 1365.325021 | 19.03 | 4.55 |
| 2026-01-01 | 98 | 118 | 4041.505940 | 26.63 | 4.62 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Where did the light disappear?

![Examples of the calibrated counts, corrected photometry and missing-light maps](../figures/localization.png)

The target has the highest spatial score in **45 of 50** usable windows. In 5 of 50, the fitted offset exceeds the corresponding 95% radial control scale. These numbers use all usable windows of the spatial test, including any later exclusions from the light-curve panel. The controls are correlated. The comparison does not resolve stars within a single point response.

[Two position models for each event](../results/tables/position_refits.csv) · [Pairwise source tests](../results/tables/two_source.csv) · [Profile and sky checks](../results/tables/profile_checks.csv)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 43 of 49 plotted windows. Median losses are 17.36 ppt in the nearest pixel and 11.61 ppt in the 3 × 3 box. Positive loss occurs in 43 and 43 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

The original linear timing model included 51 windows. Its conditional 95% period interval runs from 22.679407 to 22.679586 days. The display uses 49 windows in 41 sectors and fixes the reference times to the linear prediction. A separate local refit below lets each center move.

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 49 | 22.6794557 | 39.7 |
| 20% | 49 | 22.6794787 | 35.5 |
| 30% | 49 | 22.6794742 | 33.2 |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

A nominal full crossing on **21 January 2027** spans 08:36–18:07 UTC, centered around 13:21. South Pacific and Australian sites could observe different parts of the event. Coordinated observations would help with the long duration and baseline.

Compare the two stars in a resolved image. An independent stellar density and a dilution measurement are needed before interpreting the duration as evidence of eccentricity.
