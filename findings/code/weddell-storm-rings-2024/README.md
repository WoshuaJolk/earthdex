# The mark a storm left on the Weddell Sea ice: code and data

These programs follow a pattern of curved bands, a broken ring open to the west, that appeared in microwave maps of Weddell Sea ice as a storm crossed in July 2024. Everything is free and needs no login.

## Run it

Python 3.11 or later.

```bash
python -m pip install -r requirements.txt
python reproduce.py    # the measured numbers in the entry, about 5 minutes
python pictures.py     # the two pictures, into a folder called pictures
```

It downloads one file at a time, about 320 MB in all, into a `cache` folder beside the code, or the folder named by `STORM_CACHE`. Delete it when you're done.

`other_ice.py` is optional and long. It needs `global-land-mask` as well, downloads 4 GB two files at a time, and takes about 25 minutes on four processors. `python other_ice.py FOLDER 0718 0801 storm` checks the storm's own score alone.

## Files

| File | What it is |
|---|---|
| `reproduce.py` | Runs the next five programs |
| `storm_path.py` | The storm's lowest pressure, every three hours |
| `ring_size.py` | Follows the ring round on five storm days and 29 ordinary days |
| `drift.py` | Whether the pattern stays, and how it moves, next to an ice-drift map |
| `what_changed.py` | The broad curve against the ice beside it, and the weather there |
| `early_tests.py` | Three other ring scores |
| `other_ice.py` | One more ring score, for other days and other Antarctic ice |
| `pictures.py`, `common.py` | The pictures; maps and downloads |
| `ring_tests.csv` | All 14 ring tests, with how each came out |
| the other `.csv` files | Tables written by the programs |
| `expected_output.txt` | What `reproduce.py` printed on 3 January 2027 |

## Every ring test we tried

Five ways of scoring and five kinds of map (F18 at 91 and 37 GHz, each as H and as V minus H, and AMSR2 at 89 GHz) made 14 tests. Four favoured the storm, and all four were chosen after we had seen the maps. The rule written beforehand named 91 GHz, H and V. There H did not stand out, and V by itself was never scored.

`other_ice.py` compared the storm with 91 other two-day windows at the same place and 4,381 elsewhere. At 37 GHz, V minus H, the storm scored above all of them. That is not a chance of 1 in 4,472: windows next to each other share the same days and the same ice. The 91 at this place cover only about 13 separate weeks. With 14 tries, about one would beat 13 weeks by luck alone. The four good results also lean on each other. So the scores describe the shape and don't prove it.

## What this can't show

- How the snow changed. Nobody measured it there.
- How often storms do this. It is one storm.
- The exact width. The bands are nested, and the program doesn't pick the same one each day.
- A close match in drift. The pattern steps in 12.5 km, and morning and evening maps sit about 20 km apart, which the program allows for. The pattern and the ice-drift map differ by about 8 km a day.
- The F18 maps hold half a day each. The AMSR2 maps are daily averages.
- The pattern was drawn with everything wider than 300 km (400 km in the pictures) taken away, so broad differences don't show.
- The broad curve in `what_changed.py` was picked on 24 and 25 July, which flatters those days a little.

## Sources and credits

- SSMIS brightness temperatures, satellite F18: NOAA Climate Data Record, Colorado State University.
- AMSR2 89 GHz (JAXA) and VIIRS moonlight pictures (NOAA-20): NASA EOSDIS GIBS. The AMSR2 values are read back from the picture's colours, in steps of about 1 K.
- Ice drift: EUMETSAT OSI SAF, through MET Norway.
- Weather: ERA5, Copernicus Climate Change Service, through Open-Meteo (CC BY 4.0).
