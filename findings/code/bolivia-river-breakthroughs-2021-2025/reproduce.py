#!/usr/bin/env python3
"""Reproduce the numbers for four river breakthroughs in the Mamore basin, Bolivia, from public data.
Needs: pip install rasterio numpy scipy scikit-image pyproj requests pandas openpyxl pillow
No login or key. Reads small windows of Sentinel-2 L2A (AWS), Sentinel-1 RTC (Planetary Computer) and the
published cutoff census (Zenodo 10.5281/zenodo.18340214). Usage: python reproduce.py [--images DIR]
"""
import os, sys, io, ast, json, time
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR', AWS_NO_SIGN_REQUEST='YES', GDAL_HTTP_MAX_RETRY='4', GDAL_HTTP_RETRY_DELAY='2')
import numpy as np, requests, rasterio, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from rasterio.windows import from_bounds
from rasterio.warp import transform as warp
from rasterio.enums import Resampling
from scipy.ndimage import distance_transform_edt as edt, uniform_filter, label
from skimage.graph import MCP_Geometric
from pyproj import Transformer

S2 = 'https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/'
S1 = 'https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/'
to_utm = Transformer.from_crs(4326, 32720, always_xy=True)
# breach: point on the new channel; A, B: fixed points on the river upstream and downstream of the loop
SITES = {
 'puerto-villarroel': dict(river='Ichilo', breach=(-64.7704,-16.86214), A=(-64.77507,-16.85939), B=(-64.77045,-16.86738), box=(-1200,-1500,4500,2200),
     before='S2A_20KLG_20240718_0_L2A', after='S2A_20KLG_20250913_0_L2A', neck=('S2A_20KLG_20240718_0_L2A','S2B_20KLG_20241031_0_L2A'),
     s1=('S1A_IW_GRDH_1SDV_20250227T095147_20250227T095212_058080_072C01_rtc','S1A_IW_GRDH_1SDV_20250311T095148_20250311T095213_058255_073320_rtc'), view=(1500,200,2700)),
 'monterrey': dict(river='Ichilo', breach=(-64.5428,-17.07671), A=(-64.55946,-17.06881), B=(-64.5464,-17.08102), box=(-2500,-3000,6000,3500),
     before='S2A_20KLG_20240718_0_L2A', after='S2A_20KLG_20260928_0_L2A', neck=('S2A_20KLG_20240718_0_L2A','S2C_20KLG_20251011_0_L2A','S2C_20KLG_20251110_0_L2A'),
     s1=('S1C_IW_GRDH_1SDV_20251112T095044_20251112T095109_004979_009DA9_rtc','S1C_IW_GRDH_1SDV_20251118T225027_20251118T225052_005074_00A0DD_rtc','S1C_IW_GRDH_1SDV_20251124T095044_20251124T095109_005154_00A399_rtc'), view=(1300,100,3300)),
 'mamore-north': dict(river='Mamore', breach=(-64.79708,-15.47879), A=(-64.80411,-15.47258), B=(-64.8051,-15.4798), box=(-1500,-2500,4500,2500),
     before='S2B_20LLH_20240703_0_L2A', after='S2B_20LLH_20260812_0_L2A', neck=('S2B_20LLH_20240703_0_L2A','S2B_20LLH_20241110_0_L2A','S2C_20LLH_20250603_0_L2A'),
     s1=('S1C_IW_GRDH_1SDV_20250603T225047_20250603T225112_002624_rtc','S1A_IW_GRDH_1SDV_20250615T095122_20250615T095147_059655_07683D_rtc'), view=(1100,-200,2700)),
 'mamore-south': dict(river='Mamore', breach=(-64.77298,-15.60351), A=(-64.77998,-15.59333), B=(-64.76799,-15.60843), box=(-2500,-5000,2000,2000),
     before='S2A_20LLH_20210724_1_L2A', after='S2A_20LLH_20220917_0_L2A', neck=('S2A_20LLH_20210724_1_L2A','S2A_20LLH_20211121_1_L2A'),
     s1=('S1B_IW_GRDH_1SDV_20211221T225125_20211221T225150_030129_039909_rtc','S1A_IW_GRDH_1SDV_20220806T095117_20220806T095142_044430_054D56_rtc'), view=(-300,-1700,2700)),
}
# last image with the neck whole, first image with it open, centre of the neck
OPENING = {'mamore-north': ('S2C_20LLH_20250603_0_L2A','S2A_20LLH_20250605_0_L2A',(-64.7955,-15.4790)), 'mamore-south': ('S2A_20LLH_20211121_1_L2A','S2A_20LLH_20220209_0_L2A',(-64.7772,-15.6102)),
 'puerto-villarroel': ('S2B_20KLG_20241031_0_L2A','S2C_20KLG_20250315_0_L2A',(-64.7690,-16.8650)), 'monterrey': ('S2C_20KLG_20251110_0_L2A','S2B_20KLG_20251125_0_L2A',(-64.5451,-17.0743))}
# clear dry-season to early wet-season images in 2026 used to test whether the old bends are sealed
ENDS = {
 'puerto-villarroel': ('S2B_20KLG_20260812_0_L2A', 'S2A_20KLG_20260829_0_L2A', 'S2A_20KLG_20260928_0_L2A', 'S2B_20KLG_20261110_0_L2A', 'S2B_20KLG_20261220_0_L2A'),
 'monterrey': ('S2B_20KLG_20260812_0_L2A', 'S2A_20KLG_20260829_0_L2A', 'S2C_20KLG_20260926_0_L2A', 'S2B_20KLG_20261110_0_L2A', 'S2B_20KLG_20261220_0_L2A'),
 'mamore-north': ('S2B_20LLH_20260812_0_L2A', 'S2A_20LLH_20260829_0_L2A', 'S2A_20LLH_20261008_0_L2A', 'S2B_20LLH_20261021_0_L2A', 'S2B_20LLH_20261110_0_L2A'),
 'mamore-south': ('S2B_20LLH_20260812_0_L2A', 'S2B_20LLH_20260822_0_L2A', 'S2A_20LLH_20260908_0_L2A', 'S2A_20LLH_20260928_0_L2A', 'S2B_20LLH_20261110_0_L2A'),
}
LS = 'https://planetarycomputer.microsoft.com/api/stac/v1/collections/landsat-c2-l2/items/'
from functools import lru_cache
@lru_cache(None)
def get(url):
    for i in range(4):
        r = requests.get(url, timeout=40)
        if r.ok: return r.json()
        time.sleep(2*(i+1))
    r.raise_for_status()
def read(href, box, res, rs=Resampling.average):
    with rasterio.open(href) as d:
        w = from_bounds(*box, d.transform); n = (round((box[3]-box[1])/res), round((box[2]-box[0])/res))
        a = d.read(1, window=w, out_shape=n, resampling=rs, boundless=True, fill_value=0).astype(float)
    return a
def s2_water(item, box, res):
    it = get(S2+item); off = 0 if it['properties'].get('earthsearch:boa_offset_applied', True) else 1000
    g = read(it['assets']['green']['href'], box, res); m = read(it['assets']['swir16']['href'], box, res, Resampling.bilinear if res < 20 else Resampling.average)
    blank = ((g <= 0) | (m <= 0)).mean()
    if blank > .02: raise SystemExit(f'{item}: {blank:.0%} of the window has no data')
    g, m = np.maximum(g-off, 1), np.maximum(m-off, 1)
    return (g-m)/(g+m) > 0
def trace(w, a, b, res):
    """length of the least-cost path through water, kept near the channel centre"""
    d = edt(w); cost = np.where(w, 1+4/np.maximum(d, 1), 5000.)
    narrow = w & ~(edt(~(d >= 2)) <= 2); cost[narrow] = 30
    near = lambda p: tuple(np.argwhere(d >= 2)[np.argmin(((np.argwhere(d >= 2)-p)**2).sum(1))])
    m = MCP_Geometric(cost); s, e = near(a), near(b); m.find_costs([s], [e]); p = np.array(m.traceback(e))
    return p, np.hypot(*np.diff(p, axis=0).T).sum()*res/1000
def opening(k):
    """radar at the pixels that went from land to water between the two Sentinel-2 images"""
    a, b, c = OPENING[k]; X, Y = to_utm.transform(*c); h = 600; bx = (X-h, Y-h, X+h, Y+h); im = []
    for i in (a, b):
        it = get(S2+i); o = 0 if it['properties'].get('earthsearch:boa_offset_applied', True) else 1000
        g, n = read(it['assets']['green']['href'], bx, 10)-o, read(it['assets']['nir']['href'], bx, 10, Resampling.bilinear)-o
        if (g+n <= 200).mean() > .02: raise SystemExit(f'{i}: unusable values')
        im.append((g-n)/(g+n))
    l, n = label((im[0] < -.25) & (im[1] > -.05), np.ones((3,3))); yy, xx = np.mgrid[-h+5:h:10, -h+5:h:10]; rad = np.hypot(xx, yy)
    m = l == max(range(1, n+1), key=lambda i: (l==i).sum()/(1+rad[l==i].min()/60)*((l==i).sum() >= 15))
    core = m & (edt(m) >= (2 if (edt(m) >= 2).sum() >= 12 else 1)); land = edt(~((im[0] > -.3) | (im[1] > -.3))) >= 6
    tk = get('https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-rtc')['token']; out = []
    for i in SITES[k]['s1']:
        v = read(get(S1+i)['assets']['vv']['href']+'?'+tk, bx, 10); out.append((i.split('_')[4][:8], 10*np.log10(v[core].mean()), 10*np.log10(v[land].mean())))
    return k, a.split('_')[2], b.split('_')[2], int(m.sum()), out
def ends(k):
    """dry land along the easiest way from the far side of the old bend back to the river, by each of its two arms"""
    s = SITES[k]; X, Y = to_utm.transform(*s['breach']); b = s['box']; box = (X+b[0], Y+b[1], X+b[2], Y+b[3])
    rc = lambda ll: (lambda q: np.array([(box[3]-q[1])/20, (q[0]-box[0])/20]))(to_utm.transform(*ll))
    old, _ = trace(s2_water(s['before'], box, 20), rc(s['A']), rc(s['B']), 20); new, _ = trace(s2_water(ENDS[k][0], box, 20), rc(s['A']), rc(s['B']), 20)
    old, new = old*2, new*2; out = []
    with ThreadPoolExecutor(5) as p: masks = list(p.map(lambda i: s2_water(i, box, 10), ENDS[k]))
    for item, w in zip(ENDS[k], masks):
        top = np.array(w.shape)-1
        def away(p):
            m = np.ones(w.shape, bool); m[tuple(np.clip(p, 0, top).T)] = 0; return edt(m)
        river = away(new); i = int(np.argmax(river[tuple(np.clip(old, 0, top).T)])); far = old[i]
        up, down = away(old[:i]), away(old[i:]); yy, xx = np.mgrid[:w.shape[0], :w.shape[1]]; home = np.hypot(yy-far[0], xx-far[1]) < 25; row = []
        for mine, other in ((up, down), (down, up)):
            c = np.where(w, 1e-4, 1.); c[(mine > other) & ~home & (river > 4)] = -1; c[mine > 40] = -1
            cum, _ = MCP_Geometric(c).find_costs([tuple(far)]); v = float(np.where((river <= 5) & w, cum, np.inf).min())
            row.append(round(v)*10 if np.isfinite(v) else None)
        out.append((item.split('_')[2], *row))
    return k, out
def landsat_check():
    tk = get('https://planetarycomputer.microsoft.com/api/sas/v1/token/landsat-c2-l2')['token']; X, Y = to_utm.transform(*OPENING['mamore-south'][2]); h = 600; bx = (X-h, Y-h-1e7, X+h, Y+h-1e7); out = []  # Landsat stores southern scenes with negative northings
    for i in ('LC08_L2SP_232071_20211121_02_T1', 'LC08_L2SP_232071_20220209_02_T1'):
        A = get(LS+i)['assets']; f = lambda b: read(A[b]['href']+'?'+tk, bx, 30, Resampling.nearest)*2.75e-5-.2; g, m = f('green'), f('swir16')
        l, _ = label((g-m)/(g+m) > 0); out.append((i.split('_')[3], int((np.bincount(l.ravel())[1:] > 60).sum())))
    return out
def site(k):
    s = SITES[k]; X, Y = to_utm.transform(*s['breach']); b = s['box']; box = (X+b[0], Y+b[1], X+b[2], Y+b[3])
    rc = lambda ll, bx, r: (lambda q: np.array([(bx[3]-q[1])/r, (q[0]-bx[0])/r]))(to_utm.transform(*ll))
    wb, wa = s2_water(s['before'], box, 20), s2_water(s['after'], box, 20)
    pb, lb = trace(wb, rc(s['A'], box, 20), rc(s['B'], box, 20), 20); pa, la = trace(wa, rc(s['A'], box, 20), rc(s['B'], box, 20), 20)
    # neck: narrowest dry gap (10 m grid) between the two arms of the old loop, within 700 m of the breach
    h = 700; nb = (X-h, Y-h, X+h, Y+h); necks = []
    px = np.c_[box[0]+(pb[:,1]+.5)*20, box[3]-(pb[:,0]+.5)*20]; q = np.nonzero((abs(px[:,0]-X) < h) & (abs(px[:,1]-Y) < h))[0]
    cut = np.argmax(np.diff(q)); arms = [q[:cut+1], q[cut+1:]]
    seeds = [[(int((nb[3]-px[i,1])/10), int((px[i,0]-nb[0])/10)) for i in a] for a in arms]
    for it in s['neck']:
        wn = s2_water(it, nb, 10); D = []
        for sd in seeds:
            m = np.ones_like(wn); m[tuple(np.array(sd).T)] = 0; D.append(edt(m))
        main = []
        for a, sd in zip((wn & (D[0] < D[1]), wn & (D[1] < D[0])), seeds):
            l, _ = label(a, np.ones((3,3))); main.append(l == np.bincount([l[p] for p in sd if l[p]]).argmax())
        necks.append((it.split('_')[2], max(0, (edt(~main[0])[main[1]].min()-1)*10)))
    # Sentinel-1: are the two arms joined by low-backscatter pixels inside the same 1.4 km window?
    tk = get('https://planetarycomputer.microsoft.com/api/sas/v1/token/sentinel-1-rtc')['token']; radar = []
    for i in s['s1']:
        v = read(get(S1+i)['assets']['vv']['href']+'?'+tk, nb, 10)
        if (v <= 0).mean() > .02: raise SystemExit(f'{i}: no data at the site')
        db = 10*np.log10(uniform_filter(v, 3)); water = main[0] | main[1]; core = edt(water) >= 3; land = edt(~wn) >= 5
        lw, ll = np.median(db[core]), np.median(db[land]); l, _ = label(db < lw+(ll-lw)/3, np.ones((3,3)))
        ids = [set(np.unique(l[m & (edt(m) >= 3)]))-{0} for m in main]; big = np.bincount(l.ravel())
        joined = any(big[j] > 300 for j in ids[0] & ids[1]); radar.append((i.split('_')[4][:8], round(lw,1), round(ll,1), joined))
    return k, lb, la, necks, radar
def census():
    r = requests.get('https://zenodo.org/api/records/18340214/files/cutoff_data_Amazon_upload.xlsx/content', timeout=60)
    d = pd.read_excel(io.BytesIO(r.content)); xy = []
    for q in d.itertuples():
        x, y = np.mean(ast.literal_eval(q.centerline_x)), np.mean(ast.literal_eval(q.centerline_y))
        xy.append(to_utm.transform(*Transformer.from_crs(q.crs, 4326, always_xy=True).transform(x, y)))
    cx, cy = zip(*[(a, b) for a, b in zip(d.centerline_x, d.centerline_y)])
    L = [np.hypot(np.diff(ast.literal_eval(a)), np.diff(ast.literal_eval(b))).sum() for a, b in zip(cx, cy)]
    return d.assign(x=[p[0] for p in xy], y=[p[1] for p in xy], year=d.year_cutoff_initiation, L=L)
def pictures(out):
    from PIL import Image
    def save(name, item, bx, gain):
        with rasterio.open(get(S2+item)['assets']['visual']['href']) as d:
            a = d.read(window=from_bounds(*bx, d.transform), out_shape=(3, 512, 512), resampling=Resampling.bilinear)
        f = f'{out}/{name}.webp'; Image.fromarray(np.clip(a.transpose(1,2,0)*gain, 0, 255).astype(np.uint8)).save(f, quality=82); print(f, os.path.getsize(f)//1000, 'KB', round(bx[2]-bx[0]), 'm wide')
    for k, s in SITES.items():
        X, Y = to_utm.transform(*s['breach']); dx, dy, h = s['view']; bx = (X+dx-h, Y+dy-h, X+dx+h, Y+dy+h)
        for t in ('before', 'after'): save(f'{k}-{t}', s[t], bx, 1.5)
        X, Y = to_utm.transform(*OPENING[k][2]); save(f'{k}-old-mouths-2026', ENDS[k][-1], (X-700, Y-700, X+700, Y+700), 1.4)
if __name__ == '__main__':
    t0 = time.time(); ex = ThreadPoolExecutor(24); fc = ex.submit(census); fs = [ex.submit(site, k) for k in SITES]; fo = [ex.submit(opening, k) for k in OPENING]; fl = ex.submit(landsat_check); fe = [ex.submit(ends, k) for k in ENDS]
    c = fc.result(); print(f'census: {len(c)} cutoffs, years {c.year.min()}-{c.year.max()}')
    for k, lb, la, neck, radar in (f.result() for f in fs):
        X, Y = to_utm.transform(*OPENING[k][2]); d = np.hypot(c.x-X, c.y-Y); j = d.idxmin()
        print(f"\n{k} {SITES[k]['river']} {OPENING[k][2][1]:.4f}, {OPENING[k][2][0]:.4f}")
        print(f'  channel A-B {lb:.1f} km before, {la:.1f} km after: shortened by {lb-la:.1f} km')
        for q in neck: print(f'  neck {q[1]:.0f} m of dry land on {q[0]} (10 m pixels, so +/- 10-20 m)')
        for r in radar: print(f'  Sentinel-1 {r[0]}: water {r[1]} dB, land {r[2]} dB, arms joined: {r[3]}')
        print(f'  nearest census cutoff: {d[j]/1000:.1f} km away, year {c.year[j]}; nearest from 2017 on: {d[c.year>=2017].min()/1000:.1f} km')
    print('\nRadar at the pixels that turned from land to water')
    for k, a, b, n, out in (f.result() for f in fo):
        print(f'  {k} (Sentinel-2 {a} land, {b} water, {n} pixels): ' + '; '.join(f'{d} breach {v:.1f} dB, land {q:.1f} dB' for d, v, q in out))
    print('  mamore-south Landsat 8, separate water bodies in the 1.2 km window (2 = neck whole, 1 = open):', fl.result())
    print('\nOld bends in 2026: metres of dry land between the old bend and the river, upstream arm / downstream arm (0 = open water, 10 m pixels)')
    for k, rows in (f.result() for f in fe): print(f'  {k}: ' + '; '.join(f'{d} {u} / {v}' for d, u, v in rows))
    here = os.path.dirname(os.path.abspath(__file__)); print('\nControls (from the saved hit tables of the full run)')
    h = pd.read_csv(f'{here}/control_hits_2017_2021.csv'); ids = [654,655,722,1054,69,213,283,323,803,958,171,172,467]
    n5 = h.new_frac > .5; found = {}
    for i in ids:
        r = c.loc[i]; d = np.hypot(h.x-r.x, h.y-r.y); ok = h[h.passes & (d < .6*r.L+500)]
        found[i] = 'found' if len(ok) else 'missed'; print(f'  census {i} {r.year} loop {r.L/1000:.1f} km: {found[i]}', '' if not len(ok) else f'(new ground {ok.new_frac.max():.2f})')
    print('  known cutoffs found', list(found.values()).count('found'), 'of', len(ids), '| automatic hits', int(h.passes.sum()), '| with rule 5', int((h.passes & n5).sum()))
    for f, n in (('stable_reach_hits_2021_2026.csv','stable Guapore reach'), ('search_hits_2021_2026.csv','search 2021-2026')):
        q = pd.read_csv(f'{here}/{f}'); print(f'  {n}: hits {int(q.passes.sum())}, with rule 5 (>50% new ground) {int((q.passes & (q.new_frac > .5)).sum())}')
    if '--images' in sys.argv: pictures(sys.argv[sys.argv.index('--images')+1])
    print(f'\n{time.time()-t0:.0f} s')
