---
id: new-year-lake
name: "The lake that emptied at New Year"
batch_count: null
short_description: "A glacier in Arctic Canada dams a lake. At New Year 2022 the water broke out, and in days the lake was almost empty"
claim: >-
  A glacier-dammed lake above Lake Tuborg, Ellesmere Island, lost 1.1 ± 0.1 cubic km of water around New Year 2022, most of it in about
  four days, while Lake Tuborg rose 8 m. Its level also fell at least 78 m between March 2009 and April 2011.
claim_type: change detection
kind: flood
topic: hydrology
subjects:
  - Ice-dammed lakes (Land surface)
  - Floods (Natural hazards)
categories:
  - radar
  - elevation-models
  - satellite-imagery
status: multi-source
vouched_by: null

location: public
region: "Above Lake Tuborg, Ellesmere Island, Nunavut, Canada"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-02"

viewer: figure

images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: 9600
  figure: "findings/assets/new-year-lake/lake.webp"
  figure_caption: "The lake in August 2021, five months before the flood. The white pieces are icebergs floating in it. The glacier that dams it is at the lower left. The picture is 9.6 km wide, and north is up. Contains modified Copernicus Sentinel data 2021."

# The middle of the lake
coords:
  lat_deg: 81.02
  lon_deg: -74.5
  uncertainty_m: 500

observed_dates: ["2009-03-25", "2011-04-27", "2021-06-24", "2021-08-05", "2021-12-08", "2021-12-27", "2021-12-31", "2022-01-02", "2022-01-04", "2022-01-06", "2022-01-10", "2022-01-12", "2022-04-14", "2022-08-20", "2026-08-30"]

identifiers: []

summary_rows:
  - label: "Water lost"
    value: "1.1"
    dim: "cubic km (± 0.1)"
  - label: "Fall of the lake"
    value: "167"
    dim: "m, December 8 to January 6"
  - label: "Rise of Lake Tuborg below"
    value: "8"
    dim: "m by January 4, gone by January 10"

reproduce:
  command: "python3 findings/code/new-year-lake/reproduce.py"
  files:
    - path: findings/code/new-year-lake/README.md
      label: How to run it, results, limits and credits
    - path: findings/code/new-year-lake/reproduce.py
      label: Prints every measured number
    - path: findings/code/new-year-lake/laser.py
      label: Levels of both lakes from the laser satellite
    - path: findings/code/new-year-lake/radar_fall.py
      label: How far the lake ice had sunk at each radar pass
    - path: findings/code/new-year-lake/heights.py
      label: Lake levels and the water lost, from height maps
    - path: findings/code/new-year-lake/refill.py
      label: The earlier fall, the refill and the flow
    - path: findings/code/new-year-lake/pictures.py
      label: Makes the pictures
    - path: findings/code/new-year-lake/common.py
      label: Reading of the satellite files
    - path: findings/code/new-year-lake/requirements.txt
      label: Python packages needed
    - path: findings/code/new-year-lake/laser_points.csv
      label: Laser heights on both lakes, the sea ice and land
    - path: findings/code/new-year-lake/early_laser.csv
      label: Laser levels from 2003 to 2009
    - path: findings/code/new-year-lake/radar_passes.csv
      label: The radar pictures used, and their viewing angles
    - path: findings/code/new-year-lake/strips.csv
      label: The height maps used
    - path: findings/code/new-year-lake/two_lakes.csv
      label: Levels of both lakes around New Year, as in the chart
    - path: findings/code/new-year-lake/lake_levels.csv
      label: Every level of the upper lake, 2003 to 2026
    - path: findings/code/new-year-lake/laser_levels.csv
      label: Levels from the laser
    - path: findings/code/new-year-lake/radar_fall.csv
      label: Falls from the radar
    - path: findings/code/new-year-lake/height_map_levels.csv
      label: Levels from the height maps
    - path: findings/code/new-year-lake/lake_fall.csv
      label: Area and volume of the fall
    - path: findings/code/new-year-lake/basin.csv
      label: How much water the basin holds at each level
    - path: findings/code/new-year-lake/expected_output.txt
      label: Output on 2027-01-02
  repo: null
  data_inputs: "ArcticDEM strips, Sentinel-1 and Sentinel-2, read by the scripts without a login. Small tables cut from NASA's ICESat and ICESat-2 files, which need a free login"

credit:
  observed_by: "Copernicus Sentinel-1 and Sentinel-2, NASA ICESat and ICESat-2, and the Maxar satellites behind ArcticDEM"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "ArcticDEM strips (Polar Geospatial Center), Sentinel-1 RTC through Microsoft Planetary Computer, Sentinel-2 L2A through Earth Search, ICESat-2 ATL06 v007 and ICESat GLAH06 (NASA NSIDC DAAC)"
  release: "Accessed 2027-01-02"
  license: "ArcticDEM: CC BY 4.0. Sentinel: free, full and open Copernicus terms. NASA: no restrictions"
  usage_rules: "Credit 'DEMs provided by the Polar Geospatial Center', 'Contains modified Copernicus Sentinel data 2021 and 2022', and NASA NSIDC DAAC"

known_check:
  date: "2027-01-02"
  sources:
    - "Web searches in English"
    - "Papers that cite Lewis and others 2007 or 2009, as listed by Semantic Scholar"
    - "Glacial Lake Outburst Flood Database 4.2, July 2026 (doi:10.5281/zenodo.7330344)"
    - "Zheng and others 2026 and its supplement (doi:10.5194/tc-20-1699-2026)"
    - "Lewis 2009, PhD thesis, University of Massachusetts Amherst"
    - "Gray and others 2024 (doi:10.1029/2024GL110456), summary and one quoted sentence only"
    - "Wikipedia, Glacial lake outburst flood"
    - "Earthdex"
  result: "No earlier report found of the emptying of 2021-22, or of the fall between 2009 and 2011. The flood of July 2003 is well known. Zheng and others follow the west end of this lake until mid-2021 and list no sudden event. The flood database has no entry for northern Arctic Canada, not even 2003, so its silence says little. Gray and others name this lake's earlier floods in passing, but their full text could not be opened. Also not opened: the 2024 EGU conference abstract by Zheng and Van Wychen (EGU24-6955), and the full text of Lewis and others 2007. Not searched: French and Inuktitut sources."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In Arctic Canada there is a lake with a glacier for a dam. Around New Year 2022 its water found a way out through or under the ice, and rushed down into another lake below. Most of the upper lake was gone in about four days, and the lower lake rose by 8 m. It was the middle of the polar night. The lake is now filling up again. We saw it in satellite measurements, and found no report of it.

## Introduction
Sometimes a glacier blocks a valley. Water can't get past the ice, so it collects there and makes a lake. In this part of the Arctic, most such lakes that have been studied just fill up and [spill over the top of the ice](https://scholarworks.umass.edu/server/api/core/bitstreams/76dfee37-a687-458f-b701-09e33098e8c5/content). But sometimes the water finds a way through or under the ice instead. Then the whole lake can empty in days.

That happened here in July 2003. Scientists were camped at Lake Tuborg, the lake below, and [measured it rising 7.6 m in 84 hours](https://doi.org/10.1139/e06-125). They later called this way of emptying "[extremely rare](https://scholarworks.umass.edu/server/api/core/bitstreams/76dfee37-a687-458f-b701-09e33098e8c5/content)" in the Canadian High Arctic.

We wanted to know if it had happened again. It had.

## Methods
We used three kinds of satellite, because there is no daylight there at New Year:

- **Laser:** ICESat-2 measures the height of the ice on both lakes, to about 10 cm where it is flat.
- **Radar:** Sentinel-1 sees in the dark. When the lake's ice sinks, it shifts sideways in the radar picture, and the shift shows how far it sank. This is good to about 10 m.
- **Height maps:** ArcticDEM maps are made from pairs of satellite photos. We compared four from before the flood with one from April 2022. Bare rock nearby agreed to within half a metre.

## Results
**The upper lake fell, and the lower lake rose.**

![Chart of both lakes from December 2021 to January 2022. The upper lake falls from 313 to 146 metres above sea level. Lake Tuborg rises from 0 to 8 metres on January 4 and is back near 0 by January 10](https://github.com/dexes-org/earthdex/blob/main/findings/assets/new-year-lake/two-lakes.webp?raw=true)

*The levels of the two lakes over the same days. Each mark is one satellite pass. The dashed lines only join the marks, so Lake Tuborg may have stood even higher in between.*

- **December 27:** the upper lake had already dropped 1.8 m since December 8.
- **December 31:** it was 18 m lower, and Lake Tuborg had risen by more than 2 m.
- **January 2:** the upper lake was 70 to 80 m lower.
- **January 4:** it had nearly stopped sinking. **Lake Tuborg stood 8 m higher than usual.**
- **January 6:** the upper lake was 167 m lower than on December 8.
- **January 10:** Lake Tuborg was nearly back to its usual level.

- **A check:** on January 4 the laser also crossed the frozen sea beyond Lake Tuborg. The sea ice was at its usual height.
- **Water lost:** 1.1 cubic km, give or take 0.1. That would fill about 440,000 Olympic swimming pools.
- **An earlier fall:** the lake also dropped by at least 78 m some time between March 25, 2009 and April 27, 2011. We don't know how fast.
- **Since then:** the lake is filling again. By August 30, 2026 it was 31 m below its level of December 2021, and about three quarters of the water was back.

![Four radar pictures of the lake, on December 19 and 31, January 2 and January 12. The lake narrows, and bright bare slopes appear round it](https://github.com/dexes-org/earthdex/blob/main/findings/assets/new-year-lake/radar.webp?raw=true)

*The lake in the dark, by radar. The dark specks are icebergs frozen into its ice. As the water leaves, bare slopes show up as a bright rim. Contains modified Copernicus Sentinel data 2021 and 2022.*

![Two summer photos from space. In August 2021 icebergs float in a full lake. In August 2022 they lie in a heap between bare slopes](https://github.com/dexes-org/earthdex/blob/main/findings/assets/new-year-lake/summers.webp?raw=true)

*The summers before and after. Contains modified Copernicus Sentinel data 2021 and 2022.*

![Map of the lake's valley, coloured by how far the surface fell. The middle of the lake is darkest and fell the most](https://github.com/dexes-org/earthdex/blob/main/findings/assets/new-year-lake/fall.webp?raw=true)

*Blue shows how far the surface fell, not water. Pale green is a few metres and the darkest blue about 170 m, between June 24, 2021 and April 14, 2022. The dark grey patch was hidden by cloud. The map is 10.7 km wide, and north is up. DEMs provided by the Polar Geospatial Center.*

## Discussion
**What happened:** the upper lake fell while the lower lake rose, in the same few days. So the water ran from one into the other, as it did in 2003. It must have gone through or under the glacier, because spilling over the top can't lower a lake by 167 m.

Why it matters:

- **It isn't so rare for this lake.** It emptied this way in 2003 and again at New Year 2022. Its level also dropped some time between 2009 and 2011, though we don't know how or how fast. Mud on the bed of Lake Tuborg had shown [only three large floods in a thousand years](https://doi.org/10.1007/s10933-008-9240-4), in 1960, 1993 and 2003. So the lake may be changing, but we can't be sure.
- **It can happen in deep winter,** when nothing is melting.
- **There may be others like it.** Glaciers hold back lakes in many countries. Ordinary satellite photos show nothing in the polar night, so a winter flood in the far north is easy to miss, or is only noticed months later. Radar and laser can see in the dark. [Vacek and colleagues](https://doi.org/10.5194/egusphere-egu26-18261) have begun using radar to time such floods in Greenland.

**What we don't know:**

- **Why it started in midwinter.** In 2003 it followed weeks of summer meltwater. At New Year nothing was melting, and the lake was about 10 m lower than in early 2003.
- **How it compares with 2003.** That flood was measured in other ways, which probably gave too little.
- **When it will empty again.** At its average pace since 2022, the lake would be back at its 2021 level in the summer of 2028. At the slower pace of the last two summers it would take until 2029 or 2030. But being full doesn't mean it will empty: last time it stayed nearly level for almost six years first.

Winter floods from under the ice are known elsewhere. Early in 2021 a hidden lake under the Manson Icefield, on the same island, [lost about 4 cubic km](https://doi.org/10.1029/2024GL110456).

**What would help:** a sample of the mud in Lake Tuborg, which may hold a layer from this flood, as it does for 2003. Anyone can follow the refilling in the free pictures on the [Copernicus Browser](https://browser.dataspace.copernicus.eu/).
