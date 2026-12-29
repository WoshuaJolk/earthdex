---
id: "global-tidal-earthquake-timing-001"
name: "Global CMT and USGS ComCat earthquake catalogs"
batch_count: null
short_description: "No single follow-up test confirmed the weak link between tides and earthquake timing worldwide"
claim: "None of three follow-up tests independently confirmed the initial estimate of a 1.6% rise in earthquake rate per kilopascal of tidal stress favoring slip. Pooling the results after seeing them suggested a rise of 0.7% per kilopascal (95% interval 0.05% to 1.3%)."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
- "Earthquake occurrences"
- "Tides"
- "Fault movement"
categories:
- "seismic"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the worldwide extent of public earthquake catalogs and gives no individual locations."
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
- "Global CMT"
- "USGS ComCat"
- "EOT20 (DOI 10.17882/79489)"
- "Axial.MLDD.v202112.2"
- "tidal_gcmt"
summary_rows:
- label: "First test"
  value: "Among 17,323 shallow quakes of magnitude 5 or larger, the estimated rate rose 1.6% per kilopascal favoring slip (95% range 0.44% to 2.85%)."
- label: "Follow-ups"
  value: "Smaller Global CMT quakes gave no clear answer. The filtered USGS result narrowly contradicted the rise expected from the first test. Likely aftershocks fell short of the threshold for confirmation."
- label: "Follow-ups combined"
  value: "The estimated rise was 0.7% per kilopascal (95% range 0.05% to 1.3%). We chose to combine the results after seeing them."
- label: "Test sensitivity"
  value: "The first test detected a simulated rise of 1% per kilopascal in only 8% of trials. The minimum detectable effect remains uncertain."
- label: "Main weakness"
  value: "Stricter filtering for aftershocks more than halved the first estimate. Using nearby faults to estimate stress could hide a weak effect in the USGS data."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/global-tidal-earthquake-timing-001/chart-data.csv", "x": "quakes", "y": ["change"], "err": "standard_error", "by": "test"}
    mode: "scatter"
    x_label: "Earthquakes in each test (count)"
    y_label: "Earthquake rate change (% per kilopascal)"
    series:
      - label: "First test (Global CMT magnitude 5+)"
        style: points
        points:
          [[17323, 1.6, 0.6]]
      - label: "Global CMT below magnitude 5"
        style: points
        points:
          [[5276, 0.4, 1.1]]
      - label: "USGS without likely aftershocks"
        style: points
        points:
          [[33925, 0.3, 0.5]]
      - label: "USGS likely aftershocks"
        style: points
        points:
          [[87599, 0.8, 0.4]]
  earth_map:
    footprints:
    - label: "Worldwide earthquake catalogs"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "The worldwide tests used earthquakes recorded by Global CMT and USGS ComCat from 1976 through 2025."
reproduce:
  command: null
  files:
    - path: findings/code/global-tidal-earthquake-timing-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Global Centroid Moment Tensor (Global CMT) and USGS ComCat earthquake catalogs, 1976 to 2025. Global CMT references are DOI 10.1029/JB086iB04p02825 and DOI 10.1016/j.pepi.2012.04.002. EOT20 ocean tide model, SEANOE, DOI 10.17882/79489. Wang and colleagues (2024), Axial Seamount ML-DD catalog, version 202112.2, 2014 to 2021. Scholz, Tan and Albino (2019) described the local effect (DOI 10.1038/s41467-019-10605-2). Bradley’s tidal_gcmt data give TidalStrain.2 estimates for Global CMT earthquakes through March 2024. Bradley requests credit for Hirose, Maeda and Kamigaichi (2019), Tidal forcing of interplate earthquakes along the Tonga-Kermadec Trench. Data accessed on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Global Centroid Moment Tensor (Global CMT) and USGS ComCat earthquake catalogs, 1976 to 2025. Global CMT references are DOI 10.1029/JB086iB04p02825 and DOI 10.1016/j.pepi.2012.04.002. EOT20 ocean tide model, SEANOE, DOI 10.17882/79489. Wang and colleagues (2024), Axial Seamount ML-DD catalog, version 202112.2, 2014 to 2021. Scholz, Tan and Albino (2019) described the local effect (DOI 10.1038/s41467-019-10605-2). Bradley’s tidal_gcmt data give TidalStrain.2 estimates for Global CMT earthquakes through March 2024. Bradley requests credit for Hirose, Maeda and Kamigaichi (2019), Tidal forcing of interplate earthquakes along the Tonga-Kermadec Trench. Data accessed on 2026-12-23."
  release: ""
  license: "Global CMT is free for research with citation. The notes list USGS ComCat as US public domain and flag data from other networks. EOT20 is open access under Creative Commons (exact licence not recorded in our notes). The Axial Seamount catalog is a public download (licence not recorded in our notes). It requests citation of Wang and colleagues (2024). Bradley permits use of tidal_gcmt for any purpose and requests citations."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Bradley and Hubbard (2024), Earthquake Insights, parts II and III. These articles reviewed and retested earlier claims about tides and earthquakes."
  - "Tanaka and colleagues (2002) and Cochran and colleagues (2004) studied tides and shallow thrust earthquakes. We read about these studies through reviews and abstracts only."
  result: "Bradley and Hubbard came closest. They reproduced the patterns that Tanaka and Cochran reported in the original records. Those patterns largely faded in later earthquakes. They also showed how unequal times for rising and falling tides can bias a test. The search left open whether anyone had already estimated the same worldwide rate change per kilopascal."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

The first worldwide test suggested slightly more quakes when tides helped rocks slip. None of three follow-up tests confirmed the pattern on its own.

## Introduction

The Moon and Sun pull on land and sea. Falling tides can ease the pressure holding rocks together along a fault, a fracture in the rock.

Bradley and Hubbard found that earlier tidal patterns largely faded in later records.

## Methods

We estimated tidal stress, the push on a fault, in kilopascals. One kilopascal is about the pressure under 10 centimeters of water.

We compared stress at each quake with local stress throughout roughly a month. For USGS quakes we compared the same hour on different days. To filter out aftershocks, we kept the largest quake in each group close in time and place.

Our main control was Axial Seamount, a volcano off Oregon. Scholz, Tan and Albino had already described a strong tidal pattern there.

## Results

Before the 2015 eruption at Axial, small quakes were four times as common in the quarter of time most favorable to slip as in the least favorable quarter.

Random times gave 5% false alarms, as expected. The test detected a simulated 1% rise per kilopascal in 8% of trials. The 95% uncertainty ranges included that rise 98% of the time, above our 97% limit.

Among 17,323 shallow Global CMT quakes of magnitude 5 or larger, the estimated rate rose 1.6% per kilopascal. This passed our preset test. None of 13 subgroups passed after accounting for multiple tests.

Smaller Global CMT quakes gave an uncertain 0.4% rise. For USGS quakes of magnitude 4.5 or larger, estimates were 0.3% after filtering and 0.8% for likely aftershocks. The filtered group’s upper 95% limit fell just below the expected rise.

Chart points show unadjusted estimates. Bars span one standard error each way.

## Discussion

We chose the follow-ups after the first result. Stricter filtering cut the first estimate to 0.7% ± 0.9% per kilopascal. Tides a day earlier gave a stronger pattern. Chance or remaining clusters could explain it.

Our model failed its first check against Bradley’s estimates. We fixed a sign error and relaxed the rule before testing worldwide timing. Agreement on the push along shallow faults still fell short.

Borrowing fault directions and depths from nearby quakes could hide a real effect. We adjusted both USGS estimates for this. We chose to combine the follow-ups after seeing them.

The combined estimate was 0.7% per kilopascal. A stronger test would use about four times as many new quakes with known faults. We cannot forecast quakes this way.

AI read the sources and drafted this entry. No specialist checked the reading or analysis.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/tidal-quakes/>.
