---
id: north-greenland-ice-dammed-lake-flood-2023
name: Ice-dammed lake that drained in autumn 2023, North Greenland
batch_count: null
short_description: "A Manhattan-sized lake behind a Greenland glacier emptied within 51 days in autumn 2023"
claim: >-
  An ice-dammed lake in far north Greenland (81.53° N, 47.7° W) emptied between September 22 and November 12, 2023. Its level
  fell about 170 m and it released about 5.0 cubic kilometers of water, more than the 2024 Catalina Lake flood. It had also
  emptied in 1988–89 and spent the next 34 years refilling. We found no published report of either flood.
claim_type: change detection
kind: glacial-lake-outburst-flood
topic: hydrology
subjects:
  - Ice-dammed lakes (Land surface)
  - Floods (Natural hazards)
categories:
  - satellite-imagery
  - lidar
status: multi-source
vouched_by: null

location: public
region: "North Greenland, between Wulff Land and C.H. Ostenfeld Glacier"

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-25"

viewer: before-after

images:
  cutout: "findings/assets/north-greenland-ice-dammed-lake-flood-2023/water-lost.webp"
  cutout_label: "Depth of water lost, from ArcticDEM"
  before: "findings/assets/north-greenland-ice-dammed-lake-flood-2023/lake-before.webp"
  before_label: "7 Sep 2023: full to the pink edge"
  after: "findings/assets/north-greenland-ice-dammed-lake-flood-2023/lake-after.webp"
  after_label: "11 Aug 2024: same edge, drained"
  width_m: 31000
  figure: null
  figure_caption: null

coords:
  lat_deg: 81.53
  lon_deg: -47.70
  uncertainty_m: 1000

observed_dates: ["1985-09-04", "1988-09-03", "1989-08-21", "2023-08-16", "2023-09-07", "2023-09-11", "2023-09-22", "2023-11-12", "2023-11-14", "2024-07-05", "2024-08-11"]

identifiers:
  - "GEUS ice-marginal lake inventory lake_id 10"
  - "Dømgaard et al. 2024 Lake_id 32050"

summary_rows:
  - label: "Water released"
    value: "5.0"
    dim: "km³"
  - label: "Drop in level"
    value: "170"
    dim: "m"
  - label: "Lake area before"
    value: "59"
    dim: "km²"
  - label: "Emptied"
    value: "Sep 22 to Nov 12, 2023"
    dim: ""

viewer_data: {}

reproduce:
  command: "python3 findings/code/north-greenland-ice-dammed-lake-flood-2023/reproduce.py"
  files:
    - path: findings/code/north-greenland-ice-dammed-lake-flood-2023/reproduce.py
      label: Lake level, edge, area, drop and volume
    - path: findings/code/north-greenland-ice-dammed-lake-flood-2023/expected_output.txt
      label: Output of reproduce.py on 2026-12-25
    - path: findings/code/north-greenland-ice-dammed-lake-flood-2023/landsat_levels.csv
      label: Lake levels from Landsat shorelines, 1985 to 2026, with the readings left out and why
  repo: null
  data_inputs: "ArcticDEM strips (PGC), ICESat-2 ATL06 (OpenAltimetry), Landsat Collection 2, Sentinel-2 L2A"

credit:
  observed_by: "NASA ICESat-2, Copernicus Sentinel-2, USGS/NASA Landsat, Maxar WorldView via ArcticDEM"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "Sentinel-2 L2A, Landsat Collection 2, ICESat-2 ATL06, ArcticDEM strips s2s041"
  release: "Accessed 2026-12-25"
  license: "Sentinel: free, full and open Copernicus terms. Landsat and ICESat-2: public domain. ArcticDEM: CC BY 4.0"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2023 and 2024', USGS, NASA, and 'DEMs provided by the Polar Geospatial Center'"

known_check:
  date: "2026-12-25"
  sources:
    - "Web searches in English and Danish"
    - "Glacial Lake Outburst Flood Database v4.2 (doi:10.5281/zenodo.23370149)"
    - "GEUS ice-marginal lake inventory v4 (doi:10.22008/FK2/MBKW9N)"
    - "Dømgaard et al. 2024 dataset (doi:10.22008/FK2/K1CM4K) and preprint"
    - "EGU26-18261 conference abstract (doi:10.5194/egusphere-egu26-18261)"
    - "How et al. 2026 preprint on Greenland ice-marginal lake storage (doi:10.5194/egusphere-2026-6331)"
  result: "No published report found. The GEUS inventory lists the lake but not as a flood lake. How et al. 2026 list it among the ten largest ice-marginal lakes and mention no flood. EGU26-18261 surveys Greenland lake floods from 2016 to 2025 without naming lakes, so it may include this one. Unchecked: that team's full results, the final Dømgaard text, and early 1900s expedition reports."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
A glacier in far north Greenland holds back a lake about the size of Manhattan. In autumn 2023 the water escaped and the lake drained almost to the bottom within 51 days.

## Introduction
Lakes dammed by glaciers can empty suddenly under the ice. The 2024 flood from Greenland's Catalina Lake released 3.4 km³ and was [ranked among the three largest measured](https://science.ku.dk/english/press/news/2024/one-of-worlds-largest-glacier-floods-triggered-in-greenland/). We found this larger one while comparing satellite images of Greenland's ice margin.

## Methods
ICESat-2 laser passes gave the lake level before and after. Four ArcticDEM maps from summer 2024 gave the shape of the emptied valley. The pink edge in the pictures is the 337 m shoreline traced on those maps, not a hand drawing. Older levels come from Landsat shorelines and agree with laser and map levels within 5 m.

![The lake before and after, with the measured September 2023 edge in pink](https://github.com/dexes-org/earthdex/blob/main/findings/assets/north-greenland-ice-dammed-lake-flood-2023/lake-pair.webp?raw=true)

## Results
- **Date:** still full in a Sentinel-2 image on September 22, 2023. Laser heights on November 12 show bare ground.
- **Drop:** from 337 m to about 168 m.
- **Volume:** 5.0 km³. Allowing for 1 m height errors gives 4.9 to 5.1.
- **Earlier flood:** full in September 1988, nearly empty by June 1989, then rising for 34 years.

**The green water still inside the edge in 2024** is what sits in the deepest part of the same lake: water that never got out, plus new meltwater. It covers about 9 of the original 59 km², about 154 m below the old surface. The color is probably fine rock dust.

**The large lake to the east is separate** and about 270 m lower. Laser readings from June 2023 to March 2024, the closest on September 11 and December 11, agree within half a meter.

More pictures: [laser profile](https://github.com/dexes-org/earthdex/blob/main/findings/assets/north-greenland-ice-dammed-lake-flood-2023/laser-profile.webp), [lake level since 1985](https://github.com/dexes-org/earthdex/blob/main/findings/assets/north-greenland-ice-dammed-lake-flood-2023/lake-level-1985-2026.webp).

## Discussion
In the [world flood database](https://zenodo.org/records/23370149), only Russell Fiord, Alaska, in 1986 (5.4 km³) is larger since 1960. Older floods in Iceland, Argentina and Canada are listed at similar or larger sizes, so this is not a record.

We do not know the exact day, the peak flow or the route. The glacier that dams the lake ends in the lower lake to the east. The water most likely ran under the ice into that lake, then down its outlet river to Victoria Fjord, but we have no image of that.

![Illustration of how a lake behind a glacier usually drains, in four steps](https://github.com/dexes-org/earthdex/blob/main/findings/assets/north-greenland-ice-dammed-lake-flood-2023/how-it-drains.webp?raw=true)

*Illustration, not to scale: how lakes behind glaciers usually drain. It is not evidence about this lake, and nobody observed this one draining.*

The lake is refilling. At the old pace it would be full again in the 2050s.
