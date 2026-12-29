"""Verify the five-target collection offline, optionally repeating all spatial and ground tests."""

import argparse
import csv
import subprocess
import sys
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Recompute spatial and ASAS-SN results")
    args = parser.parse_args()
    for entry in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = entry.split("  ", 1)
        path = ROOT / name
        if (
            not path.resolve().is_relative_to(ROOT)
            or sha256(path.read_bytes()).hexdigest() != digest
        ):
            raise ValueError(f"Unexpected digest for {name}")
    with (ROOT / "results/tables/targets.csv").open(encoding="utf-8") as stream:
        targets = list(csv.DictReader(stream))
    if len(targets) != 5 or len({r["tic"] for r in targets}) != 5:
        raise ValueError("Unexpected target list")
    for row in targets:
        target = ROOT / "targets" / ("TIC-" + row["tic"])
        cmd = [sys.executable, "-B", str(target / "scripts/verify.py")]
        if args.full:
            cmd.append("--full")
        subprocess.run(cmd, check=True, cwd=target)
    if args.full:
        import overview
        import pandas as pd

        summary = []
        for tic, span, width, *other in overview.CONFIG:
            df = pd.read_csv(ROOT / "targets" / ("TIC-" + tic) / "data/photometry.csv")
            bins = overview.stack(df, width, span)
            bins["tic"] = tic
            summary.append(bins)
        expected = pd.read_csv(ROOT / "results/tables/overview_bins.csv", dtype={"tic": "str"})
        pd.testing.assert_frame_equal(
            pd.concat(summary, ignore_index=True), expected, check_dtype=False, rtol=1e-8, atol=1e-8
        )
        print("Five-target plot data checked")
    print("Collection verified")


if __name__ == "__main__":
    main()
