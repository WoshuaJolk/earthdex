---
id: northern-mali-ring-2026
name: "Northern Mali ring: an unexplained 3 km circle in the Sahara"
batch_count: null
short_description: "A 3 km ring with a hill at its center in the Sahara"
claim: >-
  A closed ring 3.0 km across with a 20 m central hill stands at 20.839° N, 4.800° W in the Taoudeni basin of northern Mali.
  Its origin is unknown. Possible causes include an impact, an eroded dome and buried magma.
claim_type: new discovery
kind: circular-structure
topic: geology
subjects:
  - Geomorphic landforms/processes (Land surface)
categories:
  - elevation-models
  - satellite-imagery
  - thermal
status: multi-source
vouched_by: null

location: public
region: "Taoudénit region, northern Mali"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-27"

viewer: data-plot

images:
  cutout: "findings/assets/northern-mali-ring-2026/satellite.webp"
  cutout_label: "Sentinel-2, 25 December 2026, contrast stretched, 6 km wide"
  cutouts:
    - src: "findings/assets/northern-mali-ring-2026/satellite.webp"
      label: "Sentinel-2, 25 December 2026, contrast stretched, 6 km wide"
    - src: "findings/assets/northern-mali-ring-2026/heights.webp"
      label: "Ground height, Copernicus GLO-30, 6 km wide"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: 6000
  figure: null
  figure_caption: null

coords:
  lat_deg: 20.839
  lon_deg: -4.800
  uncertainty_m: 150

observed_dates: ["2003-05-06", "2026-12-25"]

identifiers: []

summary_rows:
  - label: "Ring diameter, crest to crest"
    value: "3.0"
    dim: "km"
  - label: "Crest above inner floor"
    value: "16"
    dim: "m (12 to 24 by direction)"
  - label: "Central hill above floor"
    value: "20"
    dim: "m"

viewer_data:
  plot:
    title: "Median ground height around the ring"
    x_label: "Distance from center (km)"
    y_label: "Height above sea level (m)"
    series:
      - label: "Median of 72 directions"
        points: [[0.0, 277.7], [0.1, 276.4], [0.2, 266.7], [0.3, 262.2], [0.4, 260.7], [0.5, 259.9], [0.6, 259.3], [0.7, 259.7], [0.8, 259.9], [0.9, 261.1], [1.0, 262.1], [1.1, 263.4], [1.2, 265.4], [1.3, 268.2], [1.4, 272.5], [1.5, 273.2], [1.6, 272.2], [1.7, 270.3], [1.8, 267.9], [1.9, 266.6], [2.0, 266.6], [2.1, 266.6], [2.2, 266.0], [2.3, 266.0], [2.4, 266.0], [2.5, 265.1], [2.6, 264.4], [2.7, 263.9], [2.8, 263.9], [2.9, 264.2], [3.0, 263.7], [3.1, 263.5], [3.2, 263.1], [3.3, 263.2], [3.4, 263.1], [3.5, 262.9], [3.6, 262.8], [3.7, 262.9], [3.8, 262.6], [3.9, 262.8], [4.0, 263.1]]

reproduce:
  command: "python3 findings/code/northern-mali-ring-2026/analyze.py"
  files:
    - path: findings/code/northern-mali-ring-2026/analyze.py
      label: Size, shape, regional scan and known-crater check
    - path: findings/code/northern-mali-ring-2026/results.json
      label: Output of analyze.py on 2026-12-27
    - path: findings/code/northern-mali-ring-2026/scan.csv
      label: The 50 best-scoring places in the scan
    - path: findings/code/northern-mali-ring-2026/profile.csv
      label: Height profile
    - path: findings/code/northern-mali-ring-2026/pictures.py
      label: Makes both pictures
    - path: findings/code/northern-mali-ring-2026/heat_test.py
      label: ASTER heat-image test of the hill
    - path: findings/code/northern-mali-ring-2026/heat_test_output.txt
      label: Output of heat_test.py on 2026-12-27
    - path: findings/code/northern-mali-ring-2026/heat_control.py
      label: The same test on known lava and sand in Libya
    - path: findings/code/northern-mali-ring-2026/heat_control_output.txt
      label: Output of heat_control.py on 2026-12-27
    - path: findings/code/northern-mali-ring-2026/radar.py
      label: Radar views from Sentinel-1 and ALOS
  repo: null
  data_inputs: "Copernicus DEM GLO-30 (13 one-degree tiles) and Sentinel-2 L2A scene S2C_30QUJ_20261225_0_L2A, both on AWS Open Data; Sentinel-1 RTC, ALOS PALSAR mosaics and ASTER L1T on Microsoft Planetary Computer"

credit:
  observed_by: "TanDEM-X mission (Copernicus DEM), Copernicus Sentinel-1 and Sentinel-2, NASA/METI ASTER, JAXA ALOS"
  measured_by: "Claude (Anthropic AI model) and GPT-6.3 Astra (OpenAI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "Copernicus DEM GLO-30, Copernicus Sentinel-2 L2A and Sentinel-1, ASTER L1T, ALOS PALSAR mosaic"
  release: "Accessed 2026-12-27"
  license: "Pictures and heights: free, full and open Copernicus terms. ASTER and ALOS were used for measurements only and no images from them are published here"
  usage_rules: "Contains modified Copernicus Sentinel data 2026. Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved."

known_check:
  date: "2026-12-27"
  sources:
    - "Our merged list of confirmed, probable, proposed and rejected impact structures and lookalikes, 6,967 entries, including Mikheeva's catalog and the Ould Mohamed Navee et al. 2024 dataset"
    - "Rossi 2002, LPSC abstract 1309, possible craters in Mali and nearby"
    - "Niang 2025 height data for confirmed and potential West African impact sites (doi:10.5281/zenodo.14630132)"
    - "OpenStreetMap named features within 30 km, and English Wikipedia articles within 10 km"
    - "Web searches in English and French"
  result: "No match. The nearest listed structure is about 225 km away. A 2025 review of West African impact sites (Niang and others, doi:10.1016/j.jafrearsci.2025.105627) shares height tiles for its confirmed and potential sites, and none of the 22 tiles covers this ring. Not read: the text of that review, the 1:1,500,000 geological map of Mali and its notes (Bassot and others, 1981), Villemur's 1967 memoir on the northern Taoudeni basin, and oil company surveys. Any of these may already show the ring."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
A nearly round ridge 3 km across, with a hill at its center, sits in the empty desert of northern Mali. We found nobody who has described it, and we do not know what made it. A meteorite impact is one possibility, along with a worn dome or rock pushed up by magma.

## Introduction
We came across this ring while looking through public elevation data for unlisted craters. It is in open desert, about 220 km south-southwest of Taoudenni. Sand covers much of the site, so we do not know what rock the ring is made of. The [geological map of Africa](https://macrostrat.org/map/loc/-4.8/20.839), which is too coarse to show the ring, marks the area as sedimentary rock 145 to 100 million years old.

## Methods
We measured the ring on the Copernicus 30 m elevation model. We then scored every point in the nine one-degree tiles around it for a ridge higher than the ground both inside and outside, in at least 11 of 12 directions. We already knew the ring was there, so the scan shows how unusual it is, not that a blind search found it.

![Ground height across the ring](https://github.com/dexes-org/earthdex/blob/main/findings/assets/northern-mali-ring-2026/heights.webp?raw=true)

## Results
- **Shape:** the ridge is 3.0 km across and closed in every direction. It stands about 16 m above the floor inside and 11 m above the ground outside.
- **Center:** the hill is 20 m high, about 450 m wide, and 130 m from the middle of the ring.
- **Compared with the land around it:** we had a computer look for round ridges 2 to 4 km across in 90,400 km² of desert. This one stood out most. In 11 of 12 directions its ridge stands at least 7 meters above the ground both inside and outside. For the next best place, that figure is 3.5 meters.
- **Check on real craters:** the same rule ranks Tenoumer and Talemzane first in their own tiles. It misses two worn structures, Ouarkziz and BP, so it favors clear rims.
- **Other sensors:** the ring also shows in Sentinel-2 images and in Sentinel-1 and ALOS radar.
- **Surface:** in one ASTER heat image from May 6, 2003, the hill looks rich in quartz, like the ground around it and unlike lava we checked in Libya. A skin of sand could hide a different rock.

## Discussion
The ring could be an eroded impact crater, a worn dome of layered rock, or rock pushed up by buried magma. All three can leave a round ridge with a hill in the middle, and shape alone cannot tell them apart. Later papers say Villemur (1967) reported pipes of dolerite, a dark rock formed from magma, in this basin. [Dated dolerite in the basin](https://doi.org/10.1016/j.epsl.2005.04.012) is about 200 million years old. The central hill looks flat-topped and parts of the western ridge are straight.

**What would settle it:** rock from the central hill. Shocked quartz or shatter cones would show an impact, dolerite in place would point to magma, and tilted layers with neither would fit a dome. An airborne magnetic survey flown over northern Mali in 2006 could help, but we could not find the data.
