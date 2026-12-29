# TIC 401317722 · Two TESS eclipses and a 40.38-day timing hypothesis

**Dimming signal under review** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

An eclipse in Sector 101 resembles the one reported in Sector 10, 2,544.15 days earlier. A spacing of 40.3833 days predicts dimming in archival ASAS-SN measurements on both odd and even cycles.

The Sector 10 signal was published by [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![Two TESS events. ASAS-SN favors 40.38 days, with an 80.77-day binary still viable.](figures/light-curve.png)

[Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png)

## Question for review

What would best distinguish a single eclipse every 40.38 days from alternating eclipses in an 80.77-day binary? Independent reductions of the odd and even ground measurements would be useful.

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 12:47:18.98 -35:46:53.2 |
| T magnitude / approximate V | 13.80 / 14.66 |
| Gaia DR3 source | `6155656190734059648` |
| Selected TESS windows | 2 across 2 sectors |
| Reference epoch T₀ (BTJD) | 1579.405507 ± 0.005052 |
| Spacing P (days) | 40.383265 ± 0.000107 |
| Approximate full duration | 8.29 hours |
| Fractional loss | 2.14–2.51% · source-profile fits at the target position |
| Interpretation | Trial spacing · 42 viable single-phase spacings |

T₀ + E × P gives the predicted midpoint for integer cycle E. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. A stellar eclipse or blended source remains possible.

## Follow-up

The more discriminating test runs from **9 February 2027 at 22:36 to 10 February at 06:53 UTC**, centered near 02:45 UTC. Southern Africa and South America could provide complementary coverage. Only the 40.38-day spacing among the tested single-phase alternatives predicts the nominal midpoint. An 80.77-day binary may also eclipse. Several alternatives predict the 31 December 2026 window.

[Conditional forecast table](results/tables/predictions.csv) · [Neighbor measurements to plan](results/tables/neighbors.csv) · [Full interpretation](report/results.md)

## Reproduce the checks

With Python 3.12 and NumPy installed, run `python -B scripts/verify.py` from this directory. It checks the released files, matches each plotted exposure back to the detector and repeats the aperture and timing calculations. The [reproduction guide](report/reproducibility.md) covers additional tests and the limits of what the data support.

| Directory | Contents |
|---|---|
| [data](data/) | Selected time series, calibrated TESS pixel excerpts and a data dictionary |
| [figures](figures/) | Light curves and field diagnostics |
| [report](report/) | Scientific interpretation, methods, sources and reproduction instructions |
| [research_notes](research_notes/) | Decisions, failed checks and attribution |
| [results](results/) | Measurement tables and archive provenance |
| [scripts](scripts/) | Offline tests and an optional MAST comparison |
