---
id: "white-throated-sparrow-flutter-001"
name: "White-throated sparrow modulated triplet"
batch_count: null
short_description: "A flutter was more common in later eastern recordings of white-throated sparrows singing in threes"
claim: "Eastern iNaturalist recordings of white-throated sparrows (Zonotrichia albicollis) show a candidate rise in the share of three-note songs with a flutter, from 8 of 27 through 2021 to 53 of 64 in 2024–26 (one-sided Fisher’s exact test, p ≈ 0.000002). One reader scored the sample, mostly from April, so the trend in breeding populations remains uncertain."
claim_type: "new reading"
kind: "animal-signal"
topic: "biology"
subjects:
- "Perching birds"
- "Animal ecology and behavior"
categories:
- "field-observation"
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only a broad region and gives no individual recording locations, nest sites or personal details."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "50c9509d-22c7-4a22-a47d-8c48425ef4a7"
summary_rows:
- label: "Eastern sample"
  value: "Two attempts to detect the flutter automatically failed. One reader could score 120 of 313 possible three-note songs."
- label: "Songs with a flutter"
  value: "8 of 27 through 2021, 21 of 29 in 2022–23 and 53 of 64 in 2024–26."
- label: "Microphone check"
  value: "The median dip in the first note grew from 8 to 15 decibels. In the last note it stayed near 6 decibels."
- label: "Other archive"
  value: "In 2022–23, Khoo and colleagues found a flutter in 12 of 72 Macaulay Library songs. We found it in 21 of 29 iNaturalist recordings."
- label: "Main weakness"
  value: "Most recordings came from April. Different groups of migrating birds may have passed through in different years."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/white-throated-sparrow-flutter-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Three-note songs with a flutter on iNaturalist (%)"
    unit: "%"
    rows:
      - "Through 2021 (8 of 27 songs)"
      - "2022–23 (21 of 29)"
      - "2024–26 (53 of 64)"
    series:
      - label: "Share"
        values: [29.6, 72.4, 82.8]
  earth_map:
    footprints:
    - label: "Eastern Canada and the eastern United States"
      lat_min: 35.16
      lat_max: 48.95
      lon_min: -79.91
      lon_max: -61.16
    caption: "The rectangle covers all 120 eastern recordings clear enough to score. Birds recorded on migration may breed elsewhere."
reproduce:
  command: null
  files:
    - path: findings/code/white-throated-sparrow-flutter-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/white-throated-sparrow-flutter-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "White-throated sparrow recordings from iNaturalist contributors. We used the GBIF listing for dataset 50c9509d-22c7-4a22-a47d-8c48425ef4a7 on 2026-12-23. Khoo and colleagues (2025) reported the Macaulay Library counts for May through July in 2022 and 2023 (DOI 10.5751/JFO-00661-960209)."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "White-throated sparrow recordings from iNaturalist contributors. We used the GBIF listing for dataset 50c9509d-22c7-4a22-a47d-8c48425ef4a7 on 2026-12-23. Khoo and colleagues (2025) reported the Macaulay Library counts for May through July in 2022 and 2023 (DOI 10.5751/JFO-00661-960209)."
  release: ""
  license: "The 120 scored iNaturalist recordings carry CC BY-NC, CC BY or CC0. The paper by Khoo and colleagues is under CC BY 4.0. For the GBIF listing and Macaulay Library audio, licence not recorded in our notes. No audio is reproduced."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Ken Otter and colleagues (2020), Current Biology, DOI 10.1016/j.cub.2020.05.084. We read only the abstract on the spread of song dialects."
  - "Sara Chartier (2021), University of Northern British Columbia thesis on changes in white-throated sparrow song, including the western flutter."
  - "Joel Khoo and colleagues (2025), Journal of Field Ornithology 96(2), article 9, DOI 10.5751/JFO-00661-960209. The study compared migration routes and song variants using Macaulay Library recordings."
  result: "Otter and colleagues traced the eastward spread of two-note endings. Chartier documented a flutter in western two-note songs. Khoo and colleagues described the flutter in eastern three-note songs and left its spread open. The full Otter paper was unavailable. We could not check audio from xeno-canto or the Borror Laboratory of Bioacoustics."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Some white-throated sparrows end their songs in groups of three whistles, with a brief flutter in the first. We found the flutter more often in later eastern recordings, but most came from April, when many birds are migrating.

## Introduction

Listen for a long whistle, a short one and another long one. The flutter is a brief dip in the first whistle’s volume. In 2025, Joel Khoo and colleagues described this pattern in eastern birds. They called it a modulated triplet. Was it catching on?

## Methods

We used iNaturalist recordings from eastern Canada and the eastern United States. We accepted any month. We kept at most one recording per contributor in each small area each year.

A program flagged 313 possible three-note songs. It got the rhythm right in 38 of 42 test songs. In a separate western check, it found two-note endings in only 24 of 29 songs, below our 90% target. Both attempts to detect the flutter automatically failed our accuracy test.

We plotted how loud each song was over time. One AI reader judged the curves without seeing place or year. Only 120 were clear enough to score.

Our main control was the last long note, recorded moments later by the same microphone. We measured the dip in each long note in decibels.

## Results

We found a flutter in 8 of 27 recordings through 2021, 21 of 29 in 2022–23 and 53 of 64 in 2024–26. The chart uses each period’s final year. The median dip in the first note grew from 8 to 15 decibels. In the last note it stayed near 6 decibels.

## Discussion

If better microphones explained the rise, we would expect deeper dips in both notes. The mix of migrating birds could have changed. A reader could also mistake background noise for a flutter.

In 2022–23, Khoo and colleagues found 12 of 72 songs with a flutter. We found 21 of 29. They used May through July recordings from the Macaulay Library. In several cases they checked that the sound wave fell to half its height. They may have had reasons for their choices that we cannot see. We have not contacted the authors.

We added the modulated triplet category during blind scoring. We saw a hint of a rise and predicted it before scoring the eastern sample. Some recordings had appeared in earlier tests. We added the microphone check after seeing the rise.

An independent reader could compare breeding-season Macaulay Library songs from 2022–23 and 2024–26. They could apply the same half-height test to both periods. AI read the texts and plots. No specialist checked those readings.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/bird-accents/>.
