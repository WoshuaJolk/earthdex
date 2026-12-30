---
id: helene-ashe-county-landslides-2024
name: Unmapped Hurricane Helene landslide, Ashe County, North Carolina
batch_count: 2
short_description: "Two landslides from Hurricane Helene that public landslide maps do not show"
claim: >-
  Two candidate landslides in Ashe County, North Carolina, failed between 22 September and 7 October 2024, consistent with
  Hurricane Helene on 27 September. Each lost about 230 to 270 m³ of ground, and the nearest published landslide records
  are 3.2 km and 1.9 km away.
claim_type: change detection
kind: landslide
topic: geology
subjects:
  - Landslides (Natural hazards)
  - Tropical cyclones (Natural hazards)
categories:
  - satellite-imagery
  - lidar
  - aerial-photography
status: multi-source
vouched_by: null

location: public
region: "Ashe County, North Carolina, United States"

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-24"

viewer: before-after

images:
  cutout: "findings/assets/helene-ashe-county-landslides-2024/slide-1-ground-change.webp"
  cutout_label: "Slide 1: ground change 2017 to 2025, red lower, blue higher"
  cutouts:
    - src: "findings/assets/helene-ashe-county-landslides-2024/slide-1-ground-change.webp"
      label: "Slide 1: ground change 2017 to 2025, red lower, blue higher (120 m wide)"
    - src: "findings/assets/helene-ashe-county-landslides-2024/slide-2-before.webp"
      label: "Slide 2: 2020 to 2023, before (200 m wide)"
    - src: "findings/assets/helene-ashe-county-landslides-2024/slide-2-after.webp"
      label: "Slide 2: spring 2025, after (200 m wide)"
    - src: "findings/assets/helene-ashe-county-landslides-2024/slide-2-ground-change.webp"
      label: "Slide 2: ground change 2017 to 2025, red lower, blue higher (200 m wide)"
  before: "findings/assets/helene-ashe-county-landslides-2024/slide-1-before.webp"
  before_label: "Slide 1: 2020 to 2023"
  after: "findings/assets/helene-ashe-county-landslides-2024/slide-1-after.webp"
  after_label: "Slide 1: spring 2025"
  width_m: 120
  figure: null
  figure_caption: null

# Slide 1. Slide 2 is in summary_rows and sites.csv.
coords:
  lat_deg: 36.54112
  lon_deg: -81.51772
  uncertainty_m: 20

observed_dates: ["2024-09-22", "2024-10-02", "2024-10-07", "2024-10-10", "2024-10-12"]

identifiers: []

summary_rows:
  - label: slide 1
    value: "36.54112, -81.51772"
    dim: "±20 m"
  - label: slide 2
    value: "36.45475, -81.49395"
    dim: "±20 m"
  - label: ground lost
    value: "230 m³ and 266 m³"
  - label: deepest loss
    value: "1.2 m and 1.3 m"
  - label: nearest published record
    value: "3.2 km and 1.9 km"

viewer_data: {}

reproduce:
  command: "python3 findings/code/helene-ashe-county-landslides-2024/analyze.py"
  files:
    - path: findings/code/helene-ashe-county-landslides-2024/analyze.py
      label: Ground change, satellite dates, rainfall and distance to published records
    - path: findings/code/helene-ashe-county-landslides-2024/results.json
      label: Output of analyze.py on 2026-12-24
    - path: findings/code/helene-ashe-county-landslides-2024/sites.csv
      label: Both locations
    - path: findings/code/helene-ashe-county-landslides-2024/blind-review.csv
      label: Blind photo ratings, 42 sites
    - path: findings/code/helene-ashe-county-landslides-2024/search-rules.md
      label: Search and lidar rules, with amendments
    - path: findings/code/helene-ashe-county-landslides-2024/satellite_search.py
      label: Satellite search rules as code (needs the image strips, for reference)
  repo: null
  data_inputs: "NC OneMap image services, Sentinel-2 L2A tile 17SMA on Earth Search, and the public landslide inventories listed in known_check"

credit:
  observed_by: "NC OneMap, NC Collaboratory at UNC Chapel Hill, NCDOT Photogrammetry Unit, North Carolina Geological Survey, Copernicus Sentinel-2"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "NC OneMap orthoimagery 2020-2023; NC Collaboratory Helene orthoimagery 2025; NCGS elevation change 2017-2025; Copernicus Sentinel-2 L2A"
  release: "Accessed 2026-12-24"
  license: "NC OneMap data: free and unrestricted use. 2025 orthoimagery: no use constraints, acknowledgement requested. Sentinel-2: free, full and open Copernicus terms"
  usage_rules: "Credit NC OneMap (2019), www.nconemap.gov; NC Collaboratory at UNC Chapel Hill; NCGS; and 'Contains modified Copernicus Sentinel data 2024'. NCGS states that its elevation change map is not a landslide inventory or a geologic opinion."

known_check:
  date: "2026-12-24"
  sources:
    - "USGS Hurricane Helene Landslide Inventory (doi:10.5066/P14CHGKS)"
    - "NCGS Landslide Inventory of North Carolina"
    - "NCGS North Carolina Post-Helene Landslide Inventory"
    - "NCDOT Helene failure sites"
    - "ETSU Helene Landslides 2024 (largely the USGS points)"
    - "Web search for news reports"
  result: "No record within 1.8 km of either slide. All the inventories have records elsewhere in this part of the county. The USGS layer Helene_GF_Observations_Public_View was unavailable, so it is unchecked."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
Hurricane Helene brought about 270 mm of rain to this part of the North Carolina mountains in three days, and thousands of slopes gave way. These two slides, one in a planted field and one in forest, do not appear in the public landslide maps we checked.

## Introduction
Published Helene inventories were made quickly and over a large area, so some slides are likely missing. We searched part of northwest North Carolina and northeast Tennessee for fresh, bare, downslope scars with no published record nearby.

## Methods
We compared Sentinel-2 images from before and after the storm, then viewed unmatched North Carolina hits on 15 cm state aerial photos. Ground change comes from the state's 2017 and 2025 lidar. The same satellite search on a storm-free year (2023) gave 4 hits, against 83 for 2024. An AI reviewer also rated 42 unlabelled photo sites without knowing which were ours.

## Results

| | Slide 1, field | Slide 2, forest |
|---|---|---|
| Ground lost | 230 m³ over 466 m² | 266 m³ over 505 m² |
| Deepest loss | 1.2 m | 1.3 m |
| Ground gained just below | 177 m³ | 182 m³ |
| Greenness (NDVI), 22 Sep 2024 | 0.55 | 0.84 |
| Greenness (NDVI), 7 Oct 2024 | 0.23 | 0.41 |

For scale, 95% of the nearby ground changed by about 0.1 m or less. On our lidar rule, fixed in advance, both sites passed the test for ground lost but not the stricter test for a pile below. The volumes above use looser limits (0.2 m lost, 0.1 m gained) set after viewing. State transportation photos from 10 October 2024 show both scars. The blind reviewer rated them 97% and 82% likely to be landslides. None of 19 non-landslide sites reached 70%, but only 6 of 14 published landslides did.

Pictures of slide 2: [before](https://github.com/dexes-org/earthdex/blob/main/findings/assets/helene-ashe-county-landslides-2024/slide-2-before.webp), [after](https://github.com/dexes-org/earthdex/blob/main/findings/assets/helene-ashe-county-landslides-2024/slide-2-after.webp), [ground change](https://github.com/dexes-org/earthdex/blob/main/findings/assets/helene-ashe-county-landslides-2024/slide-2-ground-change.webp). Slide 1: [ground change](https://github.com/dexes-org/earthdex/blob/main/findings/assets/helene-ashe-county-landslides-2024/slide-1-ground-change.webp).

## Discussion
No geologist has examined either site, so the landslide types are our reading of images and lidar. We have not contacted the state survey, which may hold unpublished records, and its lidar map already shows ground change at both places. What appears new is identifying them as landslides.

Slide 1 is on a working farm, and the pale strip below it follows an older track. Vehicles or cleanup may have made part of that strip, so we exclude it. Digging is unlikely because most of the lost soil lies just below the scar. Storm runoff probably helped cut slide 2.

The search missed most known slides: its final version found 22% of the larger state-mapped slides in Watauga County. We rejected 49 of 58 unmatched North Carolina hits, mostly as fallen trees. Seven weaker sites are left out. A site visit by a geologist, with permission, would settle both.
