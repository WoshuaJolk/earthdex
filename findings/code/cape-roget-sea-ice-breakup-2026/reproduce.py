"""Sea ice at the Cape Roget emperor penguin colony, from Sentinel-2 and Landsat 7/8/9.

Run: python3 reproduce.py            (about 1 minute, no login)
Needs: numpy, scipy, pillow, requests, rasterio

1. Outlines the brown stain on the ice on 21 November 2026.
2. Measures how much of that outline is open water (green reflectance under 0.15) on later dates.
3. Counts the seasons in seasons.csv and draws them all in seasons.png. These were read by eye:
   'in place' means the ice carrying that season's own brown stain was still attached.
"""
import csv, os, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
from scipy.ndimage import median_filter, label
from PIL import Image, ImageDraw
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_TIMEOUT="30", GDAL_HTTP_MAX_RETRY="3", GDAL_HTTP_USERAGENT="geo-check")
import rasterio
from rasterio.crs import CRS
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT

HERE = pathlib.Path(__file__).parent
S2 = "https://earth-search.aws.element84.com/v1/search"
PC = "https://planetarycomputer.microsoft.com/api/"
LAT, LON, HALF = -71.995, 170.605, 3500
GRID = CRS.from_proj4(f"+proj=laea +lat_0={LAT} +lon_0={LON} +datum=WGS84 +units=m")
STAIN = "S2B_59DMA_20261121_0_L2A"
LATER = ["LC09_L2SR_060111_20261122_02_T2", "LC09_L2SR_061111_20261129_02_T2", "S2B_59DMA_20261207_0_L2A"]


def items(url, collection, ids):
    r = requests.post(url, json={"collections": [collection], "ids": ids, "limit": 100}, headers={"User-Agent": "geo-check"}, timeout=60)
    r.raise_for_status()
    return {f["id"]: f for f in r.json()["features"]}


def picture(item, token):
    """red, green, blue reflectance on a 7 km north-up grid"""
    landsat = item["id"][0] == "L"
    res = 30 if landsat else 10
    n = int(round(2 * HALF / res))
    out = []
    for band in ("red", "green", "blue"):
        with rasterio.open(item["assets"][band]["href"] + ("?" + token if landsat else "")) as s:
            with WarpedVRT(s, crs=GRID, transform=from_origin(-HALF, HALF, res, res), width=n, height=n, resampling=Resampling.bilinear, nodata=0, src_nodata=0) as v:
                a = v.read(1).astype(float)
        out.append(np.where(a > 0, np.clip(a * 2.75e-5 - .2, 1e-4, None), 0) if landsat else a * 1e-4)
    return np.stack(out, -1)


def stain_outline(x):
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    n = x.shape[0]
    yy, xx = np.mgrid[:n, :n] * 10 + 5 - HALF
    box = (xx > -700) & (xx < 620) & (-yy > -250) & (-yy < 1250) & (g > .6 * np.percentile(g, 80))
    d = median_filter((r - b) / (r + b + 1e-4), 5)
    lab, _ = label(box & (d > np.median(d[box]) + .02))
    size = np.bincount(lab.ravel())
    size[0] = 0
    return np.isin(lab, np.where(size * 100 > 5000)[0])


def water_share(x, stain):
    g = x[..., 1]
    n = g.shape[0]
    k = (np.arange(n) + .5) * stain.shape[0] / n
    v = g[stain[np.ix_(k.astype(int), k.astype(int))]]
    v = v[v > 0]
    return (v < .15).mean()


def main():
    rows = list(csv.DictReader(open(HERE / "seasons.csv")))
    ls = sorted({r["image"] for r in rows} | {i for i in LATER if i[0] == "L"})
    I = items(PC + "stac/v1/search", "landsat-c2-l2", ls)
    I.update(items(S2, "sentinel-2-l2a", [STAIN] + [i for i in LATER if i[0] == "S"]))
    token = requests.get(PC + "sas/v1/token/landsat-c2-l2", timeout=30).json()["token"]
    with ThreadPoolExecutor(8) as x:
        X = dict(zip(I, x.map(lambda i: picture(I[i], token), I)))
    stain = stain_outline(X[STAIN])
    print(f"Stain on 21 Nov 2026: {stain.sum() * 1e-4:.2f} square kilometres")
    for i in LATER:
        print(f"  {i}: {water_share(X[i], stain):.0%} of that outline is open water")
    kept = [r for r in rows if r["ice_at_colony_read_by_eye"] == "in place"]
    print(f"Seasons with a usable image: {len(rows)}; ice still in place after 5 December: {len(kept)}")
    print("  broken up early: " + ", ".join(r["season"] for r in rows if r not in kept))
    print("The 2026 stain outline in every season's image (the colony stands in a different place each year):")
    share = {r["season"]: water_share(X[r["image"]], stain) for r in rows}
    for r in rows:
        print(f"  {r['date']}  open water {share[r['season']]:4.0%}   ice carrying that season's stain: {r['ice_at_colony_read_by_eye']}")
    print(f"  seasons still in place whose image shows open water over half or more of the 2026 outline: {', '.join(r['season'] for r in kept if share[r['season']] >= .5)}")
    w, sheet = 230, Image.new("RGB", (6 * 230, 4 * 246), "white")
    for k, r in enumerate(rows):
        x = X[r["image"]]
        g = x[..., 1]
        im = Image.fromarray((np.clip(x / (np.percentile(g[g > 0], 90) * 1.05), 0, 1) ** 1.6 * 255).astype("u1")).resize((w - 4, w - 4), Image.BICUBIC)
        px, py = k % 6 * w, k // 6 * 246
        sheet.paste(im, (px + 2, py + 16))
        ImageDraw.Draw(sheet).text((px + 4, py + 2), r["date"] + ("" if r in kept else "  broken up"), fill=(0, 0, 0) if r in kept else (190, 0, 0))
    sheet.save(HERE / "seasons.png")


if __name__ == "__main__":
    main()
