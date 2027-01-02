"""What the laser satellite ICESat-2 measured on the upper lake, on Lake Tuborg below it and on the sea ice.

Reads laser_points.csv, a small cut from NASA's ATL06 files (heights above sea level, EGM2008). The full
files need a free NASA login, so they are not fetched here.
"""
from collections import defaultdict

import numpy as np

from common import read_table, write_table


def lowest_flat(heights):
    """The lowest height that at least 10 points share to within half a metre: ice between the icebergs."""
    heights = np.sort(heights)
    for start in heights:
        group = heights[(heights >= start) & (heights <= start + 0.5)]
        if group.size >= 10:
            return np.median(group), group.size
    return None


def most_common(heights):
    """The height most points share, for a surface that is nearly all flat."""
    groups = [heights[np.abs(heights - middle) < 0.5] for middle in np.arange(-3, 12, 0.25)]
    best = max(groups, key=len)
    return np.median(best), best.size


def levels(place, how):
    passes = defaultdict(list)
    for row in read_table("laser_points.csv"):
        if row["place"] == place:
            passes[row["time_utc"]].append((float(row["height_m"]), row["beam"]))
    found = {}
    for time, points in sorted(passes.items()):
        heights = np.array([height for height, _ in points])
        answer = how(heights) if heights.size >= 15 else None
        if answer:
            beams = len({beam for height, beam in points if abs(height - answer[0]) < 0.5})
            found[time] = (*answer, beams)
    return found


def main():
    rows = []
    for place, title, how in (("lake", "THE LAKE ABOVE", lowest_flat), ("Tuborg", "LAKE TUBORG BELOW", most_common),
                              ("fjord", "SEA ICE IN THE FJORD, for comparison", most_common)):
        print(f"LASER, {title}: metres above sea level")
        for time, (height, points, beams) in levels(place, how).items():
            rows.append(dict(place=place, time_utc=time, level_m=f"{height:.2f}", points=points, beams=beams))
            print(f"  {time} UTC  {height:7.2f} m  ({points} points in {beams} beam{'s' if beams > 1 else ''})")
    write_table("laser_levels.csv", rows)
    level = {(row["place"], row["time_utc"][:10]): float(row["level_m"]) for row in rows}
    usual = np.mean([height for (place, day), height in level.items() if place == "Tuborg" and day < "2021-12-20"])
    print("  Lake Tuborg against its average in December: " + ", ".join(
        f"{level['Tuborg', day] - usual:+.1f} m on {day}" for day in ("2021-12-31", "2022-01-04", "2022-01-10")))
    print("  Lake above against 8 December: " + ", ".join(
        f"{level['lake', day] - level['lake', '2021-12-08']:+.1f} m on {day}" for day in ("2021-12-27", "2022-01-06")))


if __name__ == "__main__":
    main()
