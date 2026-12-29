"""Locate the deficit in calibrated TESS pixels using two nuisance models.

This is a conditional fit at the selected times. The supplied field calibration,
pixel response, coverage mask and comparison windows were fixed upstream.
"""

import csv
from pathlib import Path

import numpy as np
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def contrast(time, center, duration):
    """An out-minus-in contrast, orthogonal to constant and linear trends."""
    dt = (time - center) / duration
    core = np.abs(dt) <= 0.275
    out = np.abs(dt) > 0.64
    if not np.any(core) or np.count_nonzero(out) < 2 or np.max(np.abs(dt)) > 1.55001:
        raise ValueError("Unexpected event times")
    regressors = np.column_stack([np.ones_like(dt), dt])
    weights = -core.astype(float) / core.sum()
    weights[out] = regressors[core].mean(axis=0) @ np.linalg.pinv(regressors[out])
    np.testing.assert_allclose(weights @ regressors, 0, atol=1e-8)
    return weights


def spatial_fit(event, cal, catalog, data, motion=True):
    """Return unconstrained position, highest-scoring catalog ID and control scale."""
    xx, yy = cal["xx"], cal["yy"]
    target = cal["target_xy"]
    grid = cal["prf"]

    def point(x, y):
        return map_coordinates(
            grid, [58 + 9 * (yy - y), 58 + 9 * (xx - x)], order=1, mode="constant"
        )

    def scene(dx, dy):
        return sum(a * point(x + dx, y + dy) for x, y, a in cal["scene"])

    w = contrast(cal["t_btjd"], float(event["center_btjd"]), float(event["duration_d"]))
    index = np.searchsorted(data["index"], cal["row"])
    np.testing.assert_array_equal(data["index"][index], cal["row"])
    if np.any(data["quality"][index] != 0):
        raise ValueError("Expected clean cadences")
    pixels = data["flux"][index][:, yy, xx].astype(float)
    actual = w @ pixels
    control = cal["control"].astype(float)
    mad = 1.4826 * np.median(abs(control - np.median(control, axis=0)), axis=0)
    spread = np.maximum(mad, 0.75 * cal["noise"] * np.linalg.norm(w))
    basis = [np.ones_like(xx), xx - 4, yy - 4]
    if motion:
        gx = (scene(0.035, 0) - scene(-0.035, 0)) / 0.07
        gy = (scene(0, 0.035) - scene(0, -0.035)) / 0.07
        focus = (
            scene(0.1, 0) + scene(-0.1, 0) + scene(0, 0.1) + scene(0, -0.1) - 4 * scene(0, 0)
        ) / 0.01
        basis.extend([gx, gy, focus])
    q = np.linalg.qr(np.column_stack(basis) / spread[:, None], mode="reduced")[0]

    def project(values):
        z = values / spread
        return z - (z @ q) @ q.T

    y = project(np.vstack([actual, control]))

    def response(xy):
        return project(point(*xy))

    def residual(xy):
        profile = response(xy)
        amp = max(0.0, y[0] @ profile / max(1e-15, profile @ profile))
        return y[0] - amp * profile

    scores = []
    for entry in catalog:
        xy = np.array([float(entry["x"]), float(entry["y"])])
        v = response(xy)
        score = y[0] @ v / max(np.linalg.norm(v), 1e-8)
        scores.append((entry["dr3"], xy, score))
    winner, peak, _ = max(scores, key=lambda candidate: candidate[2])
    fits = [
        least_squares(residual, start, bounds=(-0.5, 8.5), max_nfev=65) for start in [target, peak]
    ]
    best = min(fits, key=lambda fit: fit.cost)
    matrix = cal["plate"]
    east, north = matrix @ (best.x - target)
    # Linearized displacements of the measured control windows normalized to
    # the target-position amplitude. This omits model and registration errors.
    v = response(target)
    amp = y[0] @ v / (v @ v)
    design = np.column_stack(
        [v] + [(response(target + d) - response(target - d)) / 0.05 for d in 0.025 * np.eye(2)]
    )
    params = y[1:] @ np.linalg.pinv(design).T
    radius = np.linalg.norm(params[:, 1:], axis=1) / max(abs(amp), 1.0e-6)
    radius *= abs(np.linalg.det(matrix)) ** 0.5
    row = dict(
        event=event["event"],
        sector=event["sector"],
        model="motion_focus" if motion else "plane",
        east_arcsec=east,
        north_arcsec=north,
        offset_arcsec=np.hypot(east, north),
        radial_68_arcsec=np.quantile(radius, 0.68),
        radial_95_arcsec=np.quantile(radius, 0.95),
        winner=winner,
        controls=len(control),
        controls_at_least_as_far=int(np.sum(radius >= np.hypot(east, north))),
        target_loss_e_s=amp,
        converged=bool(best.success),
    )
    image = np.full((9, 9), np.nan)
    image[yy, xx] = y[0]
    return row, image


def run(root=ROOT):
    table, images = [], {}
    stars = rows(root / "data" / "field_sources.csv")
    for event in rows(root / "results/tables/profile_checks.csv"):
        if event["usable"] != "True":
            continue
        sector = int(event["sector"])
        key = event["event"]
        catalog = [s for s in stars if s["event"] == key]
        # Materialize the NPZ arrays once for both models.
        with np.load(root / "data" / "pixels" / f"s{sector:04}.npz", allow_pickle=False) as source:
            data = {k: source[k] for k in ("index", "flux", "quality")}
        with np.load(root / "data" / "calibration" / (key + ".npz"), allow_pickle=False) as source:
            cal = dict(source)
        for motion in (True, False):
            row, image = spatial_fit(event, cal, catalog, data, motion)
            table.append(row)
            images[key + "_" + row["model"]] = image
    return table, images


def write(path, table):
    with path.open("w", newline="", encoding="utf-8") as stream:
        out = csv.DictWriter(stream, fieldnames=list(table[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(table)


if __name__ == "__main__":
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    table, maps = run()
    write(out / "position_refits.csv", table)
    np.savez_compressed(out / "position_maps.npz", **maps)
    print(f"{len(table) // 2} events fit with each nuisance model")
    for row in table[:6]:
        print(
            row["event"],
            row["model"],
            "offset (arcsec)",
            round(row["offset_arcsec"], 2),
            "68% control scale",
            round(row["radial_68_arcsec"], 2),
        )
