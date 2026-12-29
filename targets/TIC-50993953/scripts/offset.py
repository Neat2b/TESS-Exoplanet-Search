"""Compare three detrended light curves with the positions measured in the difference images."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

ROOT = Path(__file__).resolve().parents[1]
ink, slate, blue, gold = "#132e46", "#425e74", "#006d79", "#b14416"
grid = "#dae4e9"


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
            "axes.edgecolor": grid,
            "xtick.major.size": 0,
            "ytick.major.size": 0,
            "figure.facecolor": "white",
        }
    )
    df = pd.read_csv(ROOT / "data/photometry.csv")
    positions = pd.read_csv(ROOT / "results/tables/positions.csv")
    refits = pd.read_csv(ROOT / "results/tables/position_refits.csv")
    events = pd.read_csv(ROOT / "results/tables/events.csv")
    fig = plt.figure(figsize=(12, 9.3))
    fig.text(0.047, 0.932, "TIC 50993953", weight="bold", fontsize=24)
    fig.text(0.953, 0.939, "T = 13.07    /    V ≈ 13.6", fontsize=14, ha="right", color=slate)
    fig.text(
        0.048,
        0.882,
        "Three similar dips in TESS, with a 5″ offset in Sector 87",
        color=blue,
        weight="bold",
        size=17,
    )
    fig.add_artist(
        Line2D([0.047, 0.953], [0.851, 0.851], transform=fig.transFigure, lw=1, color=grid)
    )
    for i, e in enumerate(events.itertuples()):
        data = df[df.sector == e.sector]
        (p,) = positions.loc[positions.event == f"132_{e.sector:03}_{e.trial_cycle}"].itertuples()
        x = 0.083 + i * 0.305
        fig.text(
            x + 0.128,
            0.801,
            f"Sector {e.sector}   ·   {str(e.date_TDB)[:4]}",
            ha="center",
            weight="bold",
            size=15,
        )
        ax = fig.add_axes([x, 0.605, 0.255, 0.168])
        ax.set(xlim=(-6, 6), ylim=(-3.2, 1.2), xticks=[-6, -3, 0, 3, 6], yticks=[-3, -2, -1, 0, 1])
        ax.grid(axis="y", color=grid)
        ax.axhline(0, color="#91a7b3", lw=1)
        ax.tick_params(pad=6, labelsize=11.8)
        if i == 0:
            ax.set_ylabel("Flux change (%)", color=ink, labelpad=8)
        q = data[data.hours_from_alignment.abs() < 6]
        if e.nominal_cadence_s < 1800:
            ax.scatter(
                q.hours_from_alignment,
                q.change_ppt / 10,
                alpha=0.28,
                s=11,
                color=slate,
                linewidths=0,
            )
        b = q.groupby(np.floor(q.hours_from_alignment * 2))[
            ["hours_from_alignment", "change_ppt"]
        ].mean()
        ax.scatter(
            b.hours_from_alignment,
            b.change_ppt / 10,
            s=40,
            lw=0.5,
            edgecolor="white",
            color=blue,
            zorder=4,
        )
        ax = fig.add_axes([x, 0.215, 0.255, 0.238])
        ax.set(
            xlim=(11, -11),
            ylim=(-11, 11),
            xticks=[10, 5, 0, -5, -10],
            yticks=[-10, -5, 0, 5, 10],
            aspect="equal",
        )
        ax.tick_params(pad=5, labelsize=11)
        ax.grid(color=grid, lw=0.75)
        if i == 0:
            ax.set_ylabel("North (arcsec)", labelpad=7, color=ink)
        q95 = refits.loc[
            (refits.event == p.event) & (refits.model == "motion_focus"), "radial_95_arcsec"
        ].item()
        ax.add_patch(
            Circle(
                (p.east_arcsec, p.north_arcsec),
                q95,
                fill=False,
                ec=gold,
                ls="--",
                lw=1.25,
                zorder=2,
            )
        )
        ax.add_patch(
            Circle(
                (p.east_arcsec, p.north_arcsec),
                p.radial_scatter_arcsec,
                ec=gold,
                fc="#fae0c9",
                alpha=0.88,
                lw=1.1,
                zorder=2,
            )
        )
        ax.scatter(
            0, 0, marker="o", s=115, facecolors="none", edgecolors=blue, linewidths=2, zorder=3
        )
        ax.scatter(
            p.neighbor_east_arcsec,
            p.neighbor_north_arcsec,
            marker="D",
            s=91,
            facecolors="none",
            edgecolors="#61448b",
            linewidths=1.9,
            zorder=3,
        )
        ax.scatter(
            p.east_arcsec, p.north_arcsec, marker="+", s=125, linewidths=2.2, color=ink, zorder=4
        )
        dist = np.hypot(p.east_arcsec, p.north_arcsec)
        fig.text(
            x + 0.127,
            0.478,
            f"Offset {dist:.1f}″   /   scatter {p.radial_scatter_arcsec:.1f}″",
            ha="center",
            color=ink,
            weight="bold",
            size=12.1,
        )
    fig.text(0.515, 0.534, "Hours from each fitted center", ha="center", weight="bold", size=12.5)
    fig.text(
        0.515,
        0.151,
        "East (arcsec)   ·   north up, east left",
        ha="center",
        weight="bold",
        size=12.2,
    )
    leg = [
        Line2D([], [], marker="o", mec=blue, mew=2, mfc="none", ms=9, ls="", label="TIC 50993953"),
        Line2D(
            [],
            [],
            marker="D",
            mec="#61448b",
            mew=1.8,
            mfc="none",
            ms=8,
            ls="",
            label="TIC 754512446",
        ),
        Line2D([], [], marker="+", mew=2, color=ink, ms=11, ls="", label="Fitted position"),
        Line2D([], [], marker="o", mec=gold, mfc="#fae0c9", ms=11, ls="", label="68% scale"),
        Line2D([], [], ls="--", color=gold, lw=1.25, label="95% scale"),
    ]
    fig.legend(
        handles=leg,
        ncol=5,
        loc="center",
        bbox_to_anchor=(0.51, 0.111),
        frameon=False,
        fontsize=12.2,
        handletextpad=0.3,
        columnspacing=1.1,
    )
    fig.text(
        0.048,
        0.064,
        "Top panels show 30 min means. Faint points are shorter exposures. Some points lie outside the axes.",
        color=slate,
        size=11.6,
    )
    fig.text(
        0.048,
        0.035,
        "Circles show radial scatter from control windows. They omit systematic errors. One TESS pixel spans about 21″.",
        size=11.6,
        color=slate,
    )
    fig.savefig(out / "depth-and-position.png", dpi=180, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    main()
