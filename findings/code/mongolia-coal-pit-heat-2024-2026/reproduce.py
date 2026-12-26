"""Heat at two open pits in eastern Mongolia, from Sentinel-2 and Landsat 8/9.

Run: python3 reproduce.py            (about 2 minutes, no login)
Needs: numpy, requests, rasterio

Hot pixel (20 m), Sentinel-2 bands 12, 11 and 8A as reflectance:
  HOTMAP test (Murphy et al. 2016), plus (b12 - b11) * sin(sun height) >= 0.10
  An image counts as hot when it has 3 or more hot pixels within a 2 km square.
Landsat: hottest surface temperature within 0.9 km, against the median 1.4 to 2 km away.
"""
import csv, os, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_TIMEOUT="30", GDAL_HTTP_MAX_RETRY="3", GDAL_HTTP_USERAGENT="geo-check")
import rasterio
from rasterio.warp import transform
from rasterio.windows import Window

HERE = pathlib.Path(__file__).parent
S2 = "https://earth-search.aws.element84.com/v1/search"
PC = "https://planetarycomputer.microsoft.com/api/"
PIT = {"A": (46.387, 114.000), "B": (45.751, 115.724)}


def items(url, collection, ids):
    out = {}
    for i in range(0, len(ids), 40):
        r = requests.post(url, json={"collections": [collection], "ids": ids[i:i + 40], "limit": 100}, headers={"User-Agent": "geo-check"}, timeout=60)
        r.raise_for_status()
        out.update({f["id"]: f for f in r.json()["features"]})
    return out


def read(url, lat, lon, n):
    with rasterio.open(url) as s:
        x, y = transform("EPSG:4326", s.crs, [lon], [lat])
        r, c = s.index(x[0], y[0])
        return s.read(1, window=Window(c - n, r - n, 2 * n, 2 * n)).astype("f4")


def hot_pixels(item, lat, lon):
    p, a, e = item["properties"], item["assets"], 1e-3
    offset = 0 if p.get("earthsearch:boa_offset_applied") or float(p.get("s2:processing_baseline", "0")) < 4 else -0.1
    b12, b11, b8 = (read(a[k]["href"], lat, lon, 52) * 1e-4 + offset for k in ("swir22", "swir16", "nir08"))
    hotmap = ((b12 / np.maximum(b11, e) >= 1.4) & (b12 / np.maximum(b8, e) >= 1.4) & (b12 >= .15)) | ((b11 / np.maximum(b8, e) >= 2) & (b11 >= .5) & (b12 >= .5))
    return int((hotmap & ((b12 - b11) * np.sin(np.radians(p["view:sun_elevation"])) >= .10)).sum())


def temperature(item, token, lat, lon):
    t = read(item["assets"]["lwir11"]["href"] + "?" + token, lat, lon, 67)
    t = np.where(t > 0, t * .00341802 + 149 - 273.15, np.nan)
    yy, xx = np.indices(t.shape) - 66.5
    d = np.hypot(yy, xx) * .03
    return float(np.nanmax(t[d < .9])), float(np.nanmedian(t[(d > 1.4) & (d < 2)]))


def main():
    rows = list(csv.DictReader(open(HERE / "images.csv")))
    s2 = [r for r in rows if r["use"] != "landsat"]
    ls = [r for r in rows if r["use"] == "landsat"]
    I = items(S2, "sentinel-2-l2a", sorted({r["image"] for r in s2}))
    L = items(PC + "stac/v1/search", "landsat-c2-l2", sorted({r["image"] for r in ls}))
    token = requests.get(PC + "sas/v1/token/landsat-c2-l2", timeout=30).json()["token"]

    def one(r):
        lat, lon = float(r["lat"]), float(r["lon"])
        if r["use"] == "landsat":
            return temperature(L[r["image"]], token, lat, lon)
        # the same rule on open steppe 5 km north, in the same image
        return hot_pixels(I[r["image"]], lat, lon), hot_pixels(I[r["image"]], lat + .045, lon) if r["use"] == "pit" else None

    with ThreadPoolExecutor(12) as x:
        R = list(zip(s2 + ls, x.map(one, s2 + ls)))
    for pit, start in (("A", "2026-04-17"), ("B", "2024-05-16")):
        q = [(r["date"], v) for r, v in R if r["use"] == "pit" and r["site"] == pit]
        print(f"Pit {pit} ({PIT[pit][0]} N, {PIT[pit][1]} E), Sentinel-2, hot area in hectares")
        for d, v in q:
            print(f"  {d}  {v[0]:4d} pixels  {v[0] * .04:4.1f} ha")
        since = [v[0] for d, v in q if d >= start]
        print(f"  hot in {sum(n >= 3 for n in since)} of {len(since)} images from {start}; steppe 5 km north hot in {sum(v[1] >= 3 for _, v in q)} of {len(q)}")
    quiet = [v[0] for r, v in R if r["use"] == "quiet mine"]
    print(f"Other listed mines, December 2026: hot in {sum(n >= 3 for n in quiet)} of {len(quiet)}")
    print("Landsat 8/9 surface temperature, degrees C: hottest in pit, typical ground around, difference")
    for r, v in R:
        if r["use"] == "landsat":
            print(f"  Pit {r['site']} {r['date']}  {v[0]:4.0f} {v[1]:4.0f} {v[0] - v[1]:4.0f}")


if __name__ == "__main__":
    main()
