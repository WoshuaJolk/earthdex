"""Extra checks added AFTER the main result was seen. Run after score_continuous.py, same arguments."""
import sys, io, json, contextlib, os, numpy as np, pandas as pd
A, C, O = sys.argv[1:4]; ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score_continuous.py')).read(), ns)
W, Z, THR, R, P, H = (ns[k] for k in ('W', 'Z', 'THR', 'R', 'P', 'H')); ez = np.sort(R[R.label == 1].z if 'z' in R else Z(R.s, R.g)[R.label == 1])
def ci(m, n=10000):
    k = W[m].groupby('ep').hit.agg(['sum', 'size']).values; j = np.random.default_rng(1).integers(0, len(k), (n, len(k))); b = k[j, 0].sum(1) / k[j, 1].sum(1)
    return f"{W[m].hit.mean():.3f} [{np.percentile(b, 2.5):.3f}, {np.percentile(b, 97.5):.3f}] windows={m.sum()} flagged={W[m].hit.sum()} pauses={len(k)}"
# HVO alert level: from 2026-04-10 HVO dropped to ADVISORY in pauses and raised to WATCH when precursory lava began or an episode was imminent
o = [x for x in json.load(open(f'{C}/hans.json')) if x['level']]
L = pd.Series([x['level'] for x in o], index=pd.to_datetime([x['t'] for x in o])).sort_index(); L = L[~L.index.duplicated(keep='last')]
ch = L[L != L.shift()]; ch = ch[ch.index >= '2026-04-10']
adv = [(a, ch.index[i + 1] if i + 1 < len(ch) else pd.Timestamp('2026-12-28 16:15')) for i, (a, v) in enumerate(ch.items()) if v == 'ADVISORY']
W['adv'] = [any(a <= t - 12*H and t <= b - 24*H for a, b in adv) for t in W.T0]; al = pd.Series(True, W.index)
print('all quiet windows      ', ci(al)); print('>=7 d after an episode ', ci(W.h_after >= 168)); print('no 52-day pause (EP55)  ', ci(W.ep != 55))
print('HVO ADVISORY only      ', ci(W.adv)); print('ADVISORY and >=7 d after', ci(W.adv & (W.h_after >= 168)))
f = W[W.adv & W.hit]; print('ADVISORY flagged by', f.by.value_counts().to_dict(), '| satellite power MW, median and 90th pct', np.expm1(f.g[f.g > 0]).quantile([.5, .9]).round().tolist())
for q in (.05, .01): t = W.z[W.adv].quantile(1 - q); print(f'threshold flagging {q:.0%} of ADVISORY windows ({t:.2f}): episodes caught {(ez > t).sum()}/20; all quiet windows flagged {(W.z > t).mean():.3f}')
e = ns['series'](1); e['on'] = e.z > THR; e['q'] = False
for _, p in P.iterrows():
    for a, b in adv:
        lo, hi = max(p.qa + 12*H, a + 12*H), min(p.qb, b - 24*H)
        if lo < hi: e.loc[lo:hi, 'q'] = True
d = e[e.q]; on = d.index[d.on]; n = sum(i == 0 or t - on[i-1] > 12*H for i, t in enumerate(on)); D = len(d) / 288
print(f'continuous, ADVISORY only: {n} alarms in {D:.1f} days = {n/D*30:.1f} per 30 days; in alarm {d.on.mean():.3f} of the time')
from scipy.stats import rankdata
r = rankdata(np.r_[ez, W.z]); n = len(ez); print('AUROC of the fused score, episodes against all quiet windows', round((r[:n].sum() - n*(n+1)/2) / n / len(W), 3))
W[['ep', 'T0', 'z', 'hit', 'adv', 'by']].assign(z=W.z.round(4), T0=W.T0.dt.strftime('%Y-%m-%dT%HZ')).to_csv(f'{O}/quiet_windows.csv', index=False)
x = np.round(np.arange(-1.0, 1.21, .05), 2); x = np.sort(np.r_[x[x != -.4], -.3986])
pd.DataFrame(dict(threshold=x, episodes_pct=[100*(ez > t).mean() for t in x], quiet_pct=[round(100*(W.z > t).mean(), 2) for t in x], advisory_pct=[round(100*(W.z[W.adv] > t).mean(), 2) for t in x])).to_csv(f'{O}/threshold_tradeoff.csv', index=False)
