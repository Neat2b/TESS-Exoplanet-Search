# TIC 401317722 · ASAS-SN timing test

[Results](results.md) · [Comparison code](../scripts/ground.py) · [Survey credits](sources.md)

The TESS timing screen retained 42 trial spacings with one recurring eclipse phase. Each has an epoch, duration and fixed cycle count. The archive was already examined before the comparison below. The resulting rankings are exploratory.

## Inputs

- [orbits.csv](../data/orbits.csv) gives the T16 row, TIC and Gaia DR3 identifiers, trial interval count `n` between the first and last TESS centers, epoch in BTJD, period and duration in days, and a preferred flag.
- [asas_sn.csv.gz](../data/asas_sn.csv.gz) contains the ASAS-SN image ID, barycentric time (BTJD), camera, band, quality, exposures per night (`m`), number of reference stars, aperture loss, reference median, subtraction loss, uncertainties, a fixed exclusion mask and season. The loss and error columns are in ppt. These are calibrated derivatives. Both reductions use the same survey data.

## Comparison

Use at least seven comparison stars. For the differential series subtract the median loss among reference stars. Separately evaluate the subtraction series. Use every eligible exposure, require zero quality flags, or use the `apart` mask to drop the same dates for each orbit in a field. The last cut excludes cycles of the preferred hypothesis overlapping other surveys evaluated in the project.

A symmetric trapezoid has unit depth and a 15% ingress and egress. Weight is inverse variance with a floor at 35% of median uncertainty and a factor 2/(1 + m). Fit either one common depth or two depths for alternating cycle numbers. Each fitted group requires two or more cycles and a sum of squared template heights of at least one. A separate arbitrary-phase binary search would require additional models.

Fit without each season, camera or cycle in turn. Predict no loss for negative or inadequately constrained training amplitudes. The score called `gain` is the decrease in weighted squared error against a flat prediction on the omitted measurements. Larger values favor the model. Depth columns report signed estimates on the whole subset. Rank is among eligible trials with the same photometry method, cut, grouping and number of depths.

[ground_scores.csv](../results/tables/ground_scores.csv) contains every comparison. In [ground_cycles.csv](../results/tables/ground_cycles.csv), `num` and `den` give the per-cycle numerator and denominator of the differential, `apart`, preferred, shared-depth fit. Divide their sums to recover the pooled depth. Individual cycles can be noisy or sampled at one edge. No rank or combined statistic is interpreted as a probability of planetary origin.
