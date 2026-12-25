#!/usr/bin/env python3
"""Strip widths, yearly loss, years left and look-back score for eight river bends in the Mamore basin, Bolivia.
Needs: pip install rasterio numpy scipy scikit-image pyproj requests pandas pillow
No login or key. Reads small windows of Sentinel-2 L2A (AWS) and Sentinel-1 RTC (Planetary Computer).
Usage: python reproduce.py [--images DIR]
"""
import os, sys, json, time
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', AWS_NO_SIGN_REQUEST='YES', GDAL_HTTP_MAX_RETRY='4', GDAL_HTTP_RETRY_DELAY='2')
from math import comb
import numpy as np, pandas as pd, requests, rasterio
from concurrent.futures import ThreadPoolExecutor
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
from rasterio.vrt import WarpedVRT
from scipy.ndimage import distance_transform_edt as edt, label, zoom, uniform_filter
from scipy.special import betaln
from scipy.stats import fisher_exact
from skimage.filters import threshold_otsu
from pyproj import Transformer
HERE = os.path.dirname(os.path.abspath(__file__)); BENDS = json.load(open(f'{HERE}/bends.json'))
S2 = 'https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/'; PC = 'https://planetarycomputer.microsoft.com/api/'
to_ll = Transformer.from_crs(32720, 4326, always_xy=True); to_utm = Transformer.from_crs(4326, 32720, always_xy=True)
H, Z = 600, 2; N = 2*H//10  # 1.2 km window, 10 m pixels, water index interpolated to 5 m
day = lambda i: '-'.join((i.split('_')[2][:4], i.split('_')[2][4:6], i.split('_')[2][6:8]))
def get(url):
    for i in range(4):
        r = requests.get(url, timeout=40)
        if r.ok: return r.json()
        time.sleep(2*(i+1))
    r.raise_for_status()
def inside(b, box): return b.left <= box[0] and b.right >= box[2] and b.bottom <= box[1] and b.top >= box[3]
def window(k): s = BENDS[k]; return s['x']-H, s['y']-H, s['x']+H, s['y']+H
def distances(k):
    """distance of every 5 m cell to the traced points of arm 1, arm 2 and the rest of the river"""
    b = window(k); out = []
    for pts in BENDS[k]['arms']:
        m = np.ones((N*Z, N*Z), bool)
        if pts: p = np.array(pts); m[((b[3]-p[:,1])/10*Z).astype(int), ((p[:,0]-b[0])/10*Z).astype(int)] = 0
        out.append(edt(m) if pts else np.full(m.shape, 1e9))
    return out
def gap(v, D, b):
    """narrowest dry gap between the water of the two arms; limit halfway between local water and forest values"""
    t = threshold_otsu(v); t = (np.median(v[v > t])+np.median(v[v < t]))/2
    w = zoom(v, Z, order=1, grid_mode=True, mode='nearest') > t; M = []
    for j in (0, 1):
        l, _ = label(w & (D[j] <= D[1-j]) & (D[j] <= D[2]), np.ones((3, 3))); q = l[(D[j] < 14) & (l > 0)]
        if not len(q): return None, None
        M.append(l == np.bincount(q).argmax())
    a = np.where(M[1], edt(~M[0]), 1e9); r, c = np.unravel_index(a.argmin(), a.shape)
    return round(max(0, a.min()-1)*10/Z), to_ll.transform(b[0]+(c+.5)*10/Z, b[3]-(r+.5)*10/Z)
def optical(a):
    """one band of one image: cut the window of every bend that uses it"""
    item, band, ks = a; it = get(S2+item); o = 0 if it['properties'].get('earthsearch:boa_offset_applied', True) or day(item) < '2022-01-25' else 1000; out = {}
    with rasterio.open(it['assets'][band]['href']) as d:
        for k in ks:
            b = window(k); assert inside(d.bounds, b), 'window crosses the image edge'
            out[k] = np.maximum(d.read(1, window=from_bounds(*b, d.transform), out_shape=(N, N), resampling=Resampling.nearest).astype(float)-o, 1)
    return item, band, out
def radar(a):
    item, ks = a; tk = get(PC+'sas/v1/token/sentinel-1-rtc')['token']; out = {}
    with rasterio.open(get(f'{PC}stac/v1/collections/sentinel-1-rtc/items/{item}')['assets']['vv']['href']+'?'+tk) as d, WarpedVRT(d, crs='EPSG:32720', resampling=Resampling.bilinear, nodata=-32768) as v:
        for k in ks:
            b = window(k)
            if not inside(v.bounds, b): continue
            q = v.read(1, window=from_bounds(*b, v.transform), out_shape=(N, N), resampling=Resampling.nearest).astype(float)
            if (q <= 0).mean() < .02: out[k] = q
    return item, out
def users(f):
    """image -> bends that use it"""
    u = {}
    for k in BENDS:
        for i in f(BENDS[k]): u.setdefault(i, []).append(k)
    return u
def years_left(w):
    """straight-line fit to the dry-season widths of 2021 to 2026"""
    z = [(int(d[:4])+(int(d[5:7])-1)/12, v) for d, v, _ in w if v is not None and d[:4] >= '2021']; m = np.polyfit(*zip(*z), 1)[0]
    return -m, z[-1][1]/-m
def pictures(out):
    from PIL import Image
    def save(a):
        name, item, x, y, h = a; b = (x-h, y-h, x+h, y+h)
        with rasterio.open(get(S2+item)['assets']['visual']['href']) as d:
            assert inside(d.bounds, b), name
            p = d.read(window=from_bounds(*b, d.transform), out_shape=(3, 512, 512), resampling=Resampling.bilinear).transpose(1, 2, 0).astype(float)
        lo, hi = np.percentile(p, 1), np.percentile(p, 98.5); f = f'{out}/{name}.webp'
        Image.fromarray((np.clip((p-lo*.8)/(hi-lo*.8), 0, 1)**.8*255).astype(np.uint8)).save(f, quality=82); return f'{f} {os.path.getsize(f)//1000} KB, {2*h} m wide, {day(item)}'
    J = []
    for k, s in BENDS.items():
        x, y = to_utm.transform(*WHERE[k]); h = min(1500, max(800, round(s['loop_m']*.17, -2)))
        for t, i in (('2021', next(i for i in s['yearly'] if day(i) >= '2021')), ('2026', s['yearly'][-1])): J.append((f'bend{k}-{t}', i, x, y, h))
        J.append((f'bend{k}-newest', s['newest'], x, y, 400))
    with ThreadPoolExecutor(12) as p: print('\n'.join(p.map(save, J)))
if __name__ == '__main__':
    t0 = time.time(); DIST = {k: distances(k) for k in BENDS}; WHERE = {}
    with ThreadPoolExecutor(24) as p:
        fo = [p.submit(optical, (i, q, ks)) for i, ks in users(lambda s: s['yearly']+[s['newest']]).items() for q in ('green', 'nir')]
        fr = [p.submit(radar, a) for a in users(lambda s: s['radar']).items()]
    O = {(i, q): v for i, q, v in (f.result() for f in fo)}; R = [f.result() for f in fr]
    for k, s in BENDS.items():
        w = []
        for i in s['yearly']+[s['newest']]: g, n = O[i, 'green'][k], O[i, 'nir'][k]; w.append((day(i), *gap((g-n)/(g+n), DIST[k], window(k))))
        *w, new = w; WHERE[k] = new[2]; loss, left = years_left(w)
        st = {i.split('_')[4][:8]: v[k] for i, v in R if k in v}; db = 10*np.log10(np.maximum(uniform_filter(np.mean(list(st.values()), 0), 3), 1e-4)); r = gap(-db, DIST[k], window(k))[0], max(st), len(st)
        print(f"\nBend {k} ({s['list']}), {s['river']}, {new[2][1]:.4f}, {new[2][0]:.4f}: {new[1]} m left on {new[0]}, losing {loss:.1f} m a year, {left:.1f} years left, loop {s['loop_m']/1000:.1f} km")
        print('  dry-season widths (m, +/- 10 to 20): '+', '.join(f'{d} {v}' for d, v, _ in w))
        print(f'  Sentinel-1: {r[0]} m in the mean of {r[2]} passes up to {r[1]}')
    q = pd.read_csv(f'{HERE}/lookback_2021_2026.csv'); f = q[q.flagged]; u = q[~q.flagged]; a, b = int(f.opened_by_2026.sum()), int(u.opened_by_2026.sum())
    print(f'\nLook-back test: {len(q)} strips on the 2021 maps. Flagged {len(f)}, opened by 2026: {a}. Not flagged {len(u)}, opened: {b}. One-sided Fisher p = {fisher_exact([[a, len(f)-a], [b, len(u)-b]], "greater")[1]:.2f}')
    n = sum(s['list'] == 'flagged' for s in BENDS.values()); A, B = a+.5, len(f)-a+.5; P = lambda j: comb(n, j)*np.exp(betaln(A+j, B+n-j)-betaln(A, B))
    print(f'If the {n} bends flagged now break at that rate (Jeffreys prior, treated as independent): {n*A/(A+B):.1f} expected, at least one {1-P(0):.0%}, at least two {1-P(0)-P(1):.0%}')
    if '--images' in sys.argv: pictures(sys.argv[sys.argv.index('--images')+1])
    print(f'\n{time.time()-t0:.0f} s')
