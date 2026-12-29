---
id: "nile-water-level-cycles-001"
name: "Roda Nilometer Data"
batch_count: null
short_description: "Tests found no clear cycle in 849 years of Nile highs and lows at Cairo"
claim: "We found no significant steady cycle in annual Nile lows or flood peaks at Cairo (622–1470) after accounting for persistence and multiple testing. The strongest of 20 tests targeted a 256-year cycle in low water (p = 0.011, Holm-adjusted p ≈ 0.22)."
claim_type: "null-result"
kind: "null-result"
topic: "hydrology"
subjects:
- "Stage height"
- "Flood levels"
- "Hydrologic regime"
categories:
- "sensor-records"
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the broad Cairo region identified in Toussoun’s published account of the Nile."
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
- "ITIA 1351 (Roda Nilometer Data)"
- "MIE_9 (Toussoun, 1925)"
- "MIE_4-2 (Toussoun, 1923)"
- "NOAA Paleoclimatology 2011-064"
summary_rows:
- label: "Record"
  value: "Annual lows and flood peaks at Cairo, 622–1470"
- label: "Proposed cycles"
  value: "10 periods from 2.2 to 256 years, each tested in both records"
- label: "Tests below the 5% cutoff"
  value: "10 assuming independent years, 3 allowing for runs of similar years, 0 after also adjusting for 20 tests"
- label: "Search from 2 to 300 years"
  value: "The strongest pattern in flood peaks was near 5 years (p ≈ 0.06). The strongest in low water gave p ≈ 0.81."
- label: "Main weakness"
  value: "Weak cycles or ones that come and go could escape detection."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/nile-water-level-cycles-001/chart-data.csv", "x": "years", "y": ["low", "high"], "line": ["cutoff"]}
    mode: "scatter"
    x_label: "Proposed cycle length (years)"
    y_label: "P-value before adjustment for 20 tests"
    series:
      - label: "Annual lows"
        style: points
        points:
          [[2.2, 0.0815], [4.2, 0.094], [7, 0.1388], [12, 0.2155], [19, 0.0695], [64, 0.4788], [76, 0.261], [88, 0.2592],
           [200, 0.1155], [256, 0.011]]
      - label: "Flood peaks"
        style: points
        points:
          [[2.2, 0.7572], [4.2, 0.625], [7, 0.036], [12, 0.8635], [19, 0.8448], [64, 0.7368], [76, 0.4103], [88, 0.5647],
           [200, 0.208], [256, 0.022]]
      - label: "5% cutoff for one test"
        style: line
        points:
          [[2.2, 0.05], [256, 0.05]]
  earth_map:
    footprints:
    - label: "Nile valley around Cairo, Egypt"
      lat_min: 29
      lat_max: 31
      lon_min: 30
      lon_max: 32
    caption: "The box marks the general area around Cairo. The earliest water levels in the record predate the Roda gauge."
reproduce:
  command: null
  files:
    - path: findings/code/nile-water-level-cycles-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Omar Toussoun compiled the Nile tables (1925). Demetris Koutsoyiannis digitised them as Roda Nilometer Data (ITIA 1351, 622–1921). We used 622–1470. The requested citation is Koutsoyiannis (2013), Hydrology and Change, DOI 10.1080/02626667.2013.804626. We also used machine-read text from Toussoun (1923 and 1925) and the tree-ring index from J. Li and colleagues (2011), Interdecadal modulation of El Niño amplitude during the past millennium, DOI 10.1038/nclimate1086. We accessed these data on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Omar Toussoun compiled the Nile tables (1925). Demetris Koutsoyiannis digitised them as Roda Nilometer Data (ITIA 1351, 622–1921). We used 622–1470. The requested citation is Koutsoyiannis (2013), Hydrology and Change, DOI 10.1080/02626667.2013.804626. We also used machine-read text from Toussoun (1923 and 1925) and the tree-ring index from J. Li and colleagues (2011), Interdecadal modulation of El Niño amplitude during the past millennium, DOI 10.1038/nclimate1086. We accessed these data on 2026-12-23."
  release: ""
  license: "Roda Nilometer Data (citation requested), licence not recorded in our notes. Toussoun (1923 and 1925), licence not recorded in our notes. Li and colleagues (2011, public data with citation requested), licence not recorded in our notes. The chart shows only derived results and the cutoff."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Kondrashov and colleagues (2005), Oscillatory modes of extended Nile River records. We saw only a search summary of the abstract."
  - "Ruzmaikin and colleagues (2006), Does the Nile reflect solar variability? The authors compared proposed cycles under different assumptions about river levels."
  - "Koutsoyiannis (2013), Hydrology and Change. The data page provides the digitised water levels."
  - "Understanding Climate: Gifts from the Nile (2024), a study of persistence and possible cycles in Nile levels."
  - "Toussoun (1923 and 1925), historical flood lists, accounts and tables of water levels."
  - "Chaney (2013), supplement to Revolt on the Nile, on matching floods to lunar years."
  - "Li and colleagues (2011), a tree-ring reconstruction of El Niño used to check flood dates."
  result: "The closest result was in the 2024 study by Koutsoyiannis and Iliopoulou. The five-year peak in flood heights just exceeded their 99% prediction limit. They saw no matching peak in low water or modern flow. Ruzmaikin and colleagues reported patterns near 88 and 200 years. The evidence weakened when they allowed for runs of similar years. Kondrashov and colleagues reported a seven-year pattern. We could not check their full paper. Chaney described a calendar convention that might explain differences in flood dates. We could not consult William Popper’s discussion in The Cairo Nilometer (1951, pp. 123–149)."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

High Nile floods often came in runs. In 849 years of records at Cairo, we found no clear sign that the river’s highs or lows followed a steady cycle.

## Introduction

At Roda, observers read water levels from a marked marble column. We used the nearly complete record from 622 to 1470. Its earliest readings predate that gauge.

Runs of high or low water can look like waves. Earlier studies reported several possible cycles.

## Methods

We tested ten proposed cycle lengths in both the annual lows and the flood peaks. We set a 5% cutoff in advance and planned to adjust for all 20 tests. Separately, we searched for the strongest wave anywhere from 2 to 300 years.

Our main control was a set of simulated rivers with no built-in cycle. Like the Nile, they could stay high or low for years. The chart shows how often they produced a wave at least as strong as the Nile’s. This fraction is the unadjusted p-value.

## Results

Before adjustment, 10 tests passed if we treated years as independent. Three passed if we allowed for runs. Both approaches flagged the 256-year pattern in lows and peaks. The seven-year test for peaks passed only when we allowed for runs.

The strongest result came from testing 256 years in low water. The nearest wave we could fit lasted 283 years, just three repeats. Its p-value rose from 0.011 to about 0.22 after adjustment. None of the 20 tests then passed.

The wider search gave p ≈ 0.81 for lows and p ≈ 0.06 for flood peaks. The strongest flood pattern was near five years. Koutsoyiannis and Iliopoulou reported the same peak in 2024.

## Discussion

In the wider search, ignoring runs gave false alarms in 99.5% to 100% of simulated rivers without cycles. Allowing for runs cut that rate to 2.5% to 4%. We added a steady seven-year wave. From middle to peak it measured a quarter of the usual year-to-year spread. The search flagged a cycle 83% to 97% of the time. Weak or intermittent cycles could escape detection.

Uncertain dates could blur short cycles. The tree-ring check missed our 1% cutoff for confirming dates (p ≈ 0.04). We had read some flood accounts before counting date matches. AI read machine-transcribed lists. No specialist checked those readings. We designed one test of the measuring scale after seeing the counts. A separate test could not reliably date a simulated scale change.

We did not repeat earlier teams’ methods. They may have reasons for their choices that we cannot see. We have not contacted the authors. The strongest check would fix the five-year period in advance and test an independent, securely dated flood record.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/nile-floods/>.
