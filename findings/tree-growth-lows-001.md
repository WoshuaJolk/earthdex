---
id: "tree-growth-lows-001"
name: "Tree growth lows of 1820 and 1580"
batch_count: null
short_description: "Average tree growth fell below normal in all 14 regions studied in 1820 and 1580"
claim: "The two lowest ring-width scores from 1500 to 1970 came in 1820 and 1580, with below-normal growth in all 14 sampled regions both years. The delay previously reported in northern forests makes Tambora’s 1815 eruption a candidate explanation for the 1820 low."
claim_type: "confirmation"
kind: "weather-event"
topic: "atmosphere"
subjects:
- "Tree rings (Biological records)"
- "Tree rings (Land records)"
- "Paleoclimate reconstructions (Paleoclimate)"
- "Volcanic forcing"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the broad extent of the public archive and gives no individual tree or site locations."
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
- "NOAA study 25570"
- "eVolv2k version 4"
- "DOI 10.1594/PANGAEA.971968"
- "NOAA study 25891"
- "NOAA study 14174"
summary_rows:
- label: "Comparison period"
  value: "471 years from 1500 to 1970"
- label: "Starting sample"
  value: "Ring widths from 4,387 sites"
- label: "Lowest growth scores"
  value: "1820 and 1580, both below normal in all 14 regions studied"
- label: "Chance comparison"
  value: "Across 471 years, 1.7% of shuffled histories had a score as low as 1820 or lower. For 1580 the figure was 1.8%."
- label: "Eruption test"
  value: "Growth four to five years after 16 eruptions was lower than in 99.7% of random sets. Without three eruptions, 23% of sets gave equally low or lower growth."
- label: "Main weakness"
  value: "Coverage was uneven. More than half the sites were in North America. Both cold and drought can narrow rings."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tree-growth-lows-001/chart-data.csv", "x": "year", "y": ["growth"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Growth score"
    series:
      - label: "All regions combined"
        style: points
        points:
          [[1810, 0.16], [1811, 1.35], [1812, 0.06], [1813, -1.4], [1814, -0.73], [1815, -1.24], [1816, -0.97], [1817, -2.51],
           [1818, -3.41], [1819, -3.52], [1820, -4.6], [1821, -3.48], [1822, -2.97], [1823, -2.21], [1824, -2.62], [1825, -0.13],
           [1826, 1.06]]
  earth_map:
    footprints:
    - label: "Tree-ring archive"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "The 14 regions span five continents. More than half the sites were in North America. The tropics had few records, and the comparison excluded southern Africa."
reproduce:
  command: null
  files:
    - path: findings/code/tree-growth-lows-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Zhao et al. (2019), cleaned International Tree-Ring Data Bank measurements, NOAA study 25570. Sigl and Toohey (2024), eVolv2k version 4, DOI 10.1594/PANGAEA.971968. Dätwyler et al. (2019), Pacific climate reconstructions, NOAA study 25891. Thompson et al. (2013), Quelccaya ice core data, NOAA study 14174, DOI 10.25921/hwxv-a390. We used all four datasets on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Zhao et al. (2019), cleaned International Tree-Ring Data Bank measurements, NOAA study 25570. Sigl and Toohey (2024), eVolv2k version 4, DOI 10.1594/PANGAEA.971968. Dätwyler et al. (2019), Pacific climate reconstructions, NOAA study 25891. Thompson et al. (2013), Quelccaya ice core data, NOAA study 14174, DOI 10.25921/hwxv-a390. We used all four datasets on 2026-12-23."
  release: ""
  license: "Sigl and Toohey, eVolv2k version 4 (CC BY 4.0). NOAA studies by Zhao, Dätwyler and Thompson (licence not recorded in our notes for any of the three)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Krakauer and Randerson (2003), search summary and paper on ring widths after eruptions, DOI 10.1029/2003GB002076."
  - "Cook et al. (2018), abstract on drought in western North America in the late 1500s, DOI 10.1029/2018JD029323."
  - "BYU News report on the Weber River, which flowed at 13% of normal in 1580."
  - "Dätwyler et al. (2019), abstract on Pacific climate after eruptions (DOI 10.1002/joc.5983) and data from NOAA study 25891."
  - "Thompson and Mosley-Thompson (1992), paper on the 1819 to 1820 ice layer at Quelccaya."
  - "Thompson et al. (2013), Quelccaya ice core data for the comparison with 1579 to 1580."
  result: "Krakauer and Randerson found the narrowest rings about four to six years after large eruptions in forests north of 45°N. We knew this from a search summary before testing the earlier eruptions. Both analyses used the same archive. Of our 16 eruptions, 11 fell within their study period. Cook and colleagues documented a western North American drought that included 1580. Thompson and Mosley-Thompson had already reported the extreme ice reading for 1819 to 1820. We could not establish a shared cause across regions for either year. The search left open whether others had published this ranking."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In 1820 and 1580, average tree growth was below normal in all 14 regions studied. The 1820 low came five years after Tambora erupted, but we cannot say what caused either low.

## Introduction

A tree adds a ring of wood each year. Cold or drought can narrow it. How often did poor growth coincide across five continents?

## Methods

We started with ring widths from 4,387 sites in the International Tree-Ring Data Bank. We compared each ring with that tree’s average over the surrounding decades. We averaged nearby sites, then grouped those averages into equally weighted regions. Lower scores mean narrower rings.

Our main control shifted each continent’s record independently by a random number of years. This kept runs of poor growth together. We took the lowest score in each shuffled history.

## Results

From 1500 to 1970, 1820 ranked lowest and 1580 came a close second. Only 1.7% of shuffled histories contained a year as bad as 1820 or worse. For 1580 the share was 1.8%.

We expected 1601 and 1816 to rank among the ten worst years. By ring width, 1601 ranked ninth but 1816 ranked 111th of 471. By wood density, a measure sensitive to summer cold, 1816 ranked second lowest of 419.

For 11 large eruptions, growth averaged over the eruption year and the next two years was ordinary. This test could miss known eruptions, so we cannot label any year unexplained.

Four of the six worst years came four or five years after large eruptions. We then fixed that interval for a test of 16 earlier eruptions from 550 to 1494. Average growth in years four and five was lower than in 99.7% of random sets of dates from the same centuries. When we omitted the eruptions of 1230, 1257 and 1345, 23% of random sets gave equally low or lower growth.

## Discussion

Before this test, we knew of a similar finding in northern forests. Krakauer and Randerson used the same archive. About 30 checks were exploratory. Delays of three to eight years gave similar results.

North America supplied over half the sites. We had few tropical records and excluded southern Africa. Different regions could have faced different stresses.

A drought hit western North America in 1580. We also considered La Niña, a cooling of the tropical Pacific. Nearly half the records used to estimate Pacific conditions came from tree rings. Without them, 1579 looked ordinary. So did the 1579 to 1580 ice layer at Quelccaya in Peru. Harvest records from Europe, Asia and the Andes could show whether crops suffered there too.

AI read the sources and drafted this entry. No specialist has checked it.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/tree-rings/>.
