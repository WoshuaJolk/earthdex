#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Brian Jordan
"""Check the two slope-change candidates, starting from the retained detector seeds.

Tested on Python 3.12, numpy 2.5.5, scipy 1.18.1, pyproj 3.8.0 and rasterio
1.5.2 (GDAL 3.12.2). Optional plate export uses Pillow 13.0.0. Run without flags for a local
consistency check. --fetch reads public COG ranges without credentials.
The primary grid is the original detector crop. Reproject directly onto it
without transferring mask indices to a new origin. The reference grid replays
the earlier shifted placement only to quantify its effect. Its per-cell labels
match by array index, not by geographic position across grids. Each pair stays
within one grid. Historical searches, classifications and injection trials
are recounted from records, not rerun.
"""

import argparse
import base64
import csv
import hashlib
import json
import math
import zlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from itertools import pairwise
from pathlib import Path
from statistics import median

import numpy as np
import rasterio as rio
from pyproj import Proj
from rasterio.enums import Resampling
from rasterio.transform import Affine, from_bounds
from rasterio.vrt import WarpedVRT
from rasterio.windows import Window, transform
from scipy import ndimage as nd

ROOT = Path(__file__).resolve().parent
GRIDS = ("registered", "reference")
BANDS = ("B02", "B03", "B04", "B08", "B11", "B12", "SCL")
USE = ("before", "partial", "after")
ENV = {
    "GDAL_DISABLE_READDIR_ON_OPEN": "EMPTY_DIR",
    "GDAL_HTTP_TIMEOUT": "18",
    "GDAL_HTTP_MAX_RETRY": "2",
    "GDAL_HTTP_RETRY_DELAY": "1",
    "CPL_VSIL_CURL_ALLOWED_EXTENSIONS": ".tif",
    "GDAL_HTTP_MULTIRANGE": "YES",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def unpack(encoded):
    raw = zlib.decompress(base64.b64decode(encoded, validate=True))
    return np.unpackbits(np.frombuffer(raw, dtype=np.uint8)).reshape(160, 160).astype(bool)


def masks(site):
    """Rebuild the original groups and the narrower four-connected verification component."""
    m = {key: unpack(value) for key, value in site["masks"].items()}
    seed = m["seed"]
    lab, _ = nd.label(seed)

    def distance(component):
        y, x = np.where(component)
        return math.hypot(y.mean() - 80, x.mean() - 80)

    scar = min(
        (lab == i for i, count in enumerate(np.bincount(lab.ravel())) if i and count >= 30),
        key=distance,
    )
    opened = nd.binary_opening(seed, structure=np.ones((2, 2)))
    groups, _ = nd.label(nd.binary_dilation(opened, iterations=2))
    group = np.bincount(groups[scar]).argmax()
    detector = (groups == group) & seed
    ring = nd.binary_dilation(scar, iterations=14) & ~nd.binary_dilation(scar, iterations=4) & ~seed
    check(group and np.all(detector[scar]), "scar outside detector group")
    for name, value in [("scar", scar), ("ring", ring), ("detector", detector)]:
        check(np.array_equal(value, m[name]), f"inconsistent {name} geometry")
    return m


def terrain(site):
    """Use the original full-sector affine and read only its detector window."""
    h, w = site["sector_shape"]
    win = Window(*site["window"])
    with rio.Env(**ENV), rio.open(site["dem_url"]) as src:
        check(
            src.crs.to_epsg() == 3413 and src.transform == Affine(*site["dem_affine"]),
            "DEM grid drift",
        )

        def average(tf, width, height, window=None):
            with WarpedVRT(
                src,
                crs="EPSG:3413",
                transform=Affine(*tf),
                width=width,
                height=height,
                resampling=Resampling.average,
                nodata=-9999.0,
            ) as vrt:
                return vrt.read(1, window=window)

        return {
            "registered": average(site["sector_affine"], w, h, win),
            "reference": average(site["reference"], 160, 160),
        }


def read_band(scene, band, config):
    """Read two grids from one COG. Only the detector grid is used for figures."""
    site = config["sites"][scene["site"]]
    native = config["native_grids"][scene["tile"]]
    size = "10" if band in BANDS[:4] else "20"
    url = scene["cog_root"] + "/" + band + ".tif"
    resample = Resampling.nearest if band == "SCL" else Resampling.bilinear
    with rio.Env(**ENV), rio.open(url) as src:
        check(
            src.crs.to_epsg() == native["epsg"] and src.transform == Affine(*native[size]),
            f"native grid drift {url}",
        )
        data = {}
        for grid in GRIDS:
            with WarpedVRT(
                src,
                crs="EPSG:3413",
                transform=Affine(*site[grid]),
                width=160,
                height=160,
                resampling=resample,
                tolerance=1e-7 if grid == "registered" else 0.125,
            ) as vrt:
                data[grid] = vrt.read(1)
        return data


def geometry(site, m):
    tf = Affine(*site["registered"])
    h, w = site["sector_shape"]
    sector = from_bounds(*site["sector_bounds"], w, h)
    check(
        sector == Affine(*site["sector_affine"])
        and tf == transform(Window(*site["window"]), sector),
        "changed sector or crop affine",
    )
    proj = Proj(3413)
    scale = proj.get_factors(site["lon"], site["lat"]).meridional_scale
    check(math.dist(tf * (80, 80), proj(site["lon"], site["lat"])) < 16, "misplaced frame")
    result = {}
    for k in ("scar", "detector"):
        n = int(m[k].sum())
        result[k + "_cells"] = n
        result[k + "_horizontal_km2"] = f"{n * abs(tf.determinant) / scale**2 / 1e6:.5f}"
    return result


def slopes(site, dem, scar):
    tf = Affine(*site["registered"])
    scale = Proj(3413).get_factors(site["lon"], site["lat"]).meridional_scale
    z = dem[nd.binary_dilation(scar, structure=np.ones((3, 3)))]
    check(np.all((z > -500) & (z < 9000)), "missing terrain in slope stencil")
    # Horn: [1,2,1] weights and a centered difference across two cells.
    gx = nd.sobel(dem, axis=1) / (8 * tf.a)
    gy = nd.sobel(dem, axis=0) / (8 * abs(tf.e))
    angle = np.degrees(np.arctan(np.hypot(gx, gy) * scale))
    return {f"slope_p{q}_deg": f"{np.percentile(angle[scar], q):.1f}" for q in (50, 90)}


def shade(dem, scene, site):
    """Historical illumination screen, limited to the 160-cell frame."""
    valid = (dem > -500) & (dem < 9000)
    z = np.where(valid, dem, 0).astype(np.float32)
    az = math.radians(float(scene["sun_az_deg"]) - site["lon"] - 45)
    el = math.radians(max(2.0, float(scene["sun_el_deg"])))
    dc, dr = math.sin(az), -math.cos(az)
    dy, dx = np.gradient(z, 10.0)
    norm = 1 / np.sqrt(1 + dx * dx + dy * dy)
    cosine = (
        -dx * norm * (dc * math.cos(el)) - dy * norm * (dr * math.cos(el)) + norm * math.sin(el)
    )
    shadow = cosine < 0.10
    h, w = z.shape
    for r in np.r_[1:25, 26:80:2, 84:200:4, 208:351:8]:
        x, y = round(dc * r), round(dr * r)
        if abs(x) >= w or abs(y) >= h:
            continue
        u, v = max(0, -x), min(w, w - x)
        a, b = max(0, -y), min(h, h - y)
        offset = np.s_[a + y : b + y, u + x : v + x]
        rise = 10 * math.hypot(x, y) * math.tan(el)
        shadow[a:b, u:v] |= valid[offset] & ((z[offset] - z[a:b, u:v]) > rise)
    return shadow


def difference(a, b):
    return (a - b) / np.maximum(a + b, 0.0001)


def measure(scene, grid, raw, dem, site, m):
    """Pixel ratios first. Report both whole-scar and clear-only medians."""
    scar = m["scar"]
    scl = raw["SCL"]
    counts = {
        "scl_cloud": int(np.isin(scl[scar], [8, 9, 10]).sum()),
        "scl_land": int(np.isin(scl[scar], [4, 5]).sum()),
    }
    if scene["role"] not in USE:
        return counts, None, None
    # earthsearch:boa_offset_applied is true. Zero is missing.
    blue, green, red, nir, sw1, sw2 = bands = [
        np.where(raw[b] > 0, raw[b].astype(np.float32) * 0.0001, np.nan) for b in BANDS[:-1]
    ]
    finite = np.all(np.isfinite(bands), axis=0) & ((red > 0.001) | (nir > 0.001))
    cloud = nd.binary_dilation(
        np.isin(scl, [8, 9, 10]) | ((blue > 0.35) & (sw1 > 0.25)), iterations=6
    )
    cloud |= nd.binary_dilation(np.isin(scl, [2, 3]), iterations=3) | (scl <= 1)
    ndsi = difference(green, sw1)
    ice = (
        (scl == 11)
        | (ndsi > 0.20)
        | ((blue > 0.24) & (sw1 < 0.20))
        | ((green > 0.26) & (ndsi > 0.10))
    )
    snow = nd.binary_dilation(ice, iterations=2)
    water = ((scl == 6) | ((difference(green, nir) > 0.15) & (nir < 0.12) & (sw1 < 0.08))) & ~ice
    clear = finite & ~(cloud | snow | water | shade(dem, scene, site))
    selected = clear & scar
    ring = clear & m["ring"]
    ndvi = difference(nir, red)
    values = {
        "ndvi": ndvi,
        "nbr": difference(nir, sw2),
        "bsi": difference(sw1 + red, nir + blue),
        "red": red,
    }
    result = dict(
        site=scene["site"],
        grid=grid,
        date=scene["utc"][:10],
        id=scene["id"],
        role=scene["role"],
        scar_cells=int(scar.sum()),
        scar_clear=int(selected.sum()),
        ring_cells=int(m["ring"].sum()),
        ring_clear=int(ring.sum()),
        snow=int(snow[scar].sum()),
        cloud=int(cloud[scar].sum()),
        finite_ndvi=int(np.isfinite(ndvi[scar]).sum()),
        **counts,
    )
    for name, mask in [
        ("scar", scar),
        ("clear", selected),
        ("ring", ring),
        ("core", nd.binary_erosion(scar)),
    ]:
        for field, a in values.items():
            result[name + "_" + field] = f"{float(np.nanmedian(a[mask])):.6f}"
    result["to_scl6_grid_m"] = ""
    if scene["site"] == "Northwestern" and (scl == 6).any():
        tf = Affine(*site[grid])
        distances = nd.distance_transform_edt(scl != 6, sampling=(abs(tf.e), tf.a))
        result["to_scl6_grid_m"] = f"{distances[scar].min():.1f}"
    return counts, result, (clear, ndvi)


def paired_pixels(data, config):
    """Differences on the common clear cells, plus a fixed June 10 footprint."""
    for grid in GRIDS:
        for name, site, dates in [
            ("August", "Lafayette", ("2024-08-23", "2026-08-23")),
            ("Onset", "Lafayette", ("2025-08-11", "2025-09-17")),
            ("June", "Northwestern", ("2026-06-05", "2026-06-10", "2026-06-25")),
        ]:
            arrays = [data[site, grid, day] for day in dates]
            keep = arrays[1][0].copy()
            if name != "June":
                keep &= arrays[0][0]
            for zone in ["scar"] if name == "June" else ["scar", "ring"]:
                mask = unpack(config["sites"][site]["masks"][zone])
                for index in np.flatnonzero(keep & mask):
                    v = [a.flat[index] for _, a in arrays]
                    yield {
                        "grid": grid,
                        "test": name,
                        "zone": zone,
                        "cell": int(index),
                        "first": f"{v[0]:.9f}",
                        "partial": f"{v[1]:.9f}" if name == "June" else "",
                        "last": f"{v[-1]:.9f}",
                    }


PLATES = {"2025-08-11", "2025-09-17", "2026-08-23", "2026-06-05", "2026-06-25"}


def save_plate(directory, stem, rgb):
    from PIL import Image

    im = Image.fromarray(np.rint(rgb).astype(np.uint8))
    for suffix, size in [("", min(400, 2 * im.width)), ("-large", min(800, 3 * im.width))]:
        plate = im.resize(
            (size, size), Image.Resampling.BICUBIC if im.width == 160 else Image.Resampling.LANCZOS
        )
        plate.save(directory / (stem + suffix + ".webp"), lossless=True, method=4)


def optical(directory, scene, raw):
    day = scene["utc"][:10]
    rgb = np.stack([raw[b]["registered"] for b in ("B04", "B03", "B02")], axis=2) * 0.0001
    # One monotone curve across channels, dates and sites. No percentile cuts.
    display = 242 * (np.arcsinh(10 * rgb) / np.arcsinh(17)) ** 0.8
    check(display.max() < 250, "optical range exceeded")
    display[(rgb == 0).any(axis=2)] = 0
    save_plate(directory, scene["site"].lower() + "-" + day, display)


def relief(directory, site):
    """Five samples per detector cell on exactly the same outer bounds."""
    tf = Affine(*site["registered"]) * Affine.scale(0.2)
    with (
        rio.Env(**ENV),
        rio.open(site["dem_url"]) as src,
        WarpedVRT(
            src,
            crs="EPSG:3413",
            transform=tf,
            width=800,
            height=800,
            resampling=Resampling.bilinear,
            nodata=-9999.0,
        ) as vrt,
    ):
        z = vrt.read(1)
    check(np.all((z > -500) & (z < 9000)), "invalid DEM in relief")
    dy, dx = np.gradient(z, abs(tf.e), tf.a)
    normal = np.sqrt(1 + dx * dx + dy * dy)
    light = ((dx + dy) * 0.5 + math.sqrt(0.5)) / normal
    local = z - nd.gaussian_filter(z, 8)
    value = 122 + 77 * light + 36 * np.tanh(local / 4)
    save_plate(directory, "lafayette-relief", np.stack((value, value, value), axis=2))


def match_record(expected, actual, label):
    check(set(expected) == set(actual), f"{label} fields changed")
    for key, v in actual.items():
        check(expected[key] == str(v), f"{label} {key}: expected {expected[key]}, got {v}")


def verify_dates(scenes, records, config, footprints):
    ids = {r["id"]: r for r in scenes}
    check(len(ids) == len(scenes) == 77, "manifest cardinality or duplicate scene")
    kept = {}
    for r in scenes:
        name = r["site"]
        date = datetime.fromisoformat(r["utc"])
        day = r["utc"][:10]
        tile = r["tile"]
        _, mgrs, stamp, _, level = r["id"].split("_")
        check(
            r["utc"].endswith("Z")
            and tile == mgrs
            and stamp == date.strftime("%Y%m%d")
            and level == "L2A",
            "scene/date mismatch",
        )
        root = f"https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/{tile[0]}/{tile[1]}/{tile[2:]}/{date.year}/{date.month}/{r['id']}"
        check(
            r["cog_root"] == root and r["stac_url"].endswith("/items/" + r["id"]), "asset mismatch"
        )
        check(
            (r["boa_applied"], r["scale"], r["offset_applied_here"]) == ("true", "0.0001", "0"),
            "radiometry changed",
        )
        check(
            tile in config["native_grids"] and (tile == "6VVN") == (name == "Lafayette"),
            "site/tile mismatch",
        )
        n = footprints[name]["scar"].sum()
        for grid in GRIDS:
            cloud, land = [int(r[grid + "_scl_" + f]) for f in ("cloud", "land")]
            check(min(cloud, land) >= 0 and cloud + land <= n, "invalid scene classes")
            if r["role"] == "cloud":
                check(cloud == n, "rejected day contains non-cloud cells")
        if r["role"] in USE:
            check((name, day) not in kept and tile != "6VUM", "duplicate overpass")
            kept[name, day] = r
    for r in scenes:
        if r["role"] == "duplicate":
            chosen = kept[r["site"], r["utc"][:10]]
            check(
                float(chosen["tile_cloud_pct"]) < float(r["tile_cloud_pct"]),
                "duplicate processing selection",
            )
        if r["role"] == "overlap":
            check(
                r["tile"] == "6VUM"
                and any(s["tile"] == "5VPG" and s["utc"][:10] == r["utc"][:10] for s in scenes),
                "unpaired overlap",
            )
    check(
        Counter(r["role"] for r in scenes)
        == {"before": 18, "after": 27, "partial": 1, "cloud": 20, "duplicate": 1, "overlap": 10},
        "scene disposition changed",
    )
    check(len(records) == 2 * len(kept) == 92, "missing or extra measurements")
    keys = set()
    for v in records:
        key = (v["site"], v["date"])
        row = kept[key]
        grid = v["grid"]
        check(grid in GRIDS and (grid, key) not in keys, "duplicate measurement")
        keys.add((grid, key))
        check(row["id"] == v["id"] and row["role"] == v["role"], "date or phase mismatch")
        m = footprints[v["site"]]
        for field in ("scar", "ring"):
            n = int(v[field + "_cells"])
            check(n == m[field].sum() and 0 < int(v[field + "_clear"]) <= n, f"{field} denominator")
        for f in ("scl_land", "scl_cloud"):
            check(v[f] == row[grid + "_" + f], "classification count mismatch")
        n = int(v["scar_cells"])
        check(
            int(v["scar_clear"]) <= int(v["finite_ndvi"]) <= n
            and int(v["finite_ndvi"]) >= 0.70 * n,
            "missing NDVI in the analysis footprint",
        )
        for field in ("cloud", "snow"):
            check(0 <= int(v[field]) <= n - int(v["scar_clear"]), "mask count inconsistent")
        good = (
            int(v["cloud"]) < n * 0.10 and int(v["snow"]) < n * 0.20 and int(v["ring_clear"]) >= 50
        )
        check(good == (v["role"] != "partial"), "inconsistent screen")
        for k, x in v.items():
            if k != "finite_ndvi" and k.endswith(("_ndvi", "_nbr", "_bsi")):
                check(-1 <= float(x) <= 1, "invalid normalized index")
    return kept


def summarize_pairs(pairs, grid, footprints):
    summary = {}
    for test in ("August", "Onset", "June"):
        for zone in ("scar",) if test == "June" else ("scar", "ring"):
            rows = [p for p in pairs if (p["grid"], p["test"], p["zone"]) == (grid, test, zone)]
            mask = footprints["Northwestern" if test == "June" else "Lafayette"][zone]
            indices = {int(p["cell"]) for p in rows}
            check(
                0 < len(rows) == len(indices)
                and all(0 <= i < mask.size and mask.flat[i] for i in indices),
                "bad paired pixel",
            )
            if test == "June":
                values = [median(float(p[k]) for p in rows) for k in ("first", "partial", "last")]
                print(
                    f"  June 5/10/25 on {len(rows)} June 10 clear cells:",
                    " ".join(f"{v:.4f}" for v in values),
                )
                summary["June"] = len(rows)
            else:
                delta = [float(p["last"]) - float(p["first"]) for p in rows]
                drop = sum(v < -0.45 for v in delta)
                print(
                    f"  Lafayette {test} {zone}: median dNDVI {median(delta):+.4f}, loss >0.45 on {drop}/{len(rows)}"
                )
                summary[test, zone] = (len(rows), f"{median(delta):+.4f}")
    return summary


def describe(name, rows, kept, grid, pairs):
    """Locate the largest same-year fall among the selected screened dates."""
    full = sorted(
        (v for v in rows if v["site"] == name and v["grid"] == grid and v["role"] != "partial"),
        key=lambda v: v["date"],
    )
    left, right = min(
        ((a, b) for a, b in pairwise(full) if a["date"][:4] == b["date"][:4]),
        key=lambda ab: float(ab[1]["scar_ndvi"]) - float(ab[0]["scar_ndvi"]),
    )
    before = [v for v in full if v["date"] <= left["date"]]
    after = [v for v in full if v["date"] >= right["date"]]
    check(
        all(v["role"] == "before" for v in before) and all(v["role"] == "after" for v in after),
        "onset does not reproduce",
    )
    first = kept[name, left["date"]]["utc"]
    last = kept[name, right["date"]]["utc"]
    print(f"  {name} bracket {first} to {last}")
    result = {"last_pre_utc": first, "first_post_utc": last, "post_dates": len(after)}
    if name == "Lafayette":
        print("    Last screened post date:", after[-1]["date"])
        for phase, group in [("before", before), ("after", after)]:
            fields = ("scar_ndvi", "scar_nbr", "scar_bsi", "ring_ndvi", "ring_nbr", "ring_bsi")
            stats = [median(float(row[k]) for row in group) for k in fields]
            print(
                f"    {len(group)} {phase} scar/ring NDVI NBR BSI:",
                " ".join(f"{v:+.4f}" for v in stats),
            )
            result[grid + "_ndvi_" + phase] = f"{stats[0]:+.4f}"
        for zone in ("scar", "ring"):
            n, delta = pairs["August", zone]
            result[grid + "_august_" + zone + "_n"] = n
            result[grid + "_august_" + zone + "_dndvi"] = delta
    else:
        vals = {v["date"]: v for v in full}
        print("    June 5 snow/cloud cells:", left["snow"], left["cloud"])
        partial = next(
            v for v in rows if v["role"] == "partial" and v["grid"] == grid and v["site"] == name
        )
        check(int(partial["scar_clear"]) == pairs["June"], "partial view denominator")
        distances = [
            float(vals[d]["to_scl6_grid_m"])
            for d in ("2025-08-04", "2026-06-05", "2026-06-25", "2026-08-14", "2026-10-08")
        ]
        result.update(partial_utc=kept[name, partial["date"]]["utc"])
        result[grid + "_partial_cells"] = pairs["June"]
        result[grid + "_ndvi_june25"] = f"{float(right['scar_ndvi']):.3f}"
        result[grid + "_ndvi_oct08"] = f"{float(vals['2026-10-08']['scar_ndvi']):.3f}"
        result[grid + "_scl6_min_m"] = min(distances)
        result[grid + "_scl6_max_m"] = max(distances)
        print(
            f"    NDVI {right['scar_ndvi']} via {vals['2026-08-29']['scar_ndvi']} on Aug 29 to {full[-1]['scar_ndvi']}, {len(after)} post dates, water centers {min(distances)}–{max(distances)} grid m"
        )
        print(
            "    Core red/NBR (Aug 4 2025, Jun 5 and 25 2026):",
            *[
                vals[d]["core_red"] + "/" + vals[d]["core_nbr"]
                for d in ("2025-08-04", "2026-06-05", "2026-06-25")
            ],
        )
    return result


def audit_search(search):
    """Recount individual retained trials. No assumption about population stability."""
    print("Recorded search thresholds:", search["cuts"])
    sectors = search["sectors"]
    area = sum(r["eligible_clear_km2"] for r in sectors)
    raw = sum(r["n_candidates_raw"] for r in sectors)
    flow = search["adjudication"]
    check(
        sum(flow.values()) == search["deduplicated"] <= raw and flow["candidates"] == 2,
        "unbalanced survey counts",
    )
    print(
        f"{len(sectors)} sectors, {area:.2f} eligible projected km² summed, {raw} raw, {search['deduplicated']} deduplicated",
        flow,
    )
    known = Counter(v["event"] for v in search["known_segments"])
    check(sum(known.values()) == flow["known"], "known-event segments")
    print(
        "Known segments by event:",
        dict(known),
        "Surprise Inlet development area (km²):",
        sum(search["development_cells"]) / 10000,
    )
    totals = Counter()
    for sector in search["calibration"]:
        controls = sector["controls"]
        injected = sector["injections"]
        centers = sector["survey_centers_xy"]
        check(centers[:10] == sector["untouched_centers_xy"], "retained center mismatch")
        check(len(centers) == sector["untouched_objects_count"], "control search size")
        check(
            len({(v["gx"], v["gy"]) for v in controls}) == len(controls) == sector["n_controls"],
            "control sample",
        )
        check(
            len({v["inj_id"] for v in injected}) == len(injected) == sector["n_injections"],
            "injection sample",
        )
        for v in controls:
            hit = any(0 <= x - v["gx"] < 100 and 0 <= y - v["gy"] < 100 for x, y in centers)
            check(v["eligible_steep_px"] >= 800 and hit == v["false_trigger"], "control result")
        for v in injected:
            check(v["n_px"] >= 200 and v["n_px"] / 10000 == v["area_km2"], "injection area")
            check(
                v["recovered"] == (0 <= v.get("offset_m", math.inf) <= 200),
                "injection match distance",
            )
        misses = [(v["inj_id"], v["area_km2"]) for v in injected if not v["recovered"]]
        hits = len(injected) - len(misses)
        triggers = sum(v["false_trigger"] for v in controls)
        check(
            hits == sector["injections_recovered"] and triggers == sector["control_false_triggers"],
            "trial totals",
        )
        totals.update(hits=hits, trials=len(injected), triggers=triggers, controls=len(controls))
        print(
            f"{sector['sector_id']}: {hits}/{len(injected)} recovered, {triggers}/{len(controls)} controls triggered, {len(sector['untouched_centers_xy'])}/{len(centers)} original centers retained, misses {misses}"
        )
    print(
        f"Combined: {totals['hits']}/{totals['trials']} injections, {totals['triggers']}/{totals['controls']} sampled controls"
    )


def audit_catalog():
    cat = read_json("catalog_checks.json")
    print("Catalog receipts", cat["review_date"], "in site order", cat["sites"])
    for source in cat["sources"]:
        print(
            " ",
            source["source"],
            source.get("coverage", ""),
            {k: v for k, v in source.items() if k.endswith("_km") or k == "ice_id"},
        )
    for site in cat["sites"]:
        for radius in (500, 5300):
            counts = {
                r["layer"]: r["count"]
                for r in cat["query_counts"]
                if r["site"] == site and r["radius_m"] == radius
            }
            print(f"  {site} {radius} m:", counts)
    for query in cat["comcat"]:
        events = query["events"]
        check(len(events) == len({r["id"] for r in events}), "duplicate event")
        counts = Counter(r["type"] for r in events)
        print(
            f"  {query['site']} ComCat 30 km UTC days: {counts['earthquake']} earthquakes, {counts['ice quake']} ice quakes, {counts['landslide']} landslides"
        )


def fetch(scenes, config, footprints, candidates, records, pairs, plates):
    """Compare every retained value with the raw data before reporting agreement."""
    by_id = {(r["id"], r["grid"]): r for r in records}
    dem = {}
    arrays = {}
    if plates:
        plates.mkdir(parents=True, exist_ok=False)
    for name, site in config["sites"].items():
        dem[name] = terrain(site)
        result = slopes(site, dem[name]["registered"], footprints[name]["scar"])
        for k, v in result.items():
            check(candidates[name][k] == v, f"{name} live {k} differs: {v}")
        print(f"Live ArcticDEM {name}:", geometry(site, footprints[name]), result, flush=True)
    if plates:
        relief(plates, config["sites"]["Lafayette"])
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs = {}
        for row in scenes:
            bands = BANDS if row["role"] in USE else ("SCL",)
            jobs[row["id"]] = {b: pool.submit(read_band, row, b, config) for b in bands}
        for row in scenes:
            name = row["site"]
            data = {b: f.result() for b, f in jobs.pop(row["id"]).items()}
            for grid in GRIDS:
                raw = {b: v[grid] for b, v in data.items()}
                counts, result, pixels = measure(
                    row, grid, raw, dem[name][grid], config["sites"][name], footprints[name]
                )
                for field, value in counts.items():
                    check(
                        int(row[grid + "_" + field]) == value, f"{row['id']} {grid} {field} differs"
                    )
                if result:
                    match_record(by_id[row["id"], grid], result, row["id"] + " " + grid)
                    arrays[name, grid, result["date"]] = pixels
            if plates and row["utc"][:10] in PLATES and row["role"] in USE:
                optical(plates, row, data)
    for i, (stored, raw) in enumerate(zip(pairs, paired_pixels(arrays, config), strict=True)):
        match_record(stored, raw, f"paired row {i + 1}")
    print(
        f"FETCH PASS: {len(scenes)} SCL windows, {len(records) // 2} six-band dates, {len(dem)} DEMs, {len(records)} grid/date rows, {len(pairs)} paired rows. Exact agreement at table precision."
    )


# Read-only release pins. A new observation or changed input requires review.
PINS = {
    "candidates.csv": "f25ec20becf2eb6e6e00a9d2e2a7fc3b732722409f71a1d296dff24de3f0c4fb",
    "catalog_checks.json": "e5c2a29409b45c58e4ab2c92db5a6f684f230f1aff7633522ed661a3f1a4a845",
    "masks.json": "8ded16a31222aa5a2760921835453adeb82fc7639edd0d72309114b2d5789a85",
    "paired_pixels.csv": "5fab557448cfb214b7fd50f58d623d2a36b70a10f044ae1dfae62de7f46a187c",
    "scene_manifest.csv": "e84a7e03ee85523d09494dda4dad56bdaa5cad2c19663833f42e7e47f676856d",
    "search_records.json": "75bc25269f470047085c9051eaad90c9914562a42d13982295409be91cbeee41",
    "verified_timeseries.csv": "e0c6b2154426cc492653d93ea6820c555def56235ba3aa5f8a3dccc6d9e23560",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="verify all onsets, controls and other dates against public range reads",
    )
    parser.add_argument(
        "--plates",
        type=Path,
        help="also write WebPs to a new directory (requires --fetch and Pillow)",
    )
    args = parser.parse_args()
    if args.plates and not args.fetch:
        parser.error("--plates requires --fetch")
    check(len(PINS) == 7, "missing data pins")
    for file, pin in PINS.items():
        actual = hashlib.sha256((ROOT / file).read_bytes()).hexdigest()
        check(actual == pin, f"{file}: input differs from reviewed data")
    config = read_json("masks.json")
    search = read_json("search_records.json")
    scenes = read_csv("scene_manifest.csv")
    records = read_csv("verified_timeseries.csv")
    pairs = read_csv("paired_pixels.csv")
    rows = read_csv("candidates.csv")
    candidates = {r["site"]: r for r in rows}
    check(
        len(candidates) == len(rows) == 2 and candidates.keys() == config["sites"].keys(),
        "candidate count",
    )
    footprints = {name: masks(site) for name, site in config["sites"].items()}
    kept = verify_dates(scenes, records, config, footprints)
    print("Manifest:", dict(Counter(r["role"] for r in scenes)))
    print(
        "Native pixel sizes in meters:",
        {
            tile: tuple(k for k in info if k != "epsg")
            for tile, info in config["native_grids"].items()
        },
    )
    audit_search(search)
    audit_catalog()
    for name, site in config["sites"].items():
        m = footprints[name]
        old = Affine(*site["reference"]) * (80, 80)
        new = Affine(*site["registered"]) * (80, 80)
        print(
            f"{name} detector minus reference center (x,y grid m): {new[0] - old[0]:+.2f}, {new[1] - old[1]:+.2f}"
        )
        result = geometry(site, m)
        result.update(
            eroded_cells=int(nd.binary_erosion(m["scar"]).sum()),
            dilated_cells=int(nd.binary_dilation(m["scar"]).sum()),
            lat_deg=site["lat"],
            lon_deg=site["lon"],
            dem_tile=site["dem_url"].split("/")[-1],
        )
        for k, v in result.items():
            check(candidates[name][k] == str(v), f"{name} inconsistent {k}")
        print(f"{name} {result}, true north {(-site['lon'] - 45):.2f}° clockwise from up")
        excluded = [r["utc"][:10] for r in scenes if r["site"] == name and r["role"] == "cloud"]
        print("  Rejected cloud dates:", len(excluded), *excluded)
    for grid in GRIDS:
        print(grid.upper())
        stats = summarize_pairs(pairs, grid, footprints)
        for name in config["sites"]:
            summary = describe(name, records, kept, grid, stats)
            bracket = search["stac"]["brackets_utc_inclusive"][name]
            check(
                [summary[k][:10] for k in ("last_pre_utc", "first_post_utc")] == bracket,
                "bracket dates changed",
            )
            for key, value in summary.items():
                check(candidates[name][key] == str(value), f"{name} inconsistent {key}")
    print(
        "LOCAL PASS: pinned inputs, masks, areas, dates, counts, pairs and summaries.", flush=True
    )
    if args.fetch:
        fetch(scenes, config, footprints, candidates, records, pairs, args.plates)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"FAIL: {exc}") from exc
