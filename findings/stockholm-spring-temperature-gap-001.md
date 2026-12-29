---
id: "stockholm-spring-temperature-gap-001"
name: "Stockholm monthly mean temperatures"
batch_count: null
short_description: "Five Finnish ice records could not settle whether Stockholm’s spring readings were too high before 1860"
claim: "An exploratory comparison found no clear change around 1860 in Stockholm’s spring temperatures relative to five Finnish ice records. The mean gap was +0.05 °C for 1822–1859 minus 1860–1879 (95% range about −0.5 to +0.5 °C), too uncertain to assess the published April–May correction of about 0.15 °C."
claim_type: "null-result"
kind: "null-result"
topic: "atmosphere"
subjects:
- "Air temperature"
- "River/lake ice breakup"
categories:
- "sensor-records"
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "NSIDC and NOAA publish these observation sites and station locations, including the stations used as city markers."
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
- "10.17043/stockholm-historical-monthly-temperature-3"
- "NSIDC G01377"
- "EK26"
- "JK02"
- "JK03"
- "10.5281/zenodo.6670163"
- "GHCN-Monthly v4"
- "SWE00139148"
- "RSM00026063"
- "NOE00111040"
- "SW000002196"
- "SW000002361"
- "SW000010537"
- "FI000000304"
- "SWE00138836"
- "SWE00138212"
summary_rows:
- label: "Ice records"
  value: "Three rivers and two lakes in Finland"
- label: "Direct comparison"
  value: "1822–1859 minus 1860–1879"
- label: "Mean gap relative to ice"
  value: "+0.05 °C (95% range about −0.5 to +0.5 °C)"
- label: "Published correction"
  value: "The correction lowers the early April–May average by about 0.15 °C."
- label: "Main weakness"
  value: "All five ice sites were in Finland. They could have warmed faster than Stockholm."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/stockholm-spring-temperature-gap-001/chart-data.csv", "x": "long_gap", "y": ["short_gap"], "by": "site"}
    mode: "scatter"
    x_label: "Gap before 1860 relative to the reference years (°C)"
    y_label: "Gap in 1822–1859 relative to 1860–1879 (°C)"
    series:
      - label: "Torne"
        style: points
        points:
          [[1.16, -0.04]]
      - label: "Aura"
        style: points
        points:
          [[0.56, 0.11]]
      - label: "Kallavesi"
        style: points
        points:
          [[0.54, -0.08]]
      - label: "Kokemäki"
        style: points
        points:
          [[0.53, 0.17]]
      - label: "Näsijärvi"
        style: points
        points:
          [[0.47, 0.08]]
  earth_map:
    points:
    - lat: 59.35
      lon: 18.05
      label: "Stockholm (city marker)"
    - lat: 65.85
      lon: 24.16
      label: "Torne River"
    - lat: 62.83
      lon: 27.77
      label: "Lake Kallavesi"
    - lat: 61.53
      lon: 23.75
      label: "Lake Näsijärvi"
    - lat: 60.45
      lon: 22.28
      label: "Turku, Aura River (city marker)"
    - lat: 61.48
      lon: 21.79
      label: "Pori, Kokemäki River (city marker)"
    - lat: 59.86
      lon: 17.63
      label: "Uppsala"
    - lat: 59.97
      lon: 30.3
      label: "St Petersburg"
    - lat: 63.41
      lon: 10.45
      label: "Trondheim"
    - lat: 65.83
      lon: 24.14
      label: "Haparanda"
    - lat: 62.63
      lon: 17.93
      label: "Härnösand"
    - lat: 60.62
      lon: 15.62
      label: "Falun"
    - lat: 60.17
      lon: 24.95
      label: "Helsinki"
    - lat: 59.28
      lon: 15.16
      label: "Örebro"
    - lat: 57.79
      lon: 16.59
      label: "Västervik"
    caption: "NSIDC gives the ice observation sites for the Torne River and lakes Kallavesi and Näsijärvi. NOAA station locations mark the cities of Stockholm, Turku and Pori and the comparison weather stations."
reproduce:
  command: null
  files:
    - path: findings/code/stockholm-spring-temperature-gap-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "All data accessed 2026-12-23. Bolin Centre, Stockholm monthly mean temperatures v3 (10.17043/stockholm-historical-monthly-temperature-3). NSIDC, Global Lake and River Ice Phenology, G01377 (10.7265/N5W66HP8), Torne, Kallavesi and Näsijärvi. Stefan Norrgård, R-IBU (2022), Aura and Kokemäki (10.5281/zenodo.6670163). NOAA, GHCN-Monthly v4, unadjusted and adjusted station temperatures and station inventory."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "All data accessed 2026-12-23. Bolin Centre, Stockholm monthly mean temperatures v3 (10.17043/stockholm-historical-monthly-temperature-3). NSIDC, Global Lake and River Ice Phenology, G01377 (10.7265/N5W66HP8), Torne, Kallavesi and Näsijärvi. Stefan Norrgård, R-IBU (2022), Aura and Kokemäki (10.5281/zenodo.6670163). NOAA, GHCN-Monthly v4, unadjusted and adjusted station temperatures and station inventory."
  release: ""
  license: "Bolin Centre v3, ODC-By. R-IBU, CC BY 4.0. NSIDC G01377, licence not recorded in our notes. NOAA GHCN-Monthly v4, public data, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Loader et al. (2011), Spring temperature variability in northern Fennoscandia AD 1693–2011, abstract only (10.1002/jqs.1528)."
  - "Norrgård and Helama (2022), Tricentennial trends in spring ice break-ups on three rivers in northern Europe, research article (10.5194/tc-16-2881-2022)."
  - "Moberg (2003), abstract only, on early Swedish summer temperature readings. The notes give no full citation."
  - "Klingbjer and Moberg (2003), Tornedalen monthly temperature record (10.1002/joc.946). We looked for a public data file."
  result: "Loader and colleagues reported that the Torne ice broke up earlier over time. Norrgård and Helama also documented the trend. Moberg reported probable excess warmth in Swedish summer readings before about 1860. The search found no public file for the Tornedalen record. The notes show no systematic search for this spring comparison."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Five Finnish ice records suggested that Stockholm’s spring readings before 1860 were too high. The mismatch persisted after 1860, so the ice could not settle the question.

## Introduction

Past studies found that Torne River ice broke up earlier over time. Moberg reported that Swedish summer readings before about 1860 were probably too high. Could ice dates reveal a similar problem in spring?

## Methods

We kept Stockholm’s adjustment for city growth but omitted the separate correction for early readings. We matched April–May temperatures to ice dates on the Torne and lakes Kallavesi and Näsijärvi. For the Aura and Kokemäki rivers we used March–April.

We estimated how ice dates varied with temperature in the reference years 1880–1980. For the Kokemäki we stopped in 1938 because a nearby power plant opened in 1939. We subtracted later averages from earlier ones. The gap was Stockholm’s temperature difference minus the difference implied by the ice.

Our main control simulated warming with and without a 0.7 °C error in early readings. At least three sites had to show 95% uncertainty ranges on the same side of zero. Real records also had to agree after accounting for winter cold.

## Results

In 400 simulations the spring test alone caught 97% of planted errors. With no error, it raised false alarms 1.3% of the time.

We compared 1880–1929 with 1930–1980. Four ice records broadly agreed with Stockholm. The Kokemäki disagreed. All five disagreed with Trondheim’s unadjusted readings. Only one of four thermometer records dated the Kokemäki change within ten years of 1939.

Against the reference years, pre-1860 gaps ranged from about +0.5 to +1.2 °C. Four ranges excluded zero. Three still did with winter included. This met our preset rule. Yet the gaps persisted in 1860–1879. Comparing 1822–1859 directly with 1860–1879 gave a mean gap of +0.05 °C (95% range about −0.5 to +0.5 °C). Each chart point pairs one site’s estimates.

## Discussion

We withdrew the claim that Stockholm read too high. We chose the shorter comparison and the city and regional checks after seeing the results. Without the city adjustment, the mismatch disappeared for comparisons starting in 1822. The adjustment may be too large. Regional differences could also explain the gap. Unadjusted readings suggest more April–May warming in Helsinki than in Örebro. Our simulations assumed a shared climate.

The test cannot resolve the published correction of about 0.15 °C to the early April–May average. The authors may have reasons we cannot see. We have not contacted them. Ice dates from Lake Mälaren near Stockholm could show whether the mismatch extends south.

AI read the sources and drafted this entry. No specialist checked the reading or analysis.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/river-ice/>.
