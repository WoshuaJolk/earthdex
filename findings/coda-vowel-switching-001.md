---
id: "coda-vowel-switching-001"
name: "Sperm whale coda vowels"
batch_count: null
short_description: "A partner’s clicks gave no reliable clue to “vowel” switches in sperm whales off Dominica"
claim: "In 976 pairs of consecutive codas from tagged sperm whales off Dominica, we found no reliable link between an intervening partner coda and a vowel switch. After accounting for whale, recording and gap length, the difference in switch rates rounded to 0.0 percentage points (95% interval from −3.4 to +3.7)."
claim_type: "null-result"
kind: "null-result"
topic: "biology"
subjects:
- "Toothed whales"
- "Ocean acoustics"
categories:
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the broad region already described in the published studies and gives no tag positions or whale tracks."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: "earth-map"
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "10.5281/zenodo.10817697"
- "10.17605/OSF.IO/A32KE"
summary_rows:
- label: "Full exchange dataset"
  value: "22 tag records from about a dozen sperm whales in one clan off Dominica"
- label: "Vowel switches"
  value: "58 in 976 pairs of consecutive codas, each pair from one tagged whale"
- label: "Raw switch rates"
  value: "5.6% when a partner’s coda met the timing rule and 6.4% otherwise"
- label: "Adjusted difference"
  value: "0.0 percentage points after rounding (95% interval from −3.4 to +3.7)"
- label: "Main weakness"
  value: "We did not measure how small a response this test could detect."
- label: "Untested question"
  value: "Only the tagged whale had vowel labels in the combined data. We could not test whether partners matched vowels."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  earth_map:
    footprints:
    - label: "Dominica and surrounding waters"
      lat_min: 15
      lat_max: 16
      lon_min: -62
      lon_max: -61
    caption: "The recordings came from waters off Dominica in the eastern Caribbean. The box gives regional context only."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "The Dominica Sperm Whale Project collected the recordings. Pratyusha Sharma’s exchange data give coda times and caller identities (Zenodo, DOI 10.5281/zenodo.10817697). Gašper Beguš and colleagues supplied the vowel labels (Open Science Framework, DOI 10.17605/OSF.IO/A32KE). We accessed both datasets on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "The Dominica Sperm Whale Project collected the recordings. Pratyusha Sharma’s exchange data give coda times and caller identities (Zenodo, DOI 10.5281/zenodo.10817697). Gašper Beguš and colleagues supplied the vowel labels (Open Science Framework, DOI 10.17605/OSF.IO/A32KE). We accessed both datasets on 2026-12-23."
  release: ""
  license: "Sharma’s exchange data are listed as CC BY 4.0. For the vowel labels from Beguš and colleagues, licence not recorded in our notes. We show only aggregate results."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Beguš and colleagues (2025), Vowel- and Diphthong-Like Spectral Patterns in Sperm Whale Codas, DOI 10.1162/OPMI.a.252. The full text and vowel data were examined."
  - "Sharma and colleagues (2024), Contextual and combinatorial structure in sperm whale vocalisations, DOI 10.1038/s41467-024-47221-8. The exchange data and code were examined."
  - "Schulz and colleagues (2008), study of timing and coda matching, DOI 10.1016/j.anbehav.2008.07.032. Only the abstract was read through search results."
  - "WhaleLM, a bioRxiv preprint on sequences of sperm whale codas, DOI 10.1101/2024.10.31.621071. Only the abstract was read."
  result: "Beguš and colleagues came closest. They described both matching and differing vowels in overlapping codas. They left open whether those exchanges followed a pattern. Sharma and colleagues reported duration matching. Schulz and colleagues reported matching of coda types. WhaleLM reported links to as many as eight previous codas. We could not tell from the abstract whether it separated a whale’s own codas from its partner’s. We read only abstracts for WhaleLM and the Schulz study. This limited search found no earlier use of duration to link these two tables."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In recordings off Dominica, a sperm whale usually kept the same “vowel” from one burst of clicks to the next. A partner’s clicks in the gap gave no reliable clue that the whale would switch vowels.

## Introduction

A *coda* is a short pattern of clicks. Two codas can have the same rhythm and sound different. Gašper Beguš and colleagues plotted which frequencies stood out. Some codas had one strong peak, others two. They called these patterns *a* and *i* by analogy with human vowels.

The team saw both matching and differing vowels in exchanges. Only the tagged whale had vowel labels in our combined data. We could track switches but could not test whether partners matched vowels.

## Methods

The vowel table lacked start times. Pratyusha Sharma’s team recorded who clicked when. For 1,328 of 1,375 codas in the vowel table, durations matched across tables to within a millionth of a second. We used duration matches to place labels in time and dropped duplicate links.

We paired consecutive codas from each tagged whale if both had labels and started less than 30 seconds apart. A partner’s coda counted if it began between those starts and less than 10 seconds before the second.

Longer gaps give a partner more time to click. Our main control compared similar gaps for the same whale in the same recording. We shuffled switches within those groups to see what chance could produce. We also checked for the match in pace that Sharma’s team had reported.

## Results

We counted 58 switches in 976 pairs. The switch rate was 5.6% when a partner’s coda counted and 6.4% otherwise. The adjusted difference rounded to 0.0 percentage points (95% interval from −3.4 to +3.7). Shuffling often gave differences at least as large.

For codas of the same rhythm, we found the expected match in pace. Durations differed by about 13% from the partner’s latest coda and 19% from that partner’s earlier or later codas.

## Discussion

We did not check whether both whales simply sped up together without copying each other. A separate test found less similarity than expected in click spacing when whales took turns. That result vanished without a correction for gradual changes. Shifting the partner’s sequence out of step gave results at least as extreme in 2 of 93 trials.

We counted 21 switches in 680 gaps under 5 seconds and 27 in 112 gaps from 8 to under 30 seconds. We chose these ranges after seeing the results and left out the middle gaps.

All recordings came from one clan. We did not measure how small a response this test could detect. A fresh test should use recordings with times and vowel labels for both whales.

AI read the sources and drafted this entry. No specialist checked the reading or analysis. We have not contacted the authors.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/whale-codas/>.
