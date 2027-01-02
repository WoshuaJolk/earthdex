"""How much colder or warmer the broad dark ring is than the ice on both sides of it, before and after; and the weather there."""
import csv, warnings
from common import *
from scipy.ndimage import binary_dilation, label, shift
warnings.filterwarnings("ignore")
DAYS = ["2024-07-20", "2024-07-21", "2024-07-22", "2024-07-24", "2024-07-25", "2024-07-26", "2024-07-27", "2024-07-28", "2024-07-30"]
CH = ("19v", "19h", "37v", "37h", "91v", "91h")


def back(a, t, half):
    """Move a map back along the drift to the evening of 24 July."""
    dx, dy = 11 * t / 24 + (22 if half == "dsc" else 0), 4 * t / 24 + (8 if half == "dsc" else 0)
    w, s = np.isfinite(a), (-dy / STEP, -dx / STEP)
    q, n = shift(np.where(w, a, 0), s, order=1), shift(w.astype(float), s, order=1)
    return np.where(n > .95, q / np.maximum(n, .01), np.nan)


def ring_and_sides():
    """The ring: 37 GHz H more than 4 K colder than its surroundings on the evenings of 24 and 25 July."""
    a, b = ssmis("2024-07-24", "asc"), ssmis("2024-07-25", "asc")
    a = np.nanmean([detail(a["37h"]), back(detail(b["37h"]), 25, "asc")], 0)
    r = np.hypot(X + 60, Y - 40)
    l, _ = label((a < -4) & (r > 130) & (r < 470) & (Y < 330))
    ring = l == np.bincount(l.ravel())[1:].argmax() + 1
    return ring, binary_dilation(ring, iterations=9) & ~binary_dilation(ring, iterations=3) & (Y < 330)


if __name__ == "__main__":
    ring, side = ring_and_sides()
    rows = []
    for d in DAYS:
        for half in ("dsc", "asc"):
            o = ssmis(d, half)
            t = (int(d[-2:]) - 24) * 24 + o["hour"] - 18
            q = [back(o[c], t, half) for c in CH]
            if np.isfinite(q[0][ring]).mean() < .7:
                continue
            rows.append((d, f"{o['hour']:.0f}h", *[round(float(np.nanmean(x[ring]) - np.nanmean(x[side])), 1) for x in q]))
    with open(os.path.join(HERE, "what_changed.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "hour_utc"] + [f"{c[:2]}GHz_{c[2].upper()}_K" for c in CH])
        w.writerows(rows)
    print(f"BROAD RING MINUS THE ICE BESIDE IT, in kelvin ({ring.sum() * STEP**2:.0f} km2, chosen on 24-25 July)")
    for name, a, b in (("20-21 July", "20", "21"), ("25-26 July", "25", "26"), ("28 July", "28", "28"), ("30 July", "30", "30")):
        m = np.mean([r[2:] for r in rows if a <= r[0][-2:] <= b], 0)
        print(f"  {name}: " + ", ".join(f"{c[:2]} {c[2].upper()} {v:+.0f}" for c, v in zip(CH, m)))
    rng = np.random.default_rng(1)
    i = rng.choice(np.flatnonzero(ring), 30, replace=False)
    t, w = weather(list(zip(LAT.flat[i], LON.flat[i])), "2024-07-20", "2024-07-28", "temperature_2m,rain,snowfall,wind_speed_10m")
    s = slice(0, 24 * 7)
    print(f"WEATHER ON THE RING, 20 to 26 July (ERA5, 30 places): warmest {w['temperature_2m'][:, s].max():.1f} C, most rain in a day "
          f"{w['rain'][:, s].reshape(30, 7, 24).sum(2).max():.1f} mm, new snow {w['snowfall'][:, s].sum(1).mean():.0f} cm, strongest wind {w['wind_speed_10m'][:, s].max():.0f} m/s")
    v = w["wind_speed_10m"][:, 24 * 5:24 * 7].mean()
    print(f"  average wind on 25 and 26 July {v:.0f} m/s, which would carry a cloud about {v * 86.4:.0f} km a day")
