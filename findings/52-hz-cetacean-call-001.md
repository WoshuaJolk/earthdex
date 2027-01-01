---
id: "52-hz-cetacean-call-001"
name: "52-hertz whale call"
batch_count: null
short_description: "A search of northeast Pacific recordings from 2011 to 2026 found no clear match for the 52-hertz whale"
claim: "In about 1,120 recorder-days from the northeast Pacific (2011 to 2026), we found no convincing 52-hertz whale call at 46.3 to 53 Hz. The rising-note control gave similar counts, and a further drop in pitch could have put the call below this range around 2016."
claim_type: "null-result"
kind: "null-result"
topic: "biology"
subjects:
- "Cetaceans"
- "Acoustic frequency"
- "Ocean acoustics"
categories:
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the broad region of public monitoring stations and gives no location for a whale."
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
- "OO.AXBA1..HDH"
- "OO.HYSB1..HDH"
- "7D.J26A..HDH"
- "7D.J42A..HDH"
- "7D.G26B..HDH"
- "7D.G34B..HDH"
- "7D.J26C..HDH"
- "7D.J34C..HDH"
- "MBARI MARS 2 kHz"
- "NOAA PMEL 52 Hz sample (ak52_10x.wav)"
- "H2.H2O.00.HDH"
summary_rows:
- label: "Recordings searched"
  value: "About 1,120 recorder-days in autumn and winter, 2011 to 2026"
- label: "Recorder-days by dataset"
  value: "43 at the second Oregon site (HYSB1), 238 in Monterey Bay, 316 across six Cascadia recorders and 522 at Axial Seamount"
- label: "Call pattern"
  value: "Groups of at least four falling notes between 46.3 and 53 Hz"
- label: "Monterey Bay control"
  value: "2,984 groups of falling notes and 2,789 groups of rising notes in 238 days"
- label: "Imitation calls detected"
  value: "75% to 93% at 12 decibels above local noise on three test days"
- label: "Main weakness"
  value: "The call may have fallen below 46.3 Hz around 2016, into the range of blue whale song."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/52-hz-cetacean-call-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Groups of at least four notes"
    rows:
      - "Second Oregon site (43 days)"
      - "Monterey Bay (238 days)"
      - "Cascadia (316 days)"
      - "Axial Seamount (522 days)"
    series:
      - label: "Falling notes (like the whale)"
        values: [702, 2984, 61, 839]
      - label: "Rising notes (control)"
        values: [675, 2789, 62, 719]
  earth_map:
    footprints:
    - label: "Northeast Pacific from Monterey Bay to Cascadia"
      lat_min: 36
      lat_max: 46
      lon_min: -130
      lon_max: -122
    caption: "The box shows the region of the main search from 2011 to 2026. We do not know how far each microphone could hear the whale."
reproduce:
  command: null
  files:
    - path: findings/code/52-hz-cetacean-call-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/52-hz-cetacean-call-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Accessed 2026-12-23. EarthScope provided recordings from the Ocean Observatories Initiative and the Cascadia Initiative. We also checked four days from the H2O observatory off Hawaii between 1999 and 2003. The Monterey Bay Aquarium Research Institute (MBARI) provided MARS 2 kHz recordings from 2015 to 2026. The NOAA Pacific Marine Environmental Laboratory (PMEL) provided the 52 Hz reference sample."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Accessed 2026-12-23. EarthScope provided recordings from the Ocean Observatories Initiative and the Cascadia Initiative. We also checked four days from the H2O observatory off Hawaii between 1999 and 2003. The Monterey Bay Aquarium Research Institute (MBARI) provided MARS 2 kHz recordings from 2015 to 2026. The NOAA Pacific Marine Environmental Laboratory (PMEL) provided the 52 Hz reference sample."
  release: ""
  license: "EarthScope (Ocean Observatories Initiative, Cascadia Initiative and H2O), licence not recorded in our notes. MBARI MARS, licence not recorded in our notes. NOAA PMEL, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "William A. Watkins and colleagues (2004), Twelve years of tracking 52-Hz whale calls from a unique source in the North Pacific. We read the full paper."
  - "BBC Earth (2015), The world’s loneliest whale may not be alone after all. The article reports John A. Hildebrand’s account of the 2010 recordings."
  - "John A. Hildebrand and colleagues, Scripps annual acoustic reports for Southern California sites M and N, 2009 to 2010. We checked both tables for 50 Hz calls."
  - "John A. Hildebrand and colleagues, Passive Acoustic Monitoring for Marine Mammals in the SOCAL Naval Training Area 2010-2011. We checked how the Scripps follow-up described the 50 Hz pulse."
  result: "Watkins and colleagues tracked one distinctive caller for 12 years. In 2015 Hildebrand estimated that its pitch might be near 47 Hz. The Scripps tables listed a similar pitch of 50 Hz. The follow-up described a much shorter sound lasting about 0.6 seconds. It mentioned a possible link to fin whales and left the source open. Separately, BBC Earth reported that two distant sensors picked up similar calls at the same time in 2010. We found no paper or timed recordings to check whether there were two callers. The authors may have information we have not seen. We have not contacted them."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We found no clear match for the 52-hertz whale in northeast Pacific recordings we sampled from 2011 to 2026. The whale could still be calling at a pitch too low for our search.

## Introduction

William A. Watkins and colleagues used Navy underwater microphones to track one distinctive voice for 12 years. In 1993 the pitch was 51.75 hertz (Hz), measured in vibrations per second. By 2004 it was close to 50 Hz. Could we still recognize its repeated falling notes?

## Methods

We sampled autumn and winter recordings from Monterey Bay to Cascadia at intervals of three to eight days. Counting each microphone separately gave about 1,120 recorder-days. We looked for groups of at least four falling notes between 46.3 and 53 Hz, with pauses between notes.

Our main control looked for rising notes in the same recordings. The whale’s recorded calls did not rise, so rising groups helped us count false alarms. We inspected plots of pitch over time for 23 promising stretches.

## Results

We detected the call in NOAA’s 2.5-minute sample. A longer test failed. A recorder off Hawaii seemed insensitive near 50 Hz on the four days we checked. On three test days we found 75% to 93% of imitations added at 12 decibels above local noise.

The chart uses a stricter cutoff than we planned. Even then, every dataset exceeded our limit of one rising group per ten days. Counts were similar in both directions. Monterey Bay had 2,984 falling groups and 2,789 rising groups in 238 days.

In October 2022 we found hundreds of falling notes near 51 Hz in Monterey Bay. Averaging them revealed extra tones about 5.1 Hz apart. We checked 61 weekdays and at least 27 weekend days in 2022. Six weekdays had at least four close matches. No weekend day did. All six stretches fell between about 8 a.m. and 2:30 p.m. local time.

## Discussion

The spacing and timing suggest an unidentified machine. We chose the timing test after spotting the pattern. We narrowed the follow-up search when blue whale song gave false matches. Ships also fooled the search.

A short visit could fall between samples. We do not know how far the microphones could hear. If the call deepened at the same relative rate as blue whale song, it could have slipped below our range around 2016. After seeing most results, we searched lower at Axial Seamount, from roughly 43 to 46 Hz. We could not separate one voice from many blue whales.

Recording at 43 to 47 Hz on several microphones at once could help track one moving caller.

An AI read the sources and drafted this entry. No specialist checked the reading or the draft.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/lonely-whale/>.
