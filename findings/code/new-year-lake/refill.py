"""The lake's level from 2003 to 2026, the earlier fall of 2009 to 2011, and how long the refill may take.

Run heights.py and laser.py first. Volumes come from basin.csv, the shape of the emptied basin. That is the
top of the ice left lying on the bed in April 2022, so they are good to about a tenth.
"""
import numpy as np

from common import read_table, write_table


def volume(level):
    basin = read_table("basin.csv")
    return np.interp(level, [float(row["level_m"]) for row in basin], [float(row["volume_km3"]) for row in basin])


def main():
    record = [(row["date"], float(row["level_m"]), "laser, ICESat") for row in read_table("early_laser.csv")]
    record += [(row["date"], float(row["level_m"]), "height map") for row in read_table("height_map_levels.csv")]
    record += [(row["time_utc"][:10], float(row["level_m"]), "laser, ICESat-2")
               for row in read_table("laser_levels.csv") if row["place"] == "lake"]
    record.sort()
    write_table("lake_levels.csv", [dict(date=day, level_m=f"{level:.1f}", how=how) for day, level, how in record])
    level = {day: height for day, height, _ in record}

    before, after = level["2009-03-25"], level["2011-04-27"]
    print("THE EARLIER FALL")
    print(f"  {before:.0f} m on 2009-03-25, {after:.0f} m on 2011-04-27: at least {before - after:.0f} m lower, "
          f"at least {volume(before) - volume(after):.1f} cubic km gone")

    full = level["2021-12-08"]
    steady = [height for day, height, _ in record if "2016-01-01" < day < "2021-12-20"]
    print("THE REFILL")
    print(f"  Nearly level from April 2016 to 8 December 2021: {min(steady):.0f} to {max(steady):.0f} m")
    now = level["2026-08-30"]
    print(f"  {now:.0f} m on 2026-08-30, {full - now:.0f} m below 8 December 2021. "
          f"Back: {volume(now):.2f} of {volume(full):.2f} cubic km, in five summers")
    ends = [("2022", "2022-01-06", "2023-05-29"), ("2023", "2023-05-29", "2023-09-05"),
            ("2024", "2023-09-05", "2024-09-02"), ("2025", "2024-09-02", "2026-03-01"),
            ("2026", "2026-03-01", "2026-08-30")]
    gains = []
    for summer, start, end in ends:
        gains.append(volume(level[end]) - volume(level[start]))
        print(f"  summer {summer}: {level[start]:.0f} to {level[end]:.0f} m, +{gains[-1]:.2f} cubic km")
    left = volume(full) - volume(now)
    print(f"  Still to come: {left:.2f} cubic km")
    for name, pace in (("an average summer", np.mean(gains)), ("the last two summers", np.mean(gains[-2:])),
                       ("the slowest one", min(gains)), ("the fastest one", max(gains))):
        print(f"  At the pace of {name} ({pace:.3f} a summer): {left / pace:.1f} more summers, "
              f"so full in summer {2026 + int(np.ceil(left / pace))}")

    edge = np.mean([float(row["edge_km3"]) for row in read_table("lake_fall.csv")])
    gone = volume(full) + edge  # the lake, and what lay under the broken glacier edge
    share = volume(full) - volume(full - 18)  # cubic km already gone by the radar pass of 31 December
    seconds = 95.5 * 3600  # from 31 December 12:57 to 4 January 12:25
    print("THE FLOW")
    print(f"  If all the rest left between 31 December 12:57 and 4 January 12:25: about "
          f"{(gone - share) * 1e9 / seconds:.0f} cubic metres a second on average")
    print(f"  Lake Tuborg, 42 square km and 8.2 m higher on 4 January, held about {42 * 8.2 / 1e3:.2f} cubic km extra")


if __name__ == "__main__":
    main()
