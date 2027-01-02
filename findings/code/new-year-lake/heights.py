"""The lake's level in every height map, how much water left, and how much has come back.

ArcticDEM strips are height maps made from pairs of satellite photos, each with its own date. Any two
of them differ by a few metres overall, so each strip is first fitted to the same bare rock. Then the
whole set is moved up or down until that rock agrees with the laser satellite ICESat-2.

  Level   the lowest wide, flat surface in the lake (the ice between the icebergs)
  Fall    a strip from before the flood minus the strip of 14 April 2022
  Volume  the average fall times the area
"""
import numpy as np
from pyproj import Transformer
from scipy.ndimage import binary_closing, binary_dilation, binary_erosion, binary_fill_holes, binary_opening
from scipy.ndimage import label, map_coordinates, median_filter, uniform_filter

from common import GRID, MIDDLE, colour, read_table, spread, two_at_a_time, window, write_table
from rasterio.enums import Resampling

PIXEL, WIDTH, HEIGHT = 10, 16000, 10000  # metres
CELL = PIXEL * PIXEL / 1e6  # square km
SUMMER = "S2A_18XWR_20210805_0_L2A"  # shows which ground is bare rock
STRIPS = "https://pgc-opendata-dems.s3.us-west-2.amazonaws.com/arcticdem/strips/"
REFERENCE = "2021-06-24"  # every strip is fitted to this one
BEFORE = ["2020-04-15", "2020-07-14", "2021-04-06", "2021-06-24"]
AFTER = "2022-04-14"
SEA = 17.8  # metres from the strips' zero (WGS84 ellipsoid) up to sea level here (EGM2008)
LEFT, TOP = MIDDLE[0] - WIDTH / 2, MIDDLE[1] + HEIGHT / 2
EAST, NORTH = np.meshgrid(LEFT + PIXEL * (np.arange(WIDTH // PIXEL) + 0.5),
                          TOP - PIXEL * (np.arange(HEIGHT // PIXEL) + 0.5))
# A box round the lake and the broken glacier edges at both ends
VALLEY = (EAST > 503000) & (EAST < 513000) & (NORTH > 8993800 + 0.3 * (EAST - 503000) - 1500) & (
    NORTH < 8993800 + 0.3 * (EAST - 503000) + 2600)


def load(strip):
    heights = window(STRIPS + strip["file"], PIXEL, WIDTH, HEIGHT, -9999)
    flags = window(STRIPS + strip["file"].replace("_dem.tif", "_bitmask.tif"), PIXEL, WIDTH, HEIGHT, 255,
                   Resampling.nearest)
    flags = np.nan_to_num(flags, nan=1).astype(int)
    return np.where(flags & 5, np.nan, heights) - SEA  # 1 is the strip's edge, 4 is cloud


def bare_rock():
    green, infrared = (colour(SUMMER, band, PIXEL, WIDTH, HEIGHT) for band in ("green", "swir16"))
    snow = (green - infrared) / (green + infrared + 1e-4)
    return binary_erosion((snow < 0.1) & (infrared > 0.06), iterations=3) & ~VALLEY


def fit(heights, reference, rock):
    """Shift a strip sideways and up or down until bare rock agrees with the reference strip."""
    north, east = np.gradient(reference, PIXEL)
    usable = rock & (np.hypot(east, north) < 1)
    for _ in range(5):
        gap = heights - reference
        here = usable & np.isfinite(gap)
        middle = np.median(gap[here])
        here &= np.abs(gap - middle) < max(3 * spread(gap[here]), 1)
        sides = np.c_[east[here], north[here], np.ones(here.sum())]
        a, b, c = np.linalg.lstsq(sides, gap[here], rcond=None)[0]
        down, right = np.gradient(heights, PIXEL)
        heights = heights - right * a - down * b - c
    gap = (heights - reference)[usable & (np.hypot(east, north) < 0.35)]
    gap = gap[np.isfinite(gap)]
    return heights - np.median(gap), spread(gap)


def laser_gap(reference, rock):
    """How far the reference strip sits above ICESat-2 on bare, gentle rock."""
    points = [row for row in read_table("laser_points.csv") if row["place"] == "land"]
    lon, lat, height = (np.array([float(row[key]) for row in points]) for key in ("lon", "lat", "height_m"))
    x, y = Transformer.from_crs(4326, GRID, always_xy=True).transform(lon, lat)
    spot = [(TOP - y) / PIXEL - 0.5, (x - LEFT) / PIXEL - 0.5]
    north, east = np.gradient(reference, PIXEL)
    good = rock & (np.hypot(east, north) < 0.15) & np.isfinite(reference)
    here = map_coordinates(good.astype(float), spot, order=1) > 0.99
    gap = map_coordinates(np.nan_to_num(reference), spot, order=1)[here] - height[here]
    return np.median(gap), spread(gap), here.sum()


def level(heights):
    """The lowest wide, flat surface in the lake, its scatter, and the map of where it is."""
    smooth = median_filter(np.nan_to_num(heights, nan=-999), 3)
    mean = uniform_filter(smooth, 5)
    rough = np.sqrt(np.maximum(uniform_filter(smooth ** 2, 5) - mean ** 2, 0))
    flat = binary_opening(VALLEY & (rough < 0.8) & (smooth > 0), iterations=2)
    counts = np.bincount(np.round(smooth[flat]).astype(int), minlength=500)
    counts = counts + np.roll(counts, 1) + np.roll(counts, -1)
    first = np.nonzero(counts * CELL > 0.06)[0][0]  # 0.06 square km is a patch 250 m across
    first = first + np.argmax(counts[first:first + 5])
    values = heights[flat & (np.abs(smooth - first) < 2)]
    values = values[np.isfinite(values)]
    return np.median(values), spread(values), values.size * CELL


def joined(area):
    """The biggest joined-up patch."""
    patches, _ = label(area)
    sizes = np.bincount(patches.ravel())
    sizes[0] = 0
    return patches == sizes.argmax()


def lake_outline(heights, surface):
    """The lake as it was: everything within 4 m of its level, with the icebergs filled in."""
    near = VALLEY & (np.abs(median_filter(np.nan_to_num(heights, nan=-999), 5) - surface) < 4)
    return binary_fill_holes(binary_closing(joined(binary_opening(near, iterations=1)), iterations=4))


def fitted_strips():
    """Every strip in strips.csv, fitted to bare rock, with its leftover scatter on that rock."""
    strips = {row["date"]: row for row in read_table("strips.csv")}
    rock = bare_rock()
    maps = dict(zip(strips, two_at_a_time(load, strips.values())))
    gap, scatter, count = laser_gap(maps[REFERENCE], rock)
    reference = maps[REFERENCE] - gap
    return rock, {date: fit(heights, reference, rock) for date, heights in maps.items()}, (gap, scatter, count)


def fill(heights):
    """Put the middle height of the surroundings into small holes."""
    for _ in range(40):
        hole = np.isnan(heights)
        if not (hole & VALLEY).any():
            break
        known = (~hole).astype(float)
        total = uniform_filter(np.nan_to_num(heights), 5)
        share = uniform_filter(known, 5)
        heights = np.where(hole & (share > 0.1), total / np.maximum(share, 1e-6), heights)
    return heights


def main():
    rock, strips, (gap, scatter, count) = fitted_strips()
    print(f"HEIGHT MAPS, moved down {gap:.1f} m to agree with ICESat-2 on bare rock ({count} points, "
          f"scatter {scatter:.1f} m)")
    rows = []
    for date, (heights, on_rock) in strips.items():
        surface, flatness, area = level(heights)
        rows.append(dict(date=date, level_m=f"{surface:.1f}", flatness_m=f"{flatness:.1f}",
                         flat_area_km2=f"{area:.2f}", rock_scatter_m=f"{on_rock:.1f}"))
        rocky = "the map the others are fitted to" if date == REFERENCE else f"rock agrees within {on_rock:.1f} m"
        print("  {date}  {level_m} m  (flat to {flatness_m} m over {flat_area_km2} square km, ".format(**rows[-1]) + rocky + ")")
    write_table("height_map_levels.csv", rows)
    levels = {row["date"]: float(row["level_m"]) for row in rows}

    bottom = fill(strips[AFTER][0])
    seen = np.isfinite(strips[AFTER][0])
    print("THE FALL, each map before the flood against 14 April 2022")
    rows = []
    for date in BEFORE:
        heights = strips[date][0]
        lake = lake_outline(heights, levels[date])
        fall = heights - bottom
        fell = binary_opening((fall > 5) & VALLEY, iterations=2) | lake
        fell = joined(binary_fill_holes(fell))
        drop = np.where(np.isnan(fall), levels[date] - bottom, fall)
        edge = fell & ~lake
        measured = lake & seen & np.isfinite(heights)
        rows.append(dict(before=date, lake_km2=f"{lake.sum() * CELL:.2f}",
                         lake_km3=f"{drop[lake].sum() * CELL / 1e3:.3f}",
                         edge_km2=f"{edge.sum() * CELL:.2f}", edge_km3=f"{np.nansum(fall[edge]) * CELL / 1e3:.3f}",
                         total_km3=f"{(drop[lake].sum() + np.nansum(fall[edge])) * CELL / 1e3:.2f}",
                         middle_fall_m=f"{np.median(fall[measured]):.0f}",
                         deepest_fall_m=f"{np.percentile(fall[measured], 99.5):.0f}",
                         lake_seen_percent=f"{100 * measured.sum() / lake.sum():.0f}"))
        print("  {before}: lake {lake_km2} square km, {lake_km3} cubic km; glacier edge {edge_km2} square km, {edge_km3}; "
              "together {total_km3} cubic km. Middle fall {middle_fall_m} m, deepest {deepest_fall_m} m "
              "({lake_seen_percent}% of the lake seen in both)".format(**rows[-1]))
    write_table("lake_fall.csv", rows)

    lake = lake_outline(strips[REFERENCE][0], levels[REFERENCE])
    basin = binary_dilation(lake, iterations=15) & VALLEY
    start = lake & (bottom < 175)
    rows = []
    for height in range(150, 325, 5):
        patches, _ = label((bottom < height) & basin)
        wet = np.isin(patches, np.setdiff1d(np.unique(patches[start]), 0)) & (patches > 0)
        rows.append(dict(level_m=height, area_km2=f"{wet.sum() * CELL:.2f}",
                         volume_km3=f"{(height - bottom[wet]).sum() * CELL / 1e3:.3f}"))
    write_table("basin.csv", rows)
    print("THE EMPTY BASIN (top of the stranded ice, April 2022): " + ", ".join(
        f"{row['volume_km3']} cubic km below {row['level_m']} m" for row in rows if row["level_m"] in (225, 260, 280, 300, 315)))


if __name__ == "__main__":
    main()
