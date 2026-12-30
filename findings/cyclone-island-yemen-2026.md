---
id: cyclone-island-yemen-2026
name: "The island that appeared after a cyclone"
batch_count: null
short_description: "A sand island grew off eastern Yemen after Cyclone Luban in 2018, then waves pushed it onto the beach"
claim: >-
  After Cyclone Luban hit eastern Yemen in October 2018, a crescent of sand rose from the sea off the mouth of Wadi al-Jiza.
  It was a small island for most of 2019, then joined the beach by 8 November. About 35 hectares of new land is still there in late 2026.
  Sand from the cyclone's flood very likely built it, but that isn't proven.
claim_type: change detection
kind: new-sand-island
topic: geology
subjects:
  - Spits and bars (Land surface)
  - Coastal processes (Land surface)
  - Tropical cyclones (Natural hazards)
categories:
  - multispectral
status: multi-source
vouched_by: null

location: public
region: "Mouth of Wadi al-Jiza, Al Mahrah, eastern Yemen"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"

viewer: data-plot

images:
  cutout: "findings/assets/cyclone-island-yemen-2026/before-after.webp"
  cutout_label: "Before the storm, and at low tide four months after it. Sentinel-2"
  cutouts:
    - src: "findings/assets/cyclone-island-yemen-2026/before-after.webp"
      label: "Before the storm, and at low tide four months after it. Sentinel-2"
    - src: "findings/assets/cyclone-island-yemen-2026/island-years.webp"
      label: "The same place from 2018 to 2026. Sentinel-2"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: null
  figure_caption: null

# Where the sand first rose. This spot is open sea again
coords:
  lat_deg: 16.190
  lon_deg: 52.247
  uncertainty_m: 500

observed_dates: ["2018-10-09", "2018-10-19", "2018-11-18", "2019-02-21", "2019-11-08"]

identifiers: []

summary_rows:
  - label: "First sand that stayed dry near high tide"
    value: "21 February 2019"
    dim: null
  - label: "Joined the beach by"
    value: "8 November 2019"
    dim: null
  - label: "New land in late 2026"
    value: "about 35"
    dim: "hectares"

viewer_data:
  plot:
    title: "How far the new land reached beyond the old shore, in pictures taken at a similar tide"
    x_label: "Year"
    y_label: "Distance from the old shore (m)"
    series:
      - label: "Farthest new land"
        points: [[2018.85, 41], [2018.93, 0], [2018.95, 0], [2018.99, 0], [2019.03, 0], [2019.06, 50], [2019.41, 1269], [2019.48, 1137], [2019.61, 1070], [2019.77, 1130], [2019.78, 1109], [2019.82, 1060], [2019.84, 1048], [2019.95, 982], [2020.15, 955], [2020.6, 475], [2020.71, 493], [2020.74, 732], [2020.8, 730], [2020.81, 742], [2020.84, 744], [2020.93, 677], [2021.04, 626], [2021.12, 630], [2021.21, 598], [2021.41, 585], [2021.78, 672], [2021.89, 672], [2021.9, 672], [2022.16, 622], [2022.18, 612], [2022.25, 606], [2022.51, 577], [2022.75, 595], [2022.79, 596], [2022.84, 589], [2022.95, 579], [2023.03, 569], [2023.11, 569], [2023.14, 570], [2023.74, 506], [2023.77, 515], [2023.92, 327], [2024.0, 322], [2024.04, 300], [2024.08, 309], [2024.15, 309], [2024.42, 294], [2024.53, 286], [2024.96, 320], [2024.97, 326], [2025.01, 326], [2025.04, 323], [2025.08, 323], [2025.12, 320], [2025.2, 310], [2025.44, 313], [2025.73, 311], [2025.76, 318], [2025.78, 340], [2025.81, 335], [2025.81, 326], [2025.85, 326], [2025.89, 316], [2025.9, 311], [2025.98, 307], [2026.01, 307], [2026.13, 304], [2026.18, 304], [2026.25, 301], [2026.26, 300], [2026.46, 309], [2026.47, 309], [2026.48, 304], [2026.79, 351], [2026.8, 361], [2026.82, 342], [2026.86, 338], [2026.87, 342], [2026.9, 335], [2026.94, 338]]

reproduce:
  command: "python3 findings/code/cyclone-island-yemen-2026/measure_island.py"
  files:
    - path: findings/code/cyclone-island-yemen-2026/README.md
      label: How to run it, results, limits and credits
    - path: findings/code/cyclone-island-yemen-2026/measure_island.py
      label: Size of the new land and its distance from the old shore
    - path: findings/code/cyclone-island-yemen-2026/joining.py
      label: Width of the water between the island and the beach
    - path: findings/code/cyclone-island-yemen-2026/before.py
      label: Search for an earlier island in Landsat pictures from 1986 to 2018
    - path: findings/code/cyclone-island-yemen-2026/tide.py
      label: Tide at the time of each picture
    - path: findings/code/cyclone-island-yemen-2026/island.py
      label: Reading the pictures, and the rules for land, shore, area and distance
    - path: findings/code/cyclone-island-yemen-2026/pictures.py
      label: Makes both pictures
    - path: findings/code/cyclone-island-yemen-2026/requirements.txt
      label: Python packages needed
    - path: findings/code/cyclone-island-yemen-2026/graph.csv
      label: Distance and area in pictures taken at a similar tide
    - path: findings/code/cyclone-island-yemen-2026/first_year.csv
      label: Every clear picture from October 2018 to October 2019
    - path: findings/code/cyclone-island-yemen-2026/joining.csv
      label: Results on how the island joined the beach
    - path: findings/code/cyclone-island-yemen-2026/before.csv
      label: Results for the years before the storm
    - path: findings/code/cyclone-island-yemen-2026/old_shore.csv
      label: How much the shoreline differed before the storm
    - path: findings/code/cyclone-island-yemen-2026/tide_waves.csv
      label: The tide fitted to the Salalah gauge
    - path: findings/code/cyclone-island-yemen-2026/left_out.csv
      label: Pictures left out of the graph, with reasons
    - path: findings/code/cyclone-island-yemen-2026/expected_output.txt
      label: Output on 2026-12-28
  repo: null
  data_inputs: "Sentinel-2 level 2A and Landsat Collection 2, downloaded by the scripts without a login, and the Salalah tide gauge from the University of Hawaii Sea Level Center"

credit:
  observed_by: "Copernicus Sentinel-2, and Landsat (NASA and USGS)"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "Sentinel-2 level 2A, Landsat 4, 5, 7 and 8, and the Salalah tide gauge"
  release: "Accessed 2026-12-28"
  license: "Sentinel data are free, full and open. Landsat is public domain. Pictures, tables and text here are CC BY 4.0, and the code is MIT"
  usage_rules: "Contains modified Copernicus Sentinel data 2018-2026. Landsat images courtesy of the U.S. Geological Survey."

known_check:
  date: "2026-12-28"
  sources:
    - "Web searches in English and Arabic, and about 18 title searches in Crossref"
    - "India Meteorological Department reports on cyclones Luban and Mekunu"
    - "NASA Earth Observatory on Luban"
    - "Sana'a Center study of extreme weather in Al Mahrah"
    - "OpenStreetMap, including its map notes"
  result: "No earlier report found of the island or the new land. Local people have very likely seen it. Not searched: social media, Google Scholar and Arabic thesis libraries. Some UN pages couldn't be opened."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
On 11 October 2018 there was only open sea here. Three days later, Cyclone Luban came ashore just to the south. By 19 October, waves were breaking on a new sandbar, and by February 2019 there was a small crescent-shaped island. The sea nearly wore it away that summer, but it grew back and joined the beach by November. Waves have pushed the sand towards the land since then, and it is now a strip of new land along the beach.

## Introduction
Wadi al-Jiza, on the coast of Al Mahrah in eastern Yemen, is dry most of the time. When a cyclone hits, it can carry a lot of water, mud and sand to the sea in a few days. Satellites pass over every few days, so we can watch what happens to that sand afterwards.

## Methods
We measured the sand in Sentinel-2 pictures from October 2018 to December 2026, with some extra Landsat dates in the first year. Area and distance are counted from the shoreline before the storm. The tide changes how much sand shows, so the graph uses only pictures taken at a similar tide. The tide comes from the gauge at Salalah in Oman, about 200 km away, so it is only a guide. A separate check, done by Claude with its own rules and without seeing these results, measured the island again. It moved our joining date a month later, and the rest broadly agreed.

![The same place from 2018 to 2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/cyclone-island-yemen-2026/island-years.webp?raw=true)

## Results
- **Before:** open sea on 9 and 11 October 2018. We also looked at 208 clear Landsat pictures from 1986 to 2018 and saw no island or bar. Some years have only a few pictures, so a small or short-lived one could have been missed.
- **Birth:** waves were breaking on a new bar by 19 October 2018, inside a big plume of mud. The first wet sand showed on 18 November. The first picture with sand still dry near high tide is from 21 February 2019.
- **An island, but only just:** every clear picture with sand showing before 8 November 2019 has water between it and the beach. At the lowest tides that water was so shallow that the island looks almost joined, as in the February picture. It may have dried out at still lower tides.
- **Nearly lost:** the island covered roughly 5 to 15 hectares in late May 2019. On 6 July, in the windy season, only about 1 hectare showed near high tide. Then it grew again.
- **Joined the beach:** about 60 m of water was left on 9 October 2019. By 8 November it was joined.
- **Since then:** the sand has moved towards the land, and the place where the island first stood is open sea again. In late 2026 there is still about 35 hectares of new land, reaching 300 to 400 m beyond the old shore.
- **Another cyclone:** Tej hit this coast directly in October 2023. The river then cut a new gap through the sand, and the new land reached less far afterwards. We saw no second island in the pictures after it.

## Discussion
We think the Luban flood washed the sand out of the wadi, and waves then shaped it into a crescent and pushed it ashore. The timing, the mud plume and the place all fit. But we know of nobody who has checked the sand on the ground, and we found no measurement of the flood. The [India Meteorological Department](https://rsmcnewdelhi.imd.gov.in/uploads/report/26/26_91b18d_luban.pdf) lists 290 mm of rain at the nearby town of Al Ghaydah. Tej was a stronger storm and made no island that we could see, so a big flood alone doesn't always do it.

Sandbars that form off river mouths after floods are well known. [Sacalin Island](https://www.whoi.edu/cms/files/sedimentology_45597.pdf), at the mouth of the Danube, also appeared after a great flood and then moved towards the shore. We haven't found an earlier report of this one.

**What would settle it:** comparing the new land's sand with sand from the wadi and from the beach on either side. If you know this coast and saw the island, we'd love to hear from you.
