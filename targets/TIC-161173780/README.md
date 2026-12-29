# TIC 161173780 · Six full eclipses at 26.2471 days

**Dimming signal under review** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

Five complete eclipses in later TESS sectors match the Sector 1 signal. The six profiles show repeat dimming at a well-defined spacing, but a stellar companion is a strong alternative.

The Sector 1 signal was published by [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![Six full events. A low-mass star fits nearly as well as a dark companion.](figures/light-curve.png)

[Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png)

## Question for review

Can a phase-matched comparison across sectors recover the proposed secondary eclipse after accounting for the number of phases searched?

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 22:39:36.82 -48:20:31.9 |
| T magnitude / approximate V | 15.13 / 16.10 |
| Gaia DR3 source | `6517444375819159936` |
| Selected TESS windows | 6 across 6 sectors |
| Reference epoch T₀ (BTJD) | 1326.801818 |
| Spacing P (days) | 26.247099 ± 0.000080 |
| Approximate full duration | 4.73 hours |
| Fractional loss | ≈4.8% · median central loss in the six selected events |
| Interpretation | Repeated spacing · two partial events excluded |

T₀ + E × P gives the predicted midpoint for integer cycle E. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. A stellar eclipse or blended source remains possible.

## Follow-up

The stellar example predicts a velocity semi-amplitude near 8.4 km/s. A set of spectra at opposite phases would be informative. The star is faint. For spatially resolved photometry in Western Australia, a useful test is **11 September 2027**, with predicted contacts at 13:55 and 18:39 UTC and a midpoint near 16:17.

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
