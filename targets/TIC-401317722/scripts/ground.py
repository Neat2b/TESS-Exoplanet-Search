"""Refit the provisional TESS spacings to ASAS-SN photometry with group omissions.

The orbit list and photometric reductions were previously examined. Even the
omitted groups do not constitute a blind search or independent validation.
"""

import csv
import gzip
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def select(rows, method, cut):
    def field(key):
        return np.array([float(row[key]) if row[key] else np.nan for row in rows])

    time = field("btjd")
    camera = np.array([row["camera"] for row in rows])
    season = field("season").astype(int)
    if method == "differential":
        loss = field("loss_ap") - field("median_ref")
        err = field("error_ap")
    else:
        loss, err = field("loss_sub"), field("error_sub")
    floor = 0.35 * np.nanmedian(err)
    weight = 2 / ((1 + field("m")) * np.maximum(floor, err) ** 2)
    keep = (field("nref") >= 7) & np.isfinite(time + weight + loss) & (weight > 0)
    if cut == "apart":
        keep &= field("apart") == 1
    if cut == "clean":
        keep &= field("quality") == 0
    return [array[keep] for array in (time, loss, weight, season, camera)]


def template(time, trial):
    dt = time - float(trial["epoch"])
    period = float(trial["period"])
    cycle = np.rint(dt / period).astype(int)
    duration = float(trial["duration"])
    level = np.clip((0.5 - abs(dt - cycle * period) / duration) / 0.15, 0.0, 1.0)
    return cycle, level


def evaluate(data, trial, parts, split):
    time, loss, weight, season, camera = data
    cycle, level = template(time, trial)
    group = {"season": season, "cycle": cycle, "camera": camera}[split]
    in_window = level > 0
    prediction = np.zeros_like(time)
    result = dict(
        n=trial["n"],
        period=trial["period"],
        preferred=trial["preferred"],
        parts=parts,
        split=split,
        observed=int(in_window.sum()),
        cycles=len(np.unique(cycle[in_window])),
    )
    eligible = True
    for arm in range(parts):
        ix = in_window & (cycle % parts == arm)
        scale = level[ix]
        w = weight[ix]
        y = loss[ix]
        k = cycle[ix]
        labels = group[ix]
        den = w @ (scale**2)
        depth = (w * y) @ scale / den if den else ""
        eligible &= scale @ scale >= 1.0 and len(np.unique(k)) >= 2
        result[f"depth{arm}_ppt"] = depth
        for label in np.unique(labels):
            train = labels != label
            if np.sum(scale[train] ** 2) < 1 or len(np.unique(k[train])) < 2:
                continue
            denom = w[train] @ (scale[train] ** 2)
            amp = (w[train] * scale[train]) @ y[train] / denom
            held = ix & (group == label)
            prediction[held] = max(0.0, amp) * level[held]
    result.setdefault("depth1_ppt", "")
    score = weight * prediction * (2 * loss - prediction)
    result.update(eligible=int(eligible), gain=score.sum())
    return result


def cycle_means(data, trial):
    time, loss, weight, _, _ = data
    cycle, level = template(time, trial)
    cycles = []
    for k in np.unique(cycle[level > 0]):
        ix = (level > 0) & (cycle == k)
        num = (weight[ix] * loss[ix]) @ level[ix]
        den = weight[ix] @ (level[ix] ** 2)
        cycles.append(dict(cycle=int(k), n=int(ix.sum()), num=num, den=den, loss_ppt=num / den))
    return cycles


def run(root=ROOT):
    orbits = read(root / "data" / "orbits.csv")
    visits = read(root / "data" / "asas_sn.csv.gz")
    (preferred,) = [r for r in orbits if r["preferred"] == "1"]
    cycles = cycle_means(select(visits, "differential", "apart"), preferred)
    results = []
    for method in ("differential", "subtraction"):
        for cut in ("all", "apart", "clean"):
            data = select(visits, method, cut)
            for split in ("season", "camera", "cycle"):
                for parts in (1, 2):
                    tests = [evaluate(data, r, parts, split) for r in orbits]
                    active = [r for r in tests if r["eligible"]]
                    for r in tests:
                        rank = 1 + sum(s["gain"] > r["gain"] + 1e-9 for s in active)
                        r.update(
                            method=method,
                            cut=cut,
                            available=len(active),
                            rank=int(rank) if r["eligible"] else "",
                        )
                    results.extend(tests)
    return results, cycles


if __name__ == "__main__":
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    scores, groups = run()
    write(out / "ground_scores.csv", scores)
    write(out / "ground_cycles.csv", groups)
    for score in scores:
        if (
            score["preferred"] == "1"
            and score["parts"] == 1
            and score["split"] == "season"
            and score["cut"] == "apart"
        ):
            print(
                score["method"],
                "observed:",
                score["observed"],
                "cycles:",
                score["cycles"],
                "depth (ppt):",
                round(score["depth0_ppt"], 3),
                "rank:",
                score["rank"],
                "of",
                score["available"],
            )
