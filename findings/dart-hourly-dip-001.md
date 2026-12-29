---
id: "dart-hourly-dip-001"
name: "GeoNet DART network"
batch_count: null
short_description: "In 27 of 33 GeoNet deployments, water height readings typically dipped by over 1 mm early in the hour"
claim: "In 27 of 33 GeoNet DART deployments, the median monthly dip exceeded 1 mm when we compared water heights at minutes 1 to 8 with minutes 15 to 55 of the UTC hour. This recurring dip is a candidate instrument effect of unknown cause."
claim_type: "new reading"
kind: "unexplained-signal"
topic: "hydrology"
subjects:
- "Ocean bottom pressure"
- "Sensor characteristics"
- "Tsunamis (Ocean waves)"
categories:
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The IOC Sea Level Station Monitoring Facility publishes the positions of these public tsunami monitoring stations in its station register."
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
- "NZA"
- "NZB"
- "NZC"
- "NZD"
- "NZE"
- "NZF"
- "NZG"
- "NZH"
- "NZI"
- "NZJ"
- "NZK"
- "NZL"
- "GeoNet DART dataset bda75638-9c75-4a76-9731-ee884b6e3c9d"
- "GeoNet DART Auto-Trigger Catalogue DOI 10.21420/8tcz-tv02"
summary_rows:
- label: "Seabed readings"
  value: "Every 15 seconds from December 2019 to December 2025, with gaps"
- label: "Dip over 1 mm"
  value: "27 of 33 deployments across 12 stations"
- label: "Successive sensors at NZE"
  value: "2.3 mm, 0.3 mm, then 1.9 mm"
- label: "Chart"
  value: "At NZF in March 2023, the lowest median readings came at 2, 5 and 8 minutes past the hour."
- label: "Tsunami search"
  value: "No convincing unlisted tsunami. The search found 4 of 10 listed events of 0.1 m or more in the test. It needed 7 to pass."
- label: "Main weakness"
  value: "We did not check the dip against an independent pressure record at the same site."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/dart-hourly-dip-001/chart-data.csv", "x": "minute", "y": ["height_mm"]}
    mode: "scatter"
    x_label: "Minutes past the hour (UTC)"
    y_label: "Median height relative to the surrounding hour’s mean (mm)"
    series:
      - label: "NZF, March 2023"
        style: points
        points:
          [[0, 0.24], [1, -1.41], [2, -4.41], [3, -1.72], [4, -2.18], [5, -4.73], [6, -1.99], [7, -2.18],
           [8, -4.65], [9, -1.79], [10, -0.39], [11, 0.04], [12, 0.2], [13, 0.39], [14, 0.31], [15, 0.47],
           [16, 0.25], [17, 0.44], [18, 0.43], [19, 0.39], [20, 0.58], [21, 0.36], [22, 0.49], [23, 0.44],
           [24, 0.54], [25, 0.43], [26, 0.47], [27, 0.47], [28, 0.49], [29, 0.5], [30, 0.41], [31, 0.42],
           [32, 0.42], [33, 0.47], [34, 0.39], [35, 0.49], [36, 0.36], [37, 0.67], [38, 0.56], [39, 0.46],
           [40, 0.48], [41, 0.41], [42, 0.53], [43, 0.5], [44, 0.38], [45, 0.47], [46, 0.27], [47, 0.44],
           [48, 0.61], [49, 0.35], [50, 0.39], [51, 0.33], [52, 0.22], [53, 0.63], [54, 0.37], [55, 0.34],
           [56, 0.54], [57, 0.39], [58, 0.43], [59, 0.21]]
  earth_map:
    points:
    - lat: -42.37
      lon: 176.91
      label: "NZA"
    - lat: -40.6
      lon: 179.1
      label: "NZB"
    - lat: -38.2
      lon: -179.8
      label: "NZC"
    - lat: -36.1
      lon: 178.6
      label: "NZD"
    - lat: -36.05
      lon: -177.71
      label: "NZE"
    - lat: -29.68
      lon: -175.01
      label: "NZF"
    - lat: -23.35
      lon: -173.4
      label: "NZG"
    - lat: -20.09
      lon: -171.86
      label: "NZH"
    - lat: -16.89
      lon: -171.19
      label: "NZI"
    - lat: -26.67
      lon: 163.95
      label: "NZJ"
    - lat: -24.31
      lon: 169.5
      label: "NZK"
    - lat: -19.31
      lon: 166.78
      label: "NZL"
    caption: "All 12 GeoNet DART stations in the southwest Pacific had at least one deployment with a typical hourly dip over 1 mm. The chart shows NZF. We compared successive sensors at NZE."
reproduce:
  command: null
  files:
    - path: findings/code/dart-hourly-dip-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "GeoNet DART water heights from recovered seabed records, courtesy of the GeoNet programme and its sponsors via AWS Open Data. We also used the GeoNet DART Auto-Trigger Catalogue, the NOAA NCEI/WDS tsunami event catalogue, the USGS earthquake catalogue and NOAA ETOPO 2022 seafloor depths. Station positions match the register of the IOC Sea Level Station Monitoring Facility (DOI 10.14284/482). We accessed these sources on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "GeoNet DART water heights from recovered seabed records, courtesy of the GeoNet programme and its sponsors via AWS Open Data. We also used the GeoNet DART Auto-Trigger Catalogue, the NOAA NCEI/WDS tsunami event catalogue, the USGS earthquake catalogue and NOAA ETOPO 2022 seafloor depths. Station positions match the register of the IOC Sea Level Station Monitoring Facility (DOI 10.14284/482). We accessed these sources on 2026-12-23."
  release: ""
  license: "GeoNet water heights on AWS are licensed under CC BY 3.0 New Zealand. The data notes list the USGS earthquake catalogue and NOAA ETOPO 2022 as public domain. GeoNet DART Auto-Trigger Catalogue (licence not recorded in our notes). NOAA NCEI/WDS tsunami event catalogue (licence not recorded in our notes). IOC station register (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "GeoNet’s DART network page on sampling and reporting schedules."
  - "GeoNet’s DART Auto-Trigger Catalogue and its notes on pressure spikes."
  - "GeoNet’s Tilde data guide and DART trigger notebook on GitHub."
  - "Titles of DART issues in four GitHub repositories."
  result: "GeoNet already described repeated spikes at NZA. Its catalogue also lists a spike at NZB on 1 March 2024 that coincided with a jump in the readings. We found no mention of the hourly dip in this brief search. Some GeoNet sites barred automated access, and the GitHub issue search covered titles only. The operators may already know the pattern and its cause."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In 27 of 33 GeoNet sensor deployments, water height readings typically dipped by more than a millimetre early in the hour. Our search for unlisted tsunamis in the southwest Pacific found no convincing case.

## Introduction

GeoNet’s DART sensors measure water height from pressure on the seabed. While investigating missed tsunamis, we noticed dips at the same minutes past the hour.

## Methods

We averaged the 15-second readings by minute. We subtracted the average for the hour centred on that minute and set aside unusually large swings.

Each month, we grouped readings by minute past the hour in Coordinated Universal Time (UTC). We took the middle value, or median, for each minute. We compared the median for minutes 1 to 8 with that for minutes 15 to 55. Each deployment’s dip was the median of these monthly differences.

Our main control for the dip compared successive sensors at station NZE.

A possible tsunami had to reach at least four sensors at times consistent with ocean depths. We shifted station records in time to estimate chance matches.

## Results

At NZF in March 2023, the deepest dips came at two, five and eight minutes past the hour. At NZE, three successive sensors showed dips of 2.3 mm, 0.3 mm and 1.9 mm. Six of the 33 deployments showed dips under 1 mm. Removing the hourly pattern cut background noise by up to about half.

From September 2020 through December 2025, 33 signals crossed the search threshold. We expected about five by chance. Of the 33, 21 matched listed tsunamis and six were possible echoes. Five looked like instrument jumps. The remaining signal came from NZA, where GeoNet had already documented repeated spikes.

We recovered 77% of the simple 3 mm waves we added to the records. The test on known tsunamis failed. We excluded 2023 because we used it to adjust the search. We found four of ten listed events of 0.1 m or more. We needed seven.

## Discussion

We chose the minute ranges and compared sensors after seeing the pattern. The changes at NZE suggest the electronics may play a part. GeoNet says stations normally report to shore every six hours. This makes routine transmissions an unlikely cause of an hourly dip.

We reviewed some misses during revisions. We reran the search after fixing false alarms where records joined. Earthquake shaking can hide real waves. One test event was in Lake Taupo, beyond the network’s reach.

GeoNet may already have an explanation. We have not contacted the operators or the catalogue authors. An independent pressure sensor beside a DART sensor could tell us whether both record the dip.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/hidden-tsunamis/>.
