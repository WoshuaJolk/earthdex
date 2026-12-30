---
id: mabar-plain-sinking-2026
name: "A farm plain in Yemen has sunk about 7 metres since 2000"
batch_count: null
short_description: "Satellites show a farm plain in western Yemen still sinking by about a third of a metre a year"
claim: >-
  The middle of the northern Ma'bar plain (Qa' Jahran) in western Yemen is sinking by about 33 cm a year, measured by
  satellite laser from 2018 to 2026 and by radar from 2023 to 2026. One repeatedly measured spot is about 7 m lower than in 2000.
  The sinking was already known from 2006 to 2011, but we found no published rate for any later year.
  Pumping too much groundwater is the likeliest cause, but this isn't proven.
claim_type: change detection
kind: land-subsidence
topic: geology
subjects:
  - Land subsidence (Natural hazards)
  - Land subsidence (Ground water processes/measurements)
categories:
  - radar
  - lidar
  - elevation-models
status: multi-source
vouched_by: null

location: public
region: "Ma'bar plain (Qa' Jahran), Dhamar Governorate, Yemen"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"

viewer: data-plot

images:
  cutout: "findings/assets/mabar-plain-sinking-2026/sinking-speed.webp"
  cutout_label: "Speed away from the satellite, 2023 to 2026, from Sentinel-1 radar"
  cutouts:
    - src: "findings/assets/mabar-plain-sinking-2026/sinking-speed.webp"
      label: "Speed away from the satellite, 2023 to 2026, from Sentinel-1 radar"
    - src: "findings/assets/mabar-plain-sinking-2026/height-change.webp"
      label: "Height change on flat ground, from 2000 to 2011-2013"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: null
  figure_caption: null

# Middle of the fast-sinking area, not a single building or well
coords:
  lat_deg: 14.836
  lon_deg: 44.316
  uncertainty_m: 1000

observed_dates: []

identifiers: []

summary_rows:
  - label: "Sinking speed, laser, 2018 to 2026"
    value: "33"
    dim: "cm a year (31 to 34)"
  - label: "Total drop at one spot, 2000 to January 2026"
    value: "7.4"
    dim: "m (6.3 to 8.5)"
  - label: "Area sinking fastest (over 15 cm a year in the radar)"
    value: "8 x 4"
    dim: "km"

viewer_data:
  plot:
    title: How far the ground has dropped since 2000
    x_label: Year
    y_label: Height change since February 2000 (m)
    series:
      - label: "Ma'bar plain"
        points:
          - [2000.1, 0.0, 0.0]
          - [2012.5, -2.89, 1.1]
          - [2018.84, -4.94, 1.11]
          - [2019.09, -4.84, 1.11]
          - [2019.35, -5.06, 1.11]
          - [2019.84, -5.24, 1.11]
          - [2020.59, -5.55, 1.11]
          - [2020.83, -5.51, 1.11]
          - [2021.25, -5.53, 1.11]
          - [2022.58, -6.17, 1.11]
          - [2025.56, -7.14, 1.11]
          - [2026.05, -7.36, 1.11]
      - label: "Small basin to the west"
        points:
          - [2000.1, 0.0, 0.0]
          - [2012.5, -1.93, 1.1]
          - [2020.75, -2.54, 1.11]
          - [2021.5, -2.71, 1.11]
          - [2022.74, -2.68, 1.11]
          - [2025.48, -2.93, 1.11]

reproduce:
  command: "python3 findings/code/mabar-plain-sinking-2026/quick.py"
  files:
    - path: findings/code/mabar-plain-sinking-2026/README.md
      label: How to run it, checks, limits and credits
    - path: findings/code/mabar-plain-sinking-2026/quick.py
      label: Works out every number from the small tables
    - path: findings/code/mabar-plain-sinking-2026/radar.py
      label: Speed from Sentinel-1 radar pairs
    - path: findings/code/mabar-plain-sinking-2026/laser.py
      label: Height change from ICESat-2 laser passes
    - path: findings/code/mabar-plain-sinking-2026/heights.py
      label: Height change between the 2000 and 2011-2013 maps
    - path: findings/code/mabar-plain-sinking-2026/full.py
      label: Rebuilds the tables from the open downloads
    - path: findings/code/mabar-plain-sinking-2026/pictures.py
      label: Makes both maps
    - path: findings/code/mabar-plain-sinking-2026/requirements.txt
      label: Python packages needed for the full run
    - path: findings/code/mabar-plain-sinking-2026/expected_output.txt
      label: Output on 2026-12-28
  repo: null
  data_inputs: "LiCSAR Sentinel-1 pairs, ICESat-2 ATL06 laser heights, NASADEM and Copernicus DEM GLO-30, all downloaded by the scripts without a login"

credit:
  observed_by: "Copernicus Sentinel-1 (LiCSAR, COMET), NASA ICESat-2, NASA Shuttle Radar Topography Mission, TanDEM-X mission (Copernicus DEM)"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "LiCSAR Sentinel-1 radar pairs, ICESat-2 ATL06, NASADEM, Copernicus DEM GLO-30"
  release: "Accessed 2026-12-28"
  license: "Copernicus Sentinel data and WorldDEM-30: free to use, share and adapt with their notices. NASA data: openly shared"
  usage_rules: "LiCSAR contains modified Copernicus Sentinel data 2022-2026 analysed by the Centre for the Observation and Modelling of Earthquakes, Volcanoes and Tectonics (COMET). LiCSAR uses JASMIN, the UK's collaborative data analysis environment (http://jasmin.ac.uk). Map background: contains modified Copernicus Sentinel data 2026. Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30."

known_check:
  date: "2026-12-28"
  sources:
    - "Speth 2012, Delft University student report done with KAUST"
    - "Abdullin and others 2015, KAUST conference poster"
    - "Al-Masnay and others 2022, map of ground cracks around the plain"
    - "Al-Dhali'i 2024 (in Arabic), on water levels, wells and cracks in the plain"
    - "Yemeni news reports in Arabic, 2010 to 2024"
    - "Web and library searches in English and Arabic"
  result: "Known, updated here. The sinking was measured for 2006 to 2011, and the 2015 poster also compared height maps. We found no published rate for any later year. Some library indexes and one Yemeni news site could not be searched, so a later figure may exist."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
A farm plain in western Yemen is sinking by about a third of a metre a year, and part of it is now about 7 metres lower than in 2000. Scientists measured the sinking up to 2011, and new satellite data show it hasn't stopped.

## Introduction
People farm this plain, and the ground has been cracking for years. A crack [split a main road in 2010](https://nashwannews.com/131559/), and new ones were reported in [2017](https://alraseefpress.net/?id=48&p=news_details) and [2022](https://www.almashhad.news/237807). We found no public figure for how fast the ground is sinking now.

## Methods
We measured the sinking in three ways. Height maps from 2000 and from 2011 to 2013 show how far the ground had dropped by then. ICESat-2 laser heights measured the same spot again and again from 2018 to 2026. Sentinel-1 radar shows the speed across the whole plain from 2023 to 2026, seen from the east and from the west. We ran the same checks on other flat ground nearby, which stayed level on average, and tested the radar method on a made-up sinking bowl.

![Height change on flat ground, from 2000 to 2011-2013](https://github.com/dexes-org/earthdex/blob/main/findings/assets/mabar-plain-sinking-2026/height-change.webp?raw=true)

## Results
- **Speed:** the laser spot is sinking by 33 cm a year. Radar at the same points gives 30 to 35. The radar map shows lower numbers, up to about 30, because the satellite looks down at a slant.
- **Size:** the part sinking fastest is about 8 km long and 4 km wide.
- **Total:** the laser spot had dropped by about 3 m by 2012 and by about 7.4 m in January 2026, give or take 1 m.
- **Steady:** we saw no change in speed since 2018. It may have been slower before 2012, but we can't be sure.
- **Next door:** a small farm basin about 15 km to the south-west dropped by about 3.4 m between 2000 and 2012. Earlier studies had it sinking by tens of centimetres a year up to 2011. It has slowed to somewhere between 3 and 9 cm a year.
- **Elsewhere in Yemen:** we ran a wider radar search of the farm basins, which isn't part of the code here. Where it could read the ground, we found no other place confirmed as fast. It couldn't read most of the Red Sea coastal plain and had gaps in other areas, so there may be others.
- **Compared with other places:** this is among the fastest-sinking farm plains we found. The worst parts of greater Mexico City were faster, at roughly 40 to 45 cm a year between 2014 and 2020 ([Cigna and Tapete 2021](https://doi.org/10.1016/j.rse.2020.112161), [Fernández-Torres and others 2024](https://doi.org/10.1007/s11069-023-06259-5)).

## Discussion
The sinking itself is not a new discovery. [Speth (2012)](http://resolver.tudelft.nl/uuid:40899215-ed42-47f3-8944-a22ff421d6b2) and [Abdullin and others (2015)](https://presentations.copernicus.org/EGU2015/EGU2015-13844_presentation.pdf) measured it up to 2011. What we add is that it has carried on, how fast it is now, and how far the ground has dropped in total.

The cause isn't proven. Too much pumping fits best: [Al-Dhali'i (2024)](https://doi.org/10.35696/arts.v12i4.2214) puts the water at about 55 m deep in 1981 and 140 m in 2013, but doesn't say if those are the same wells. The ground also sinks in the dry winter, so it isn't only soil collapsing when rain wets it. Yemen's seismic centre has also pointed to faults from a 1982 earthquake. Solar pumps can't have started it, because they spread after 2015, but they could be helping to keep it going. We don't know why the small basin slowed down.

We have only an average for 2012 to 2018, roughly 30 cm a year, and nobody has checked our numbers on the ground.

**What would settle it:** a GPS station on the plain, and a record of water levels in named wells over the same years.
