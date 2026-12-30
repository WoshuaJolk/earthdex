---
id: cape-roget-sea-ice-breakup-2026
name: Sea ice breakup at the Cape Roget emperor penguin colony, November 2026
batch_count: null
short_description: "The sea ice under an Antarctic emperor penguin colony broke up between November 24 and 28, 2026"
claim: >-
  The sea ice under the Cape Roget emperor penguin colony, Antarctica, broke up between November 24 and 28, 2026. In 19 of 22
  seasons with usable images since 2001, the ice there was still in place after December 5. It was also lost early in 2010, and
  broke loose at the start of December in 2018. Solid ice remained about 1 km to the west.
claim_type: change detection
kind: sea-ice-breakup
topic: hydrology
subjects:
  - Sea ice (Cryosphere)
  - Penguins
categories:
  - satellite-imagery
  - radar
status: multi-source
vouched_by: null

location: public
region: "Cape Roget, Victoria Land, Antarctica"
location_reason: >-
  The colony's name and position are already public in the British Antarctic Survey colony list and in published papers. The
  entry is about the sea ice, which cannot be checked without the coordinates.

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-26"

viewer: before-after

images:
  cutout: "findings/assets/cape-roget-sea-ice-breakup-2026/before.webp"
  cutout_label: "21 Nov 2026, Sentinel-2. The brown stain marks the colony"
  before: "findings/assets/cape-roget-sea-ice-breakup-2026/before.webp"
  before_label: "21 Nov 2026: brown stain on solid ice"
  after: "findings/assets/cape-roget-sea-ice-breakup-2026/after.webp"
  after_label: "29 Nov 2026: open water. Red line: where the stain was"
  width_m: 5000
  figure: null
  figure_caption: null

coords:
  lat_deg: -71.986
  lon_deg: 170.609
  uncertainty_m: 500

observed_dates: ["2010-11-10", "2010-11-24", "2018-11-24", "2018-12-03", "2018-12-08", "2026-11-19", "2026-11-20", "2026-11-21", "2026-11-22", "2026-11-24", "2026-11-28", "2026-11-29", "2026-12-07"]

identifiers: []

summary_rows:
  - label: "Broke up"
    value: "Nov 24 to 28, 2026"
    dim: ""
  - label: "Ice still in place after Dec 5"
    value: "19 of 22"
    dim: "seasons since 2001"
  - label: "Open water at the stain, Nov 29"
    value: "93%"
    dim: ""
  - label: "Solid ice remained"
    value: "about 1"
    dim: "km to the west"

viewer_data: {}

reproduce:
  command: "python3 findings/code/cape-roget-sea-ice-breakup-2026/reproduce.py"
  files:
    - path: findings/code/cape-roget-sea-ice-breakup-2026/reproduce.py
      label: Stain outline, open-water share and the season-by-season pictures
    - path: findings/code/cape-roget-sea-ice-breakup-2026/expected_output.txt
      label: Output of reproduce.py on 2026-12-26
    - path: findings/code/cape-roget-sea-ice-breakup-2026/seasons.csv
      label: The image used for each of the 22 seasons, and our reading of it
  repo: null
  data_inputs: "Sentinel-2 L2A (Earth Search), Landsat 7/8/9 Collection 2 Level 2 and Sentinel-1 GRD (Microsoft Planetary Computer)"

credit:
  observed_by: "Copernicus Sentinel-1 and Sentinel-2, and Landsat 7, 8 and 9 (USGS/NASA)"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "Sentinel-1 GRD, Sentinel-2 L2A, Landsat 7/8/9 Collection 2 Level 2"
  release: "Accessed 2026-12-26"
  license: "Sentinel: free, full and open Copernicus terms. Landsat: public domain"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2018-2026' and 'Landsat courtesy of the U.S. Geological Survey'"

known_check:
  date: "2026-12-26"
  sources:
    - "Web searches for Cape Roget and for the 2026 season"
    - "Fretwell 2024, six years of sea ice at emperor colonies (doi:10.1017/S0954102024000130)"
    - "Kooyman & Ponganis on Ross Sea colonies, 2000 to 2012 (doi:10.1017/S0954102016000559), abstract only"
    - "British Antarctic Survey and NSIDC news pages"
  result: "No report found of the 2026 breakup, or of the 2010 and 2018 ones at this colony. The full Kooyman & Ponganis paper was not readable and could mention 2010."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
The Cape Roget emperor penguin colony stands on sea ice. In 2026 that ice broke up between November 24 and 28. In most years it is still in place after December 5.

## Introduction
Emperor colonies are found from space by the brown stain they leave on white ice. The same images show when the ice under the stain breaks up. A [published study](https://doi.org/10.1017/S0954102024000130) counts a breakup before December 5 as early.

## Methods
We outlined the stain in a Sentinel-2 image from November 21, 2026 and measured how much of that outline was open water later. Radar, which sees through cloud, narrowed the dates. For earlier years we picked one usable image per season and judged by eye whether the ice carrying that season's stain was still attached.

## Results
- **November 22 and 24:** the ice was solid.
- **November 28:** radar shows separate floes.
- **November 29:** 93% of the outline was open water. Solid ice remained about 1 km to the west.
- **December 7:** loose floes had drifted back over the spot.
- **Other years:** in 19 of 22 seasons the stained ice was still in place after December 5. In 2010 it was gone by November 24. In 2018 it had cracked loose by December 3 and was gone by December 8.

![Four images from November 22 to 29, 2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/cape-roget-sea-ice-breakup-2026/breakup-dates.webp?raw=true)

![The early breakups in 2010 and 2018](https://github.com/dexes-org/earthdex/blob/main/findings/assets/cape-roget-sea-ice-breakup-2026/2010-and-2018.webp?raw=true)

![One image from each of the 22 seasons](https://github.com/dexes-org/earthdex/blob/main/findings/assets/cape-roget-sea-ice-breakup-2026/all-22-seasons.webp?raw=true)

## Discussion
**The colony stands in a slightly different place each year.** The count of 19 follows the stain, not one fixed point. In three of those 19 seasons (2001, 2008 and 2024) the stained ice was still attached, but more than half of the spot used in 2026 was already open water.

**Limits:** the season readings were made by eye. 2018 is borderline, because on December 3 the stained ice was still one large floe. The November 24 radar image was shifted 0.9 km so that its icebergs line up. Some seasons since 2001 have no usable image. We checked other colonies only in part, so this says nothing about the rest of Antarctica.
