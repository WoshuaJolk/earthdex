---
id: mongolia-coal-pit-heat-2024-2026
name: Lasting heat at two open pits, eastern Mongolia
batch_count: null
short_description: "Two open pits in eastern Mongolia, probably coal mines, have shown heat in satellite images for months"
claim: >-
  Two open pits in eastern Mongolia, probably coal mines, show strong heat that lasts for months. One (46.387° N, 114.000° E)
  was hot in all 18 clear Sentinel-2 images we checked from April 17 to December 23, 2026. The other (45.751° N, 115.724° E)
  was hot in all 29 from May 2024 to December 2026. Burning coal is the likely cause. We found no public report of either.
claim_type: change detection
kind: surface-heat
topic: environment
subjects:
  - Thermal anomalies
  - Coal production/use
categories:
  - satellite-imagery
  - thermal
status: multi-source
vouched_by: null

location: public
region: "Sükhbaatar province, eastern Mongolia"

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-26"

viewer: before-after

images:
  cutout: "findings/assets/mongolia-coal-pit-heat-2024-2026/pit-a-after.webp"
  cutout_label: "Pit A, 23 Dec 2026, infrared. Orange is heat"
  before: "findings/assets/mongolia-coal-pit-heat-2024-2026/pit-a-before.webp"
  before_label: "Pit A, 4 Jan 2026: no hot pixels"
  after: "findings/assets/mongolia-coal-pit-heat-2024-2026/pit-a-after.webp"
  after_label: "Pit A, 23 Dec 2026: 5.0 hectares hot"
  width_m: 1760
  figure: null
  figure_caption: null

coords:
  lat_deg: 46.387
  lon_deg: 114.000
  uncertainty_m: 500

observed_dates: ["2024-05-16", "2024-09-08", "2024-10-03", "2025-03-22", "2025-06-05", "2025-09-01", "2025-11-10", "2026-01-03", "2026-01-04", "2026-02-03", "2026-02-10", "2026-03-27", "2026-04-17", "2026-04-24", "2026-04-29", "2026-05-07", "2026-05-11", "2026-05-19", "2026-06-03", "2026-06-11", "2026-06-18", "2026-06-20", "2026-07-13", "2026-07-18", "2026-07-28", "2026-08-07", "2026-08-09", "2026-08-24", "2026-08-25", "2026-09-04", "2026-09-16", "2026-09-21", "2026-10-11", "2026-10-21", "2026-11-02", "2026-11-08", "2026-11-28", "2026-12-12", "2026-12-19", "2026-12-20", "2026-12-23"]

identifiers: []

summary_rows:
  - label: "Pit A, images with heat"
    value: "18 of 18"
    dim: "Apr 17 to Dec 23, 2026"
  - label: "Pit B, images with heat"
    value: "29 of 29"
    dim: "May 2024 to Dec 2026"
  - label: "Hot area, late December 2026"
    value: "5.0 and 3.9"
    dim: "hectares, A and B"
  - label: "Other mines, same test"
    value: "0 of 14"
    dim: "hot"

viewer_data: {}

reproduce:
  command: "python3 findings/code/mongolia-coal-pit-heat-2024-2026/reproduce.py"
  files:
    - path: findings/code/mongolia-coal-pit-heat-2024-2026/reproduce.py
      label: Hot-pixel counts, comparison mines and Landsat temperatures
    - path: findings/code/mongolia-coal-pit-heat-2024-2026/expected_output.txt
      label: Output of reproduce.py on 2026-12-26
    - path: findings/code/mongolia-coal-pit-heat-2024-2026/images.csv
      label: Every image used, with both pit positions
  repo: null
  data_inputs: "Sentinel-2 L2A (Earth Search), Landsat 8/9 Collection 2 Level 2 (Microsoft Planetary Computer)"

credit:
  observed_by: "Copernicus Sentinel-2, and Landsat 8 and 9 (USGS/NASA)"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "Sentinel-2 L2A, Landsat 8/9 Collection 2 Level 2"
  release: "Accessed 2026-12-26"
  license: "Sentinel: free, full and open Copernicus terms. Landsat: public domain"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2024-2026' and 'Landsat courtesy of the U.S. Geological Survey'"

known_check:
  date: "2026-12-26"
  sources:
    - "Web searches in English and Mongolian, by province, district and place"
    - "Global catalogue of night-time heat sources (Elvidge et al. 2023, doi:10.3390/rs15194760), description only"
    - "OpenStreetMap"
  result: "No public report found. The searches returned grass fires in the same province, but nothing on these pits. Local-language coverage may be incomplete, and people nearby probably know about the heat."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
Two open pits in eastern Mongolia show heat in satellite images month after month. Burning coal is the likely cause. In late December 2026 the hot areas covered about 5 and 4 hectares.

## Introduction
Coal can heat up and burn by itself when it is exposed to air. We came across these pits while looking for coal sites with lasting night-time heat in Mongolia, Central Asia and southern Africa.

## Methods
We took up to two clear Sentinel-2 images a month for 2026, and up to one a quarter for 2024 and 2025. In a 2 km square around each pit we counted 20 m pixels that passed a published hot-spot test (HOTMAP) and a second threshold that corrects for sun height. An image counts as hot with 3 or more such pixels. We added the second threshold after the first test alone gave false hits at a quiet mine.

## Results
- **Pit A** (46.387° N, 114.000° E): at most one hot pixel per image in January and February 2026. All 18 images from April 17 to December 23 were hot, with 1.1 to 7.0 hectares of hot pixels. It was also briefly hot in late 2025.
- **Pit B** (45.751° N, 115.724° E): all 29 images since May 2024 were hot. The hot area was about 1 hectare in January 2026, 6.2 in September and 3.9 on December 19.
- **Comparison:** the same test found no heat at 14 other mines, or on open steppe 5 km north of each pit.
- **Second satellite:** Landsat measures temperature directly. On December 7, 2026 the hottest patch of Pit A was 20 °C, and the ground around it about −13 °C. The difference was 10 °C in January.

![Pit A on six dates in 2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/mongolia-coal-pit-heat-2024-2026/pit-a-six-dates.webp?raw=true)

![Pit B on six dates, 2024 to 2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/mongolia-coal-pit-heat-2024-2026/pit-b-six-dates.webp?raw=true)

![Hot area in every image checked](https://github.com/dexes-org/earthdex/blob/main/findings/assets/mongolia-coal-pit-heat-2024-2026/timeline.webp?raw=true)

## Discussion
Blasting or a grass fire would show up once or twice, not for months in the same pit. Both sites are open pits with dark layers and waste heaps, in a province with coal mines, but we identified them as coal from images only.

**What is not proven:** the images show heat, not what is burning or how it started. Some of it could be deliberate. The area is that of hot pixels, not of burning ground, and 2024 and 2025 were checked less often than 2026.

**What would settle it:** a record from the mines or a local inspection.
