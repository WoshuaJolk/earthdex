#!/usr/bin/env python3
"""Re-measure two Hurricane Helene landslides in Ashe County, NC, from public services.

pip install numpy scipy rasterio pyproj requests shapely
python3 analyze.py            # prints JSON, a minute or two, about 30 MB
"""
import concurrent.futures as cf, datetime as dt, io, json, os
import numpy as np, rasterio, requests, shapely
from pyproj import Transformer
from shapely.geometry import shape

os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif", GDAL_HTTP_TIMEOUT="45", GDAL_HTTP_MAX_RETRY="4", GDAL_HTTP_RETRY_DELAY="1")
# Frame centre, then boxes (x0, x1, y0, y1 in metres from the centre) for the scar and the debris below it.
SITES = {
    "slide-1": dict(lat=36.54112, lon=-81.51772, frame=(36.5404, -81.5172), loss=(-75, 15, 60, 115), gain=(-60, 20, 20, 100)),
    "slide-2": dict(lat=36.45475, lon=-81.49395, frame=(36.4547, -81.4939), loss=(-25, 5, -25, 80), gain=(-20, 45, -100, -20)),
}
# Pixel used for the satellite dates: bare part of each scar.
S2_POINT = {"slide-1": (36.54110, -81.51775), "slide-2": (36.4547, -81.4939)}
LIDAR = "https://services.nconemap.gov/secure/rest/services/Elevation/nc_elevation_change_20172025/ImageServer/exportImage"
INVENTORIES = {
    "USGS Hurricane Helene inventory": ("https://services.arcgis.com/v01gqwM5QqNysAAi/arcgis/rest/services/USGS_Hurricane_Helene_Landslide_Inventory/FeatureServer", [0]),
    "NCGS statewide landslide inventory": ("https://services2.arcgis.com/kCu40SDxsCGcuUWO/arcgis/rest/services/NC_Landslide_Inventory/FeatureServer", [0, 1, 2]),
    "NCGS post-Helene inventory": ("https://services2.arcgis.com/kCu40SDxsCGcuUWO/arcgis/rest/services/North_Carolina_Post_Helene_Landslide_Inventory/FeatureServer", [0, 1, 2]),
    "NCDOT Helene failure sites": ("https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/NCDOT_GAM_Helene_Failure_Sites/FeatureServer", [0]),
    "ETSU Helene landslides": ("https://services5.arcgis.com/ZYK688A64hFRZ5yX/arcgis/rest/services/Helene_Landslides_2024_WFL1/FeatureServer", [1, 18]),
}
MERC = Transformer.from_crs(4326, 3857, always_xy=True).transform
UTM = Transformer.from_crs(4326, 26917, always_xy=True)


def get(url, **params):
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, timeout=40)
            r.raise_for_status()
            return r
        except requests.RequestException as exc:
            error = exc
    raise error


def lidar(site, half=200, n=800):
    """Ground elevation change 2017 to 2025. Stored as signed hundredths of a foot; returned in metres."""
    lat, lon = site["frame"]
    x, y = MERC(lon, lat)
    k = half / np.cos(np.radians(lat))
    raw = get(LIDAR, bbox=f"{x-k},{y-k},{x+k},{y+k}", bboxSR=3857, imageSR=3857, size=f"{n},{n}",
              format="tiff", f="image", interpolation="RSP_NearestNeighbor").content
    with rasterio.open(io.BytesIO(raw)) as src:
        d = src.read(1).astype(np.uint32).view(np.int32) * 0.003048
    axis = np.linspace(-half, half, n)
    gx, gy = np.meshgrid(axis, axis[::-1])
    box = lambda b: (gx >= b[0]) & (gx <= b[1]) & (gy >= b[2]) & (gy <= b[3])
    area = (2 * half / n) ** 2
    loss, gain = box(site["loss"]) & (d <= -0.2), box(site["gain"]) & (d >= 0.1)
    quiet = np.abs(d[~box((-90, 110, -140, 140))])
    return dict(loss_m3=round(float(-d[loss].sum() * area)), loss_m2=round(float(loss.sum() * area)),
                deepest_m=round(float(d[loss].min()), 2), gain_m3=round(float(d[gain].sum() * area)),
                gain_m2=round(float(gain.sum() * area)), nearby_ground_change_p95_m=round(float(np.quantile(quiet, 0.95)), 2))


def ndvi():
    """Lowest NDVI in a 3 x 3 pixel window on each clear Sentinel-2 date (scene class 4 or 5)."""
    items = requests.post("https://earth-search.aws.element84.com/v1/search", timeout=40, json={
        "collections": ["sentinel-2-l2a"], "datetime": "2024-09-20T00:00:00Z/2024-10-13T00:00:00Z", "limit": 100,
        "query": {"grid:code": {"eq": "MGRS-17SMA"}, "eo:cloud_cover": {"lt": 60}, "s2:nodata_pixel_percentage": {"lt": 70}}}).json()["features"]

    def one(item):
        out = []
        with rasterio.open(item["assets"]["red"]["href"]) as red, rasterio.open(item["assets"]["nir"]["href"]) as nir, \
                rasterio.open(item["assets"]["scl"]["href"]) as scl:
            for name, (lat, lon) in S2_POINT.items():
                x, y = Transformer.from_crs(4326, red.crs, always_xy=True).transform(lon, lat)

                def window(src, pad):
                    row, col = src.index(x, y)
                    return src.read(1, window=((row - pad, row + pad + 1), (col - pad, col + pad + 1))).astype(float) * 1e-4
                r, i = window(red, 1), window(nir, 1)
                if r.min() > 0 and round(window(scl, 0)[0, 0] * 1e4) in (4, 5):
                    out.append((name, item["properties"]["datetime"][:10], round(float(((i - r) / (i + r)).min()), 2)))
        return out
    with cf.ThreadPoolExecutor(5) as pool:
        rows = sorted(set(sum(pool.map(one, items), [])))
    return {name: {date: v for n, date, v in rows if n == name} for name in S2_POINT}


def nearest(job):
    """Distance from each slide to the closest published record within 10 km."""
    name, (url, layers) = job
    best = {}
    for site, s in SITES.items():
        e, n = UTM.transform(s["lon"], s["lat"])
        here, found = shapely.Point(e, n), []
        for layer in layers:
            page = get(f"{url}/{layer}/query", where="1=1", outFields="", outSR=4326, f="geojson", resultRecordCount=2000,
                       geometry=f"{s['lon']-.112},{s['lat']-.09},{s['lon']+.112},{s['lat']+.09}",
                       geometryType="esriGeometryEnvelope", inSR=4326).json()
            if "features" not in page:
                raise RuntimeError(f"{name} layer {layer}: {page}")
            if page.get("properties", {}).get("exceededTransferLimit"):
                raise RuntimeError(f"{name} layer {layer}: too many records for one page")
            for f in page["features"]:
                if f.get("geometry"):
                    g = shapely.transform(shape(f["geometry"]), lambda a: np.c_[UTM.transform(a[:, 0], a[:, 1])])
                    found.append(g.distance(here))
        best[site] = dict(records_in_box=len(found), nearest_m=round(min(found)) if found else None)
    return name, best


def rain():
    rows = get("https://mesonet.agron.iastate.edu/iemre/multiday/2024-09-25/2024-09-27/36.54/-81.52/json").json()["data"]
    return round(sum(r["mrms_precip_in"] for r in rows) * 25.4)


if __name__ == "__main__":
    with cf.ThreadPoolExecutor(8) as pool:
        change = {k: pool.submit(lidar, s) for k, s in SITES.items()}
        dates, mm = pool.submit(ndvi), pool.submit(rain)
        print(json.dumps(dict(run_date=dt.date.today().isoformat(), lidar_change={k: v.result() for k, v in change.items()},
                              ndvi=dates.result(), radar_rain_mm_sep25_27_slide_1=mm.result(),
                              nearest_published_record=dict(pool.map(nearest, INVENTORIES.items()))), indent=1))
