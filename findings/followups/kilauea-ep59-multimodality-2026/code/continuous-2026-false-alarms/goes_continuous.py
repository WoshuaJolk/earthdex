"""Fire power in 7x7 GOES-18 pixels over Halemaumau for every full-disk scan.
Same projection, pixel box and fill handling as the author's fetch_goes_fdcf_point.
usage: goes_continuous.py START END OUT.csv [threads]"""
import sys, re, io, csv, os, time, urllib.request, urllib.parse
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
import numpy as np, h5py
LAT, LON = 19.4069, -155.2834
B = 'https://noaa-goes18.s3.amazonaws.com/'

def get(u):
    for a in range(5):
        try: return urllib.request.urlopen(u, timeout=60).read()
        except Exception as e:
            err = e; time.sleep(2 * (a + 1))
    raise err
sc = lambda v: float(np.asarray(v).ravel()[0])

def keys(d):
    p = f"ABI-L2-FDCF/{d.year}/{d.timetuple().tm_yday:03d}/"
    return re.findall('<Key>([^<]+)', get(B + '?list-type=2&prefix=' + urllib.parse.quote(p)).decode())

def box(raw):
    with h5py.File(io.BytesIO(raw), 'r') as ds:
        a = ds['goes_imager_projection'].attrs
        re_, rp = sc(a['semi_major_axis']), sc(a['semi_minor_axis'])
        H = sc(a['perspective_point_height']) + re_; l0 = np.deg2rad(sc(a['longitude_of_projection_origin']))
        la, lo = np.deg2rad(LAT), np.deg2rad(LON)
        ph = np.arctan(rp**2 / re_**2 * np.tan(la)); e2 = 1 - rp**2 / re_**2
        rc = rp / np.sqrt(1 - e2 * np.cos(ph)**2)
        x, y, z = H - rc*np.cos(ph)*np.cos(lo-l0), -rc*np.cos(ph)*np.sin(lo-l0), rc*np.sin(ph)
        yr, xr = np.arctan(z/x), np.arcsin(-y/np.sqrt(x*x+y*y+z*z))
        ax = lambda n: ds[n][:]*sc(ds[n].attrs['scale_factor'])+sc(ds[n].attrs['add_offset'])
        ix, iy = int(np.argmin(abs(ax('x')-xr))), int(np.argmin(abs(ax('y')-yr)))
        s = np.s_[iy-3:iy+4, ix-3:ix+4]
        v = ds['Power']; p = v[s].astype(float); fv = v.attrs.get('_FillValue')
        if fv is not None: p[p == sc(fv)] = np.nan
        p = p*sc(v.attrs.get('scale_factor', 1.))+sc(v.attrs.get('add_offset', 0.))
        return ix, iy, float(np.nansum(p)), int((~np.isnan(p)).sum()), ' '.join(map(str, ds['Mask'][s].ravel()))

def one(k):
    s = re.search(r'_s(\d{13})', k).group(1)
    try: return [s, *box(get(B + k)), '']
    except Exception as e: return [s, '', '', '', '', '', repr(e)[:120]]

if __name__ == '__main__':
    d, end, out = date.fromisoformat(sys.argv[1]), date.fromisoformat(sys.argv[2]), sys.argv[3]
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 24
    done = {l.split(',')[0][:7] for l in open(out)} if os.path.exists(out) else set()
    with ThreadPoolExecutor(n) as ex, open(out, 'a', newline='') as f:
        w = csv.writer(f)
        while d <= end:
            if f"{d.year}{d.timetuple().tm_yday:03d}" not in done:
                w.writerows(list(ex.map(one, keys(d)))); f.flush()
            d += timedelta(1)
