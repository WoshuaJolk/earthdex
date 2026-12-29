---
id: "march-1855-indian-ocean-storm-001"
name: "March 1855 South Indian Ocean storm"
batch_count: null
short_description: "Two ships’ logs point to a possible cyclone in the southern Indian Ocean in March 1855"
claim: "Wind shifts and pressure lows near 980 hPa on Siam and 987 hPa on Valparaiso suggest a candidate cyclone between the ships on 21–25 March 1855. Only Siam met the 10 hPa threshold for a pressure drop, and the search failed its seasonal test."
claim_type: "new reading"
kind: "weather-event"
topic: "atmosphere"
subjects:
- "Tropical cyclones (Weather events)"
- "Sea level pressure (Atmospheric pressure)"
- "Wind direction (Surface winds, Atmosphere)"
- "Wind speed (Surface winds, Atmosphere)"
categories:
- "sensor-records"
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The boxes show historical weather observations at sea from NOAA’s public ship records."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "ICOADS SIAM, March 1855"
- "ICOADS VALPARAI, March 1855"
- "IBTrACS v04r01 South Indian Ocean"
summary_rows:
- label: "Candidate event"
  value: "21–25 March 1855, southern Indian Ocean"
- label: "Siam"
  value: "About 980 hPa on 23 March near 14° S, 90° E"
- label: "Valparaiso"
  value: "About 987 hPa on 24 March, roughly 800 km west of Siam"
- label: "Seasonal check"
  value: "With signs of a gale, the rate of pressure drops was 2.3 times the off-season rate (p = 0.09). The test required at least 5 times that rate and p < 0.01."
- label: "Main weakness"
  value: "We chose this case by hand. The two logs cannot establish that the winds circled the same centre."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/march-1855-indian-ocean-storm-001/chart-data.csv", "x": "day", "y": ["siam", "valparaiso"]}
    mode: "scatter"
    x_label: "Day of March 1855"
    y_label: "Lowest recorded air pressure each day (hPa)"
    series:
      - label: "Siam"
        style: points
        points:
          [[20, 997.4], [21, 995.1], [22, 981.6], [23, 979.9], [24, 981.6], [25, 991.6], [26, 994.9]]
      - label: "Valparaiso"
        style: points
        points:
          [[20, 997.9], [21, 994.3], [22, 990.7], [23, 990.3], [24, 986.8], [25, 989.8], [26, 991.5]]
  earth_map:
    footprints:
    - label: "Siam"
      lat_min: -19.78
      lat_max: -13.68
      lon_min: 89.38
      lon_max: 91.28
    - label: "Valparaiso"
      lat_min: -25.04
      lat_max: -7.53
      lon_min: 80.89
      lon_max: 82.83
    caption: "Each box covers the positions where one ship recorded air pressure on 20–26 March 1855. The observations cannot establish a storm track."
reproduce:
  command: null
  files:
    - path: findings/code/march-1855-indian-ocean-storm-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "NOAA, International Comprehensive Ocean–Atmosphere Data Set (ICOADS), historical ship observations, final untrimmed archive. Climatology of the World’s Oceans (CLIWOC 2.1), ship logbooks. NOAA, International Best Track Archive for Climate Stewardship (IBTrACS), South Indian Ocean, v04r01. Wikipedia contributors, list of cyclones affecting the Mascarene Islands. All accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "NOAA, International Comprehensive Ocean–Atmosphere Data Set (ICOADS), historical ship observations, final untrimmed archive. Climatology of the World’s Oceans (CLIWOC 2.1), ship logbooks. NOAA, International Best Track Archive for Climate Stewardship (IBTrACS), South Indian Ocean, v04r01. Wikipedia contributors, list of cyclones affecting the Mascarene Islands. All accessed 2026-12-23."
  release: ""
  license: "NOAA ICOADS (US government data), licence not recorded in our notes. NOAA IBTrACS, licence not recorded in our notes. CLIWOC 2.1, licence not recorded in our notes. Wikipedia contributors, CC BY-SA."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "NOAA IBTrACS v04r01, the South Indian Ocean storm track archive. Its records here begin in 1848."
  - "Wikipedia contributors’ list of cyclones affecting the Mascarene Islands, including Mauritius."
  result: "Neither list had a match for March 1855. IBTrACS lists storms in January, April–May and May that year. The Mascarene list has entries in January and April. An island list could miss a storm far offshore. We could not check the 1855 storm lists of Meldrum and the Mauritius Meteorological Society. An earlier account may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Two ships may have passed on opposite sides of a cyclone in the southern Indian Ocean in March 1855. Both crews recorded falling pressure and shifting winds, but our search failed its seasonal test.

## Introduction

Winds in a cyclone circle a centre of low air pressure. Could one such centre explain the winds aboard *Siam* and *Valparaiso*, about 800 kilometres apart?

## Methods

We searched ship records from the Indian and Atlantic oceans for 1789–1855. We compared each ship’s daily low with its typical pressure over the six days before and after. We flagged drops of at least 10 hectopascals (hPa), a unit of pressure.

Our main control was the same search outside cyclone season in the same waters. In the southern Indian Ocean we compared December through April with June through October. One ship-day means one ship reporting for one day. We set our rule in advance. The rate per ship-day had to rise at least fivefold in season, with little chance of a fluke.

## Results

The search detected a known March 1830 storm in the log of *Bridgewater*. Pressure drops failed the seasonal test even when we required signs of a gale. In the southern Indian Ocean we counted 16 such events in 8,519 ship-days during cyclone season. Outside the season we counted 4 in 4,918 ship-days. The seasonal rate was only 2.3 times as high. Chance could explain the difference. In the Atlantic we saw no increase.

On 20 March 1855 the first reading aboard *Siam* was about 1,001 hPa. The day’s low was 997.4 hPa. Pressure fell to about 980 hPa on 23 March, then rose. The crew reported force 12 winds, meaning hurricane force, for about two days. The wind shifted from east to north.

To the west, *Valparaiso* recorded winds from the southeast and then the southwest. Pressure reached about 987 hPa on 24 March. Only *Siam* met the 10 hPa threshold. The chart shows daily lows. *Siam* took several readings a day and *Valparaiso* just one.

## Discussion

We picked this case by hand. We cannot say how rare this pattern was. A single copying error seems unlikely to explain the sustained fall aboard *Siam*. Separate gales remain possible. The timing of the lows cannot establish a track.

After reading the accounts, we tested whether severe gales with turning winds were more common in cyclone season. The CLIWOC logbooks showed no clear difference either. AI read the digitised accounts. No specialist checked that reading.

Neither the international cyclone archive nor the Mauritius list gave a match for that March. An offshore storm could escape an island list. A third ship’s log closer to the suspected centre could show whether the winds circled it.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/ship-logs/>.
