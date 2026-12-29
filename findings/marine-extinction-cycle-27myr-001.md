---
id: "marine-extinction-cycle-27myr-001"
name: "Proposed 27-million-year marine extinction cycle"
batch_count: null
short_description: "A test of a 27-million-year cycle in marine extinctions was inconclusive"
claim: "The planned test of a 27.16-million-year marine extinction cycle was inconclusive, with about 3% of shuffles matching or beating the fit across stages in each list. In an exploratory test on shared stages, 16% to 44% of paired shuffles matched or beat the Paleobiology Database fit after we fitted each cycle to the shuffled Sepkoski list."
claim_type: "null-result"
kind: "null-result"
topic: "biology"
subjects:
- "Mass extinctions"
- "Extinction rate"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the worldwide extent of the compilations and reveals no fossil locality."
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
identifiers: []
summary_rows:
- label: "Younger die-offs"
  value: "10 of 19 within 3 million years of a predicted peak"
- label: "Older Cambrian die-offs"
  value: "1 of 6 within the same window, with 1.3 expected by chance"
- label: "Fixed timing"
  value: "About 3% of shuffles in each list matched or beat the fit across stages. The result was inconclusive."
- label: "Exploratory test"
  value: "After refitting the timing, 16% to 44% of paired shuffles matched or beat the database fit across shared stages."
- label: "Test sensitivity"
  value: "The test found an added rhythm about 9 times in 10 when it explained 10% of the variation in extinction."
- label: "Main weakness"
  value: "Sepkoski’s list helped set the timing. Both lists record much the same extinction history."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/marine-extinction-cycle-27myr-001/chart-data.csv", "x": "age", "y": ["younger", "cambrian"], "line": ["limit"]}
    mode: "scatter"
    x_label: "Time of die-off (million years ago)"
    y_label: "Reported distance from nearest peak (million years)"
    series:
      - label: "Younger die-offs"
        style: points
        points:
          [[2.6, 6.91], [11.6, 2.13], [33.9, 2.76], [66, 2.18], [93.9, 2.92], [145, 0.3], [182, 9.54], [201.3, 1.68],
           [247.1, 6.84], [252.2, 1.74], [259.8, 5.86], [307, 1.26], [327.1, 8.37], [358.9, 3.68], [372.2, 9.62], [382.7, 7.04],
           [443.8, 0.26], [445.2, 1.14], [452.1, 8.08]]
      - label: "Cambrian die-offs"
        style: points
        points:
          [[486, 12.38], [493, 5.38], [497, 1.36], [510, 11.62], [513, 12.54], [521, 4.54]]
      - label: "Hit limit (3 million years)"
        style: line
        points:
          [[2.6, 3], [521, 3]]
  earth_map:
    footprints:
    - label: "Worldwide marine fossil record"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "The lists cover marine fossils worldwide. The map shows no individual fossil sites."
reproduce:
  command: null
  files:
    - path: findings/code/marine-extinction-cycle-27myr-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Paleobiology Database marine animal records and stage dates, accessed 2026-12-23. Sepkoski (2002), A compendium of fossil marine animal genera, with updated intervals from Palaeoverse, accessed 2026-12-23. International Commission on Stratigraphy chart (2008). Gradstein and colleagues, The Geologic Time Scale 2012, via Palaeoverse. The chart shows ages and distances as printed in Melott and Bambach (2014), Table 1, arXiv 1310.4712."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Paleobiology Database marine animal records and stage dates, accessed 2026-12-23. Sepkoski (2002), A compendium of fossil marine animal genera, with updated intervals from Palaeoverse, accessed 2026-12-23. International Commission on Stratigraphy chart (2008). Gradstein and colleagues, The Geologic Time Scale 2012, via Palaeoverse. The chart shows ages and distances as printed in Melott and Bambach (2014), Table 1, arXiv 1310.4712."
  release: ""
  license: "Paleobiology Database occurrences and stage dates are CC BY 4.0. Sepkoski genus data via Palaeoverse, licence not recorded in our notes. International Commission on Stratigraphy chart, licence not recorded in our notes. The Geologic Time Scale 2012, licence not recorded in our notes. Melott and Bambach Table 1, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Melott and Bambach (2014), Analysis of periodicity of extinction using the 2012 geological timescale, arXiv 1310.4712. Read the paper, including Table 1."
  - "Alroy (2008), Dynamics of origination and extinction in the marine fossil record, PMC2556405. Read the paper."
  - "Raup and Sepkoski (1984), Periodicity of extinctions in the geologic past. Abstract or summary only."
  - "Rohde and Muller (2005), Cycles in fossil diversity. Abstract or summary only."
  - "Feng and Bailer-Jones (2013), The Astrophysical Journal 768, 152, on the solar orbit and biodiversity. Abstract or summary only."
  - "Erlykin and colleagues (2017 and 2018). Abstracts or summaries only. The notes lack full citations."
  - "Rampino, Caldeira and Zhu (2020), study of a proposed 27.5-million-year rhythm in land vertebrate extinctions. Abstract or summary only."
  result: "Raup and Sepkoski reported a roughly 26-million-year rhythm in marine family losses. Melott and Bambach reported both the 10 hits in 19 younger intervals and the single hit in six Cambrian intervals. Alroy found no regular rhythm, the closest earlier result to our reading of the evidence. The search did not cover all recent journals. We cannot tell whether others have run the same paired shuffle test."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Our test could not settle whether marine extinctions follow a 27-million-year rhythm. Ten of 19 major die-offs fell near predicted peaks, but the same fossil history helped set those peaks.

## Introduction

Raup and Sepkoski reported a roughly 26-million-year rhythm in 1984. Alroy found no regular rhythm in 2008.

In 2014, Melott and Bambach proposed peaks in extinction risk every 27.16 million years, the latest 9.5 million years ago. They listed 19 intervals of heavy losses over the past 470 million years and classified 15 as mass extinctions.

## Methods

A die-off within 3 million years of a peak counted as a hit. We also tested the rhythm across unequal time intervals called stages.

We started with about 986,000 marine fossil records from the Paleobiology Database and Sepkoski’s list of genera, groups of related species. Uncertain dates ruled out about 29% of Sepkoski’s genera.

We tracked losses among genera alive when each stage began. We revised the scoring and stage groupings after seeing losses but before testing for a rhythm.

We assigned losses to stage ends and removed the long-term trend. Our main control shuffled the remaining changes among stage ends, keeping the uneven gaps and predicted peaks fixed.

## Results

The chart uses Melott and Bambach’s Table 1 and the 2012 time scale. Dots on or below the line count as hits.

Updating the dates left the published count at 10 hits in 19 younger intervals. The six Cambrian events played no part in setting the timing. Only one was a hit, against 1.3 expected by chance.

Across stages, about 3% of shuffles in each list matched or beat the observed fit on updated dates. Under the rule we set before testing, that result was inconclusive.

## Discussion

After seeing the results, we shuffled the lists together to preserve their similarities. For the stages they shared, we fitted a rhythm to the shuffled Sepkoski list and tested it on the other shuffled list. With peaks 26 to 28.5 million years apart, 16% of shuffles matched or beat the observed fit. Widening the range to 20 to 40 million years raised that to 44%.

Losses per million years showed a stronger rhythm. Stage lengths also showed a weak rhythm. Placing losses at stage midpoints weakened the fit.

Using longer intervals for Sepkoski’s list, we only partly reproduced Melott and Bambach’s result. They may have reasons for their choices that we cannot see. We have not contacted them.

AI read the source texts. No specialist checked that reading.

We lean toward chance, though a faint rhythm remains possible. The clearest test would keep the peaks fixed and use dates measured directly in independent rock sections.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/extinction-beat/>.
