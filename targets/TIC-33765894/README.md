# TIC 33765894 · A 19.69656-day signal in 36 TESS sectors

**Dimming signal under review** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

The Sector 13 event belongs to a sequence of 49 well-covered TESS dips, including earlier measurements in 2018. A joint fit gives a 1.25% loss lasting 3.87 hours. A planet and a brown dwarf can produce similar profiles.

The Sector 13 signal was published by [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![49 well-covered events. The companion’s mass remains unknown.](figures/light-curve.png)

[Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png) · [Velocity examples](results/tables/example_velocities.csv)

## Question for review

Does an odd–even depth difference survive a different extraction and a sector-matched comparison? The most useful independent constraint on the companion would be a velocity measurement at more than one phase.

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 04:08:27.74 -71:54:55.4 |
| T magnitude / approximate V | 13.98 / 14.88 |
| Gaia DR3 source | `4653841298532999552` |
| Selected TESS windows | 49 across 36 sectors |
| Reference epoch T₀ (BTJD) | 1662.936285 |
| Spacing P (days) | 19.69656186 |
| Approximate full duration | 3.87 hours |
| Fractional loss | 1.25% · joint aperture fit to 49 events |
| Interpretation | Repeated spacing · sector-based scale about 1.1 seconds |

T₀ + E × P gives the predicted midpoint for integer cycle E. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. The radius by itself cannot establish a planetary mass.

## Follow-up

An eclipse is predicted from **14 January 2027 at 20:59 to 15 January at 00:52 UTC**, centered near 22:55 UTC. Southern Africa is well placed for a source check. Same-instrument spectra at contrasting phases would provide a more direct mass test.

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
