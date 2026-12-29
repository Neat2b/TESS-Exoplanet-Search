# Sample and comparison

[Overview](../README.md) · [Numerical results](results.md) · [Reproduction](reproducibility.md)

## Selection

The parent study examined the 411 single-event entries in [Roth et al. (2026), Table 2](https://content.cld.iop.org/journals/0067-0049/284/1/19/revision3/apjsae5b6ct2_mrt.txt). These five are a retrospective selection for recurrence, potential interest and a concrete test that might distinguish alternative explanations. They are not a statistically complete planet sample. The release does not rank them by odds of being planets.

## Figure construction

The comparison pools observations only within the displayed windows. Cycle zero is the original catalog event in each field. The plotting script checks the sector against Table 2. Other windows include earlier as well as later events. Every exposure is assigned to a bin by hours from its reference time. The two longer plots use 60-minute bins and the other three use 30-minute bins. Compute the mean within each event, then average across contributing events with equal weight. [The table](../results/tables/overview_bins.csv) records bin center, mean change in parts per thousand, number of contributing events, group and TIC. Negative flux change means dimming. Divide ppt by ten for percent.

The two sparsest targets use fitted source profiles. TIC 33765894 uses a dedicated aperture reduction. TIC 161173780 and TIC 38683089 use central contrasts from a field model. The nominal depths come from those different estimators. They need not equal the minimum of a plotted bin. The folds are conditional on selected centers. No detection significance follows from stacking these windows.

## Diagnostics

Each directory includes a fixed aperture measurement, a local trapezoid timing check and fits of the missing-light position with and without image-motion and focus terms. A star winning a spatial fit can still be an unresolved pair. The two sparse targets also include an ASAS-SN study of candidate spacings.

A new reduction of the same TESS exposures tests choices such as the baseline and aperture. Only a separate instrument, survey or epoch adds observational information. Independent photometry can localize the dimming. Companion classification can require spectroscopy, high angular resolution imaging or additional constraints.
