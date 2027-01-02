"""Three other ways we scored 'how ringed is it', kept here because they count as tries.

1. distance: share of one half-day map's pattern explained by distance from the best middle alone
2. loose arc: longest unbroken arc round that middle, when the ring may wander 37 km (it turned out to pass almost anything)
3. strict circle: longest unbroken arc of a true circle on AMSR2, any middle within 300 km, any radius from 200 to 450 km"""
import warnings
from common import *
from drift import DAYS
from ring_size import pattern, ordinary_days, STORM
warnings.filterwarnings("ignore")
KINDS = {"91 GHz V-H": lambda o: o["91v"] - o["91h"], "91 GHz H": lambda o: o["91h"], "37 GHz V-H": lambda o: o["37v"] - o["37h"], "37 GHz H": lambda o: o["37h"]}


def longest(ok):
    run = best = 0
    for v in np.r_[ok, ok]:
        run = run + 1 if v else 0
        best = max(best, run)
    return min(best, 24) * 15


def distance_score(a):
    best = (-1, 0, 0)
    for cx in range(-300, 301, 25):
        for cy in range(-300, 301, 25):
            if cx * cx + cy * cy > 90000:
                continue
            r = np.hypot(X - cx, Y - cy)
            m = (r >= 75) & (r < 450)
            g = m & np.isfinite(a)
            s = (np.degrees(np.arctan2(Y - cy, X - cx)) % 360 // 15).astype(int)
            if g.sum() < .7 * m.sum() or (np.bincount(s[g], minlength=24) > .6 * np.bincount(s[m], minlength=24)).sum() < 18:
                continue
            b, v = ((r[g] - 75) // 25).astype(int), np.clip(a[g], *np.percentile(a[g], [1, 99]))
            mu = np.bincount(b, v) / np.maximum(np.bincount(b), 1)
            best = max(best, (1 - ((v - mu[b]) ** 2).sum() / ((v - v.mean()) ** 2).sum(), cx, cy))
    return best


def loose_arc(a, cx, cy):
    r, s = np.hypot(X - cx, Y - cy), (np.degrees(np.arctan2(Y - cy, X - cx)) % 360 // 15).astype(int)
    p = np.array([[np.nanmean(np.r_[np.nan, a[(s == i) & (r >= 25*j) & (r < 25*j+25)]]) for j in range(24)] for i in range(24)])
    c = np.full((24, 24), np.nan)
    for j in range(4, 20):
        c[:, j] = np.nanmean(p[:, j-1:j+2], 1) - .5 * (np.nanmean(p[:, j-4:j-2], 1) + np.nanmean(p[:, j+3:j+5], 1))
    return max(longest(np.nanmax(np.where(np.isfinite(c[:, j-1:j+2]), g * c[:, j-1:j+2], -9), 1) > .5) for j in range(6, 16) for g in (1, -1))


PLACES = []
for cx in range(-300, 301, 25):
    for cy in range(-300, 301, 25):
        if cx * cx + cy * cy <= 90000:
            r = np.hypot(X - cx, Y - cy).ravel()
            m = np.flatnonzero(r < 560)
            PLACES.append((m, (np.degrees(np.arctan2(Y - cy, X - cx)) % 360 // 15).astype(int).ravel()[m] * 30 + (r[m] // 18.75).astype(int)))


def strict_circle(a):
    f, best = a.ravel(), 0
    g = np.isfinite(f)
    for m, ix in PLACES:
        k = g[m]
        n, v = np.bincount(ix[k], minlength=720).reshape(24, 30), np.bincount(ix[k], f[m][k], minlength=720).reshape(24, 30)
        for j in range(11, 24):
            mean = lambda p, q: v[:, p:q].sum(1) / n[:, p:q].sum(1)
            with np.errstate(all="ignore"):
                best = max(best, longest(mean(j, j+2) - np.maximum(mean(j-4, j-1), mean(j+3, j+6)) > 1))
    return best


if __name__ == "__main__":
    res = {}
    for d in DAYS:
        for half in ("dsc", "asc"):
            o = ssmis(d, half)
            for k, f in KINDS.items():
                a = detail(f(o))
                s, cx, cy = distance_score(a)
                if s > 0:
                    res.setdefault(k, []).append((d[-2:], s, loose_arc(a, cx, cy)))
    print("OTHER SCORES, same place, half-day maps: 20-22 July, then 25-28 July")
    for k, q in res.items():
        b, a = [r for r in q if r[0] <= "22"], [r for r in q if "25" <= r[0] <= "28"]
        say = lambda q, i, f: f"{min(r[i] for r in q):{f}} to {max(r[i] for r in q):{f}}"
        print(f"  {k}: distance score {say(b, 1, '.2f')}, then {say(a, 1, '.2f')}; loose arc {say(b, 2, '.0f')} degrees, then {say(a, 2, '.0f')}")
    o = [strict_circle(pattern(d)) for d in ordinary_days()]
    print(f"  strict circle on AMSR2: 24 to 28 July {', '.join(str(strict_circle(pattern(d))) for d in STORM)} degrees; {len(o)} ordinary days, most {max(o)}")
