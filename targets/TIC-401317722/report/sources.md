# Sources and prior work

[Overview](../README.md) · [Results](results.md) · [Archive inventory](../results/provenance/tess_file_inventory.csv)

## Starting observation

J. T. Roth et al. (2026), [The T16 Planet Hunt](<https://doi.org/10.3847/1538-4365/ae5b6c>), *The Astrophysical Journal Supplement Series*, 284, 19. The published [single-transit catalog, Table 2](https://content.cld.iop.org/journals/0067-0049/284/1/19/revision3/apjsae5b6ct2_mrt.txt) supplies the target selection. Row numbers refer to one-based data order in the machine-readable file.

| Row | TIC | Sector | Camera / CCD | Published BTJD | Width (days) | Depth (mag) |
|---:|---:|---:|---:|---:|---:|---:|
| 284 | 401317722 | 10 | 1 / 2 | 1579.40318 | 0.3181 | 0.0069 |

The table labels the box-search quantities as approximate. A drop of 0.0069 mag corresponds to 0.633% of the total measured flux on that scale. Aperture dilution, sky removal, profile modeling and the assumed shape all affect a comparison with the depths here.

The published Gaia number is `6155656190733260288`. This reanalysis uses Gaia DR3 `6155656190734059648`. Keep these values as text. The [ExoFOP field](https://exofop.ipac.caltech.edu/tess/target.php?id=401317722) provides an additional route to check changing catalog information.

A Gaia identifier changes between releases. The printed Gaia ID `6155656190733260288` corresponds to the DR2 and DR4 identifiers in this comparison. The working DR3 identifier is `6155656190734059648`. [Fabian Juenemann’s Gaia dip catalog, v2.1.0](https://doi.org/10.5281/zenodo.25637048) also flags this target. The three Gaia samples represent one episode. The earlier Gaia dip deserves separate credit.

## Observations and calibration

- NASA's Transiting Exoplanet Survey Satellite (TESS) provided the full-frame images. The NASA Explorer Program funds the mission. Calibrated image cutouts were obtained from the Mikulski Archive for Space Telescopes at STScI using [TESSCut](https://mast.stsci.edu/tesscut/). See [TESS data at MAST](https://archive.stsci.edu/missions-and-data/tess). Each source query, file name and checksum is in the inventory.
- [ESA Gaia](https://www.cosmos.esa.int/web/gaia) data were processed by the Gaia Data Processing and Analysis Consortium (DPAC). See the [Gaia archive](https://gea.esac.esa.int/archive/) for source records. Release identifiers can change.
- [TESS Input Catalog v8.2, Paegert et al.](https://cdsarc.cds.unistra.fr/viz-bin/cat/IV/39) underlies the neighbor planning list. The [TFOP SG1 guidance](https://astrodennis.com/TFOP_SG1_Guidelines_Latest.pdf#page=11) informed the nearby-eclipsing-binary check. These are independent review materials.
- [ASAS-SN Sky Patrol](https://www.astronomy.ohio-state.edu/asassn/public/) and [its light curve methods](https://www.astronomy.ohio-state.edu/asassn/public/examples.shtml). Credit Shappee et al. (2014), Kochanek et al. (2017) and the ASAS-SN collaboration. The release includes derived losses and comparison-star summaries, with the survey's image identifiers.
- [ATLAS](https://fallingstar.com/home.php) archival photometry is discussed as context. Original ATLAS products and their reduction are outside this release.
- [TESS detector models](https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/) and [PRF file inventory](../results/provenance/prf_inventory.csv). The four grid models per sector are interpolated at the indicated detector coordinates. The individual model URLs and digests allow an independent calibration.

## Scope of attribution

The working intervals and diagnostic measurements are an AI-assisted reanalysis of public observations. Catalog checks reflect a snapshot through 29 December 2026 and cannot establish priority. The file names use TIC numbers as field labels. They do not designate an official TOI or CTOI. Please retain the survey credits and check each provider's current citation guidance before reuse.
