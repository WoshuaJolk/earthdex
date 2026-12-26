---
id: atlantic-oil-slick-source-2015-2026
name: Recurring oil-like slicks above a lost 1970 tanker, North Atlantic
batch_count: null
short_description: "Thin slicks keep rising at one spot in the deep Atlantic, near where an oil tanker sank in 1970"
claim: >-
  A fixed source in the deep Atlantic, about 630 km west of Portugal (40.23° N, 16.84° W), keeps sending up thin, oil-like
  slicks: radar shows them on about 60 days from June 2015 to December 2026. The best match is the tanker Albacruz, which sank
  on January 14, 1970 with at least 15,000 tons of crude oil and was logged only to the nearest degree, 29 km away. The link is
  likely, not proven, and we found no record of anyone having seen the wreck. We found no published report of the slicks.
claim_type: new discovery
kind: oil-slick-source
topic: environment
unesco:
  - Oil pollution
  - Marine pollution
  - Atlantic Ocean
categories:
  - radar
  - documents
status: candidate
vouched_by: null

location: public
region: "North Atlantic, about 630 km west of Portugal, in international waters"
location_reason: >-
  The point is where the film reaches the sea surface, not a located wreck. The seabed there is more than 5 km down, so looting
  or diving is not realistic. The ship was a commercial tanker lost in 1970, and its logged position is already public in the UK
  Hydrographic Office wreck list. The slicks cannot be checked without the coordinates.

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-26"

viewer: figure

images:
  cutout: "findings/assets/atlantic-oil-slick-source-2015-2026/cutout.webp"
  cutout_label: "17 Jun 2026, Sentinel-1 radar. Red ring: same place in every picture"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: 20000
  figure: "findings/assets/atlantic-oil-slick-source-2015-2026/eight-days.webp"
  figure_caption: "Eight of the 61 days, 2017 to 2026. Oil smooths the sea, so it looks black on radar. The ring is in the same place each time."

coords:
  lat_deg: 40.226
  lon_deg: -16.838
  uncertainty_m: 3000

observed_dates: ["2015-06-02", "2017-06-21", "2017-06-27", "2017-08-14", "2017-09-13", "2017-11-24", "2017-12-18", "2018-06-04", "2018-06-28", "2018-09-14", "2019-02-11", "2020-06-05", "2020-08-04", "2020-09-21", "2021-03-26", "2021-04-13", "2021-05-01", "2021-05-31", "2021-08-11", "2021-08-23", "2022-05-20", "2023-02-20", "2023-04-09", "2023-06-20", "2023-08-19", "2023-12-29", "2024-11-05", "2025-04-22", "2025-05-04", "2025-05-16", "2025-05-28", "2025-06-27", "2025-07-15", "2025-08-08", "2025-08-14", "2025-08-20", "2025-09-25", "2025-10-07", "2025-10-13", "2025-11-18", "2026-02-28", "2026-03-12", "2026-04-17", "2026-04-29", "2026-05-17", "2026-05-22", "2026-05-24", "2026-05-30", "2026-06-04", "2026-06-16", "2026-06-17", "2026-06-29", "2026-07-05", "2026-07-11", "2026-07-17", "2026-09-03", "2026-09-21", "2026-10-15", "2026-11-02", "2026-12-02", "2026-12-08"]

identifiers:
  - "UK Hydrographic Office wreck_id 35117 (Albacruz, likely source)"

summary_rows:
  - label: "Days with a slick"
    value: "61"
    dim: "Jun 2015 to Dec 2026"
  - label: "Calm radar pictures with a slick"
    value: "42%"
    dim: "71 of 171"
  - label: "Same test, empty sea nearby"
    value: "1% and 6%"
    dim: "two places"
  - label: "Distance to logged sinking"
    value: "29"
    dim: "km"

viewer_data: {}

reproduce:
  command: "python3 findings/code/atlantic-oil-slick-source-2015-2026/reproduce.py"
  files:
    - path: findings/code/atlantic-oil-slick-source-2015-2026/reproduce.py
      label: Radar test, wreck list, published slick list and region ranking
    - path: findings/code/atlantic-oil-slick-source-2015-2026/expected_output.txt
      label: Output of reproduce.py on 2026-12-26
    - path: findings/code/atlantic-oil-slick-source-2015-2026/radar_scenes.csv
      label: Every radar picture used, with wind and result at the three places
  repo: null
  data_inputs: "Sentinel-1 GRD (Microsoft Planetary Computer), SkyTruth Cerulean slick outlines, UKHO wrecks through EMODnet, GlobalOSD-SAR (Zenodo)"

credit:
  observed_by: "Copernicus Sentinel-1"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "Sentinel-1 GRD, SkyTruth Cerulean, UK Hydrographic Office global wrecks, Open-Meteo wind history"
  release: "Accessed 2026-12-26"
  license: "Sentinel: free, full and open Copernicus terms. UKHO wrecks: Open Government Licence v3. Slick outlines: SkyTruth Cerulean, credited"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2015-2026', UK Hydrographic Office, EMODnet and SkyTruth"

known_check:
  date: "2026-12-26"
  sources:
    - "Web searches in English and Spanish, by ship name and by place"
    - "SkyTruth Cerulean map and articles"
    - "GlobalOSD-SAR, 100,329 slicks from 2014 to 2020 (doi:10.5281/zenodo.15286918)"
    - "UK Hydrographic Office wreck list, through EMODnet"
    - "Wikipedia shipwreck lists, 1900 to 2026, and OpenStreetMap"
  result: "No published report found. Cerulean holds many of these outlines one at a time, mostly labelled as probably from ships. GlobalOSD-SAR has none within 190 km. Unchecked: paid shipping archives, Portuguese navy records and uboat.net."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
For at least 11 years, thin oil-like slicks have kept appearing at one spot in open sea far west of Portugal. An oil tanker sank close by in 1970, and it may still be leaking more than 5 km down.

## Introduction
A slick from a passing ship can turn up anywhere. Slicks that keep starting at one point suggest something fixed on the seabed. We found this spot while looking for places where slicks repeat.

## Methods
We took the Sentinel-1 radar pictures of the spot in light wind (2 to 6 m/s), when oil shows best, plus three from other conditions, and searched each with one fixed rule for dark threads. We ran the same rule on two empty places, 61 km east and 48 km south. The 5 km search circle was set after seeing the first pictures.

![The spot, and empty sea 61 km east in the same four radar pictures](https://github.com/WoshuaJolk/earthdex/blob/main/findings/assets/atlantic-oil-slick-source-2015-2026/spot-vs-empty-sea.webp?raw=true)

## Results
- **Here:** a dark thread in 71 of 171 pictures (42%), on 61 days.
- **Empty sea:** 1 of 149 (1%) to the east, 7 of 117 (6%) to the south. A few of the 71 may also be natural streaks.
- **Known example:** we ranked every square kilometer of a wide stretch of the Atlantic by days with a small slick. The wreck of the tanker Prestige came first. This spot came second.
- **Seen more often:** with Sentinel-1A alone, threads show in 12 of 58 calm pictures from 2016 to 2024, and 9 of 12 since. The later sample is small, and this does not show that more oil is escaping.

![Slick outlines at the known Prestige wreck, at this spot, and at the next place in the ranking](https://github.com/WoshuaJolk/earthdex/blob/main/findings/assets/atlantic-oil-slick-source-2015-2026/known-wreck-comparison.webp?raw=true)

All 71 pictures: [2015 to 2025](https://github.com/WoshuaJolk/earthdex/blob/main/findings/assets/atlantic-oil-slick-source-2015-2026/all-pictures-1.webp), [2025 and 2026](https://github.com/WoshuaJolk/earthdex/blob/main/findings/assets/atlantic-oil-slick-source-2015-2026/all-pictures-2.webp).

## Discussion
**The likely source** is the Albacruz. The UK wreck list gives only 40° N, 17° W, and this spot rounds to exactly that. A [British court case](https://charterpartycases.com/case/529-the-albazero-1977-ac-774) says the ship was lost with 15,000 tons of crude oil. Only 3 of the 90 one-degree squares we searched hold a recorded tanker or oil-cargo wreck, so a chance match is about 1 in 30.

![Recorded wrecks around the spot](https://github.com/WoshuaJolk/earthdex/blob/main/findings/assets/atlantic-oil-slick-source-2015-2026/recorded-wrecks.webp?raw=true)

**What is not proven:** radar shows a smooth film, not its chemistry. We found no record of anyone having seen the wreck. A natural seep, an unlisted wreck or the cargo ship Aghios Nicolaos (1940, wood and zinc) could also be the source. We also tested whether the slicks trail with wind and current; the result was too weak to count.

**What would settle it:** an oil sample from the surface, or a seabed survey.
