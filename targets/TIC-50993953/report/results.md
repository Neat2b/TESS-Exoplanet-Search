# TIC 50993953 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The source-profile depths were **19.89 ± 1.12, 19.11 ± 0.92 and 19.46 ± 1.25 ppt**, with scatter estimated from displaced windows. The same events have much smaller depths in the summed 3 × 3 aperture. Dilution and the choice of baseline both matter. A 2% loss refers to the fitted source.

The fitted displacements are 0.92″, 2.87″ and 5.00″. Adding image-motion and focus terms changes the last offset from 4.82″ to 5.00″. Its radial 68% and 95% control scales are 2.01″ and 5.41″. Of 584 overlapping controls, 33 give linearized displacement estimates at least as large. The event position is a nonlinear fit. These controls cannot give a formal false-alarm probability.

The nominal source scores highest in the first two sectors. In Sector 87, Gaia DR3 `3060050575040409728`, identified with TIC 754512446, scores slightly higher. It lies 8.17″ away in the Gaia comparison and is roughly 7 T magnitudes fainter. Its expected target-relative flux is only about 0.16% at equal throughput. Even the simultaneous two-source fit assigns the neighbor a loss of 10.26 ± 2.51 electrons/s against a total flux estimate of 1.74 electrons/s. Source profiles are strongly correlated. A calibration error, an unresolved source and an eclipsing pair at the target position remain viable.

A suggested shallow secondary weakened after allowing for image-shape changes. An older Gaia point has quality concerns. In a separate masked ATLAS comparison, 13 eligible measurements spanned just four events and the preferred model failed one of the two required tests. Alternative single-phase spacings include about 60.24 and 30.12 days. A separate 57.0683-day binary interpretation has mixed support. The supplied single-phase ASAS-SN comparison does not explore that full family of two-phase orbits.

[Three difference images](../figures/positions.png) · [Fixed-aperture results](fixed-apertures.md) · [Timing alternatives](../figures/windows.png)

### All displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2019-01-16 | 7 | 0 | 1500.209086 | 19.89 | 1.12 |
| 2021-01-08 | 33 | 19 | 2223.074437 | 19.11 | 0.92 |
| 2024-12-24 | 87 | 57 | 3668.803299 | 19.46 | 1.25 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Where did the light disappear?

![Examples of the calibrated counts, corrected photometry and missing-light maps](../figures/localization.png)

The target has the highest spatial score in **2 of 3** usable windows. In 0 of 3, the fitted offset exceeds the corresponding 95% radial control scale. These numbers use all usable windows of the spatial test, including any later exclusions from the light-curve panel. The controls are correlated. The comparison does not resolve stars within a single point response.

[Two position models for each event](../results/tables/position_refits.csv) · [Pairwise source tests](../results/tables/two_source.csv) · [Profile and sky checks](../results/tables/profile_checks.csv)

## ASAS-SN timing comparison

For the subset avoiding overlap with the other surveys, fit the depth while leaving out one season in turn. The table gives signed depths from the full subset and the rank from predictions for omitted seasons. Eligibility depends on coverage.

| Reduction | Exposures in window | Cycles | Fitted depth (ppt) | Rank |
|---|---:|---:|---:|---:|
| differential | 7 | 3 | 25.38 | 1 / 28 |
| subtraction | 7 | 3 | 21.09 | 6 / 28 |

The trial spacing ranked first in **9 of 18** shared-depth configurations (two reductions, three cuts, three grouping rules). The tests reuse the same underlying archive. Both the spacing and the method choices were investigated before this exercise. The conclusion concerns recurrence only.

[All scores](../results/tables/ground_scores.csv) · [Cycle measurements](../results/tables/ground_cycles.csv) · [Ground methods](ground.md)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 3 of 3 plotted windows. Median losses are 11.13 ppt in the nearest pixel and 4.86 ppt in the 3 × 3 box. Positive loss occurs in 3 and 3 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

The assigned cycles are 0, 19 and 57. A linear fit to the three centers has one residual degree of freedom. The quoted errors describe the fit at this choice of cycles. The 34 alternatives are listed in [orbits.csv](../data/orbits.csv). An alternating 76.091-day binary also fits the timestamps.

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 3 | 38.0454885 | 0.9 |
| 20% | 3 | 38.0455319 | 1.0 |
| 30% | 3 | 38.0455576 | 1.0 |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

A resolved sequence on **24 January 2027** could test the source and many period alternatives. The 38.0455-day hypothesis predicts 02:50–07:09 UTC, centered at 04:59. A 76.091-day binary gives nearly the same midpoint with possible contacts at 02:13 and 07:46. Seek a baseline from about 01:19 to 08:39 across sites in Chile and western North America. The bright Moon complicates the observation. The January 5 forecast tests a different 57-day binary hypothesis.

Separate TIC 50993953 from TIC 754512446 and check fainter unresolved or uncatalogued sources. Compare stable stars in the same sector for a shared astrometric shift.
