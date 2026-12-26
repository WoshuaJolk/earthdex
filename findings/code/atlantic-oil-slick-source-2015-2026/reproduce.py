"""Atlantic oil-slick source, 40.23 N 16.84 W: recompute the numbers in the entry from public data.

python3 reproduce.py            radar test, wreck list and published slick list (about 7 minutes, no login)
python3 reproduce.py --region   also ranks every square kilometre of the region (downloads about 400 MB)
Needs numpy, scipy, rasterio, requests. The region ranking and drift test also need shapely.

The thread rule was fixed once and used unchanged at all three places. Two choices were made after looking
at the slick pictures: the 5 km search circle, and its centre 1.8 km north of the first estimate of the spot.
With the circle on the first estimate instead, the count at the spot is 66 of 171, not 71.
"""
import csv, json, math, os, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, rasterio, requests
from rasterio.enums import Resampling
from rasterio.windows import Window
from scipy import ndimage as nd
from scipy.interpolate import RectBivariateSpline
from scipy.stats import fisher_exact

HERE = os.path.dirname(os.path.abspath(__file__))
PC = "https://planetarycomputer.microsoft.com/api/"
S = requests.Session(); S.headers["User-Agent"] = "earthdex-reproduce"
# frame centre (lon, lat) and how far north of it the 5 km circle sits (km)
PLACES = {"spot": (-16.835, 40.21, 1.8), "61 km east": (-16.12, 40.22, 0), "48 km south": (-16.72, 39.80, 0)}
COLS = {"spot": "thread_at_spot", "61 km east": "thread_61km_east", "48 km south": "thread_48km_south"}
SPOT = (40.226, -16.838)
HALF, N = 10.0, 500                       # 20 x 20 km frame, 40 m pixels


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def frame(href, lon, lat):
    """Read a north-up 20 km radar frame, placed with the scene's own ground control points."""
    env = dict(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_TIMEOUT="50", GDAL_HTTP_MAX_RETRY="3")
    with rasterio.Env(**env), rasterio.open(href) as d:
        g, _ = d.gcps
        rs, cs = sorted({q.row for q in g}), sorted({q.col for q in g})
        X = np.full((len(rs), len(cs)), np.nan); Y = X.copy()
        for q in g:
            X[rs.index(q.row), cs.index(q.col)] = q.x; Y[rs.index(q.row), cs.index(q.col)] = q.y
        fx, fy = RectBivariateSpline(rs, cs, X, kx=2, ky=2), RectBivariateSpline(rs, cs, Y, kx=2, ky=2)

        def inv(x, y):
            r, c = d.height / 2, d.width / 2
            for _ in range(12):
                J = [[fx(r, c, dx=1)[0, 0], fx(r, c, dy=1)[0, 0]], [fy(r, c, dx=1)[0, 0], fy(r, c, dy=1)[0, 0]]]
                dr, dc = np.linalg.solve(J, [x - fx(r, c)[0, 0], y - fy(r, c)[0, 0]]); r += dr; c += dc
            return r, c
        k = math.cos(math.radians(lat)) * 111.32
        p0, px, py = inv(lon, lat), inv(lon + 5 / k, lat), inv(lon, lat + 5 / 111.2)
        if not (0 <= p0[0] <= d.height and 0 <= p0[1] <= d.width):
            return None
        s = np.linspace(-HALF, HALF, N); E, Q = np.meshgrid(s, -s)
        row = p0[0] + (px[0] - p0[0]) / 5 * E + (py[0] - p0[0]) / 5 * Q
        col = p0[1] + (px[1] - p0[1]) / 5 * E + (py[1] - p0[1]) / 5 * Q
        r0, r1, c0, c1, f = int(row.min()), int(row.max()) + 2, int(col.min()), int(col.max()) + 2, 4
        z = d.read(1, window=Window(c0, r0, c1 - c0, r1 - r0), out_shape=((r1 - r0) // f, (c1 - c0) // f),
                   boundless=True, resampling=Resampling.average).astype(float)
        return nd.map_coordinates(z, [(row - r0) / f, (col - c0) / f], order=1).astype("float32")


def threads(a):
    """Dark patches 4 robust standard deviations below the local sea, >= 0.06 km2 and >= 0.8 km long."""
    ok = nd.minimum_filter((a > 5).astype(np.uint8), 25) > 0
    if ok.mean() < .6 or not ok[230:270, 230:270].all():
        return None                       # the frame falls off the edge of the picture
    v = nd.gaussian_filter(a, 1.5)
    r = v / np.maximum(nd.zoom(nd.median_filter(v[::5, ::5], 25), 5, order=1), 1)
    m0 = np.median(r[ok]); sd = 1.4826 * np.median(np.abs(r[ok] - m0))
    L, n = nd.label((r < m0 - 4 * sd) & ok, np.ones((3, 3)))
    z = np.bincount(L.ravel(), minlength=n + 1); keep = np.zeros(n + 1, bool)
    for i, q in enumerate(nd.find_objects(L), 1):
        keep[i] = z[i] >= 40 and max(q[0].stop - q[0].start, q[1].stop - q[1].start) >= 20
    return keep[L]


def radar():
    rows = list(csv.DictReader(open(f"{HERE}/radar_scenes.csv")))
    tok = S.get(PC + "sas/v1/token/sentinel-1-grd", timeout=60).json()["token"]
    yy, xx = np.mgrid[-250:250, -250:250] * .04

    def one(job):
        row, place = job; lon, lat, up = PLACES[place]
        for k in range(4):
            try:
                it = S.get(PC + "stac/v1/collections/sentinel-1-grd/items/" + row["scene"], timeout=60).json()["assets"]
                a = frame((it.get("vv") or it["hh"])["href"] + "?" + tok, lon, lat); break
            except Exception as e:
                err = e; time.sleep(3 * (k + 1))
        else:
            return row, place, f"error: {err!r:.80}"
        m = None if a is None else threads(a)
        return row, place, None if m is None else int((m & (np.hypot(xx, yy + up) < 5)).sum() >= 40)
    jobs = [(r, p) for r in rows for p in PLACES if r[COLS[p]] != ""]      # frames that fall on the picture
    with ThreadPoolExecutor(12) as ex:
        out = list(ex.map(one, jobs))
    print("Calm-weather radar pictures with a dark thread within 5 km")
    hits = {}
    for p in PLACES:
        o = [(r, v) for r, q, v in out if q == p and isinstance(v, int)]; hits[p] = o
        c = [v for r, v in o if r["wind_2_to_6"] == "1"]
        print(f"  {p}: {sum(v for _, v in o)} of {len(o)} ({100*sum(v for _, v in o)/len(o):.0f}%), "
              f"{len({r['date'] for r, v in o if v})} days; only wind 2 to 6 m/s: {sum(c)} of {len(c)}")
    print("  errors:", sum(isinstance(v, str) for _, _, v in out),
          "| differ from radar_scenes.csv:", sum(isinstance(v, int) and v != int(r[COLS[p]]) for r, p, v in out))
    d = sorted(r["date"] for r, v in hits["spot"] if v); print("  first and last day:", d[0], d[-1])
    for name, pick in (("all satellites", ""), ("Sentinel-1A only", "S1A")):
        o = [(int(r["date"][:4]), v) for r, v in hits["spot"] if r["wind_2_to_6"] == "1" and r["scene"].startswith(pick)]
        e = [v for y, v in o if 2016 <= y <= 2024]; l = [v for y, v in o if y >= 2025]
        p = fisher_exact([[sum(e), len(e) - sum(e)], [sum(l), len(l) - sum(l)]])[1]
        print(f"Seen more often, {name}: 2016-24 {sum(e)} of {len(e)}, 2025-26 {sum(l)} of {len(l)}, p = {p:.1g}")


def wrecks():
    u = ("https://ows.emodnet-humanactivities.eu/wfs?service=WFS&version=2.0.0&request=GetFeature&outputFormat=application/json"
         "&srsName=EPSG:4326&typeNames=emodnet:wwshipwrecks&bbox=-22,36,-12,45,EPSG:4326")
    F = S.get(u, timeout=90).json()["features"]; sq = set()
    print(f"UK Hydrographic Office wreck list, 36-45 N 12-22 W: {len(F)} records")
    for f in F:
        p = f["properties"]; c = f["geometry"]["coordinates"]
        if "tank" in str(p["type"]).lower() or "oil" in str(p["cargo"]).lower():
            sq.add((round(c[1]), round(c[0])))
            print(f"  {p['name']}, {p['type']}, sunk {p['date_sunk']}, logged at {p['position']}, "
                  f"{km(SPOT, (c[1], c[0])):.0f} km from the slick source")
    print(f"  one-degree squares with a tanker or oil-cargo wreck: {len(sq)} of 90")


def published_slicks():
    b = S.get("https://zenodo.org/api/records/15286918/files/positives.shp/content", timeout=120).content
    a = np.frombuffer(b[100:100 + (len(b) - 100) // 28 * 28], dtype=[("h", ">i4", 2), ("t", "<i4"), ("x", "<f8"), ("y", "<f8")])
    d = np.hypot((a["x"] - SPOT[1]) * 85, (a["y"] - SPOT[0]) * 111.2)
    print(f"GlobalOSD-SAR list, 2014-2020: {len(a)} slicks, nearest is {d.min():.0f} km away")


def region():
    from collections import defaultdict
    from shapely.geometry import shape, Point
    from shapely import affinity
    from shapely.ops import unary_union
    B = "https://api.cerulean.skytruth.org/collections/public.slick_plus/items?f=geojson&limit=500"

    def box(b, props="&properties=id,slick_timestamp,area"):
        o = []
        while True:
            for k in range(4):
                try:
                    F = S.get(f"{B}{props}&bbox={','.join(map(str, b))}&offset={len(o)}", timeout=90).json()["features"]; break
                except Exception:
                    time.sleep(3)
            else:
                raise SystemExit("SkyTruth did not answer")
            o += F
            if len(F) < 500: return o
    K = math.cos(math.radians(40.21)) * 111.32; C = defaultdict(set); seen = set(); near = {}
    with ThreadPoolExecutor(5) as ex:
        for F in ex.map(box, [(x, y, x + 1, y + 1) for x in range(-22, -12) for y in range(36, 45)]):
            for q in F:
                p = q["properties"]; g = q["geometry"]
                if p["id"] in seen or not g: continue
                seen.add(p["id"])
                if p["area"] >= 4e7: continue                    # small slicks only, under 40 km2
                for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                    a = np.array(poly[0]); i = np.floor((a[:, 0] + 22) * K).astype(int); j = np.floor((a[:, 1] - 36) * 111.2).astype(int)
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            for c in set(zip(i + dx, j + dy)): C[c].add(p["slick_timestamp"][:10])
    out = []
    for n, c in sorted(((len(v), c) for c, v in C.items()), reverse=True):
        if all(math.hypot(c[0] - o[1][0], c[1] - o[1][1]) > 15 for o in out): out.append((n, c))
        if len(out) == 6: break
    print(f"SkyTruth outlines: {len(seen)} slicks, {len(C)} square kilometres touched. Most days with a small slick:")
    for n, c in out: print(f"  {n} days at {36 + (c[1] + .5) / 111.2:.2f} N, {22 - (c[0] + .5) / K:.2f} W")


if __name__ == "__main__":
    radar(); wrecks(); published_slicks()
    if "--region" in sys.argv: region()
