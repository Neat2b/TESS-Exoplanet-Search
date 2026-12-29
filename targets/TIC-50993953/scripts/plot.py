"""Render a figure from the released TESS measurements. All output goes to build/."""

import json
from pathlib import Path

import matplotlib as mpl
import numpy as np
import pandas as pd

mpl.use("Agg")
import matplotlib.pyplot as plt
from astropy.time import Time
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
info = json.loads((ROOT / "results/provenance/analysis_manifest.json").read_text())
TIC = {info["t16_row"]: info["tic"]}
ink = "#122f46"
blue = "#155aa2"
green = "#007565"
orange = "#aa461c"
slate = "#435f73"
muted = "#718596"
grid = "#dae5ec"
pale = "#eff5f8"
mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 13,
        "text.color": ink,
        "axes.labelcolor": slate,
        "xtick.color": slate,
        "ytick.color": slate,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.spines.bottom": False,
        "axes.spines.left": False,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "axes.unicode_minus": True,
        "lines.solid_capstyle": "round",
        "figure.facecolor": "white",
        "axes.axisbelow": True,
    }
)
labels = {
    132: (
        "Three TESS eclipses",
        "1.9–2.0% fitted loss   ·   4.3 hours   ·   38.04551 days is one possible spacing",
        "The last event shifts in the difference image. An eclipse on another star is still possible.",
    )
}


def fielddata(r):
    return pd.read_csv(ROOT / "results/tables/neighbors.csv").rename(
        columns={"T_mag": "T", "V_mag": "V"}
    )


def write(fig, r, name):
    (ROOT / "build").mkdir(exist_ok=True)
    p = ROOT / "build" / (name + ".png")
    fig.canvas.draw()
    w, h = fig.canvas.get_width_height()
    for t in fig.findobj(mpl.text.Text):
        if not t.get_text().strip() or not t.get_visible():
            continue
        b = t.get_window_extent(fig.canvas.get_renderer())
        if b.width > 0 and b.height > 0:
            assert b.xmin >= -3 and b.xmax < w + 3 and (b.ymin >= -3) and (b.ymax < h + 3), (
                r,
                name,
                t.get_text(),
                b,
                w,
                h,
            )
    fig.savefig(
        p,
        dpi=165,
        metadata={
            "Software": "Matplotlib",
            "Description": "TESS reanalysis. AI-assisted, unrefereed. See the original T16 catalog, Table 2.",
        },
    )
    plt.close(fig)


def title(fig, r, tag):
    c = fielddata(r).iloc[0]
    fig.text(0.05, 0.944, f"TIC {TIC[r]}", weight="bold", fontsize=23)
    fig.text(
        0.951, 0.947, f"T {c['T']:.2f}    /    V ≈ {c.V:.1f}", ha="right", size=15, color=slate
    )
    fig.text(0.05, 0.882, tag, size=21, weight="bold", color=green)


def legendline(fig, y):
    fig.add_artist(Line2D([0.05, 0.95], [y, y], transform=fig.transFigure, lw=1, color=grid))


def date(a):
    t = Time(float(a) + 2457000, format="jd", scale="tdb")
    return t.to_datetime().strftime("%d %b %Y").lstrip("0")


def decorate(a, r, s, sc, bot, lab=""):
    a.set_xlim(-s, s)
    a.set_ylim(*sc[:2])
    a.set_yticks(sc[2])
    a.yaxis.set_major_formatter(
        FuncFormatter(lambda y, _: (format(round(y, 3), "g")).replace("-", "−"))
    )
    a.set_xticks(np.arange(-s, s + 0.1, s / 3 if s != 8 else 4))
    a.grid(axis="y", color=grid, lw=0.8)
    a.axhline(0, color="#8ba2b1", lw=0.95)
    a.tick_params(labelsize=12, pad=5, labelbottom=bot)
    if lab:
        a.text(0.013, 1.055, lab, weight="bold", size=13, transform=a.transAxes)


def bins(d, span, minutes=30):
    g = d[d.hours_from_alignment.between(-span, span)].copy()
    g["tbin"] = (np.floor(g.hours_from_alignment * 60 / minutes) + 0.5) * minutes / 60
    cols = ["hours_from_alignment", "change_ppt"]
    if "TIC_212359877_change_ppt" in d:
        cols += ["TIC_212359877_change_ppt"]
    return g.groupby(["trial_cycle", "tbin"])[cols].mean().reset_index()


def draw(a, d, s, r):
    b = bins(d, s)
    if len(b) < len(d) * 0.9:
        a.scatter(
            d.hours_from_alignment,
            d.change_ppt / 10,
            s=10,
            color=muted,
            alpha=0.29,
            linewidths=0,
            clip_on=True,
        )
    a.scatter(
        b.hours_from_alignment,
        b.change_ppt / 10,
        s=33,
        color=blue,
        edgecolor="white",
        lw=0.45,
        zorder=4,
    )


def card(r):
    data = pd.read_csv(ROOT / "data" / "photometry.csv")
    fig = plt.figure(figsize=(11.7, 9.1))
    tag, sub, note = labels[r]
    title(fig, r, tag)
    fig.text(0.05, 0.834, sub, size=14.3, color=slate)
    legendline(fig, 0.81)
    tc = data.groupby("trial_cycle").alignment_BTJD.first()
    fig.text(
        0.036,
        0.492,
        "Change in flux (%)",
        rotation=90,
        weight="bold",
        size=13,
        va="center",
        ha="center",
    )
    fig.text(0.535, 0.121, "Hours from the reference midpoint", size=13, weight="bold", ha="center")
    n = len(tc)
    s = {132: 6, 284: 12}[r]
    sc = {132: (-3.2, 1.2, [-3, -2, -1, 0, 1]), 284: (-3.65, 1.65, [-3, -2, -1, 0, 1])}[r]
    for j, (c, d) in enumerate(data.groupby("trial_cycle")):
        a = fig.add_axes(
            [
                0.112,
                0.637 - j * 0.215 if n == 3 else 0.549 - j * 0.341,
                0.831,
                0.126 if n == 3 else 0.21,
            ]
        )
        decorate(a, r, s, sc, j == n - 1, f"Sector {int(d.sector.iloc[0])}   ·   {date(tc[c])}")
        a.text(
            0.99,
            1.055,
            f"BTJD {tc[c]:.5f}",
            ha="right",
            transform=a.transAxes,
            size=12.5,
            color=slate,
        )
        draw(a, d, s, r)
    foot = "Dark points show 30-minute means. Individual readings are faint where the cadence is shorter."
    legendline(fig, 0.1)
    fig.text(0.05, 0.064, foot, color=slate, size=11.8)
    fig.text(0.05, 0.033, note, color=ink, size=11.8)
    write(fig, r, "light-curve")


if __name__ == "__main__":
    card(info["t16_row"])
