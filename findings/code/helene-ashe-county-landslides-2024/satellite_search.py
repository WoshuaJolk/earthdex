"""Apply search-rules.md version 2 to one year. Needs band strips prepared separately. Usage: satellite_search.py 24|23"""
import sys, json, pickle, numpy as np
from scipy import ndimage as nd
from rasterio.transform import Affine
from skimage.measure import regionprops
from pyproj import Transformer
Y = sys.argv[1]
t, epsg, W, H = pickle.load(open('data/grid.pkl', 'rb')); T = Affine(*t)
L = lambda n: np.load(f'data/{n}.npy', mmap_mode='r')
def bands(d):
    r = L(d+'_B04').astype('f4')*1e-4; n = L(d+'_B08').astype('f4')*1e-4; s = np.asarray(L(d+'_SCL'))
    bad = np.isin(s, (0, 1, 3, 8, 9, 10)) | (r <= 0) | (n <= 0)
    return (n-r)/np.maximum(n+r, 1e-3), r, nd.binary_dilation(bad, iterations=2)
def local_median(x, bad, k=16):
    h, w = x.shape; h2, w2 = h//k*k, w//k*k
    b = np.where(bad, np.nan, x)[:h2, :w2].reshape(h2//k, k, w2//k, k).transpose(0, 2, 1, 3).reshape(h2//k, w2//k, -1)
    import warnings; warnings.simplefilter('ignore')
    m = np.nanmedian(b, 2); m = np.where(np.isnan(m), np.nanmedian(m), m); m = nd.median_filter(m, 5)
    z = nd.zoom(m, (h/m.shape[0], w/m.shape[1]), order=1); return z[:h, :w]
v0, r0, b0 = bands('pre'+Y); valid = ~b0; core = (v0 >= .60) & ~b0; body = core.copy(); drops = []
for p in ('a', 'b'):
    v, r, b = bands(p+Y); core &= ~b & (r-r0 >= .08) & (v0-v >= .30); body &= ~b & (r-r0 >= .05) & (v0-v >= .25); valid &= ~b; drops.append(v0-v)
assert valid.mean() > .5, 'less than half the ground is usable: control is void'
dem = np.asarray(L('dem')); g = nd.gaussian_filter(dem, 1); gy, gx = np.gradient(g, 10.); slope = np.degrees(np.arctan(np.hypot(gx, gy)))
low = nd.minimum_filter(dem, size=31); lab, n = nd.label(body, np.ones((3, 3))); to = Transformer.from_crs(epsg, 4326, always_xy=True).transform
cc = nd.sum(core, lab, np.arange(n+1)); out = []; why = dict(patches=n, core=0, area=0, slope=0, top=0, relief=0, valley=0)
for q in regionprops(lab):
    if cc[q.label] < 3: why['core'] += 1; continue
    if q.area*100 < 500: why['area'] += 1; continue
    r, c = q.coords.T; z = dem[r, c]; s = slope[r, c]
    if np.median(s) < 12: why['slope'] += 1; continue
    if np.median(s[z >= np.quantile(z, .8)]) < 18: why['top'] += 1; continue
    if np.ptp(z) < 15: why['relief'] += 1; continue
    if z.max()-low[r[z.argmax()], c[z.argmax()]] < 25: why['valley'] += 1; continue
    P = np.c_[c-c.mean(), r-r.mean()].astype(float); ev, U = np.linalg.eigh(np.cov(P.T)+np.eye(2)/12); el = float(np.sqrt(ev[1]/ev[0])); ang = 0
    i = z.argmax(); x, y = T*(c[i]+.5, r[i]+.5); xm, ym = T*(c.mean()+.5, r.mean()+.5); lo, la = to(x, y); lom, lam = to(xm, ym)
    out.append(dict(id=int(q.label), lon=round(lo, 5), lat=round(la, 5), clon=round(lom, 5), clat=round(lam, 5), area=int(q.area*100), relief=round(float(np.ptp(z))), slope=round(float(np.median(s))), elong=round(el, 1), angle=round(float(ang)), drop=round(float(np.median(np.minimum(*[d[r, c] for d in drops]))), 2), pre=round(float(np.median(v0[r, c])), 2)))
np.save(f'out/v2_lab{Y}.npy', np.where(np.isin(lab, [o['id'] for o in out]), lab, 0).astype('i4'))
json.dump(out, open(f'out/v2_hits{Y}.json', 'w'), indent=0)
print(Y, 'grid', W, H, 'valid km2', round(valid.sum()/1e4), 'forest km2', round(((v0 >= .7) & valid).sum()/1e4), 'rejected', why, 'HITS', len(out))
