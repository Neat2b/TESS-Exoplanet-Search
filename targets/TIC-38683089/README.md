# TIC 38683089 · A long eclipse at 22.6795 days

**Dimming signal under review** · Independent, AI-assisted analysis · 29 December 2026 · Unrefereed

[Results](report/results.md) · [Methods](report/methods.md) · [Reproduce](report/reproducibility.md) · [Data guide](data/README.md) · [Sources](report/sources.md)

## Overview

A repeating loss lasting nearly 9½ hours is visible in TESS. A separate extraction retained 49 of 51 windows, including the Sector 2 event. The companion could be stellar.

The Sector 2 signal was published by [Roth et al. (2026), Table 2](https://doi.org/10.3847/1538-4365/ae5b6c). The parent search examined 411 entries. [This note](research_notes/independent_contributions.md) distinguishes the catalog event from the additional work.

![49 retained windows out of 51. The duration is difficult to explain on a circular orbit.](figures/light-curve.png)

[Measurements](data/photometry.csv) · [Event table](results/tables/events.csv) · [Field chart](figures/field.png)

## Question for review

How sensitive is the unusually long duration to the adopted stellar density, neighboring light and the treatment of the local sky?

## Working ephemeris

| Quantity | Estimate |
|---|---|
| Position (J2000) | 04:23:39.42 -61:42:25.6 |
| T magnitude / approximate V | 14.87 / 15.55 |
| Gaia DR3 source | `4678131881212276864` |
| Selected TESS windows | 49 across 41 sectors |
| Reference epoch T₀ (BTJD) | 1365.325021 |
| Spacing P (days) | 22.6794993 |
| Approximate full duration | 9.45 hours |
| Fractional loss | ≈2.3% · median central loss in 49 retained windows |
| Interpretation | Repeated spacing · 51 timing windows, 49 displayed |

T₀ + E × P gives the predicted midpoint for integer cycle E. BTJD is BJD on the TDB time scale minus 2,457,000 days. Timing errors are conditional on the assumed cycle count and model. A stellar eclipse or blended source remains possible.

## Follow-up

A nominal full crossing on **21 January 2027** spans 08:36–18:07 UTC, centered around 13:21. South Pacific and Australian sites could observe different parts of the event. Coordinated observations would help with the long duration and baseline.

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
