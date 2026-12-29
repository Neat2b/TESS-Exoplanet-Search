# TIC 401317722 · Measurements and interpretation

[Overview](../README.md) · [Methods](methods.md) · [Reproduce](reproducibility.md)

## Eclipse measurements

The fitted losses were **21.40 ± 0.84 and 25.13 ± 1.23 ppt**. The second is deeper in fractional units. The missing count rates are much closer. Changes in aperture, dilution and geometry complicate an odd–even interpretation. Both difference-image fits favor the nominal Gaia DR3 position.

Among the 42 candidate TESS spacings, the 63-interval solution ranks first under all 18 shared-depth variants of the ASAS-SN comparison supplied here. The variants reuse measurements. After excluding cycles overlapping other surveys, **70 in-window exposures** sample **19 cycles**. The fitted ensemble loss is 26.41 ppt with a cycle-based uncertainty scale of about 6.4 ppt in the earlier survey analysis. Fifteen cycles have positive fitted losses. Many individual cycles are noisy. These are not 19 individually detected eclipses.

The even and odd groups average roughly 27.6 and 25.1 ppt. One cycle carries 44% of the even group's weight. All nine useful ATLAS visits in a separate analysis sampled odd cycles, so that archive alone cannot verify both parities. A binary orbit twice as long remains a serious alternative.

A star 49.8″ southwest, Gaia DR3 `6155656083357887744`, also has a suspicious ASAS-SN residual. TESS profile fits and the earlier ATLAS comparison weigh against this neighbor as the primary source. The ground residual remains unexplained. A smaller unresolved binary could evade both checks.

[Timing sensitivity](../results/tables/fit_sensitivity.csv) · [Shape sensitivity](../results/tables/shape_sensitivity.csv)

### All displayed windows

| TDB date | Sector | Cycle | Reference BTJD | Loss (ppt) | Scatter scale (ppt) |
|---|---:|---:|---:|---:|---:|
| 2019-04-05 | 10 | 0 | 1579.405507 | 21.40 | 0.84 |
| 2026-03-24 | 101 | 63 | 4123.551176 | 25.13 | 1.23 |

Reference times locate the measured windows. Some are predictions. The scatter column is estimator-specific and excludes uncertainty in the choice of source, period and extraction. One part per thousand (ppt) is 0.1%.

[All measured windows](../results/tables/events.csv) · [Light curve](../figures/light-curve.png) · [Plotted measurements](../data/photometry.csv)

## Where did the light disappear?

![Examples of the calibrated counts, corrected photometry and missing-light maps](../figures/localization.png)

The target has the highest spatial score in **2 of 2** usable windows. In 0 of 2, the fitted offset exceeds the corresponding 95% radial control scale. These numbers use all usable windows of the spatial test, including any later exclusions from the light-curve panel. The controls are correlated. The comparison does not resolve stars within a single point response.

[Two position models for each event](../results/tables/position_refits.csv) · [Pairwise source tests](../results/tables/two_source.csv) · [Profile and sky checks](../results/tables/profile_checks.csv)

## ASAS-SN timing comparison

For the subset avoiding overlap with the other surveys, fit the depth while leaving out one season in turn. The table gives signed depths from the full subset and the rank from predictions for omitted seasons. Eligibility depends on coverage.

| Reduction | Exposures in window | Cycles | Fitted depth (ppt) | Rank |
|---|---:|---:|---:|---:|
| differential | 70 | 19 | 26.41 | 1 / 36 |
| subtraction | 70 | 19 | 28.85 | 1 / 36 |

The trial spacing ranked first in **18 of 18** shared-depth configurations (two reductions, three cuts, three grouping rules). The tests reuse the same underlying archive. Both the spacing and the method choices were investigated before this exercise. The conclusion concerns recurrence only.

[All scores](../results/tables/ground_scores.csv) · [Cycle measurements](../results/tables/ground_cycles.csv) · [Ground methods](ground.md)

## Aperture sensitivity

The simple check has adequate two-sided coverage in 2 of 2 plotted windows. Median losses are 21.18 ppt in the nearest pixel and 21.41 ppt in the 3 × 3 box. Positive loss occurs in 2 and 2 of those windows respectively. These selections, sky estimates and apertures differ from the main reduction. The same exposures underlie both estimates.

[Aperture measurements and failed coverage tests](../results/tables/aperture_check.csv) · [Field chart](../figures/field.png)

## Timing sensitivity

The TESS centers differ by 2,544.14567 days. Dividing by 63 gives the proposed spacing. Two centers determine a straight line exactly. There are no residual degrees of freedom to validate that count from TESS alone. The errors propagate timing uncertainty at fixed count. The retained trial counts appear in [orbits.csv](../data/orbits.csv).

The local refit moves each center by up to 35% of the event duration. It then uses the assigned cycles and equal event weights. The figures below show sensitivity to the assumed length of ingress and egress, each as a fraction of total duration.

| Ingress fraction | Centers used | Conditional spacing (days) | Residual RMS (min) |
|---:|---:|---:|---:|
| 10% | 2 | 40.3832536 | zero degrees of freedom |
| 20% | 2 | 40.3832865 | zero degrees of freedom |
| 30% | 2 | 40.3833743 | zero degrees of freedom |

[Per-event local fits](../results/tables/local_timing.csv) · [Fit summaries](../results/tables/timing_summary.csv)

The local search uses already detrended windows near the selected times. Agreement is a consistency check. It cannot recover or validate a period in a blind search. No calibrated planet probability, nearby false-positive probability or mass measurement is inferred.

## Follow-up

The more discriminating test runs from **9 February 2027 at 22:36 to 10 February at 06:53 UTC**, centered near 02:45 UTC. Southern Africa and South America could provide complementary coverage. Only the 40.38-day spacing among the tested single-phase alternatives predicts the nominal midpoint. An 80.77-day binary may also eclipse. Several alternatives predict the 31 December 2026 window.

Check the source 49.8″ southwest on the same images and compare colors and durations between odd and even returns. A second spectrum at a different orbital phase would test for stellar motion.
