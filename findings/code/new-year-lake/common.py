"""Reading small windows of free satellite files. No login is needed.

Files are read straight from public storage, at most 2 at a time. Every window that has been read is
kept in the folder named by NEWYEAR_CACHE, or in `cache` beside this file. Delete it when you're done.
"""
import csv
import hashlib
import json
import os
import ssl
import urllib.request
from concurrent.futures import ThreadPoolExecutor

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "4")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "3")
os.environ.setdefault("GDAL_HTTP_TIMEOUT", "90")

import certifi
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT

SAFE = ssl.create_default_context(cafile=certifi.where())
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("NEWYEAR_CACHE") or os.path.join(HERE, "cache")
GRID = "EPSG:32618"  # UTM zone 18 north. Lengths at the lake are true to within 0.04%
MIDDLE = (508300, 8994800)  # the middle of the lake, metres east and north
SCENES = "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/"
RADAR = "https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/"
TOKEN = "https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-rtc"


def window(url, pixel, width_m, height_m, nodata, how=Resampling.average, middle=MIDDLE, name=None):
    """One rectangle of a file, averaged to square pixels, with missing pixels as NaN. North is up."""
    left, top = middle[0] - width_m / 2, middle[1] + height_m / 2
    width, height = round(width_m / pixel), round(height_m / pixel)
    key = hashlib.sha1(repr((name or url, left, top, pixel, width, height, how.name)).encode()).hexdigest()[:20]
    path = os.path.join(CACHE, key + ".npz")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        grid = dict(crs=GRID, transform=from_origin(left, top, pixel, pixel), width=width, height=height)
        address = url() if callable(url) else url
        with rasterio.open(address) as source, WarpedVRT(
            source, resampling=how, src_nodata=nodata, nodata=nodata, **grid
        ) as view:
            data = view.read(1).astype("float32")
        data[data == nodata] = np.nan
        np.savez_compressed(path, data=data)
    return np.load(path)["data"]


def read_json(url, name):
    path = os.path.join(CACHE, name + ".json")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(url, timeout=90, context=SAFE) as reply:
            data = json.load(reply)
        with open(path, "w") as file:
            json.dump(data, file)
    with open(path) as file:
        return json.load(file)


def colour(scene, band, pixel, width_m, height_m, middle=MIDDLE, how=Resampling.average):
    """One band of a Sentinel-2 picture, as the share of light sent back."""
    item = read_json(SCENES + scene, scene)
    return window(item["assets"][band]["href"], pixel, width_m, height_m, 0, how, middle) / 1e4


def radar(scene, pixel, width_m, height_m, middle=MIDDLE):
    """One Sentinel-1 radar picture (HH), as brightness in decibels."""
    def address():
        item = read_json(RADAR + scene, scene)
        with urllib.request.urlopen(TOKEN, timeout=90, context=SAFE) as reply:  # a free pass for anyone, not a login
            token = json.load(reply)["token"]
        return item["assets"]["hh"]["href"] + "?" + token
    data = window(address, pixel, width_m, height_m, -32768, Resampling.bilinear, middle, name=scene)
    return 10 * np.log10(np.where(data > 0, data, np.nan))


def two_at_a_time(work, items):
    with ThreadPoolExecutor(2) as pool:
        return list(pool.map(work, items))


def spread(values):
    """Typical scatter, little affected by a few bad points."""
    return 1.4826 * np.median(np.abs(values - np.median(values)))


def read_table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_table(name, rows):
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8") as file:
        table = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(rows)
