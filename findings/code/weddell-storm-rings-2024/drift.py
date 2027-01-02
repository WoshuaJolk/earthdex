"""Does the pattern stay, and does it move like ice? Slide each half-day map over the one from the evening of 24 July."""
import csv, glob, warnings
from common import *
warnings.filterwarnings("ignore")
DAYS = ["2024-07-20", "2024-07-21", "2024-07-22", "2024-07-24", "2024-07-25", "2024-07-26", "2024-07-27", "2024-07-28", "2024-07-30"]
NEAR = np.hypot(X, Y) < 500


def slide(a, b, mx=16):
    """Best match within 200 km, and how far a has moved from b (km east, km north)."""
    g = np.full((2 * mx + 1, 2 * mx + 1), np.nan)
    for i in range(-mx, mx + 1):
        for j in range(-mx, mx + 1):
            s = np.roll(a, (-i, -j), (0, 1))
            m = NEAR & np.isfinite(s) & np.isfinite(b)
            if m.sum() > 2500:
                g[i + mx, j + mx] = np.corrcoef(s[m], b[m])[0, 1]
    i, j = np.unravel_index(np.nanargmax(g), g.shape)
    return g[i, j], (j - mx) * STEP, (i - mx) * STEP


def ice_map():
    """The EUMETSAT OSI SAF ice-drift map, 24 to 28 July, inside 450 km of the middle."""
    import xarray as xr
    v = []
    for a, b in ((24, 26), (26, 28)):
        f = f"ice_drift_sh_polstere-625_multi-oi_202407{a}1200-202407{b}1200.nc"
        d = xr.open_dataset(fetch("https://thredds.met.no/thredds/fileServer/osisaf/met.no/ice/drift_lr/merged/2024/07/" + f, f))
        x0, y0 = MAP.transform(d["lon"].values, d["lat"].values)
        x1, y1 = MAP.transform(d["lon1"].values[0], d["lat1"].values[0])
        m = np.isfinite(d["lat1"].values[0]) & (np.hypot(x0, y0) < 450)
        v.append(((x1 - x0)[m].mean(), (y1 - y0)[m].mean()))
    return np.sum(v, 0)


if __name__ == "__main__":
    kinds = {"37 GHz": ("37v", "37h"), "91 GHz": ("91v", "91h")}
    ref = ssmis("2024-07-24", "asc")
    ref = {k: detail(ref[v] - ref[h]) for k, (v, h) in kinds.items()}
    rows = []
    for d in DAYS:
        for half in ("dsc", "asc"):
            o = ssmis(d, half)
            t = (int(d[-2:]) - 24) * 24 + o["hour"] - 18
            for k, (v, h) in kinds.items():
                r, e, n = slide(detail(o[v] - o[h]), ref[k])
                rows.append((d, f"{o['hour']:.0f}h", k, round(t), round(r, 2), e, n, half))
    with open(os.path.join(HERE, "drift.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "hour_utc", "frequency", "hours_after_24_july_18h", "match", "km_east", "km_north"])
        w.writerows([r[:7] for r in rows])
    print("MATCH WITH THE EVENING OF 24 JULY (1 = the same, near 0 = nothing alike), V minus H, F18 satellite")
    for k in kinds:
        q = [r for r in rows if r[2] == k]
        say = lambda a, b: " to ".join(f"{v:.2f}" for v in (min(r[4] for r in q if a <= r[0][-2:] <= b), max(r[4] for r in q if a <= r[0][-2:] <= b)))
        print(f"  {k}: 20-21 July {say('20', '21')}; 25-26 July {say('25', '26')}; 27-28 July {say('27', '28')}; 30 July {say('30', '30')}")
    q = np.array([(r[3] / 24, r[7] == "dsc", r[5], r[6]) for r in rows if r[2] == "37 GHz" and "24" <= r[0][-2:] <= "28" and r[3] >= 0], float)
    A = np.c_[q[:, 0], q[:, 1], np.ones(len(q))]           # morning and evening maps sit about 20 km apart, so fit that too
    e, n = (np.linalg.lstsq(A, q[:, i], rcond=None)[0][0] for i in (2, 3))
    print(f"DRIFT 24 to 28 July: pattern {e:.0f} km a day east, {n:+.0f} north")
    e, n = ice_map() / 4
    print(f"  ice-drift map (OSI SAF): {e:.0f} km a day east, {n:+.0f} north")
