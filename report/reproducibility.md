# Reproduce the five-field comparison

From the top level of the repository, use Python 3.12. The default verifier needs NumPy. Installing the [full environment](../requirements.txt) also supports spatial diagnostics, rendering and optional comparisons with TESSCut files.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -B scripts/verify.py --full
python -B scripts/overview.py
```

The numerical checks and plot run offline once dependencies are present. The full verifier checks file digests, the underlying exposure links and the plotted table, plus the target-level aperture, local timing, position and applicable ASAS-SN comparisons. The plotting script writes `build/five-signals.png` and `build/overview_bins.csv`. Printed digits and font rendering may vary by platform.

For a single field, change into the relevant folder under [targets](../targets/) and follow its own reproduction guide. The optional archive comparison uses the original MAST URLs. It downloads only if explicitly requested. Keep separate download caches for each TIC.

Each target is a snapshot of a separate repository. Its integrity manifest covers the files of that target. The collection manifest also covers the shared files and the target manifests. SHA-256 checks are for accidental changes. They are not a signature.

This release supports direct measurements on the selected images. It does not replay target selection across 411 stars, regenerate the survey calibration from all original frames or repeat every supporting analysis. The per-target methods identify which products are supplied as measurements and which calculations can be rerun.
