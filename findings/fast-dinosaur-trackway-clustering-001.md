---
id: "fast-dinosaur-trackway-clustering-001"
name: "Dececchi et al. (2024), Dataset S1"
batch_count: null
short_description: "One Australian quarry supplied 3% of the dinosaur trails in a study and 34% of those we rated fast"
claim: "One Australian quarry supplied 87 of 3,134 trackways and 64 of 189 rated fast by relative stride length. A follow-up test excluding that group still indicated a candidate pattern of clustering by site label (permutation test within footprint length groups, p about 0.006)."
claim_type: "new reading"
kind: "animal-signal"
topic: "biology"
subjects:
- "Macrofossils (Land records)"
- "Animal ecology and behavior"
- "Reptiles"
- "Birds"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "This comparison of published measurements shows only a worldwide footprint and gives no fossil site names, coordinates or directions."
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
identifiers: []
summary_rows:
- label: "Sample"
  value: "3,134 dinosaur trails grouped under 719 site labels"
- label: "Rated fast"
  value: "189 trails, about 6%. Resampling sites gave a 95% range of 3% to 11%."
- label: "Australian quarry"
  value: "87 of 3,134 trails (3%) and 64 of 189 rated fast (34%)"
- label: "Without the quarry"
  value: "About 4% rated fast. Of 75 other site groups with at least 10 trails, 49 had none rated fast."
- label: "Main weakness"
  value: "The test for distinguishing walks from runs scored 76% at best, below the 80% target. The stricter rule missed every run among the tallest birds."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/fast-dinosaur-trackway-clustering-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Trails from the Australian quarry (%)"
    unit: "%"
    mark: [2]
    rows:
      - "All 3,134 trails"
      - "189 trails rated fast"
    series:
      - label: "Share"
        values: [3, 34]
  earth_map:
    footprints:
    - label: "Worldwide dinosaur trackway compilation"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "The collection draws on published dinosaur tracks worldwide. The shaded area shows its broad scope. Individual fossil sites are omitted."
reproduce:
  command: null
  files:
    - path: findings/code/fast-dinosaur-trackway-clustering-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/fast-dinosaur-trackway-clustering-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Dececchi and colleagues (2024), Dataset S1, dinosaur trackways (DOI 10.1073/pnas.2413810121). Bishop and colleagues (2018), S3, bird strides and foot contact times (DOI 10.1371/journal.pone.0192172). Esperante and colleagues (2025), S1, Bolivian trackways (DOI 10.1371/journal.pone.0335973). We accessed all three through PubMed Central on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Dececchi and colleagues (2024), Dataset S1, dinosaur trackways (DOI 10.1073/pnas.2413810121). Bishop and colleagues (2018), S3, bird strides and foot contact times (DOI 10.1371/journal.pone.0192172). Esperante and colleagues (2025), S1, Bolivian trackways (DOI 10.1371/journal.pone.0335973). We accessed all three through PubMed Central on 2026-12-23."
  release: ""
  license: "Dececchi and colleagues, CC BY-NC-ND. Only aggregate results are shown. Bishop and colleagues, CC BY. Esperante and colleagues, CC BY."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "We searched Europe PMC for open papers on dinosaur trackways, footprints, stride lengths and pace measurements."
  - "We retrieved papers and supplements from PubMed Central Open Data for trackway measurements and comparisons with living birds."
  - "Esperante and colleagues (2025) discussed worldwide speed estimates in their study of Bolivian tracks."
  - "We read only the summary of the Australian quarry study by Romilio and colleagues (2013, DOI 10.1080/02724634.2012.694591)."
  result: "Esperante and colleagues described mostly slow to moderate speeds for two-legged dinosaurs worldwide. They cited examples of high speeds at a few sites. Romilio and colleagues proposed wading and swimming at the Australian quarry. The search focused on open papers with measurements. We found no record of a search specifically for earlier tests of clustering by site. We cannot say who tested it first."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

One Australian quarry supplied 3% of all dinosaur trails in the study and 34% of those we rated fast. Fast ratings clustered even without that group, but long strides alone cannot establish running.

## Introduction

A trail of footprints is a trackway. Esperante and colleagues reported mostly slow to moderate speeds for two-legged dinosaurs worldwide. They also described signs of high speeds at a few sites. We tested whether fast ratings clustered by site.

## Methods

We used Dececchi and colleagues’ worldwide compilation. We combined two spellings of the quarry name and grouped missing names together. We counted records only once if site, print length and stride all matched.

A stride runs from one print to the next made by the same foot. We estimated hip height as four times print length, or four and a half times for prints under 10 cm.

Could a stride longer than twice hip height identify a run? We checked against foot contact times in 12 bird species. We weighted walks and runs equally. Even after adjusting for size, our best score was 76%, below our 80% target.

Before testing the fossils, we added a stricter rule. A fast rating required a stride longer than 2.9 times hip height, with a higher threshold for small animals.

Our main control kept each trail at its site. We shuffled ratings among trails with similar print lengths. We compared how much the share rated fast varied by site before and after shuffling.

## Results

In simulations, the test detected clustering whenever we planted it. With equal chances at every site, it raised false alarms 3.5% of the time.

We counted 3,134 trails under 719 site labels. The quarry group contained 87 trails, including 64 of the 189 rated fast. Overall, about 6% qualified. Resampling whole sites gave a 95% range of 3% to 11%.

Without the quarry group, about 4% qualified. Across all remaining groups, almost no shuffles in the follow-up test matched the observed clustering (p about 0.006). Of 75 groups with at least 10 trails, 49 had none rated fast.

In Bolivia, 1.4% of 781 usable records qualified. One site cannot confirm clustering across sites.

## Discussion

We planned the test with and without the quarry. We tried narrower print length groups after seeing the results.

The stricter rule missed every run among the tallest birds. In some size groups, it rated up to 10% of walking strides fast.

Romilio and colleagues suggested wading and swimming at the quarry. We read only their summary. The authors may have field evidence we lack. We have not contacted them.

Mud and measuring methods could also explain the pattern. A key check is to compare new trails matched by mud type and measuring team.

AI read the source texts. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/dinosaur-speed/>.
