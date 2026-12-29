# TIC 50993953 · Three TESS eclipses and a displaced source fit

**Dimming signal under review** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

The 2019 event in Sector 7 recurs in Sectors 33 and 87. The three fitted losses span about 0.08 percentage points. The last difference image places the missing light about 5″ southwest of TIC 50993953.

The Sector 7 signal was published by [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![Three similar dips. The position of the missing light changes between sectors.](figures/depth-and-position.png)

[Individual light curves](figures/light-curve.png) · [Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png) · [Positions](figures/positions.png) · [January tests](figures/windows.png)

## Question for review

Can a sector-dependent error in the TESS pixel response or image registration explain the offset in Sector 87? I would particularly value a position fit using an independent field model.

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 07:16:14.01 -03:05:55.5 |
| T magnitude / approximate V | 13.07 / 13.60 |
| Gaia DR3 source | `3060050570748370688` |
| Selected TESS windows | 3 across 3 sectors |
| Reference epoch T₀ (BTJD) | 1500.209416 ± 0.002854 |
| Spacing P (days) | 38.045509 ± 0.000080 |
| Approximate full duration | 4.32 hours |
| Fractional loss | 1.91–1.99% · source-profile fits at the target position |
| Interpretation | Trial spacing · 34 viable single-phase spacings |

T₀ + E × P gives the predicted midpoint for integer cycle E. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. A stellar eclipse or blended source remains possible.

## Follow-up

A resolved sequence on **24 January 2027** could test the source and many period alternatives. The 38.0455-day hypothesis predicts 02:50–07:09 UTC, centered at 04:59. A 76.091-day binary gives nearly the same midpoint with possible contacts at 02:13 and 07:46. Seek a baseline from about 01:19 to 08:39 across sites in Chile and western North America. The bright Moon complicates the observation. The January 5 forecast tests a different 57-day binary hypothesis.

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
