# Five repeating signals in the T16 single-event sample

Independent analysis of archival TESS photometry · 29 December 2026 · AI-assisted · Unrefereed

[Target table](results/tables/targets.csv) · [Methods](report/methods.md) · [Reproduction](report/reproducibility.md) · [Attribution](research_notes/independent_contributions.md)

[Roth et al. (2026)](https://doi.org/10.3847/1538-4365/ae5b6c) published 411 single-transit candidates in the T16 Planet Hunt. I went back to the TESS images to look for additional events. These five fields have recurring dips that merit a closer look. Their host stars and companion types remain open to review.

![Comparison of each remeasured published event against the other selected TESS windows](figures/five-signals.png)

Orange diamonds show our extraction of the event listed by Roth et al. Teal points average the other selected windows, some of which predate the catalog event. [Plotted values](results/tables/overview_bins.csv) use equal event weights within each bin. Plot scales differ. These are excerpts chosen after a search.

## The five fields

| TIC and report | Original sector | Windows / sectors | Loss | Spacing (d) | Main uncertainty |
|---|---:|---:|---:|---:|---|
| [50993953](targets/TIC-50993953/README.md) | 7 | 3 / 3 | 1.91–1.99% | 38.04551 (trial) | 5″ offset in Sector 87 |
| [401317722](targets/TIC-401317722/README.md) | 10 | 2 / 2 | 2.14–2.51% | 40.38326 (trial) | An 80.77-day binary fits |
| [33765894](targets/TIC-33765894/README.md) | 13 | 49 / 36 | 1.25% | 19.69656 | Mass is unknown |
| [161173780](targets/TIC-161173780/README.md) | 1 | 6 / 6 | ≈4.8% | 26.24710 | A small star also fits |
| [38683089](targets/TIC-38683089/README.md) | 2 | 49 / 41 | ≈2.3% | 22.67950 | Long duration and dilution |

The number of windows includes the original one. The sample contains 109 selected windows across the five targets. Percentages are extraction-dependent. The two trial spacings have multiple alternatives. No planetary probability or mass has been established.

## A question about TIC 50993953

In Sectors 7, 33 and 87 the fitted losses range from 1.91% to 1.99%. The last difference image places the missing light about 5″ from the target, toward a star roughly seven T magnitudes fainter. That star supplies too little light under the catalog assumptions. The measured offset is also within the 5.41″ radial scale containing 95% of the translated control estimates.

Could a sector-dependent error in image registration or the pixel response explain this shift? An independent reduction of these three cutouts would be particularly helpful.

[Three light curves and position fits](targets/TIC-50993953/figures/depth-and-position.png) · [Difference images](targets/TIC-50993953/figures/positions.png) · [Position measurements](targets/TIC-50993953/results/tables/position_refits.csv) · [Original cutout requests](targets/TIC-50993953/results/provenance/tess_file_inventory.csv)

## Other tests worth repeating

- **[TIC 401317722](targets/TIC-401317722/report/results.md)** has only two TESS eclipses. ASAS-SN measurements across 19 otherwise unshared cycles support the 40.38-day timing. Could two similar eclipses per 80.77-day binary orbit explain them?
- **[TIC 33765894](targets/TIC-33765894/report/results.md)** has the most informative planet-sized profile here. The size also fits a brown dwarf. A repeat of the odd–even comparison using sectors with both parities would be valuable.
- **[TIC 161173780](targets/TIC-161173780/report/results.md)** has six full TESS events. A low-mass star fits nearly as well as a dark companion.
- **[TIC 38683089](targets/TIC-38683089/report/results.md)** has an unusually long eclipse. A separate reduction retained 49 of the original 51 windows. The two problem windows are included for inspection.

## Reuse the data

Each directory in [targets](targets/) is self-contained. It includes the plotted readings, calibrated TESS pixel excerpts, an event table, field chart, methods, rejected or ambiguous results, source links and scripts. There are no submodules.

With Python 3.12 and NumPy, `python -B scripts/verify.py` checks the released files and repeats the basic numeric tests. The [full instructions](report/reproducibility.md) cover the remaining calculations. Independent checks, earlier ephemerides and examples where the interpretation fails are welcome.
