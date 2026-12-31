"""5-min 1-5 Hz and 5-15 Hz RMS (um/s) for one HV vertical channel, one day at a time.
Same filter, demeaning and scale as the author's extract_waveform_window. A bin with under 95% of its samples is missing.
usage: seismic_continuous.py STA START END OUT.csv [threads]"""
import sys, io, csv, os, time, urllib.request, urllib.error
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.signal import butter, sosfiltfilt
from obspy import read, UTCDateTime
U = 'https://service.earthscope.org/fdsnws/dataselect/1/query?net=HV&sta=%s&loc=--&cha=HHZ&starttime=%s&endtime=%s'
SC = 1e6 / 4.81e8

def fetch(sta, a, b):
    for k in range(5):
        try:
            r = urllib.request.urlopen(U % (sta, a, b), timeout=180); return r.read() if r.status == 200 else b''
        except urllib.error.HTTPError as e:
            if e.code in (204, 404): return b''
            err = e
        except Exception as e: err = e
        time.sleep(3 * (k + 1))
    raise err

def bins(raw, t0, n):
    """n consecutive 5-min bins from UTCDateTime t0: end time, r15, r515, share of samples present"""
    out = [[str(t0 + 300 * (i + 1))[:16], '', '', 0.0] for i in range(n)]
    if len(raw) < 512: return out
    st = read(io.BytesIO(raw)); fs = st[0].stats.sampling_rate; N = int(round(300 * fs))
    x = np.full(N * n, np.nan)
    for tr in st:
        if tr.stats.sampling_rate != fs: continue
        i = int(round((tr.stats.starttime - t0) * fs)); d = tr.data.astype(float)
        lo, hi = max(i, 0), min(i + len(d), len(x))
        if hi > lo: x[lo:hi] = d[lo - i:hi - i]
    s = [butter(4, b, btype='bandpass', fs=fs, output='sos') for b in ([1., 5.], [5., 15.])]
    for i in range(n):
        v = x[i * N:(i + 1) * N]; ok = np.isfinite(v); out[i][3] = round(float(ok.mean()), 4)
        if ok.mean() < .95: continue
        if not ok.all(): v = np.interp(np.arange(N), np.flatnonzero(ok), v[ok])
        v = (v - v.mean()) * SC
        out[i][1:3] = [float(np.sqrt(np.mean(sosfiltfilt(q, v) ** 2))) for q in s]
    return out

if __name__ == '__main__':
    sta, d, end, out = sys.argv[1], date.fromisoformat(sys.argv[2]), date.fromisoformat(sys.argv[3]), sys.argv[4]
    n = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    done = {l[:10] for l in open(out) if l[11:16] == '12:00'} if os.path.exists(out) else set()
    days = [d + timedelta(i) for i in range((end - d).days + 1)]; days = [x for x in days if str(x) not in done]
    def one(x):
        try: return bins(fetch(sta, f'{x}T00:00:00', f'{x + timedelta(1)}T00:00:00'), UTCDateTime(str(x)), 288)
        except Exception as e: print(x, repr(e)[:200], flush=True); return []
    with ThreadPoolExecutor(n) as ex, open(out, 'a', newline='') as f:
        w = csv.writer(f)
        for r in ex.map(one, days): w.writerows(r); f.flush()
