"""Apply the frozen two-sensor rule to the continuous record. See PROTOCOL.md.
usage: score_continuous.py AUTHOR_DIR CACHE_DIR OUT_DIR"""
import sys, glob, numpy as np, pandas as pd
A, C, O = sys.argv[1:4]
f = pd.read_csv(f'{A}/results/window_features_causal.csv'); X = ['seis_hflf_pre_max', 'goes_pre_log']
M, S = f[X].mean().values, f[X].std(ddof=0).values
Z = lambda s, g: ((s - M[0]) / S[0] + (g - M[1]) / S[1]) / 2
THR = Z(f[X[0]], f[X[1]])[f.label == 0].max()
co = pd.read_csv(f'{A}/results/cohort_40_windows.csv', parse_dates=['t0_utc', 't_end_utc'])
ep = co[co.label == 1].sort_values('t0_utc'); nx = lambda c: ep[c].dt.tz_localize(None)
ends = [pd.Timestamp('2025-12-24 12:13')] + list(nx('t_end_utc'))[:-1]; starts = list(nx('t0_utc')); H = pd.Timedelta('1h')
P = pd.DataFrame(dict(ep=ep.ep.values, a=ends, b=starts)); P['qa'], P['qb'] = P.a + 72*H, P.b - 72*H

g = pd.concat([pd.read_csv(x, header=None, names=['s','ix','iy','frp','n','mask','err'], dtype={'s': str}) for x in sorted(glob.glob(f'{C}/goes_*.csv'))])
print('satellite scans', len(g), 'unreadable', g.frp.isna().sum(), 'pixel positions', g[['ix','iy']].dropna().drop_duplicates().values.tolist())
g['t'] = pd.to_datetime(g.s.str[:11], format='%Y%j%H%M').dt.floor('10min')
g = g.dropna(subset=['frp']).drop_duplicates('t').set_index('t').sort_index()
s = pd.read_csv(f'{C}/rimd.csv', header=None, names=['t','lf','hf','cov'], parse_dates=['t']).drop_duplicates('t').set_index('t').sort_index()
idx = pd.date_range('2025-12-24 00:05', '2026-12-29 00:00', freq='5min'); s = s.reindex(idx)
s['r'] = s.hf / (s.lf + 1e-9); s['r30'] = s.r.rolling(6, min_periods=3).median()
G = np.log1p(g.frp.clip(lower=0))
print('seismic bins missing', round(float(s.r.isna().mean()), 4), '| satellite slots missing', round(1 - G.index.isin(pd.date_range(idx[0].floor('D'), idx[-1], freq='10min')).sum() / (len(idx) / 2), 4))

def feat(T0):
    w = s.r[T0 - pd.Timedelta('715min'):T0 - pd.Timedelta('5min')]
    q = G.reindex([T0 - pd.Timedelta(minutes=m) for m in (120, 60, 30)])
    return w.rolling(6, min_periods=3).median().max(), q.max(), w.notna().mean(), int(q.notna().sum())
# check on the author's own 40 windows (T0 rounded to 5 min / 10-min scans)
R = []
for _, r in co.iterrows():
    T = r.t0_utc.tz_localize(None).floor('5min'); a = feat(T.floor('10min'))
    R.append((r.window_id, r.label, a[0], a[1], Z(a[0], a[1]) > THR))
R = pd.DataFrame(R, columns=['id','label','s','g','hit']); print('author windows re-scored from raw: hits', R[R.label==1].hit.sum(), 'false', R[R.label==0].hit.sum())

W = []
for _, p in P.iterrows():
    for T in pd.date_range((p.qa + 12*H).ceil('h'), p.qb.floor('h'), freq='h'):
        W.append((p.ep, T, *feat(T), (T - p.a)/H, (p.b - T)/H))
W = pd.DataFrame(W, columns=['ep','T0','s','g','cov','ng','h_after','h_before'])
ok = (W['cov'] >= .8) & (W.ng == 3); print('quiet hourly windows', len(W), 'unusable', int((~ok).sum())); W = W[ok].copy()
W['z'] = Z(W.s, W.g); W['hit'] = W.z > THR; W['by'] = np.where(~W.hit, '', np.where(W.g == 0, 'seismic', np.where(Z(W.s, 0) > THR, 'both', 'satellite')))
rng = np.random.default_rng(1); k = W.groupby('ep').hit.agg(['sum','size']).values
B = [(lambda j: k[j,0].sum()/k[j,1].sum())(rng.integers(0, len(k), len(k))) for _ in range(20000)]
print(f'TEST 1 share flagged {W.hit.mean():.4f} ({W.hit.sum()}/{len(W)}), 95% by pause {np.percentile(B,[2.5,97.5]).round(4)}'); print(W.by.value_counts().to_dict())
D = W[W.T0.dt.hour == 0]; print('one window per day at a fixed hour, range over hours:', [round(float(W[W.T0.dt.hour==h].hit.mean()),3) for h in range(24)])
print(W.groupby('ep').hit.agg(['sum','size','mean']).round(3).T.to_string())

def series(mem):
    e = pd.DataFrame(index=idx); ga = G.copy(); ga.index = ga.index + pd.Timedelta('15min'); ga = ga.groupby(level=0).max().reindex(idx)
    if mem: e['s'] = s.r30.rolling(144, min_periods=1).max(); e['g'] = ga.rolling(144, min_periods=1).max()
    else: e['s'] = s.r30; e['g'] = ga.rolling(21, min_periods=1).max()
    e['z'] = Z(e.s, e.g); return e
for name, mem in (('TEST 2 12-h memory', 1), ('TEST 3 current values', 0)):
    e = series(mem); al = []; days = hit = good = 0; e['on'] = e.z > THR; pre = []
    for _, p in P.iterrows():
        q = e[p.qa + (12*H if mem else 0*H):p.qb]; days += len(q)/288; good += q.z.notna().sum(); hit += q.on.sum()
        last = None
        for t in q.index[q.on]:
            if last is None or t - last > 12*H: al.append([p.ep, t, t])
            al[-1][2] = last = t
        v = e[p.qb:p.b - pd.Timedelta('5min')]; o = v.index[v.on]; pre.append(((p.b - o[0])/H if len(o) else None, float(v.on.mean()), bool(e.on.asof(p.b - pd.Timedelta('5min')))))
    al = pd.DataFrame(al, columns=['ep','first','last']); al['h_after'] = [(t - P.set_index('ep').a[i])/H for i, t in zip(al.ep, al['first'])]; al['h_before'] = [(P.set_index('ep').b[i] - t)/H for i, t in zip(al.ep, al['first'])]
    al['hours'] = (al['last'] - al['first'])/H; al['smax'] = [e.s[a:b].max() for a, b in zip(al['first'], al['last'])]; al['gmax_MW'] = [np.expm1(e.g[a:b].max()) for a, b in zip(al['first'], al['last'])]
    print(f'\n{name}: {len(al)} alarms in {days:.1f} quiet days = {len(al)/days*30:.2f} per 30 days; share of usable quiet time in alarm {hit/good:.4f}; pauses with an alarm {al.ep.nunique()}/20')
    print('  last 72 h: hours before start of first alarm', [None if a is None else round(a) for a,_,_ in pre], '| on at T0-5 min', sum(c for *_,c in pre), '/20')
    print(al.round(2).to_string()); al.to_csv(f'{O}/alarms_{"memory" if mem else "current"}.csv', index=False)
W.to_csv(f'{O}/quiet_windows_hourly.csv', index=False)
print('\ntop HF/LF needed alone', M[0] + S[0]*(2*THR + M[1]/S[1]), 'thr', THR)
