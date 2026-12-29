# Data guide · TIC 33765894

[Overview](../README.md) · [Methods](../report/methods.md) · [Archive products](../results/provenance/tess_file_inventory.csv)

## Photometry

[photometry.csv](photometry.csv) contains 9,566 selected exposures in 49 windows. `BTJD_TDB` is barycentric Julian date on TDB minus 2,457,000 days. `alignment_BTJD` is the adopted center. `hours_from_alignment` measures the difference in hours. `trial_cycle` depends on the assumed spacing. `norm_flux = 1 + change_ppt / 1000`. A dimming has negative change. Estimated loss in the results tables is positive for dimming. One ppt is 0.1%. Preserve all long identifiers as strings.

[windows.csv](windows.csv) lists 49 extraction windows, their roles and nominal center coordinates in zero-based cutout pixels. The [pixel excerpts](pixels/) have 11,299 native exposures in 36 sectors, including flags and original backgrounds. `sNNNN.npz` contains `index` (zero-based row in the FITS table), `time` (native TIME in BTJD), `quality`, `flux` and `flux_err`. Both cubes are indexed as exposure, row, column. Units are electrons/s. Overlapping windows share exposures. No pickle deserialization is needed.

### Inputs for the position fits

- [field_sources.csv](field_sources.csv) gives event-specific DR3 IDs, Gaia G, propagated detector positions and catalog distances in arcseconds.
- [calibration/](calibration/) holds one NPZ per usable spatial window. `row` is the native FITS index, `t_btjd` the corrected times, `xx` and `yy` the retained pixel columns and rows. `noise` is a first-difference noise estimate per pixel. `control` contains off-event detector contrasts in electrons/s, one row per `control_btjd`, stored at single precision.
- `scene` contains star positions x, y and adopted flux in electrons/s. `target_xy` includes the registration adjustment. `plate` converts detector offsets to sky offsets in arcseconds. `prf` is a 117 × 117 interpolated pixel-response grid at nine samples per pixel. See the [model file inventory](../results/provenance/prf_inventory.csv).

## Results tables

| File | Interpretation |
|---|---|
| [aperture_check.csv](../results/tables/aperture_check.csv) | Native-cadence, local-sky check. Sample counts, coverage status and fixed-window losses in ppt with baseline fluxes in electrons/s. Empty values indicate failed coverage or nonpositive baseline. |
| [cadence_index.csv](../results/tables/cadence_index.csv) | Link from plotted BTJD to zero-based TESSCut FITS row and NPZ row. offset_s equals target-corrected time minus the archive time in seconds. |
| [events.csv](../results/tables/events.csv) | Per-window times, selected cadence count, nominal cadence in seconds, signed depth and local scatter scale in ppt. The measurement column identifies the estimator. |
| [example_velocities.csv](../results/tables/example_velocities.csv) | Predicted relative radial velocities of two contrasting model companions in km/s. No spectroscopic observations are included here. |
| [joint_fit.json](../results/tables/joint_fit.json) | Joint timing and profile fit with period errors in seconds, durations in hours, depth in ppt, limb darkening and impact parameter. |
| [local_centers.csv](../results/tables/local_centers.csv) | Local time fits by sector and cycle, including non-detections. Times in BTJD, timing offsets in minutes, depths in ppt. Use flags identify selected events. |
| [local_timing.csv](../results/tables/local_timing.csv) | Local, fixed-duration trapezoid comparison by ingress fraction. Contains the initial center, shift in minutes, fitted BTJD, loss in ppt and boundary flag. |
| [localization.csv](../results/tables/localization.csv) | Original motion-corrected offsets and radial scales, in arcseconds, for the subset shown on the example localization plate. |
| [loss_maps.npz](../results/tables/loss_maps.npz) | One array per usable simple aperture test. Keys are event names. Values are fitted missing light in electrons/s, in detector order. |
| [neighbors.csv](../results/tables/neighbors.csv) | TIC field list within approximately 150″. J2000 and approximate 2027 positions are in degrees. The RMS and disposition fields are blank or unmeasured planning fields. No neighbor is cleared. |
| [position_refits.csv](../results/tables/position_refits.csv) | New fit for each usable window with a sky plane alone and with motion and focus terms. East and north are positive in arcseconds. The winning DR3 source has the highest signed score. Controls overlap. |
| [predictions.csv](../results/tables/predictions.csv) | Selected conditional forecasts through 2027. Start, center and end are UTC rounded to minutes. The underlying barycentric midpoint preserves more digits for calculation. Cycle labels are model-specific. Reference model is a planning flag. |
| [profile_checks.csv](../results/tables/profile_checks.csv) | Original spatial test conditions. Duration is in days. Counts, sky, linear and motion are losses in ppt under four extractions. Spread columns ending in mad are robust scatter. Profile separation and noise are in pixels. The winner is a Gaia DR3 ID. |
| [timing_summary.csv](../results/tables/timing_summary.csv) | Equal-weight regression of local centers against assumed integer cycles. Residual RMS is omitted for exactly two centers. |
| [two_source.csv](../results/tables/two_source.csv) | Separate fits with each competing Gaia source. Proxy, single-source loss, pair losses and their robust scatter estimates are in electrons/s. Captured is a response fraction. Cosine measures profile similarity. n counts controls. |
| [visibility.csv](../results/tables/visibility.csv) | Example geometric coverage by site, in UTC. High and dark means target altitude ≥30° and Sun altitude ≤−18°. Weather, access, equipment and additional model uncertainty are excluded. |

The [analysis manifest](../results/provenance/analysis_manifest.json) records the published starting event, working parameters, counts and coordinate conventions. The [archive inventory](../results/provenance/tess_file_inventory.csv) supplies public MAST requests and the original ZIP and FITS checksums. Look up each sector within its own target directory.
