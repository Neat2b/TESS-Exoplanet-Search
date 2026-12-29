# TIC 33765894 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The joint aperture fit gives **12.52 ppt** and a full duration of **3.87 hours**. The adopted K dwarf has an illustrative radius of 0.75 solar radii. If the loss belongs to this star, fits with radius ratios near 0.10–0.11 correspond to about 0.73–0.81 Jupiter radii. Stellar parameters and dilution contribute additional uncertainty.

One extraction gives odd events 0.92 ± 0.40 ppt deeper. Only seven of twelve sectors with matched groups show that sign. The effect varies with extraction. Two comparably sized stars on a 39.39-day orbit have difficulty reproducing the short ingress. A faint star, a brown dwarf or a blended pair remains possible.

The nominal source scores highest in 46 of 49 spatial fits. Two other fits favor a faint neighbor about 15″ away. In Sector 96 an apparent displacement near the edge of the stamp coincides with sky structure in other fields. A single early fitted center there is inadequate evidence for a change of period.

Example companions of 1 and 62.85 Jupiter masses produce similar eclipse profiles but velocity semi-amplitudes near 0.091 and 5.44 km/s. The earlier analysis of 41 usable Gaia spectra did not distinguish these examples reliably. The velocity file gives **model predictions only**.

[Individual time fits](../results/tables/local_centers.csv) · [Joint fit](../results/tables/joint_fit.json) · [Predicted velocities](../results/tables/example_velocities.csv)

### First, published and last displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2018-07-28 | 1 | -17 | 1328.094733 | 15.86 | 1.61 |
| 2019-06-28 | 13 | 0 | 1662.936285 | 13.28 | 1.27 |
| 2025-12-17 | 98 | 120 | 4026.523707 | 12.43 | 1.59 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Where did the light disappear?

![Examples of the calibrated counts, corrected photometry and missing-light maps](../figures/localization.png)

The target has the highest spatial score in **46 of 49** usable windows. In 5 of 49, the fitted offset exceeds the corresponding 95% radial control scale. These numbers use all usable windows of the spatial test, including any later exclusions from the light-curve panel. The controls are correlated. The comparison does not resolve stars within a single point response.

[Two position models for each event](../results/tables/position_refits.csv) · [Pairwise source tests](../results/tables/two_source.csv) · [Profile and sky checks](../results/tables/profile_checks.csv)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 49 of 49 plotted windows. Median losses are 10.40 ppt in the nearest pixel and 7.42 ppt in the 3 × 3 box. Positive loss occurs in 49 and 48 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

Sector 13 is cycle zero. Earlier eclipses have negative cycle numbers. The dedicated aperture fit uses 9,566 measurements. The period scale estimated by sector is 1.08 seconds. The timing model assumes a common linear period. The interval between adjacent eclipses could be half a binary orbit.

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 49 | 19.6965840 | 9.7 |
| 20% | 49 | 19.6965677 | 8.5 |
| 30% | 49 | 19.6965514 | 9.2 |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

An eclipse is predicted from **14 January 2027 at 20:59 to 15 January at 00:52 UTC**, centered near 22:55 UTC. Southern Africa is well placed for a source check. Same-instrument spectra at contrasting phases would provide a more direct mass test.

Consult the velocity examples and repeat spectra with a common zero point. Check Sector 96 separately against nearby fields with changing sky levels.
