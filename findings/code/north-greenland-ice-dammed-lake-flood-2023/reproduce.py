"""Measure the 2023 drainage of an ice-dammed lake at 81.53 N, 47.7 W, Greenland.

Reads small windows of public ArcticDEM strips, ICESat-2 ATL06 heights from OpenAltimetry, and
landsat_levels.csv beside this file. Needs numpy, scipy, rasterio, pyproj, requests. About 3 minutes.
"""
import csv, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, rasterio, requests
from pyproj import Transformer
from rasterio.windows import from_bounds
from scipy import ndimage as nd

os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_TIMEOUT="90", GDAL_HTTP_MAX_RETRY="3")
BOX, R = (-50000, -934000, -34000, -903000), 16          # EPSG:3413 metres, 16 m cells
W, H = (BOX[2] - BOX[0]) // R, (BOX[3] - BOX[1]) // R
STAC = "https://stac.pgc.umn.edu/api/v1/collections/arcticdem-strips-s2s041-2m/items/"
BEFORE = "SETSM_s2s041_WV01_20180902_10200100762BF800_102001007C7BBE00_2m_lsf_seg1"
AFTER = ["SETSM_s2s041_WV01_20240705_10200100EFE3A500_10200100F3B62900_2m_seg1",
         "SETSM_s2s041_WV01_20240619_10200100EED0CB00_10200100F0CF3200_2m_seg1",
         "SETSM_s2s041_WV01_20240629_10200100F2033100_10200100F6680600_2m_seg2",
         "SETSM_s2s041_WV02_20240706_10300100FDA2F300_10300100FE84D200_2m_seg1"]
ATL06 = "https://openaltimetry.earthdatacloud.nasa.gov/data/api/icesat2/atl06"
SEED = (slice(780, 900), slice(500, 600))                  # middle of the main basin


def strip(name):
    href = requests.get(STAC + name, timeout=60).json()["assets"]
    out = []
    for kind, fill in (("dem", -9999), ("mask", 1)):
        with rasterio.open(href[kind]["href"].replace("s3://pgc-opendata-dems", "https://pgc-opendata-dems.s3.us-west-2.amazonaws.com")) as d:
            out.append(d.read(1, window=from_bounds(*BOX, d.transform), boundless=True, fill_value=fill, out_shape=(H, W)).astype("f4"))
    z, mask = out
    z[(z < -999) | (mask != 0)] = np.nan
    return z


def points(date, track):
    q = dict(date=date, trackId=track, minx=-48.1, miny=81.45, maxx=-46.4, maxy=81.75, client="portal", outputFormat="json")
    j = requests.get(ATL06, params=q, timeout=120).json()
    p = np.array([v for s in j["series"] for v in s["lat_lon_elev"]], float)
    x, y = Transformer.from_crs(4326, 3413, always_xy=True).transform(p[:, 1], p[:, 0])
    return x, y, p[:, 2]


def laser(date, track):
    x, y, h = points(date, track)
    c, r = ((x - BOX[0]) // R).astype(int), ((BOX[3] - y) // R).astype(int)
    ok = (c >= 0) & (c < W) & (r >= 0) & (r < H)
    return r[ok], c[ok], h[ok]


def lower_lake(date, track):
    """Level of the separate lake to the east: the most common height on its surface."""
    x, y, h = points(date, track)
    h = h[(x > -36000) & (x < -24000) & (y > -920000) & (y < -900000) & (h > 40) & (h < 140)]
    n, e = np.histogram(h, np.arange(40, 141))
    return float(np.median(h[abs(h - e[n.argmax()] - .5) < 1.5]))


def basin(m):
    lab, _ = nd.label(m)
    n = np.bincount(lab[SEED].ravel()); n[0] = 0
    return lab == n.argmax()


def lake(z, level, low):
    """Area below `level` joined to the main basin, with necks under about 130 m cut."""
    m = basin(np.isfinite(z) & (z < level))
    hole = nd.binary_fill_holes(nd.binary_closing(m, iterations=2)) & ~np.isfinite(z)   # maps fail on open water
    near = nd.distance_transform_edt(~m, return_distances=False, return_indices=True)
    bed = np.where(hole, np.minimum(z[tuple(near)], 200), z)
    k = m | hole
    e = basin(nd.binary_dilation(basin(nd.binary_opening(k, iterations=4)), iterations=5, mask=k))
    return e, bed, float((level - np.maximum(bed[e], low)).sum()) * R * R / 1e9


with ThreadPoolExecutor(8) as ex:
    zs = list(ex.map(strip, [BEFORE] + AFTER))
    P = {("2023-08-16", 871): 0, ("2023-09-11", 1276): 0, ("2023-11-12", 834): 0, ("2023-11-14", 871): 0, ("2024-09-11", 1313): 0}
    P = dict(zip(P, ex.map(lambda k: laser(*k), P)))

z0 = zs[0]
slope = np.hypot(*np.gradient(z0, R))
bedrock = np.isfinite(z0) & (slope > .02) & (slope < .15) & (z0 > 335) & (z0 < 620)
after = []
for n, z in zip(AFTER, zs[1:]):
    s = bedrock & np.isfinite(z); d = (z - z0)[s]; o = np.median(d)
    after.append(z - o); print(f"{n[13:26]}  shift {o:+.2f} m, scatter on bedrock {1.48 * np.median(abs(d - o)):.2f} m")


def merge(order):
    z = after[order[0]].copy()
    for i in order[1:]:
        z = np.where(np.isfinite(z), z, after[i])
    return z


raw = merge(range(4)); g = np.hypot(*np.gradient(raw, R))
land = nd.binary_dilation(basin(np.isfinite(raw) & (raw < 337)), iterations=150) & ~nd.binary_dilation(basin(np.isfinite(raw) & (raw < 337)), iterations=3)
d = np.concatenate([(h - raw[r, c])[land[r, c] & (g[r, c] < .1) & (raw[r, c] < 700)] for r, c, h in P.values()])
d = d[abs(d) < 20]; off = float(np.median(d))
print(f"laser minus map on land {off:+.2f} m, scatter {1.48 * np.median(abs(d - off)):.2f} m")

r, c, h = P["2023-09-11", 1276]
core = nd.binary_erosion(basin(np.isfinite(raw) & (raw + off < 330)), iterations=4)
top = round(float(np.median(h[core[r, c]])), 1)
r, c, h = P["2023-11-14", 871]
low = round(float(np.median(h[core[r, c] & (raw[r, c] < 172) & (h < 200)])), 1)
print(f"lake level 2023-09-11 {top} m; leftover pool 2023-11-14 {low} m; drop {top - low:.0f} m")
r, c, h = P["2023-11-12", 834]; s = core[r, c]
print(f"2023-11-12: {s.sum()} laser points inside the old lake, median {np.median(h[s] - raw[r, c][s] - off):+.1f} m from the bare 2024 ground, {np.median(top - h[s]):.0f} m below the old surface")

for date in ("2023-06-12", "2023-09-11", "2023-12-11", "2024-03-11"):
    low_lake = lower_lake(date, 1276)
    print(f"separate lake to the east {date}: {low_lake:.1f} m, {top - low_lake:.0f} m below the full lake")

edge, bed, vol = lake(raw + off, top, low)
rows = np.where(edge)[0]
print(f"lake area {edge.sum() * R * R / 1e6:.1f} km2, {(rows.max() - rows.min()) * R / 1000:.0f} km north to south, mean water lost {vol * 1e9 / (edge.sum() * R * R):.0f} m")
v = [lake(merge([i] + [j for j in range(4) if j != i]) + off, top, low)[2] for i in range(4)]
u = [lake(raw + off, top + e, low)[2] for e in (-1, 1)] + [lake(raw + off + e, top, low)[2] for e in (-1, 1)]
print(f"volume released {vol:.2f} km3; map order changes it {min(v):.2f} to {max(v):.2f}; 1 m height errors {min(u):.2f} to {max(u):.2f}")
r, c, h = P["2024-09-11", 1313]; s = core[r, c] & (raw[r, c] < 176)
pool = float(np.median(h[s])); print(f"leftover water 2024-09-11: level {pool:.0f} m, {top - pool:.0f} m below the old surface, about {(edge & (bed < pool)).sum() * R * R / 1e6:.0f} km2")

for q in csv.DictReader(open(Path(__file__).with_name("landsat_levels.csv"))):
    if q["used"] == "yes" and q["date"][:4] in ("1985", "1988", "1989", "2002", "2012", "2023", "2024", "2026"):
        print("Landsat shoreline", q["date"], q["level_m"], "m")
