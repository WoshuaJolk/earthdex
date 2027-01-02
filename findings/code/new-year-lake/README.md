# The lake that emptied at New Year: code and data

These programs measure how a lake held in by a glacier above Lake Tuborg, Ellesmere Island, Canada, emptied around New Year 2022, how far Lake Tuborg rose below it, and how the lake has filled since. Everything the programs fetch is free and needs no login. The laser heights need a free NASA login, so they are here as small tables.

## Run it

Python 3.11 or later.

```bash
python -m pip install -r requirements.txt
python reproduce.py    # every measured number in the entry, about 2 to 5 minutes
python pictures.py     # the five pictures, another minute or two, into a folder called pictures
```

It reads small windows from public files, at most 2 at a time, and keeps about 200 MB in a `cache` folder beside the code, or in the folder named by `NEWYEAR_CACHE`. Delete it when you're done. The programs write their tables over the ones here. Run `reproduce.py` before `pictures.py`.

## Files

| File | What it is |
|---|---|
| `reproduce.py` | Runs the next four programs and prints every measured number |
| `laser.py` | Levels of the upper lake, Lake Tuborg and the sea ice, from `laser_points.csv` |
| `radar_fall.py` | How far the lake's ice had sunk at each radar pass |
| `heights.py` | The lake's level in 19 height maps, and the area and volume of the fall |
| `refill.py` | The fall of 2009 to 2011, the refill, and the flow |
| `pictures.py` | `lake.webp`, `fall.webp`, `radar.webp`, `summers.webp`, `two-lakes.webp` |
| `common.py` | Reading of the satellite files |
| `laser_points.csv` | A cut from NASA's ICESat-2 files. Every point on the upper lake, every 3rd on Lake Tuborg, every 6th on the sea ice and on land |
| `early_laser.csv` | The upper lake's level from the older laser satellite ICESat, 2 to 9 shots a pass |
| `radar_passes.csv` | The radar pictures, with the viewing angle and direction at the lake, from ESA's own files for each pass |
| `strips.csv` | The ArcticDEM height maps used |
| `laser_levels.csv`, `radar_fall.csv`, `height_map_levels.csv`, `lake_fall.csv`, `basin.csv`, `lake_levels.csv`, `two_lakes.csv` | Tables written by the programs |
| `expected_output.txt` | What `reproduce.py` printed on 2 January 2027 |

## Results

Heights are in metres above sea level (EGM2008). The entry rounds Lake Tuborg's rise to 8 m. Times are UTC. The laser times are when each data file begins, a few minutes at most before the lake was crossed.

| | Result |
|---|---|
| Upper lake, 8 December 2021, laser | 313.2 m |
| 27 December, 01:27, laser | 311.4 m |
| 31 December, 12:57, radar | 18 m lower (54 of 54 squares matched, most between 17 and 19 m) |
| 2 January 2022, 12:41 and 20:51, radar | 71 m and 79 m lower |
| 4 January, 12:25, radar | the picture already matches 16 January: 54 of 54 squares, moved 6 m |
| 6 January, 11:19, laser | 146.4 m, 167 m lower than on 8 December |
| Lake Tuborg, 2 to 16 December, laser | -0.3 to -0.1 m above sea level, average -0.2 |
| 31 December, 01:19 | +2.2 m, so 2.4 m above its December average |
| 4 January, 01:10 | +8.0 m, so 8.2 m above its December average. Four laser lines agree within a few cm |
| 10 January, 11:11 | +0.4 m, so 0.6 m above its December average |
| Sea ice in the fjord, 4 January, same pass | -0.15 m, as usual |
| Water lost | 1.09 to 1.16 cubic km from four pairs of maps. With the map of 24 June 2021: 1.03 from the lake and 0.12 from the broken glacier edges |
| Area | 9.4 square km of lake and 2.3 square km of glacier edge |
| Average flow, 31 December to 4 January | about 2,800 cubic metres a second, if nearly all the rest left by then |
| 25 March 2009 to 27 April 2011 | 300 m to 222 m, at least 0.6 cubic km |
| 30 August 2026 | 282 m, 31 m below 8 December 2021 |

**Use 1.1 cubic km, give or take 0.1.** The spread between the maps is smaller than that. The wider range allows for glacier ice that slumped and wasn't floating, for the months between the maps and the flood, and for gaps.

## When would it be full again?

| Pace | Full in the summer of |
|---|---|
| Average of the five summers since the flood (0.15 cubic km each) | 2028 |
| The last two summers (0.09 each) | 2029 |
| The slowest summer | 2030 |
| The fastest summer | 2028 |

"Full" here means the level of 8 December 2021. This is arithmetic, not a forecast of a flood: the lake stood between 313 and 318 m from April 2016 until December 2021 before it emptied.

## How each part works

- **Laser level:** the lowest height that at least 10 points share to within half a metre. That is the flat ice between the icebergs. For Lake Tuborg and the sea, which are nearly all flat, it is the height that most points share.
- **Radar:** the map of a radar picture assumes the ground is where it always was. Ice that has sunk slides away from the satellite in the picture, by the fall divided by the tangent of the viewing angle. Small squares of lake ice are matched between two passes of the same track, and the movement of land squares is taken away. Before the flood the method gives 0 to -1 m.
- **Height maps:** each is fitted to the map of 24 June 2021 on bare rock, and the whole set is then moved 2.5 m down to agree with ICESat-2 on the same rock. Cloud is left out. In the volumes only, small gaps are filled from their surroundings. In the picture the gap is left grey.

## What this can't show

- **Lake Tuborg's highest point.** The laser crossed it on 31 December, 4 January and 10 January. It may have stood higher in between.
- **The exact start.** The lake was already 1.8 m lower on 27 December. The pass before that was on 8 December.
- **Where the water came out.** We infer it went through or under the glacier, because spilling over the top can't lower a lake by 167 m.
- **How the lake fell between 2009 and 2011,** or how fast.
- **That this flood was bigger or smaller than 2003.** The published 0.32 to 0.55 cubic km for 2003 comes from Lake Tuborg's rise and from a simple bowl shape, and its author calls it probably too low.
- **The bed itself.** The map of April 2022 shows the top of stranded ice, so `basin.csv` holds the space above that ice.

One thing we can't explain: the 2009 thesis puts Lake Tuborg at 11 m above sea level, but the laser finds its ice within about 0.3 m of the sea ice in the fjord next to it.

## Sources and credits

| Data | Used for | Terms and credit |
|---|---|---|
| ArcticDEM strips, 2 m, read from AWS | Levels, volume, the picture of the fall | CC BY 4.0. DEMs provided by the Polar Geospatial Center. Made from Maxar images |
| Sentinel-1 RTC, read through Microsoft's Planetary Computer | The fall in the dark | Free, full and open Copernicus terms. Contains modified Copernicus Sentinel data 2021 and 2022 |
| Sentinel-2 L2A, read through Earth Search on AWS | Summer pictures, bare rock | The same |
| ICESat-2 ATL06 v007 and ICESat GLAH06 | Lake levels | NASA NSIDC DAAC, no restrictions |

Lewis, T. (2009), PhD thesis, University of Massachusetts Amherst, [open copy](https://scholarworks.umass.edu/server/api/core/bitstreams/76dfee37-a687-458f-b701-09e33098e8c5/content). The three floods in a thousand years are on printed page 96, "extremely rare" on page 102, the 42 square km of Lake Tuborg and the 7.6 m rise in chapter 3.

The code is under the MIT License. The pictures, tables and text are under CC BY 4.0, with the credits above.
