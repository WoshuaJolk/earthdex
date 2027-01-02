"""Follow the outer ring round, on AMSR2 89 GHz V minus H, each day by itself; then the same on ordinary days.

From a trial middle, each 15-degree direction is searched from 275 to 475 km out for the brightest 38 km band.
It counts when the band is more than 1 K above the ice both nearer and farther out. A circle is fitted and the search repeated."""
import csv, warnings, datetime as D
from common import *
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
STORM = ["2024-07-24", "2024-07-25", "2024-07-26", "2024-07-27", "2024-07-28"]


def pattern(day):
    a = to_map(amsr2(day), X, Y)
    a[(a > 25) | (smooth((a > 25).astype(float), 60) > .12)] = np.nan     # open water and the loose ice edge
    return detail(a)


def directions(a, cx, cy, lo=275, hi=475):
    r, s = np.hypot(X - cx, Y - cy), (np.degrees(np.arctan2(Y - cy, X - cx)) % 360 // 15).astype(int)
    q, out = np.arange(lo - 75, hi + 76, 12.5), []
    for i in range(24):
        pr = []
        for c in q:
            v = a[(s == i) & (abs(r - c) < 19)]
            pr.append(np.nanmean(v) if np.isfinite(v).sum() > 4 else np.nan)
        pr, best = np.array(pr), None
        for j in range(6, len(q) - 6):
            up = min(pr[j] - np.nanmean(pr[j-6:j-3]), pr[j] - np.nanmean(pr[j+4:j+7]))
            if np.isfinite(up) and pr[j] == np.nanmax(pr[j-2:j+3]) and (best is None or up > best[1]):
                best = (q[j], up)
        if best and best[1] > 1:
            out.append((i * 15 + 7.5, *best))
    return np.array(out).reshape(-1, 3)


def ring(a):
    cx = cy = -50.
    rad = np.nan
    for _ in range(4):
        t = directions(a, cx, cy)
        if len(t) < 6:
            break
        x, y = cx + t[:, 1] * np.cos(np.radians(t[:, 0])), cy + t[:, 1] * np.sin(np.radians(t[:, 0]))
        cx, cy, rad = least_squares(lambda p: np.hypot(x - p[0], y - p[1]) - p[2], (cx, cy, 380), loss="soft_l1", f_scale=25).x
    return len(t) * 15, cx, cy, rad


def ordinary_days():
    days = [D.date(2024, 6, 1) + D.timedelta(i) for i in range(122)]
    return [str(d) for d in days if (d.day % 3 == 1 or D.date(2024, 7, 17) <= d <= D.date(2024, 8, 2))
            and not D.date(2024, 7, 22) <= d <= D.date(2024, 8, 1)]


if __name__ == "__main__":
    from scipy.ndimage import label
    from storm_path import path
    at = [p for p in path() if p[0] == "2024-07-23T12:00"][0]
    rows = []
    print("RING SIZE (AMSR2 89 GHz, V minus H)")
    for d in STORM:
        n, cx, cy, r = ring(pattern(d))
        lon, lat = MAP.transform(cx, cy, direction="INVERSE")
        rows.append((d, "after the storm", n, round(2 * r), round(lat, 1), round(lon, 1)))
        print(f"  {d}: seen in {n} of 360 degrees, {2*r:.0f} km across, middle {-lat:.1f} S {-lon:.1f} W")
    for d in ordinary_days():
        a = pattern(d)
        if np.isfinite(a[np.hypot(X, Y) < 500]).mean() < .85:      # not enough ice yet
            continue
        rows.append((d, "ordinary day", ring(a)[0], "", "", ""))
    for d in ("2024-07-21", "2024-07-24", "2024-07-26"):
        l, _ = label(pattern(d) < -4)
        k = l == l[80, 82] if l[80, 82] else np.zeros_like(l, bool)
        print(f"  dark patch near the middle, {d}: " + (f"{2 * np.sqrt(k.sum() * STEP**2 / np.pi):.0f} km wide, {np.hypot(X[k].mean() - at[4], Y[k].mean() - at[5]):.0f} km "
              "from the lowest pressure at midday on 23 July" if k.any() else "not there"))
    o = [r[2] for r in rows if r[1] == "ordinary day"]
    print(f"  same search on {len(o)} ordinary days, June to September 2024: middle value {np.median(o):.0f} degrees, most {max(o)}")
    with open(os.path.join(HERE, "ring_size.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "what", "degrees_seen", "width_km", "middle_lat", "middle_lon"])
        w.writerows(rows)
