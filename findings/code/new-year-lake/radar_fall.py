"""How far the lake's ice had sunk at each radar pass, in the dark.

The satellite looks down at a slant, and the radar map assumes the ground is where it always was. So when
the lake's ice sinks, it slides sideways in the picture, away from the satellite:

  fall = slide x tan(viewing angle)

Each pass is compared with an earlier one from the same track, so both look from the same place. Small
squares of lake ice are matched between the two pictures. Squares of land do the same, as a check, and
their slide is taken away.
"""
import numpy as np
from scipy.ndimage import gaussian_filter
from skimage.feature import match_template

from common import MIDDLE, radar, read_table, spread, two_at_a_time, write_table

PIXEL, WIDTH, HEIGHT = 10, 13000, 8000  # metres
HALF, REACH = 22, 45  # half a square, and how far to search, in pixels
LAKE = [(x, 8995500 + 0.37 * (x - 507300) + side) for x in range(505900, 509100, 200) for side in (-350, 0, 350)]
LAKE += [(x, 8997350 + 0.8 * (x - 511000)) for x in range(510500, 511700, 200)]
LAND = [(505500, 8997500), (507000, 8998200), (509500, 8997900), (503500, 8996500), (507500, 8993900),
        (511500, 8994300), (512500, 8996400), (506700, 8993700), (504800, 8997000), (508600, 8998200)]


def load(scene):
    picture = radar(scene, PIXEL, WIDTH, HEIGHT)
    return gaussian_filter(np.nan_to_num(picture, nan=-20), 1)


def peak(scores):
    """Place of the best match, to a part of a pixel."""
    row, column = np.unravel_index(scores.argmax(), scores.shape)
    place = [float(row), float(column)]
    for axis, here in enumerate((row, column)):
        if 0 < here < scores.shape[axis] - 1:
            line = scores[:, column] if axis == 0 else scores[row]
            low, top, high = line[here - 1:here + 2]
            place[axis] += 0.5 * (low - high) / (low - 2 * top + high)
    return place, scores.max()


def slide(old, new, spot):
    """How far one square moved, in metres east and north, and how well it matched."""
    column = round((spot[0] - MIDDLE[0] + WIDTH / 2) / PIXEL)
    row = round((MIDDLE[1] + HEIGHT / 2 - spot[1]) / PIXEL)
    square = old[row - HALF:row + HALF, column - HALF:column + HALF]
    top, left = max(row - HALF - REACH, 0), max(column - HALF - REACH, 0)
    search = new[top:row + HALF + REACH, left:column + HALF + REACH]
    (down, right), score = peak(match_template(search, square))
    return (right + left - column + HALF) * PIXEL, (row - HALF - down - top) * PIXEL, score


def fall(old, new, row):
    """Middle fall of the lake ice, its scatter, and how many squares matched."""
    away = np.array([float(row["away_east"]), float(row["away_north"])])
    land = np.array([slide(old, new, spot) for spot in LAND])
    land = land[land[:, 2] > 0.5]
    still = np.median(land[:, :2], axis=0)
    lake = np.array([slide(old, new, spot) for spot in LAKE])
    moved = lake[:, :2] - still
    along, across = moved @ away, moved @ np.array([-away[1], away[0]])
    good = (lake[:, 2] > 0.5) & (np.abs(across) < 40)
    metres = along * np.tan(np.radians(float(row["angle_deg"])))
    return metres[good], spread(land[:, :2] @ away), len(land)


def main():
    passes = read_table("radar_passes.csv")
    pictures = dict(zip([row["scene"] for row in passes], two_at_a_time(load, [row["scene"] for row in passes])))
    first = {row["track"]: row["scene"] for row in passes if row["use"] == "reference"}
    rows = []
    print(f"RADAR: how far the lake ice had sunk ({len(LAKE)} squares tried on each pass)")
    for row in sorted(passes, key=lambda row: row["time_utc"]):
        if row["use"] == "reference":
            continue
        metres, still, count = fall(pictures[first[row["track"]]], pictures[row["scene"]], row)
        enough = len(metres) >= 15
        rows.append(dict(time_utc=row["time_utc"], track=row["track"],
                         fall_m=f"{np.median(metres) + 0:.0f}" if enough else "",
                         low_m=f"{np.percentile(metres, 10):.0f}" if enough else "",
                         high_m=f"{np.percentile(metres, 90):.0f}" if enough else "",
                         squares=len(metres), land_scatter_m=f"{still:.0f}"))
        found = "{fall_m} m ({low_m} to {high_m}), " if enough else "too changed to match, "
        print(("  {time_utc} UTC, track {track}: " + found + "{squares} squares matched, "
               "land steady to {land_scatter_m} m").format(**rows[-1]))
    write_table("radar_fall.csv", rows)

    old, new = (pictures[row["scene"]] for row in passes if row["track"] == "114" and row["use"] == "flood")
    lake = np.array([slide(old, new, spot) for spot in LAKE])
    good = lake[lake[:, 2] > 0.5]
    print(f"  4 January 12:25 against 16 January, same track: {len(good)} of {len(LAKE)} squares match, moved "
          f"{np.median(np.hypot(good[:, 0], good[:, 1])):.0f} m in the picture, so the ice had nearly stopped sinking")


if __name__ == "__main__":
    main()
