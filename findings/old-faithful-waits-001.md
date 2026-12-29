---
id: "old-faithful-waits-001"
name: "Old Faithful"
batch_count: null
short_description: "At Old Faithful in 2007 and 2008, a longer wait between eruptions tended to be followed by a shorter one"
claim: "In 8,376 usable waits at Old Faithful from April 2007 through October 2008, we found a candidate pattern of negative dependence between successive waits (estimated correlation −0.25 after removing slow drift). Azzalini and Bowman had already reported Old Faithful timing dependence in August 1985, and this result is consistent with that earlier report, while no link at lags 2 through 12 reached 0.08 in this record."
claim_type: "confirmation"
kind: "unexplained-signal"
topic: "geology"
subjects:
- "Geyser (Land surface)"
- "Geothermal dynamics"
categories:
- "sensor-records"
- "thermal"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "Old Faithful is a public landmark. The map gives no exact logger position because the source does not publish coordinates."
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
- "10.5061/dryad.s1rn8pkbv"
- "Zenodo 12523526"
- "OF (Old Faithful)"
- "MASS::geyser"
summary_rows:
- label: "Record"
  value: "April 2007 to October 2008, in six-minute steps"
- label: "Usable waits"
  value: "8,376"
- label: "Successive waits"
  value: "−0.25 overall, −0.30 and −0.19 in the two halves"
- label: "Two waits back"
  value: "0.00 after rounding, versus about −0.09 with timing errors alone"
- label: "Main weakness"
  value: "The record lacks eruption lengths, which could reveal patterns that waits alone miss."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/old-faithful-waits-001/chart-data.csv", "x": "back", "y": ["observed", "timing_error"]}
    mode: "scatter"
    x_label: "How many waits back"
    y_label: "Extra link to the next wait (unitless)"
    series:
      - label: "Old Faithful"
        style: points
        points:
          [[1, -0.25], [2, 0], [3, -0.03], [4, -0.02], [5, -0.03], [6, -0.01], [7, -0.02], [8, 0],
           [9, -0.04], [10, -0.04], [11, -0.03], [12, -0.01]]
      - label: "Timing errors alone (simulation)"
        style: points
        points:
          [[2, -0.09]]
  earth_map:
    caption: "The records are from Old Faithful in Yellowstone’s Upper Geyser Basin. The source gives no logger coordinates."
reproduce:
  command: null
  files:
    - path: findings/code/old-faithful-waits-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Thompson, Staniczenko and Fagan, Yellowstone Upper Basin Geyser Binary Eruption Data, April 2007 to October 2008, revised, Dryad DOI 10.5061/dryad.s1rn8pkbv, Zenodo copy 12523526, column OF. The exploratory comparison used Azzalini and Bowman’s August 1985 Old Faithful waits and eruption lengths, MASS::geyser via Rdatasets, accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Thompson, Staniczenko and Fagan, Yellowstone Upper Basin Geyser Binary Eruption Data, April 2007 to October 2008, revised, Dryad DOI 10.5061/dryad.s1rn8pkbv, Zenodo copy 12523526, column OF. The exploratory comparison used Azzalini and Bowman’s August 1985 Old Faithful waits and eruption lengths, MASS::geyser via Rdatasets, accessed 2026-12-23."
  release: ""
  license: "Yellowstone eruption data, CC0. The data notes list GPL for the MASS package. For the August 1985 observations separately, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Search extracts from Azzalini and Bowman (1990) on Old Faithful’s eruption timing."
  - "Abstract of Fagan and colleagues (2022) on interactions among Yellowstone geysers using the same thermometer record, DOI 10.1029/2021JB023749."
  - "GeyserTimes archive index, terms, automated access rules and logger catalogue, consulted for available observations."
  result: "Azzalini and Bowman came closest. They reported that the last wait alone was insufficient for Old Faithful in 1985. Fagan and colleagues studied how different geysers affect each other. The brief search found no comparison of how far back waits mattered across geysers. Only extracts of the earlier study and the abstract of the later one were available for this check. The GeyserTimes archive was not downloaded because of access rules. Priority remains open."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

At Yellowstone’s Old Faithful, a longer wait than usual between eruptions tended to be followed by a shorter one. Over 19 months, only the most recent wait gave a clear clue about the next one.

## Introduction

A wait runs from the start of one eruption to the start of the next. Several waits can look long simply because the geyser has slowed down. Once we allow for that, how far back does it help to look?

## Methods

Thermometers in water flowing away from Old Faithful tracked eruptions in six-minute steps from April 2007 through October 2008. We set aside unusually short or long waits and kept the breaks they left. We compared each remaining wait with nearby waits to account for changes in pace.

We tested each of the past 12 waits in turn. We measured its link to the next wait after accounting for all intervening waits. A negative value means longer waits tended to pair with shorter ones.

Our main control used simulated geysers with known patterns, including some with no link between waits. We varied the pace, rounded times, missed some eruptions and added others. The first two rounds failed because the test too often overstated how far back the pattern went. We raised the minimum strength to 0.06 and then 0.08 in either direction. The final rule passed on fresh simulations before we tested the real waits. In 78 of 80 simulations about as long as Old Faithful’s record, it correctly identified a pattern reaching back two waits.

## Results

Among 8,376 usable waits, the link between successive waits was −0.25. It was −0.30 in the first half and −0.19 in the second. The link persisted after accounting for time of day. Two waits back, the value rounded to 0.00. No link from 2 through 12 waits back reached 0.08 in either direction.

Recording an eruption late stretches one wait and shortens the next. In a simulation, timing errors alone also produced a link of about −0.09 two waits back.

## Discussion

That difference makes timing errors alone an unlikely explanation. We could still miss weaker links. The record also lacks eruption lengths.

We saw rough patterns before planning the test. After seeing the results, we tested whether the link followed a curve, tried forecasts and compared eruption lengths from August 1985. That month, the next eruption was long 61% of the time after two long eruptions and 31% after a short one then a long one. The geyser may have changed since then.

The clearest check would repeat the test on other years in the GeyserTimes archive, with and without eruption lengths.

AI read the source material and drafted this entry. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/geyser-clock/>.
