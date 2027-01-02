"""Where the middle of the storm was: the lowest sea-level air pressure in ERA5, a weather model fed with observations."""
import csv
from common import *
from scipy.interpolate import RectBivariateSpline


def path():
    la, lo = np.arange(-70, -56.9, 1.), np.arange(-28, -1.9, 2.)
    t, w = weather([(a, o) for a in la for o in lo], "2024-07-22", "2024-07-26", "pressure_msl")
    s = w["pressure_msl"].reshape(len(la), len(lo), -1)
    g1, g2 = np.arange(-69.5, -57.4, .1), np.arange(-27, -2.9, .2)
    G1, G2 = np.meshgrid(g1, g2, indexing="ij")
    out, at = [], (-61, -13)                       # start: the low seen near 61 S 13 W at midday on 22 July
    for h in range(12, 97, 3):
        f = RectBivariateSpline(la, lo, s[:, :, h])(g1, g2)
        near = np.hypot(G1 - at[0], (G2 - at[1]) * .45) < 1.6
        i, j = np.unravel_index(np.where(near, f, 9e9).argmin(), f.shape)
        at = (g1[i], g2[j])
        x, y = MAP.transform(at[1], at[0])
        out.append((t[h], at[0], at[1], f[i, j], x, y, h))
    return out


if __name__ == "__main__":
    p = path()
    with open(os.path.join(HERE, "storm_path.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time_utc", "lat", "lon", "pressure_hpa"])
        w.writerows([(a, round(b, 1), round(c, 1), round(d, 1)) for a, b, c, d, *_ in p])
    print("STORM PATH (ERA5)")
    for r in p:
        if r[6] % 12 == 0:
            print(f"  {r[0]}  {-r[1]:.1f} S {-r[2]:.1f} W  {r[3]:.0f} hPa")
