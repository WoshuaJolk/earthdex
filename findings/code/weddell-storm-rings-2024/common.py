"""Maps, downloads and small tools shared by the other programs. No login needed."""
import os, re, time, json, urllib.parse, urllib.request
import numpy as np
from PIL import Image
from pyproj import Transformer
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("STORM_CACHE", os.path.join(HERE, "cache"))
os.makedirs(CACHE, exist_ok=True)
try:
    import certifi
    os.environ.setdefault("SSL_CERT_FILE", certifi.where())
except ImportError:
    pass

# The map: equal-area, in km, middle at 64 S 14 W. Row 0 is the south edge.
MAP = Transformer.from_crs(4326, "+proj=laea +lat_0=-64 +lon_0=-14 +ellps=WGS84 +units=km", always_xy=True)
POLAR = Transformer.from_crs(4326, 3031, always_xy=True)
STEP = 12.5
AX = (np.arange(161) - 80) * STEP
X, Y = np.meshgrid(AX, AX)
LON, LAT = MAP.transform(X, Y, direction="INVERSE")
BOX = (-1700000, 1700000, 400000, 3800000)     # the part of NASA's south polar map we ask for, in metres


def fetch(url, name, tries=4):
    """Download once, one file at a time, and keep it in the cache folder."""
    path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        for i in range(tries):
            try:
                data = urllib.request.urlopen(url, timeout=300).read()
                break
            except Exception as e:
                if i == tries - 1:
                    raise SystemExit(f"Could not download {url}\n{e}")
                time.sleep(10 * (i + 1))
        with open(path + ".part", "wb") as f:
            f.write(data)
        os.replace(path + ".part", path)
        time.sleep(0.5)
    return path


def gibs(layer, day, px):
    q = dict(SERVICE="WMS", REQUEST="GetMap", VERSION="1.1.1", LAYERS=layer, STYLES="", SRS="EPSG:3031",
             BBOX=",".join(map(str, BOX)), WIDTH=px, HEIGHT=px, FORMAT="image/png", TIME=day)
    return fetch("https://gibs.earthdata.nasa.gov/wms/epsg3031/best/wms.cgi?" + urllib.parse.urlencode(q), f"{layer}_{day}_{px}.png")


def to_map(a, x, y, order=1):
    """Take values of a square NASA picture at places given in km on our map."""
    lon, lat = MAP.transform(x, y, direction="INVERSE")
    e, n = POLAR.transform(lon, lat)
    p = (BOX[2] - BOX[0]) / a.shape[0]
    return map_coordinates(a, [(BOX[3] - n) / p - .5, (e - BOX[0]) / p - .5], order=order, cval=np.nan)


def colours():
    """NASA's colour table for AMSR2, to turn colours back into kelvin (steps of about 1 K)."""
    t = open(fetch("https://gibs.earthdata.nasa.gov/colormaps/v1.3/AMSR_Sea_Ice_Brightness_Temp.xml", "amsr2_colours.xml")).read()
    table = {}
    for e in re.findall(r"<ColorMapEntry[^>]+>", t):
        rgb = re.search(r'rgb="(\d+),(\d+),(\d+)"', e)
        v = re.search(r'value="[\[(]([\d.]+),([\d.]+)', e)
        if rgb and v and 'transparent="true"' not in e:
            table[tuple(map(int, rgb.groups()))] = (float(v[1]) + float(v[2])) / 2
    return table


def amsr2(day):
    """AMSR2 89 GHz daily map: V minus H in kelvin, on NASA's 6.25 km polar map."""
    c, out = colours(), {}
    for p in "VH":
        im = np.array(Image.open(gibs(f"AMSRU2_Sea_Ice_Brightness_Temp_6km_89{p}", day, 336)).convert("RGBA")).astype(int)
        out[p] = np.array([[c.get(tuple(q[:3]), np.nan) if q[3] else np.nan for q in row] for row in im])
    return out["V"] - out["H"]


def smooth(a, km, step=STEP):
    w = np.isfinite(a)
    n, q = gaussian_filter(np.where(w, a, 0), km / step), gaussian_filter(w.astype(float), km / step)
    with np.errstate(all="ignore"):
        return np.where(w & (q > .35), n / q, np.nan)


def detail(a, km=300, step=STEP):
    """Take away everything wider than about km, which leaves the pattern."""
    return a - smooth(a, km / 2.355, step)


def ssmis(day, half):
    """One half-day of NOAA's F18 map ('dsc' about 3 h, 'asc' about 18 h UTC), in kelvin, on our map. Ice only."""
    import xarray as xr
    f = f"CSU_SSMIS_FCDR-GRID_V02R00_F18_D{day.replace('-', '')}.nc"
    d = xr.open_dataset(fetch("https://www.ncei.noaa.gov/data/ssmis-brightness-temperature-csu/access/FCDR-GRID/2024/" + f, f))
    r, c, o = (LAT + 89.875) / .25, ((LON % 360) - .125) / .25, {}
    for k in ("19v", "19h", "37v", "37h", "91v", "91h"):
        a = d[f"fcdr_tb{k}_{half}"].values
        o[k] = map_coordinates(np.concatenate([a, a[:, :4]], 1), [r, c], order=1, mode="nearest")
    t = d[f"time_offset_{half}"].values
    t = map_coordinates(np.concatenate([t, t[:, :4]], 1), [r, c], order=0, mode="nearest")
    d.close()
    ice = (o["19v"] - o["19h"] < 45) & (o["19v"] > 215)       # open water is cold and strongly polarised
    o = {k: np.where(ice, v, np.nan) for k, v in o.items()}
    o["hour"] = float(np.nanmedian(t[60:100, 60:100]))
    return o


def weather(points, start, end, what):
    """ERA5 through Open-Meteo, hourly, for a list of (lat, lon)."""
    out = []
    for i in range(0, len(points), 70):
        q = points[i:i + 70]
        u = ("https://archive-api.open-meteo.com/v1/archive?latitude=" + ",".join(f"{a:.2f}" for a, _ in q) + "&longitude=" + ",".join(f"{o:.2f}" for _, o in q)
             + f"&start_date={start}&end_date={end}&hourly={what}&models=era5&cell_selection=nearest&wind_speed_unit=ms")
        r = json.load(open(fetch(u, f"era5_{what[:8]}_{start}_{len(points)}_{i}.json")))
        out += r if isinstance(r, list) else [r]
    return out[0]["hourly"]["time"], {k: np.array([r["hourly"][k] for r in out], float) for k in what.split(",")}
