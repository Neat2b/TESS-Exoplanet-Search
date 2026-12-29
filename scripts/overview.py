"""Compare the published-window reductions to the other selected TESS event windows."""

import json
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
ink, slate, blue, gold = "#132e46", "#425e74", "#006d79", "#b14416"
line = "#d4e2e8"

CONFIG = [
    (
        "50993953",
        6,
        0.5,
        (-2.95, 1.08),
        [0, -1, -2],
        "38.0455 d  ·  trial",
        "Source position varies",
    ),
    (
        "401317722",
        12,
        1,
        (-3.1, 1.05),
        [0, -1, -2],
        "40.3833 d  ·  trial",
        "80.77 d binary possible",
    ),
    ("33765894", 6, 0.5, (-1.91, 0.94), [0, -1], "19.6966 d", "Mass unknown"),
    ("161173780", 6, 0.5, (-7.55, 3.05), [0, -3, -6], "26.2471 d", "A small star also fits"),
    ("38683089", 12, 1, (-4.35, 2.05), [0, -2, -4], "22.6795 d", "Unusually long eclipse"),
]


def stack(df, width, span):
    """Average within event first so early, slower cadence data retain equal weight."""
    data = df.loc[df.hours_from_alignment.abs() < span].copy()
    data["bin"] = np.floor(data.hours_from_alignment / width) * width + width / 2
    per_event = data.groupby(["trial_cycle", "bin"], as_index=False)["change_ppt"].mean()
    output = []
    for part, flag in [("original", True), ("other", False)]:
        rows = per_event.loc[(per_event.trial_cycle == 0) == flag]
        bins = rows.groupby("bin")["change_ppt"].agg(["mean", "count"]).reset_index()
        bins.columns = ["hour", "change_ppt", "events"]
        bins["group"] = part
        output.append(bins)
    return pd.concat(output, ignore_index=True)


def main():
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 12,
            "text.color": ink,
            "xtick.color": slate,
            "ytick.color": slate,
            "axes.edgecolor": line,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "xtick.major.size": 0,
            "ytick.major.size": 0,
            "figure.facecolor": "white",
        }
    )
    fig = plt.figure(figsize=(12, 11.6))
    fig.text(0.048, 0.944, "Five repeating signals in TESS photometry", weight="bold", size=23)
    fig.text(
        0.049,
        0.906,
        "T16 Planet Hunt  ·  Reanalysis of single events in Roth et al. (2026), Table 2",
        color=slate,
        size=15,
    )
    items = [
        Line2D(
            [],
            [],
            linestyle="none",
            marker="D",
            ms=7.3,
            color=gold,
            label="Original event remeasured",
        ),
        Line2D(
            [], [], marker="o", ms=6.7, lw=1.5, color=blue, label="Mean of other selected events"
        ),
    ]
    fig.legend(
        handles=items,
        loc="center left",
        bbox_to_anchor=(0.033, 0.863),
        ncol=2,
        frameon=False,
        handletextpad=0.6,
        fontsize=13.5,
    )
    combined = []
    for i, (tic, span, width, limits, ticks, spacing, caution) in enumerate(CONFIG):
        folder = ROOT / "targets" / ("TIC-" + tic)
        df = pd.read_csv(folder / "data/photometry.csv")
        meta = json.loads((folder / "results/provenance/analysis_manifest.json").read_text())
        es = int(meta["published_table2"]["sector"])
        if set(df.loc[df.trial_cycle == 0, "sector"]) != {es}:
            raise ValueError("Check reference sector")
        summary = stack(df, width, span)
        summary["tic"] = tic
        combined.append(summary)
        y = 0.827 - i * 0.137
        fig.add_artist(Line2D([0.048, 0.953], [y, y], color=line, lw=1, transform=fig.transFigure))
        fig.text(0.048, y - 0.033, "TIC " + tic, weight="bold", size=15.5)
        n = df.trial_cycle.nunique() - 1
        fig.text(
            0.048,
            y - 0.061,
            f"S{es} + {n} other event" + ("s" if n > 1 else ""),
            color=slate,
            size=12.3,
        )
        fig.text(0.048, y - 0.087, spacing, weight="bold", size=13.3, color=blue)
        fig.text(0.048, y - 0.112, caution, color=slate, size=12)
        ax = fig.add_axes([0.35, y - 0.099, 0.598, 0.087])
        ax.set(ylim=limits, xlim=(-span, span), yticks=ticks, xticks=np.linspace(-span, span, 5))
        ax.tick_params(pad=5, labelsize=11)
        ax.set_ylabel("Flux (%)", color=slate, fontsize=11.5)
        ax.grid(axis="y", color=line, lw=0.9)
        ax.axhline(0, color="#8ca3b2", lw=0.9)
        x = summary[summary.group == "other"]
        ax.plot(
            x.hour,
            x.change_ppt / 10,
            "o-",
            ms=6.5,
            mec="white",
            mew=0.55,
            color=blue,
            lw=1.65,
            zorder=2,
        )
        x = summary[summary.group == "original"]
        ax.scatter(
            x.hour,
            x.change_ppt / 10,
            s=32,
            marker="D",
            linewidths=0.55,
            edgecolor="white",
            color=gold,
            zorder=3,
        )
    fig.text(
        0.653, 0.135, "Hours from each reference midpoint", ha="center", size=12.6, weight="bold"
    )
    fig.add_artist(
        Line2D([0.048, 0.953], [0.116, 0.116], color=line, lw=1, transform=fig.transFigure)
    )
    fig.text(
        0.048,
        0.087,
        "Relative flux change. Equal weight per event in each 30 min bin (60 min for the two longer windows).",
        size=11.6,
        color=slate,
    )
    fig.text(
        0.048,
        0.060,
        "Axes and extractions vary by target. Selected events include earlier observations. Trial spacings have aliases.",
        size=11.6,
        color=slate,
    )
    fig.text(
        0.048,
        0.029,
        "NASA TESS / MAST     ·     AI-assisted analysis     ·     Unrefereed     ·     Companion types unresolved",
        size=11.8,
        weight="bold",
    )
    fig.savefig(out / "five-signals.png", dpi=178, metadata={"Software": "Matplotlib"})
    pd.concat(combined, ignore_index=True).to_csv(out / "overview_bins.csv", index=False)
    plt.close(fig)


if __name__ == "__main__":
    main()
