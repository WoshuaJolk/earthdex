---
id: southern-ocean-37s-acoustic-signal-2017-2026
name: Recurring 37-second downsweep signal across the Southern Indian Ocean
batch_count: null
short_description: "A 66-to-35 Hz sound repeats every 37 s near Antarctica and Western Australia, 3,794 km apart (source unproven)"
claim: >-
  Two public deep-ocean hydrophone networks 3,794 km apart — at the southern Kerguelen Plateau
  (62.36° S, 81.71° E) and off Cape Leeuwin, Western Australia (34.89° S, 114.15° E) — record an
  unidentified downsweep falling from about 66 Hz into the 30s Hz roughly every 37 seconds across
  64 detected dates between 2016 and 2026. Averaging 1,158 Kerguelen sweeps from 2017 and 1,438 from
  2021 reveals a faint 25–26 Hz tone about 9 seconds before the sweep (25.67 Hz vs. 25.75 Hz Antarctic
  blue whale song in 2017; 25.09 Hz vs. 25.14 Hz in 2021), pointing to an Antarctic blue whale as a
  leading suspect. The caller is not proven, nobody has seen the animal making the sound, and we have
  not found this 37-second pattern described in published literature.
claim_type: new discovery
kind: ocean-acoustic-signal
categories:
  - sensor-records
status: multi-source
vouched_by: null

location: public
region: "Southern Indian Ocean — southern Kerguelen Plateau (nominal mooring) and Cape Leeuwin, Western Australia"
location_reason: >-
  Coordinates mark published deep-ocean hydrophone moorings (Australian Antarctic Data Centre / IWC-SORP
  AAS 4102 and Geoscience Australia / IMS Cape Leeuwin H01W1–3), not a fixed nest, rookery, or lootable site.
  The signal comes from historic 2016–2026 open-ocean acoustic recordings of a mobile pelagic source, and
  mooring positions are required for independent verification.

discoverer: "Ryan Orbuch (@orbuch)"
contact: "https://x.com/orbuch"
discovered_date: "2026-12-22"

viewer: figure

images:
  cutout: "findings/assets/southern-ocean-37s-acoustic-signal-2017-2026/cutout.webp"
  cutout_label: "Southern Kerguelen Plateau (April 15, 2021) spectrogram showing 66-to-35 Hz downsweeps repeating every ~37 s (36.3 s and 37.6 s), and the 3,794 km span to Cape Leeuwin"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: "findings/assets/southern-ocean-37s-acoustic-signal-2017-2026/evidence.webp"
  figure_caption: "A: Annual detected dates with uninterrupted 37-second runs at Southern Kerguelen Plateau (18 dates; 14 in April) and Cape Leeuwin (46 dates; 30 in May–June; 0 in 48,184 Sep–Feb hours). B: Date-by-date excess power 9 s before the sweep at Kerguelen in 2017 (13/13 positive, +3.18 dB) and 2021 (8/10 positive, +2.78 dB), with matching Antarctic blue whale song pitches."

coords:
  lat_deg: -62.3601
  lon_deg: 81.7053
  uncertainty_m: 20000

observed_dates:
  - "2017-03-24"
  - "2017-03-25"
  - "2017-03-28"
  - "2017-03-29"
  - "2017-03-31"
  - "2017-04-05"
  - "2017-04-08"
  - "2017-04-09"
  - "2017-04-10"
  - "2017-04-11"
  - "2017-04-12"
  - "2017-04-13"
  - "2017-04-14"
  - "2018-03-19"
  - "2018-07-29"
  - "2021-04-09"
  - "2021-04-12"
  - "2021-04-13"
  - "2021-04-14"
  - "2021-04-15"
  - "2021-04-17"
  - "2021-04-18"
  - "2021-04-19"
  - "2021-04-20"
  - "2021-04-23"

identifiers:
  - "AADC AAS 4102 Kerguelen v2 (doi:10.4225/15/59c301278a8c5)"
  - "AADC AAS 4102 Kerguelen v7 (doi:10.26179/vte3-jj26)"
  - "Geoscience Australia / IMS Cape Leeuwin AU/IM H01W1-3"

summary_rows:
  - label: "Dominant interval"
    value: "37 s"
    dim: "peak in 20–60 s search at both sites"
  - label: "Site separation"
    value: "3,794 km"
    dim: "Kerguelen Plateau to Cape Leeuwin"
  - label: "Detected dates"
    value: "64"
    dim: "46 Cape (30 May–Jun), 18 Kerguelen (14 Apr)"
  - label: "Pre-sweep tone (-9 s)"
    value: "25.67 / 25.09 Hz"
    dim: "2017 / 2021 vs. blue whale 25.75 / 25.14 Hz"

viewer_data: {}

reproduce:
  command: "python3 findings/code/southern-ocean-37s-acoustic-signal-2017-2026/reproduce.py"
  files:
    - path: findings/code/southern-ocean-37s-acoustic-signal-2017-2026/reproduce.py
      label: Reproduces site separation, annual counts and Kerguelen pre-sweep statistics
    - path: findings/code/southern-ocean-37s-acoustic-signal-2017-2026/kerguelen_daily_evidence.csv
      label: Date-by-date Kerguelen sweep counts and -9 s excess power (2017 and 2021)
    - path: findings/code/southern-ocean-37s-acoustic-signal-2017-2026/site_detections_by_year.csv
      label: Annual detected dates with uninterrupted runs at both hydrophone sites (2014–2026)
    - path: findings/code/southern-ocean-37s-acoustic-signal-2017-2026/expected_output.txt
      label: Verified output of reproduce.py
  repo: null
  data_inputs: >-
    Australian Antarctic Data Centre / IWC-SORP AAS 4102 Kerguelen recordings (CC BY 4.0:
    doi:10.4225/15/59c301278a8c5, doi:10.26179/vte3-jj26, doi:10.26179/qnn4-z957);
    Cape Leeuwin hydrophone triad AU/IM H01W1–3 (derived counts only; no Cape audio redistributed).

credit:
  observed_by: "B. S. Miller, M. Milnes & S. Whiteside (Australian Antarctic Data Centre / IWC-SORP AAS 4102) and Geoscience Australia / IMS Cape Leeuwin (AU/IM H01W1–3)"
  measured_by: "Ryan Orbuch (@orbuch)"
  found_by: "Ryan Orbuch (@orbuch, https://x.com/orbuch)"

data:
  source: "AADC / IWC-SORP AAS 4102 Southern Kerguelen Plateau hydrophone recordings (2014–2024) and Cape Leeuwin triad AU/IM H01W1–3 (2015–2026)"
  release: "AADC v2 (2020), v7 (2022), v8 (2024); Cape Leeuwin daily archives 2015-01-01 to 2026-10-31"
  license: "AADC / IWC-SORP Kerguelen recordings and spectrograms: CC BY 4.0. Cape Leeuwin: derived date/interval counts only (no raw audio redistributed)."
  usage_rules: >-
    Data provided by the International Whaling Commission's Southern Ocean Research Partnership were all
    based upon non-lethal samples collected under a protocol approved by the Australian Antarctic Program
    Animal Ethics Committee (AAPAEC). These data were provided by the Partnership for the purpose of
    collaborative investigation.

known_check:
  date: "2026-12-26"
  sources:
    - "OpenAlex and Crossref literature searches for Southern Ocean 37-second downsweeps, D-call sequences, and Indian Ocean baleen songs"
    - "Shabangu et al. (2024, Scientific Reports, doi:10.1038/s41598-024-72696-2)"
    - "Jolliffe et al. (2026, Frontiers in Marine Science, doi:10.3389/fmars.2026.1821993)"
    - "Nguyen Hong Duc et al. (2025, Frontiers in Remote Sensing, doi:10.3389/frsen.2025.1539618)"
    - "Rankin et al. (2005) and Ward et al. (2017, JASA Express Letters, 142:EL231)"
    - "Aulich et al. (2022, Frontiers in Marine Science) and Bestley et al. (2019, Scientific Reports)"
  result: >-
    We have not found this 37-second repeating 25–26 Hz tone plus 66-to-35 Hz downsweep pattern described
    in published literature. Nguyen Hong Duc et al. (2025) note patterned downsweep sequences without
    reporting a 37-second interval, and Ward et al. (2017) describe a 22–28 Hz unidentified Australian
    'spot call' that repeats every 120–200 s rather than 37 s. Ward's 2020 thesis could not be accessed.

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
An unidentified underwater sound — a note falling from about 66 Hz into the 30s Hz roughly every 37 seconds — appears on deep-ocean hydrophones near Antarctica and off Western Australia, 3,794 km apart. Averaging more than 1,000 sweeps from Kerguelen reveals a faint 25–26 Hz tone about nine seconds before each sweep that closely matches Antarctic blue whale song in two separate years, making an Antarctic blue whale the leading suspect, though the source remains unproven.

## Introduction
Low-frequency downsweeps are produced by several baleen whales across the Southern Ocean, but regular, multi-minute sequences locked to a 37-second cadence across widely separated basins have not been documented in standard regional catalogues. Determining whether the same acoustic rhythm recurs across years and carries an accompanying tonal signature helps narrow down what produces it without overclaiming a migration or a new population.

## Methods
We screened 76,601 hours (80,172 WAV files, 2014–2024) from the Australian Antarctic Data Centre / IWC-SORP Southern Kerguelen Plateau recordings (`62.3601° S, 81.7053° E` nominal) and 92,086 overlapping usable hours (2015–2026) across the three Cape Leeuwin hydrophones (`34.8929° S, 114.1539° E`, `AU/IM H01W1–3`) using a gap-aware downsweep and cadence detector. Before requiring a fixed rhythm, we checked 1-second inter-candidate gap histograms across 20–60 s at each site. To test for a hidden pre-sweep component at Kerguelen, we aligned 1,158 sweeps from 13 dates in March–April 2017 and 1,438 sweeps from 10 dates in April 2021 (excluding February 2017 development dates), measured excess power 9 s before sweep onset relative to flanking windows (-18 s and +9 s) with 19,999 random cycle rotations per date, and ran a free 22–29 Hz peak search comparing the pre-sweep tone against ordinary Antarctic blue whale song in the same clips alongside a random-moment pitch control.

## Results
- **Shared 37-second interval across two basins:** In unconditioned 20–60 s inter-note gap histograms, 37 s is the single most common 1-second bin at Southern Kerguelen Plateau and independently on all three Cape Leeuwin channels, remaining peak after dropping the three busiest dates in each region.
- **Seasonal detections (64 dates total):** Cape Leeuwin logged 46 dates with uninterrupted runs (30 in May–June, 43 in 2022–2026, and 0 dates across 48,184 shared hours from September through February). Southern Kerguelen Plateau logged 18 dates (14 in April), including a continuous April 15, 2021 passage with 31 falling notes in 18 min 4 s (gaps 34.7–38.8 s). Only 2018 had detections at both sites (Cape March 19, Kerguelen July 29); on 2,430 dates with ≥12 hours of audio in both areas, detections fell in different years.
- **Pre-sweep 25–26 Hz tone at Kerguelen (exploratory):** Averaging aligned sweeps exposes a faint downward-sliding tone roughly 9 s before the sweep: **+3.18 dB** across **13 of 13 dates** in 2017 (`p = 0.00005`) and **+2.78 dB** across **8 of 10 dates** in 2021 (`p = 0.00005`).
- **Pitch match to Antarctic blue whale song (good to ~0.1 Hz):** In the free 22–29 Hz search, the pre-sweep tone sits at **25.67 Hz** (resampled 25.61–25.69 Hz) against ordinary Antarctic blue whale song at **25.75 Hz** (25.71–25.78 Hz) in 2017, and both drop by ~0.6 Hz to **25.09 Hz** (25.08–25.13 Hz) vs. **25.14 Hz** (25.13–25.18 Hz) in 2021. In random-moment controls, a random time falls within 0.1 Hz of background song 48% of the time in 2017 (due to loud continuous song) but only 8% of the time in 2021.

| Site / Measure | Period | Sample | Key Result |
| --- | --- | --- | --- |
| Cape Leeuwin triad (`AU/IM H01W1–3`) | 2015–2026 | 92,086 shared hrs | 46 dates (30 May–Jun; 0 in 48,184 Sep–Feb hrs) |
| Southern Kerguelen Plateau (`AAS 4102`) | 2014–2024 | 76,601 hrs (80,172 WAVs) | 18 dates (14 Apr); April 15, 2021 run: 31 notes in 18 m 4 s |
| Kerguelen pre-sweep tone (2017) | Mar–Apr 2017 | 1,158 sweeps, 13 dates | +3.18 dB (13/13 d, `p = 0.00005`); 25.67 vs. 25.75 Hz song |
| Kerguelen pre-sweep tone (2021) | Apr 2021 | 1,438 sweeps, 10 dates | +2.78 dB (8/10 d, `p = 0.00005`); 25.09 vs. 25.14 Hz song |

## Discussion
The caller is **not proven** — nobody has visually observed, tagged, or biopsied an animal while this 37-second pattern was recorded. Several important caveats remain: (1) the pitch match applies only to the averaged pre-sweep tone, which is not visible before every individual sweep, and the tone and loud downsweep have not been proven to come from the same animal; (2) strong background blue whale song in 2017 means 2021 carries most of the pitch evidence, and two years do not establish a multi-year trend; (3) other baleen whales (fin, sei) and the unidentified Australian "spot call" (Ward et al., 2017 — though at 120–200 s intervals and ~24.1/22.8 Hz projected for 2017/2021) cannot be conclusively excluded without direct attribution; and (4) shared cadence across 3,794 km does not prove migration, a single population, or any number of animals. Kerguelen recorder clocks are verified only at day scale, and Cape Leeuwin raw audio is not redistributed. Settling the source requires a synchronized visual sighting, acoustic tag, or localized multi-hydrophone track recorded during an active 37-second bout.

**Contact:** [@orbuch on X](https://x.com/orbuch)
