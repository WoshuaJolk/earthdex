"""Makes the pictures in the entry, into a folder called pictures. North is up in all of them."""
import io
import os
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import dates
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_closing, binary_dilation, binary_fill_holes, binary_opening, gaussian_filter

from rasterio.enums import Resampling

from common import HERE, colour, radar, read_table, window, write_table
from heights import AFTER, HEIGHT, REFERENCE, SEA, STRIPS, VALLEY, WIDTH, fitted_strips, joined, load

OUT = os.path.join(HERE, "pictures")
FONT = os.path.join(matplotlib.get_data_path(), "fonts", "ttf", "DejaVuSans.ttf")
LAKE = (508300, 8996000)  # middle of the close-up pictures
FINE = 5  # metres a pixel for the map of the fall


def save(image, name, limit=149_000):
    os.makedirs(OUT, exist_ok=True)
    for quality in range(92, 20, -3):
        path = os.path.join(OUT, name)
        image.save(path, "WEBP", quality=quality, method=6)
        if os.path.getsize(path) <= limit:
            break
    print(f"  {name}: {image.width} x {image.height}, {os.path.getsize(path) / 1000:.0f} KB")


def shade(heights, pixel):
    """Light from the north-west on the shape of the ground."""
    north, east = np.gradient(gaussian_filter(heights, 1), -pixel, pixel)
    light = (1 + 0.9 * (east * 0.7 - north * 0.7)) / np.sqrt(1 + east ** 2 + north ** 2)
    return np.clip(0.42 + 0.42 * light, 0, 1)


def sharp(strip, moved):
    """A strip at 5 m a pixel, moved up or down as heights.py found."""
    data = window(STRIPS + strip["file"], FINE, WIDTH, HEIGHT, -9999)
    flags = window(STRIPS + strip["file"].replace("_dem.tif", "_bitmask.tif"), FINE, WIDTH, HEIGHT, 255,
                   Resampling.nearest)
    return np.where(np.nan_to_num(flags, nan=1).astype(int) & 5, np.nan, data - SEA + moved)


def fall_map():
    """The shape of the ground, with every place that sank coloured by how far it fell."""
    _, fitted, _ = fitted_strips()
    files = {row["date"]: row for row in read_table("strips.csv")}
    days = ("2020-07-14", REFERENCE, AFTER)
    spare, before, after = (sharp(files[day], np.nanmedian(fitted[day][0] - load(files[day]))) for day in days)
    before = np.where(np.isnan(before), spare, before)
    valley = np.kron(VALLEY, np.ones((2, 2), bool))
    drop = before - after
    sank = joined(binary_fill_holes(binary_opening((np.nan_to_num(drop) > 5) & valley, iterations=4)))
    unseen = valley & np.isnan(drop) & binary_dilation(sank, iterations=40)
    unseen = binary_fill_holes(binary_closing(unseen, iterations=3))
    print(f"  {unseen.sum() * FINE ** 2 / 1e6:.1f} square km hidden by cloud is left plain grey")
    ground, drop = np.where(sank, after, before), np.nan_to_num(drop)
    ground = np.where(np.isnan(ground), np.nanmedian(after[sank]), ground)
    light = shade(ground, FINE)[..., None]
    blue = matplotlib.colormaps["YlGnBu"](np.clip(0.18 + 0.82 * drop / 170, 0, 1))[..., :3]
    image = np.where(sank[..., None], blue * (0.45 + 0.75 * light), light * np.array([1.0, 0.985, 0.955]))
    image[unseen] = 0.62
    image = Image.fromarray((np.clip(image, 0, 1) * 255).astype("uint8"))
    left, top = 600, 120  # leaves out the edges, where the maps end
    image = image.crop((left, top, left + 2140, top + 1200))
    save(image.resize((1600, 897), Image.LANCZOS), "fall.webp")


def labelled(picture, text, pixel, bar_km=2):
    """A strip of text above a picture, with a scale bar and a north arrow on it."""
    image = Image.fromarray((np.clip(picture, 0, 1) * 255).astype("uint8")).convert("RGB")
    size = image.width // 42
    font = ImageFont.truetype(FONT, size)
    page = Image.new("RGB", (image.width, image.height + round(size * 1.8)), "white")
    page.paste(image, (0, page.height - image.height))
    pen = ImageDraw.Draw(page)
    pen.text((size * 0.4, size * 0.3), text, font=font, fill="black")
    length, x, y = bar_km * 1000 / pixel, page.width - size, page.height - size
    pen.rectangle((x - length - size * 0.6, y - size * 1.9, x + size * 0.6, y + size * 0.5), fill="white")
    pen.rectangle((x - length, y - size * 0.1, x, y + size * 0.2), fill="black")
    pen.text((x - length / 2, y - size * 0.9), f"{bar_km} km", font=font, fill="black", anchor="mm")
    top = page.height - image.height + size * 0.6
    pen.rectangle((x - size * 1.1, top, x + size * 0.6, top + size * 2.9), fill="white")
    pen.polygon([(x - size * 0.25, top + size * 0.2), (x - size * 0.8, top + size * 1.3), (x + size * 0.3, top + size * 1.3)],
                fill="black")
    pen.text((x - size * 0.25, top + size * 2.05), "N", font=font, fill="black", anchor="mm")
    return page


def stack(pages, columns):
    gap = 14
    wide, high = pages[0].size
    rows = -(-len(pages) // columns)
    sheet = Image.new("RGB", (wide * columns + gap * (columns - 1), high * rows + gap * (rows - 1)), "white")
    for i, page in enumerate(pages):
        sheet.paste(page, ((i % columns) * (wide + gap), (i // columns) * (high + gap)))
    return sheet


def four_passes():
    pages = []
    for scene, text in (("S1A_IW_GRDH_1SDH_20211219T125757_20211219T125826_041078_04E153_rtc", "19 December 2021: full"),
                        ("S1A_IW_GRDH_1SDH_20211231T125756_20211231T125826_041253_04E71D_rtc", "31 December: about 18 m lower"),
                        ("S1A_IW_GRDH_1SDH_20220102T124144_20220102T124209_041282_04E820_rtc", "2 January 2022: about 70 m lower"),
                        ("S1A_IW_GRDH_1SDH_20220112T125756_20220112T125825_041428_04ED12_rtc", "12 January: nearly all the water gone")):
        brightness = radar(scene, 12.5, 9600, 5600, middle=LAKE)
        pages.append(labelled(np.nan_to_num((brightness + 21) / 25), text, 12.5))
    save(stack(pages, 2), "radar.webp")


def full_lake():
    """The full lake on 5 August 2021, with nothing drawn on it. The satellite's own pixels are 10 m wide."""
    bands = np.dstack([colour("S2A_18XWR_20210805_0_L2A", band, 6, 9600, 5400, middle=LAKE, how=Resampling.cubic)
                       for band in ("red", "green", "blue")])
    picture = np.nan_to_num(np.clip(bands / 0.95, 0, 1)) ** 0.62
    save(Image.fromarray((picture * 255).astype("uint8")), "lake.webp")


def two_summers():
    pages = []
    for scene, text in (("S2A_18XWR_20210805_0_L2A", "5 August 2021: full, with icebergs floating in it"),
                        ("S2A_18XWR_20220820_1_L2A", "20 August 2022: most of the water gone, icebergs stranded")):
        bands = np.dstack([colour(scene, band, 10, 9600, 5000, middle=LAKE) for band in ("red", "green", "blue")])
        pages.append(labelled(np.nan_to_num(np.clip(bands / 0.95, 0, 1)) ** 0.62, text, 10))
    save(stack(pages, 1), "summers.webp")


def two_lakes():
    """The levels of both lakes over the same days, also written to two_lakes.csv."""
    levels = {(row["place"], row["time_utc"]): float(row["level_m"]) for row in read_table("laser_levels.csv")}
    rows = [dict(lake=dict(lake="upper", Tuborg="Lake Tuborg")[place], time_utc=time, level_m=f"{level:.1f}", how="laser")
            for (place, time), level in levels.items() if place != "fjord" and "2021-12-01" < time < "2022-02-02"]
    full = levels["lake", "2021-12-08 12:43"]
    rows += [dict(lake="upper", time_utc=row["time_utc"], level_m=f"{full - float(row['fall_m']):.1f}", how="radar")
             for row in read_table("radar_fall.csv") if "2021-12-30" < row["time_utc"] < "2022-01-03"]
    rows.sort(key=lambda row: (row["lake"], row["time_utc"]))
    write_table("two_lakes.csv", rows)
    figure, axes = plt.subplots(2, 1, figsize=(11, 8.2), sharex=True, height_ratios=(1.25, 1))
    for axis, lake, title, colour_ in ((axes[0], "upper", "The lake behind the glacier fell 167 m", "#1f4e9c"),
                                       (axes[1], "Lake Tuborg", "Lake Tuborg below it rose 8 m, then sank back", "#c2521a")):
        mine = [row for row in rows if row["lake"] == lake]
        days = [datetime.fromisoformat(row["time_utc"]) for row in mine]
        heights = [float(row["level_m"]) for row in mine]
        axis.plot(days, heights, color=colour_, lw=1.2, ls=(0, (4, 4)), alpha=0.6)
        for how, mark, fill_ in (("laser", "o", colour_), ("radar", "s", "white")):
            axis.plot([d for d, row in zip(days, mine) if row["how"] == how],
                      [h for h, row in zip(heights, mine) if row["how"] == how],
                      mark, ms=9, color=colour_, mfc=fill_, mew=2, label=how)
        for day, height, row in zip(days, heights, mine):
            if "2021-12-26" < row["time_utc"] < "2022-01-12":
                text = f"{height:.1f} m" if lake == "Lake Tuborg" else f"{height:.0f} m"
                axis.annotate(text, (day, height), xytext=(-50, -4) if text == "242 m" else (11, 6), textcoords="offset points", fontsize=12)
        axis.set_title(title, loc="left", fontsize=15, pad=9)
        axis.set_ylabel("Metres above sea level", fontsize=12)
        axis.grid(alpha=0.25)
        axis.spines[["top", "right"]].set_visible(False)
        axis.tick_params(labelsize=12)
    axes[0].legend(frameon=False, fontsize=12, loc="lower left")
    axes[0].set_ylim(120, 340)
    axes[1].set_ylim(-1.2, 10)
    axes[1].set_xlim(datetime(2021, 12, 6), datetime(2022, 1, 31))
    axes[1].xaxis.set_major_locator(dates.DayLocator(interval=7))
    axes[1].xaxis.set_major_formatter(lambda x, _: f"{dates.num2date(x).day} {dates.num2date(x):%b}")
    figure.tight_layout()
    data = io.BytesIO()
    figure.savefig(data, dpi=130)
    save(Image.open(data).convert("RGB"), "two-lakes.webp")


if __name__ == "__main__":
    print("PICTURES")
    full_lake()
    fall_map()
    four_passes()
    two_summers()
    two_lakes()
