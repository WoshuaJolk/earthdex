#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Brian Jordan
"""Check the Knight Inlet measurements, finding and plates from the retained seeds.

Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1, Rasterio 1.5.2 (GDAL 3.12.2),
pyproj 3.8.0, Pillow 13.0.0, PyYAML and Shapely 2.2.0. Other raster or WebP
libraries may round differently. Keep the finding, assets and code together.
Use --fetch to remeasure from public data. Add --plates NEW_DIRECTORY for
byte comparison. Historical searches and trial outcomes are dated records.
"""

import argparse
import base64
import csv
import hashlib
import json
import math
import re
import time
import xml.etree.ElementTree as ET
import zlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from statistics import median
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import numpy as np
import rasterio as rio
import yaml
from pyproj import Geod, Proj, Transformer
from rasterio.enums import Resampling
from rasterio.transform import Affine
from rasterio.vrt import WarpedVRT
from rasterio.windows import Window, transform
from scipy import ndimage as nd

ROOT = Path(__file__).resolve().parent
BANDS = ("B02", "B03", "B04", "B08", "B11", "B12", "SCL")
ENV = {
    "GDAL_DISABLE_READDIR_ON_OPEN": "EMPTY_DIR",
    "GDAL_HTTP_TIMEOUT": "25",
    "GDAL_HTTP_MAX_RETRY": "3",
    "GDAL_HTTP_RETRY_DELAY": "1",
    "CPL_VSIL_CURL_ALLOWED_EXTENSIONS": ".tif",
    "GDAL_HTTP_MULTIRANGE": "YES",
}


SLUG = "knight-inlet-fjord-slope-change-2026"
FINDING = ROOT.parents[1] / (SLUG + ".md")
ASSETS = ROOT.parents[1] / "assets" / SLUG
PINS = {
    "candidates.csv": "32107f5a0c251cd7288c9c4df9befa518b3d32d154b764af15038634253c3cec",
    "paired_pixels.csv": "bfdf779f35d48f3f9cfb325259f812304e236db8684faa9472dc0290ae7044af",
    "scene_manifest.csv": "e502fdeea7a99ace574b3473d73857de69796e3022e9a108d8d7a5f836112bde",
    "shifts.csv": "ed5d1a35ce98ea1a215917a81c4c35d06d8923d506ef2a07fb9f267ed96f50c8",
    "verified_timeseries.csv": "28be366604d3f487a9701e28ab5f842b8e92f20f89de40045b6f2fc021eb6eed",
    "winter_gap.csv": "b4b2c20ce201a49a02ac56c4dcbd0984b72961f01cd42abd654e525343078ca5",
    "catalog_checks.json": "07208de65f1d697ae8c3aa21f2365e6f3134d78b1ffb6266a24d48c4b82aa172",
    "masks.json": "93453d97e11e8d217e4804a671574af43f5a6e93b8b03b365f4d5cb6f579c241",
    "search_records.json": "af31649b586468832e29e632607fab1ad1777cb9dfb837c88494a8ab1c482876",
}
PLATES = {
    "knight-2025-08-20-large.webp": "b8bad441ef573cbda7d1e741bf45ae4b219a4176ebb15efb8f976af35a098553",
    "knight-2025-08-20.webp": "1dd394d47d54ea49aca7bb42b59cf94677b8b468781bc9bfc4d462b2e56a8327",
    "knight-2026-01-20-large.webp": "18f52f537b3b6d31bd04098253b7ec1c23ea7c106fae4adc368dd97bdf76aa13",
    "knight-2026-01-20.webp": "8fb947fa3ba3daa6beb354d3a0d7ec76ecfa939f6c864b9e6886070fbe6913a6",
    "knight-2026-02-19-large.webp": "c14627497056fdb260cd52d260a60cfccf6476370f93face7d205b0c892e5e59",
    "knight-2026-02-19.webp": "4c806fa0f51ebfb0a86f383e41f2ee6eed288acd0972ca05ac4965aa4a1b75b2",
    "knight-2026-05-07-large.webp": "17be25317099471ef456088bd3b46d28774abffe6233f0d950c0d2cd50737b95",
    "knight-2026-05-07.webp": "cecf1ef645055b244c52c7ffc585c584caf79bb0d9723ac2c3d8878c17d2517c",
    "knight-2026-08-20-large.webp": "8475020cf52f542f5fc1a8aa2a24c90e50db2f50ecdc10a3bd3127a837ab5eb0",
    "knight-2026-08-20.webp": "a839d585ed9afb8aa5ca05b52d6a38b03f220ee7f6f049ceb3a22098d74de46e",
}
DOCUMENT = "a1076cb01f0e196f611f4d4debd0c1b9932cbcb21b789f8febf132f74e502486"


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
    m = {k: unpack(v) for k, v in site["masks"].items()}
    seed = m["seed"]
    lab, _ = nd.label(seed)
    scar = min(
        (lab == i for i, count in enumerate(np.bincount(lab.ravel())) if i and count >= 30),
        key=lambda c: math.hypot(np.where(c)[0].mean() - 80, np.where(c)[1].mean() - 80),
    )
    opened = nd.binary_opening(seed, structure=np.ones((2, 2)))
    groups, _ = nd.label(nd.binary_dilation(opened, iterations=2))
    nz = groups[scar & (groups > 0)]
    group = int(np.bincount(nz).argmax()) if nz.size else 1
    detector = (groups == group) & seed
    ring = nd.binary_dilation(scar, iterations=14) & ~nd.binary_dilation(scar, iterations=4) & ~seed
    check(
        detector.sum() == 260 and scar.sum() == 261 and (scar ^ detector).sum() == 1,
        "detector/verification mismatch",
    )
    for name, value in [("scar", scar), ("ring", ring), ("detector", detector)]:
        check(np.array_equal(value, m[name]), f"inconsistent {name} geometry")
    return m


def terrain(site, direct=False):
    h, w = site["sector_shape"]
    win = Window(*site["window"])
    check(site["dem_resampling"] == "bilinear", "DEM interpolation")
    affine = site["sector_affine"]
    if direct:
        win, h, w, affine = None, 160, 160, site["registered"]
    with rio.Env(**ENV), rio.open(site["dem_url"]) as src:
        check(
            src.crs.to_epsg() == site["dem_epsg"] and src.transform == Affine(*site["dem_affine"]),
            "DEM grid drift",
        )
        with WarpedVRT(
            src,
            crs="EPSG:3413",
            transform=Affine(*affine),
            width=w,
            height=h,
            resampling=Resampling.bilinear,
            tolerance=0.125,
            nodata=-9999.0,
        ) as vrt:
            return vrt.read(1, window=win).astype(np.float32)


def read_band(scene, band, config):
    site = config["sites"][scene["site"]]
    native = config["native_grids"][scene["tile"]]
    size = "10" if band in BANDS[:4] else "20"
    url = scene["cog_root"] + "/" + band + ".tif"
    resamp = Resampling.nearest if band == "SCL" else Resampling.bilinear
    with rio.Env(**ENV), rio.open(url) as src:
        check(
            src.crs.to_epsg() == native["epsg"] and src.transform == Affine(*native[size]),
            f"native grid drift {url}",
        )
        with WarpedVRT(
            src,
            crs="EPSG:3413",
            transform=Affine(*site["registered"]),
            width=160,
            height=160,
            resampling=resamp,
            tolerance=1e-7,
        ) as vrt:
            return vrt.read(1)


def difference(a, b):
    return (a - b) / np.maximum(a + b, 0.0001)


def shade(dem, scene, site):
    valid = np.isfinite(dem) & (dem > -500) & (dem < 9000)
    z = np.where(valid, dem, 0).astype(np.float32)
    az = math.radians(float(scene["sun_az_deg"]) - site["lon"] - 45.0)
    el = math.radians(max(2.0, float(scene["sun_el_deg"])))
    dc, dr = math.sin(az), -math.cos(az)
    dy, dx = np.gradient(z, 10.0)
    norm = 1.0 / np.sqrt(1.0 + dx * dx + dy * dy)
    cosine = -dx * norm * (dc * math.cos(el)) - dy * norm * (dr * math.cos(el)) + norm * math.sin(el)
    shadow = cosine < 0.10
    h, w = z.shape
    for r in np.r_[1:25, 26:80:2, 84:200:4, 208:351:8]:
        x, y = round(dc * r), round(dr * r)
        if abs(x) >= w or abs(y) >= h:
            continue
        u, v = max(0, -x), min(w, w - x)
        a, b = max(0, -y), min(h, h - y)
        off = np.s_[a + y : b + y, u + x : v + x]
        rise = 10.0 * math.hypot(x, y) * math.tan(el)
        shadow[a:b, u:v] |= valid[off] & ((z[off] - z[a:b, u:v]) > rise)
    return shadow


def measure(scene, raw, dem, site, m):
    scar, ring = m["scar"], m["ring"]
    core = nd.binary_erosion(scar)
    scl = raw["SCL"]
    blue, green, red, nir, sw1, sw2 = bands = [
        np.where(raw[b] > 0, raw[b].astype(np.float32) * 0.0001, np.nan) for b in BANDS[:-1]
    ]
    finite = np.all(np.isfinite(bands), axis=0) & ((red > 0.001) | (nir > 0.001))
    cloud = nd.binary_dilation(np.isin(scl, [8, 9, 10]) | ((blue > 0.35) & (sw1 > 0.25)), iterations=6)
    cloud |= nd.binary_dilation(np.isin(scl, [2, 3]), iterations=3) | (scl <= 1)
    ndsi = difference(green, sw1)
    ice = (scl == 11) | (ndsi > 0.20) | ((blue > 0.24) & (sw1 < 0.20)) | ((green > 0.26) & (ndsi > 0.10))
    snow = nd.binary_dilation(ice, iterations=2)
    water = ((scl == 6) | ((difference(green, nir) > 0.15) & (nir < 0.12) & (sw1 < 0.08))) & ~ice
    clear = finite & ~(cloud | snow | water | shade(dem, scene, site))
    selected = clear & scar
    ring_clr = clear & ring
    ndvi = difference(nir, red)
    vals = {"ndvi": ndvi, "nbr": difference(nir, sw2), "bsi": difference(sw1 + red, nir + blue), "red": red}
    scale = float(Proj(3413).get_factors(site["lon"], site["lat"]).meridional_scale)
    to_scl6 = ""
    if (scl == 6).any():
        dists = nd.distance_transform_edt(scl != 6, sampling=(10.0, 10.0))
        to_scl6 = f"{float(dists[scar].min()) / scale:.1f}"
    result = {
        "site": scene["site"],
        "date": scene["utc"][:10],
        "id": scene["id"],
        "role": scene["role"],
        "scar_cells": int(scar.sum()),
        "scar_clear": int(selected.sum()),
        "ring_cells": int(ring.sum()),
        "ring_clear": int(ring_clr.sum()),
        "snow": int(snow[scar].sum()),
        "cloud": int(cloud[scar].sum()),
        "finite_ndvi": int(np.isfinite(ndvi[scar]).sum()),
        "scl_cloud": int(np.isin(scl[scar], [8, 9, 10]).sum()),
        "scl_land": int(np.isin(scl[scar], [4, 5]).sum()),
        "to_scl6_horiz_m": to_scl6,
    }
    for nm, mk in [("scar", scar), ("clear", selected), ("ring", ring_clr), ("core", core)]:
        for f, a in vals.items():
            v = float(np.nanmedian(a[mk])) if mk.any() else float("nan")
            result[nm + "_" + f] = f"{v:.6f}"
    return result, (clear, ndvi)


def save_plate(directory, stem, raw):
    from PIL import Image

    rgb = np.stack([raw[b] for b in ("B04", "B03", "B02")], axis=2).astype(np.float32) * 0.0001
    # Same monotone stretch for all channels and dates. Reserve headroom for interpolation.
    disp = 18 + 214 * (np.arcsinh(10 * rgb) / np.arcsinh(14.0)) ** 0.8
    disp[(rgb == 0).any(axis=2)] = 18
    check(disp.max() < 250, "optical range")
    im = Image.fromarray(np.rint(disp).astype(np.uint8))
    for suffix, size in [("", 320), ("-large", 480)]:
        pic = im.resize((size, size), Image.Resampling.BICUBIC)
        check(all(0 < lo <= hi < 255 for lo, hi in pic.getextrema()), "clipped display")
        pic.save(directory / (stem + suffix + ".webp"), lossless=True, method=4)


def terrain_stats(site, scar, load):
    scale = Proj(3413).get_factors(site["lon"], site["lat"]).meridional_scale
    stats = {}
    for direct in (True, False):
        z = load(site, direct)
        check(np.isfinite(z).all() and z.min() > -500, "incomplete elevation grid")
        angle = np.degrees(np.arctan(np.hypot(nd.sobel(z, axis=0), nd.sobel(z, axis=1)) * scale / 80))
        for q in (50, 90):
            key = ("crop_" if direct else "") + f"slope_p{q}_deg"
            stats[key] = f"{np.percentile(angle[scar], q):.1f}"
    return z, stats


def comparisons(config, arrays, masks):
    pairs, shifts = [], []
    for test in config["pair_defs"]:
        tile = test.get("tile", "retained")
        c0, n0 = arrays[test["first"], tile]
        c1, n1 = arrays[test["last"], tile]
        for zone in ("scar", "ring"):
            eligible = masks[zone] & c0
            for i in np.flatnonzero(eligible & c1):
                pairs.append(
                    {
                        "test": test["name"],
                        "site": test["site"],
                        "zone": zone,
                        "cell": str(i),
                        "first_date": test["first"],
                        "last_date": test["last"],
                        "first": f"{n0.flat[i]:.9f}",
                        "last": f"{n1.flat[i]:.9f}",
                    }
                )
            if test["first"] == "2025-08-20":
                # The ring and scar are interior, so no shifted cell crosses the image edge.
                check(not eligible[[0, -1], :].any() and not eligible[:, [0, -1]].any(), "shift boundary")
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        keep = eligible & np.roll(c1, (dy, dx), axis=(0, 1))
                        delta = (np.roll(n1, (dy, dx), axis=(0, 1)) - n0)[keep]
                        shifts.append(
                            {
                                "zone": zone,
                                "dx": str(dx),
                                "dy": str(dy),
                                "n": str(keep.sum()),
                                "median_delta": f"{np.median(delta):.6f}",
                                "below": str((delta < -0.35).sum()),
                            }
                        )
    return pairs, shifts


def replay(config, m, scenes, gap, plates, load_band=read_band, load_dem=terrain):
    site = config["sites"]["KnightInlet"]
    dem, slopes = terrain_stats(site, m["scar"], load_dem)
    arrays, records = {}, []
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs = [{b: pool.submit(load_band, row, b, config) for b in BANDS} for row in scenes]
        gap_jobs = [pool.submit(load_band, row, "SCL", config) for row in gap]
        for row, job in zip(scenes, jobs, strict=True):
            data = {b: f.result() for b, f in job.items()}
            r, px = measure(row, data, dem, site, m)
            records.append({k: str(v) for k, v in r.items()})
            arrays[r["date"], row["tile"]] = px
            if row["role"] != "overlap":
                arrays[r["date"], "retained"] = px
                stem = config["plate_dates"].get("KnightInlet:" + r["date"])
                if stem and plates:
                    save_plate(plates, stem, data)
        for row, job in zip(gap, gap_jobs, strict=True):
            count = np.isin(job.result()[m["scar"]], [8, 9, 10]).sum()
            check(count == int(row["cloud_cells"]), "winter SCL drift " + row["id"])
    pairs, shifts = comparisons(config, arrays, m)
    return records, pairs, shifts, slopes


def download(url):
    req = Request(url, headers={"User-Agent": "Knight-Inlet-reproduction/1.0"})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=35) as response:
                return response.read()
        except (URLError, TimeoutError, ConnectionError) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError) and exc.code not in (502, 503, 504)):
                raise OSError(f"{url} failed: {exc}") from exc
            print(f"Retrying {url.split('?')[0]} after {exc}", flush=True)
            time.sleep(2 ** (attempt + 1))


def verify_stac(rows, config):
    url = "https://earth-search.aws.element84.com/v1/search?collections=sentinel-2-l2a&limit=20&ids="
    for start in range(0, len(rows), 18):
        part = rows[start : start + 18]
        fs = json.loads(download(url + ",".join(r["id"] for r in part)))["features"]
        by_id = {f["id"]: f for f in fs}
        check(len(part) == len(fs) == len(by_id), "STAC batch size")
        for row in part:
            f = by_id[row["id"]]
            p = f["properties"]
            grid = config["native_grids"][row["tile"]]
            expected = {
                "utc": p["datetime"],
                "tile": p["grid:code"][5:],
                "sun_az_deg": p["view:sun_azimuth"],
                "sun_el_deg": p["view:sun_elevation"],
                "tile_cloud_pct": p["eo:cloud_cover"],
                "boa_applied": str(p["earthsearch:boa_offset_applied"]).lower(),
                "stac_url": next(i["href"] for i in f["links"] if i["rel"] == "self"),
            }
            for k, v in expected.items():
                check(row[k] == str(v), f"{row['id']} STAC {k} changed")
            check(row["boa_applied"] == "true" and row["offset_applied_here"] == "0", "BOA offset")
            for key, band in zip(
                ("blue", "green", "red", "nir", "swir16", "swir22", "scl"), BANDS, strict=True
            ):
                a = f["assets"][key]
                check(a["href"] == row["cog_root"] + "/" + band + ".tif", "asset URL")
                spacing = "10" if band in BANDS[:4] else "20"
                check(
                    p["proj:epsg"] == grid["epsg"] and a["proj:transform"][:6] == grid[spacing], "STAC grid"
                )
                if key != "scl":
                    b = a["raster:bands"][0]
                    check(
                        float(row["scale"]) == b["scale"] == 0.0001 and b["offset"] == -0.1,
                        "reflectance scale",
                    )
    print(f"STAC matched metadata for {len(rows)} items and seven assets per item.", flush=True)


def verify_bc(cat, site, scar):
    import shapely
    from shapely.geometry import Point, Polygon, shape

    def features(src):
        response = json.loads(download(src["url"]))
        check(response["crs"]["properties"]["name"].endswith("3005"), "BC projection")
        result = response["features"]
        check(response.get("numberMatched", len(result)) == len(result), "BC response truncated")
        return result

    w = cat["wfs"]
    for key, src in w["layers"].items():
        hits = int(ET.fromstring(download(src["url"])).attrib["numberMatched"])
        check(hits == src["hits"], "WFS count changed " + key)
    project = Transformer.from_crs(3413, 3005, always_xy=True).transform
    point = Point(*Transformer.from_crs(4326, 3005, always_xy=True).transform(site["lon"], site["lat"]))
    tf = Affine(*site["registered"])
    footprint = shapely.union_all(
        [
            Polygon([project(*(tf * (x + i, y + j))) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))])
            for y, x in zip(*np.where(scar))
        ]
    )
    (park,) = features(w["park"])
    check(
        park["properties"]["CONSERVANCY_AREA_NAME"] == w["park"]["name"]
        and park["properties"]["ESTABLISHMENT_DATE"][:10] == w["park"]["established"]
        and shape(park["geometry"]).contains(footprint)
        and w["park"]["cells"] == scar.sum(),
        "conservancy containment",
    )
    cuts = w["cutblocks"]
    blocks = features(cuts)
    nearest = min(blocks, key=lambda a: shape(a["geometry"]).distance(footprint))
    g = shape(nearest["geometry"])
    check(
        len(blocks) == cuts["count"]
        and nearest["properties"]["VCCB_SYSID"] == cuts["nearest_id"]
        and round(g.distance(footprint) / 1000, 3) == cuts["scar_edge_km"]
        and round(g.distance(point) / 1000, 3) == cuts["point_km"],
        "cutblock edge",
    )
    permits = {}
    for f in features(w["permits"]):
        p = f["properties"]
        permits[p["CUTTING_PERMIT_ID"]] = {
            "tenure": p["FOREST_FILE_ID"],
            "expired": p["CURRENT_EXPIRY_DATE_CALC"][:10],
            "point_km": round(shape(f["geometry"]).distance(point) / 1000, 2),
        }
    check(permits == w["permits"]["records"], "permit geometry or dates")
    names = {f["properties"]["name"]: f["geometry"]["coordinates"] for f in features(cat["names"])}
    for key, p in cat["names"]["places"].items():
        check(names[key] == p["xy"], "name position changed " + key)
    print("BC polygons, permits, names and layer counts matched.", flush=True)


def survey(search):
    covered = [s for s in search["sectors"] if "error" not in s]
    objs = search["objects"]
    counts = Counter(o["disposition"] for o in objs)
    check(
        Counter(o["sector"] for o in objs) == Counter({s["name"]: s["n_candidates_raw"] for s in covered}),
        "raw counts",
    )
    for n, o in enumerate(objs, 1):
        check(o["rank"] == n, "rank order")
        if o["disposition"] == "merged":
            check(
                0 < o["into"] < n
                and o["distance_m"] < 500
                and objs[o["into"] - 1]["disposition"] != "merged",
                "merge",
            )
    check(
        counts
        == {
            "known": 1,
            "visual reject": 18,
            "unreviewed": 1,
            "secondary": 7,
            "withheld": 1,
            "featured": 1,
            "merged": 5,
        },
        "disposition",
    )
    trials = search["trials"]
    pos = search["controls"]
    check(
        all(p["recovered"] and p["dist_to_truth_km"] <= 3 and not p["n_false_positives"] for p in pos),
        "controls",
    )
    inj = [x for t in trials.values() for x in t["injections"]]
    neg = [x for t in trials.values() for x in t["windows"]]
    check(
        all(x["recovered"] == (x.get("offset_m") is not None and x["offset_m"] <= 200) for x in inj),
        "injection radius",
    )
    stats = dict(
        **search["cuts"],
        sectors=len(search["sectors"]),
        covered=len(covered),
        area=f"{sum(x['eligible_clear_km2'] for x in covered):,.2f}",
        raw=len(objs),
        kept=len(objs) - counts["merged"],
        targets=len(pos),
        injections=len(inj),
        recovered=sum(x["recovered"] for x in inj),
        windows=len(neg),
        triggered=sum(x["false_trigger"] for x in neg),
    )
    print("Regional records", stats, dict(counts))
    (featured,) = [o for o in objs if o["disposition"] == "featured"]
    return stats, featured


def summarize(site, m, records, pairs, shifts, slopes, config, scenes):
    tf = Affine(*site["registered"])
    check(tf == transform(Window(*site["window"]), Affine(*site["sector_affine"])), "crop affine")
    y, x = np.where(m["detector"])
    xy = tf * (round(x.mean(), 2) + 0.5, round(y.mean(), 2) + 0.5)
    lon, lat = Transformer.from_crs(3413, 4326, always_xy=True).transform(*xy)
    check((round(lon, 5), round(lat, 5)) == (site["lon"], site["lat"]), "detector center")
    factors = Proj(3413).get_factors(site["lon"], site["lat"])
    scale = factors.meridional_scale
    result = dict(
        site="KnightInlet",
        lat_deg=site["lat"],
        lon_deg=site["lon"],
        dem_tile=site["dem_url"].split("/")[-1],
        width_m=round(160 * tf.a / scale),
        north_deg=f"{(-factors.meridian_convergence) % 360:.2f}",
        eroded_cells=nd.binary_erosion(m["scar"]).sum(),
        dilated_cells=nd.binary_dilation(m["scar"]).sum(),
        ring_cells=m["ring"].sum(),
        **slopes,
    )
    for mask in ("detector", "scar"):
        n = m[mask].sum()
        result[mask + "_cells"] = n
        result[mask + "_horizontal_km2"] = f"{n * abs(tf.determinant) / scale**2 / 1e6:.5f}"
    periods = {k: [r for r in records if r["role"] == k] for k in ("before", "after")}
    pre, post = periods["before"][-1], periods["after"][0]
    utcs = {row["id"]: row["utc"] for row in scenes}
    result.update(last_pre_utc=utcs[pre["id"]], first_post_utc=utcs[post["id"]])
    result.update(
        last_pre=pre["date"],
        first_post=post["date"],
        last_post=periods["after"][-1]["date"],
        days=(date.fromisoformat(post["date"]) - date.fromisoformat(pre["date"])).days,
        snow_buffered=post["snow"],
        clear_first=post["scar_clear"],
        red_ratio=f"{float(post['scar_red']) / float(pre['scar_red']):.2f}",
    )
    for role, series in periods.items():
        result[role + "_dates"] = len(series)
        for col in ("scar_ndvi", "clear_ndvi", "ring_ndvi", "core_ndvi", "scar_nbr"):
            result[col + "_" + role] = f"{median(float(x[col]) for x in series):.4f}"
        for col in ("scar_red", "ring_red", "scar_ndvi", "clear_ndvi"):
            result["endpoint_" + col + "_" + role] = (
                f"{float((pre if role == 'before' else post)[col]):.4f}"
            )
    by_date = {r["date"]: r for r in periods["after"]}
    for dt in ("2026-05-07", result["last_post"]):
        result["core_" + dt] = f"{float(by_date[dt]['core_ndvi']):.4f}"
    d = [float(r["to_scl6_horiz_m"]) for r in periods["after"]]
    result.update(
        water_min_m=min(d),
        water_median_m=median(d),
        water_max_m=max(d),
        within_50_m=sum(i <= 50 for i in d),
    )
    check({i["test"] for i in pairs} == {d["name"] for d in config["pair_defs"]}, "pair definitions")
    for p in config["pair_defs"]:
        for zone in ("scar", "ring"):
            px = [r for r in pairs if r["test"] == p["name"] and r["zone"] == zone]
            ids = [int(r["cell"]) for r in px]
            check(
                len(set(ids)) == len(ids) and all(0 <= i < m[zone].size and m[zone].flat[i] for i in ids),
                "paired geometry",
            )
            check(
                all((r["first_date"], r["last_date"]) == (p["first"], p["last"]) for r in px),
                "paired dates",
            )
            diff = [float(r["last"]) - float(r["first"]) for r in px]
            key = p["name"] + "_" + zone
            result[key + "_n"] = len(px)
            result[key + "_delta"] = f"{median(diff):.4f}"
            result[key + "_below"] = sum(x < -0.35 for x in diff)
            if p["first"] == "2025-08-20":
                subset = {(int(s["dx"]), int(s["dy"])): s for s in shifts if s["zone"] == zone}
                check(set(subset) == {(i, j) for i in range(-1, 2) for j in range(-1, 2)}, "shift grid")
                zero = subset[0, 0]
                check(
                    int(zero["n"]) == len(px)
                    and int(zero["below"]) == result[key + "_below"]
                    and abs(float(zero["median_delta"]) - median(diff)) < 1e-6,
                    "unshifted comparison",
                )
                values = [float(r["median_delta"]) for r in subset.values()]
                result[zone + "_shift_min"] = f"{min(values):.4f}"
                result[zone + "_shift_max"] = f"{max(values):.4f}"
    return {k: str(v) for k, v in result.items()}


def verify_numbers(text, expected, label):
    # Check the sequence, including repeats, signs, denominators and order.
    plain = re.sub(r"https?://[^ )]+", "", str(text))
    actual = re.findall(r"−?[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?", plain)
    target = [str(x).replace("-", "−") for x in expected]
    check(actual == target, f"{label} numeric mismatch, expected {target}, got {actual}")


def verify_article(s, scenes, config, m, cat, stats, featured):
    _, header, body = FINDING.read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(header)
    check(meta["id"] == SLUG and meta.get("batch_count", 1) == 1 and meta["status"] == "candidate", "scope")
    check(meta["known_check"]["date"] == cat["checked"], "catalog date")
    check(meta["observed_dates"] == [x["utc"][:10] for x in scenes if x["role"] != "overlap"], "date list")
    check(meta["identifiers"] == [x["id"] for x in scenes] + [Path(s["dem_tile"]).stem], "asset IDs")
    check(
        {f["path"] for f in meta["reproduce"]["files"]}
        == {f"findings/code/{SLUG}/{k}" for k in [*PINS, "reproduce.py"]},
        "attachment list",
    )
    check(all(meta["coords"][k] == float(s[k]) for k in ("lat_deg", "lon_deg")), "coordinates")
    check(
        featured["n_px"] == int(s["detector_cells"])
        and featured["follow_up_cells"] == int(s["scar_cells"])
        and featured["horizontal_km2"] == float(s["detector_horizontal_km2"])
        and featured["follow_up_km2"] == float(s["scar_horizontal_km2"]),
        "survey footprint",
    )
    images = meta["images"]
    check(images["width_m"] == int(s["width_m"]), "ground width")
    h, w = m["scar"].shape
    verify_numbers(
        images["figure_caption"],
        [f"{images['width_m']:,}", f"{w * 10:,}", 3413, s["north_deg"], w, h, 2025, 2026],
        "caption",
    )
    y, x = np.where(m["scar"])
    boxes = meta["viewer_data"]["highlights"][0]["boxes"]
    names = set()
    for fig in images["figures"]:
        dt = fig["detail"].split()[-1]
        stem = config["plate_dates"]["KnightInlet:" + dt]
        for field, ext in (("src", ".webp"), ("large", "-large.webp")):
            fn = stem + ext
            check(fig[field] == f"findings/assets/{SLUG}/{fn}", "frame date or location")
            names.add(fn)
        ((left, top, bw, bh),) = boxes[fig["label"]]
        check(
            x.min() >= left * w / 100
            and x.max() + 1 <= (left + bw) * w / 100
            and y.min() >= top * h / 100
            and y.max() + 1 <= (top + bh) * h / 100,
            "incomplete highlight",
        )
    check(names == set(PLATES) and 2 * len(images["figures"]) == len(names), "figure list")
    begin, end, last = [date.fromisoformat(s[k]) for k in ("last_pre", "first_post", "last_post")]
    winter = [begin.day, end.day, end.year]
    verify_numbers(meta["claim"], [2, s["scar_horizontal_km2"], *winter], "claim")
    aug = "Knight_Aug25_Aug26_"
    verify_numbers(
        meta["summary_rows"],
        [
            *winter,
            s["days"],
            s["scar_horizontal_km2"],
            s["scar_cells"],
            s["scar_ndvi_before"],
            s["scar_ndvi_after"],
            s["before_dates"],
            s["after_dates"],
            20,
            s[aug + "scar_delta"],
            s[aug + "ring_delta"],
        ],
        "summary",
    )
    to_ll = Transformer.from_crs(3005, 4326, always_xy=True).transform
    landmarks = []
    for key in ("Bald Peak", "Herries Point", "Tsukola Point", "Kwalate Point"):
        p = cat["names"]["places"][key]
        bearing, _, d = Geod(ellps="WGS84").inv(float(s["lon_deg"]), float(s["lat_deg"]), *to_ll(*p["xy"]))
        check(round(d / 1000, 5) == p["km"] and round(bearing % 360, 4) == p["bearing"], "geodesic " + key)
        landmarks.append(f"{d / 1000:.2f}")
        if key == "Herries Point":
            landmarks.append(round(bearing % 360))
    log = cat["dated_records"]
    osm, com, ed = log["osm"], log["comcat"], log["earthdex"]
    verify_numbers(
        meta["known_check"]["sources"],
        [
            *landmarks,
            osm["built"],
            osm["radius_m"],
            com["radius_km"],
            2024,
            com["landslides"],
            2026,
            ed["matches"],
            ed["existing"],
            ed["km"],
        ],
        "searches",
    )
    wfs = cat["wfs"]
    permits = wfs["permits"]["records"]
    check(all(p["expired"] < s["last_pre"] for p in permits.values()), "permit expiry")
    check(
        all(
            not row["hits"] for k, row in wfs["layers"].items() if "AUTH" not in k and "TREATMENT" not in k
        ),
        "forestry or fire hit",
    )
    # Compute the three printed rows from the four paired comparisons.
    comparison = []
    for test, dt in [
        ("Onset_10UCB", [*winter, 10]),
        ("Onset_9UYS", [*winter, 9]),
        ("Knight_Aug25_Aug26", [20, 2025, 20, 2026]),
    ]:
        comparison.extend(dt)
        for zone in ("scar", "ring"):
            comparison.extend([s[test + "_" + zone + "_delta"], s[test + "_" + zone + "_n"]])
    expected = [
        *winter,
        last.day,
        20,
        stats["min_slope_deg"],
        stats["min_group"],
        stats["targets"],
        stats["targets"],
        stats["recovered"],
        stats["injections"],
        stats["triggered"],
        stats["windows"],
        stats["sectors"],
        stats["covered"],
        stats["area"],
        stats["merge_m"],
        stats["raw"],
        stats["kept"],
        s["before_dates"],
        s["after_dates"],
        s["lat_deg"],
        s["lon_deg"].lstrip("-"),
        s["detector_cells"],
        s["detector_horizontal_km2"],
        s["scar_cells"],
        s["scar_horizontal_km2"],
        s["scar_ndvi_before"],
        s["scar_ndvi_after"],
        s["ring_ndvi_before"],
        s["ring_ndvi_after"],
        *comparison,
        end.day,
        10,
        s["snow_buffered"],
        s["clear_first"],
        s["scar_cells"],
        s["days"],
        s["red_ratio"],
        s["endpoint_scar_red_before"],
        s["endpoint_scar_red_after"],
        s["endpoint_ring_red_before"],
        s["endpoint_ring_red_after"],
        s[aug + "scar_below"],
        s[aug + "scar_n"],
        s[aug + "ring_below"],
        s[aug + "ring_n"],
        -0.35,
        1,
        s["scar_shift_min"],
        s["scar_shift_max"],
        s["core_2026-05-07"],
        7,
        s["core_" + s["last_post"]],
        last.day,
        round(float(s["crop_slope_p50_deg"])),
        30,
        s["slope_p50_deg"],
        90,
        s["slope_p90_deg"],
        s["crop_slope_p50_deg"],
        s["crop_slope_p90_deg"],
        s["water_min_m"],
        s["water_max_m"],
        s["water_median_m"],
        s["within_50_m"],
        s["after_dates"],
        50,
        wfs["park"]["cells"],
        s["scar_cells"],
        9,
        10,
        wfs["half_width_m"] // 1000,
        wfs["cutblocks"]["scar_edge_km"],
        45,
        permits["824"]["point_km"],
        permits["840"]["point_km"],
    ]
    verify_numbers(body, expected, "body and results table")
    check(hashlib.sha256(FINDING.read_bytes()).hexdigest() == DOCUMENT, "finding text changed")
    print(
        f"Verified {len(expected)} numeric tokens in body and table, plus metadata, names, summaries and highlights."
    )


def check_pins(folder, pins):
    for name, digest in pins.items():
        check(
            hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest, name + " SHA-256 mismatch"
        )


def match_table(name, expected, actual):
    check(len(actual) == len(expected), name + " count")
    for i, (a, b) in enumerate(zip(expected, actual, strict=True), 1):
        check(a == b, f"{name} row {i} differs: {a} versus {b}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fetch", action="store_true", help="check live metadata, raster windows and BC geometry"
    )
    parser.add_argument("--plates", type=Path, help="rebuild and compare all frames in a fresh directory")
    args = parser.parse_args()
    if args.plates and not args.fetch:
        parser.error("--plates requires --fetch")
    check_pins(ROOT, PINS)
    check_pins(ASSETS, PLATES)
    check({p.name for p in ASSETS.iterdir()} == set(PLATES), "unexpected asset")
    config = read_json("masks.json")
    site = config["sites"]["KnightInlet"]
    m = masks(site)
    cat = read_json("catalog_checks.json")
    stats, featured = survey(read_json("search_records.json"))
    scenes = read_csv("scene_manifest.csv")
    gap = read_csv("winter_gap.csv")
    records = read_csv("verified_timeseries.csv")
    pairs = read_csv("paired_pixels.csv")
    shifts = read_csv("shifts.csv")
    (candidate,) = read_csv("candidates.csv")
    check([r["role"] for r in scenes] == ["before"] * 14 + ["after"] * 14 + ["overlap"] * 2, "date roles")
    dates = [s["utc"][:10] for s in scenes[:28]]
    check(dates == sorted(set(dates)) and len({x["id"] for x in scenes + gap}) == 52, "unique acquisitions")
    check(len(gap) == 22 and all(dates[13] < s["utc"][:10] < dates[14] for s in gap), "winter gap")
    check(Counter(s["utc"][:10] for s in gap) == {s["utc"][:10]: 2 for s in gap}, "winter overlap")
    for sc, row in zip(scenes, records, strict=True):
        check(
            sc["id"] == row["id"] and sc["utc"][:10] == row["date"] and sc["role"] == row["role"],
            "date metadata",
        )
        for zone in ("scar", "ring"):
            check(
                0 <= int(row[zone + "_clear"]) <= int(row[zone + "_cells"]) == m[zone].sum(), "cell count"
            )
    slopes = {k: v for k, v in candidate.items() if "slope_p" in k}
    summary = summarize(site, m, records, pairs, shifts, slopes, config, scenes)
    match_table("summary", [candidate], [summary])
    verify_article(summary, scenes, config, m, cat, stats, featured)
    print("Measurements", json.dumps(summary, sort_keys=True))
    print(f"LOCAL PASS: {len(PINS)} inputs, {len(PLATES)} images, {len(pairs)} paired rows.", flush=True)
    if args.fetch:
        if args.plates:
            args.plates.mkdir(parents=True, exist_ok=False)
        verify_stac(scenes + gap, config)
        verify_bc(cat, site, m["scar"])
        ts, px, offsets, terrain_values = replay(config, m, scenes, gap, args.plates)
        match_table("measurements", records, ts)
        match_table("paired cells", pairs, px)
        match_table("shifts", shifts, offsets)
        rebuilt = summarize(site, m, ts, px, offsets, terrain_values, config, scenes)
        match_table("live summary", [candidate], [rebuilt])
        verify_article(rebuilt, scenes, config, m, cat, stats, featured)
        if args.plates:
            check({p.name for p in args.plates.iterdir()} == set(PLATES), "rebuilt set")
            for fn in PLATES:
                check(
                    (ASSETS / fn).read_bytes() == (args.plates / fn).read_bytes(),
                    fn + " regenerated bytes differ",
                )
            print(f"Matched all {len(PLATES)} WebPs byte for byte.")
        print(
            "FETCH PASS: 30 multispectral windows, 22 interim SCL windows, both DEM warps and every result row."
        )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        raise SystemExit(f"FAIL: {exc}") from exc
