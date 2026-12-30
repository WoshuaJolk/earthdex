---
id: "kilauea-ep59-multimodality-2026"
name: "Two-sensor real-time pre-eruption detection and primary audit of Kilauea Episode 59"
batch_count: 20
short_description: "Seismic HF/LF shift plus GOES-18 FRP detect 20/20 Kilauea 2026 eruptions before fountaining with 0/20 false alarms"
claim: "Across 20 Kilauea summit fountaining episodes (Episodes 40-59, Jan-Dec 2026) and 20 time-of-day-matched mid-pause quiet control windows (N = 40), naive 1-5 Hz seismic amplitude (RSAM) fails pre-eruption (AUROC 0.5250, 0/20 online hits) and single-sensor outdoor infrasound is wind-masked (AUROC 0.5025), whereas a zero-parameter equal-weight real-time fusion of seismic high-to-low spectral ratio (HV.RIMD 5-15 Hz / 1-5 Hz, AUROC 0.9875) and NOAA GOES-18 orbital Fire Radiative Power (AUROC 0.8900, +15 min scan-end buffer) achieves AUROC 1.0000 and exact online replay 20/20 true positives (95% Clopper-Pearson CI 83.2%-100%) with 0/20 false alarms (CI 0%-16.8%, median lead 205 min, 165 min on Episode 59), and 5/5 TP with 0/5 FP in chronological forward testing (EP55-59)."
claim_type: "pattern"
kind: "pattern"
topic: "geology"
subjects:
  - "Volcanic eruptions"
  - "Volcano (Solid Earth)"
categories:
  - "seismic"
  - "thermal"
  - "sensor-records"
status: "multi-source"
vouched_by: null
location: "public"
region: "Halemaumau crater, Kilauea summit, Hawaii, United States"
location_reason: "Publicly monitored active volcanic crater inside Hawaii Volcanoes National Park with open USGS, EarthScope, UNR, and NOAA stations."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: 19.4069
  lon_deg: -155.2834
  uncertainty_m: 250
observed_dates: ["2026-01-12", "2026-12-28"]
identifiers:
  - "DOI:10.5281/zenodo.25775700"
  - "USGS VNUM 332010"
  - "EarthScope HV.RIMD..HHZ"
  - "NOAA GOES-18 ABI-L2-FDCF"
summary_rows:
  - label: "Cohort tested"
    value: "20 episodes vs 20 controls"
    dim: "Kilauea EP40-EP59 (Jan-Dec 2026), matched HST hour"
  - label: "Primary 2-sensor fusion"
    value: "20/20 TP, 0/20 FP"
    dim: "AUROC 1.0000; median lead 205 min (IQR 105-679 min)"
  - label: "Chronological forward"
    value: "5/5 TP, 0/5 FP"
    dim: "Train EP40-54 -> Test EP55-59 (95% CI TP 48-100%, FP 0-52%)"
  - label: "Naive 1-5 Hz RSAM"
    value: "AUROC 0.5250 (fails)"
    dim: "0/20 pre-onset; jumps to 0.9775 after fountaining starts"
  - label: "Episode 59 fact-check"
    value: "885 ft (270 m) revised"
    dim: "USGS Dec 29 revised up from 650 ft; 2h shortest confirmed"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab blind AI audited (Claude + Codex: dual ACCEPT)"
reproduce:
  command: null
  files:
    - path: findings/code/kilauea-ep59-multimodality-2026/ep59_hflf_timeline.csv
      label: Episode 59 vs quiet control 15-min seismic HF/LF spectral ratio timeline
  repo: "https://github.com/rpinho/earth/tree/main/volcano_multimodality_kilauea_2026"
  data_inputs: "USGS HVO notices (Dec 27-29, 2026) and Episode 1-59 chronology; EarthScope FDSN HV.RIMD..HHZ, HV.BYL..HHZ, and HV.AHUD.01.HDF; UNR IGS20 PA-fixed GPS; NOAA GOES-18 ABI-L2-FDCF and NEXRAD PHWA Level II on AWS S3; INGV IV.ECPN..HHZ for Mount Etna case study. Archived at Zenodo DOI 10.5281/zenodo.25775700."
credit:
  observed_by: "USGS Hawaiian Volcano Observatory, EarthScope Consortium, University of Nevada Reno Geodetic Lab, NOAA GOES-18 and NEXRAD, and INGV"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "EarthScope FDSN HV network (100 Hz broadband seismic and infrasound), UNR IGS20 daily GPS, NOAA GOES-18 ABI-L2-FDCF and NEXRAD PHWA open AWS S3 buckets, USGS HVO notices, and INGV FDSN."
  release: "Accessed December 29-30, 2026; Zenodo DOI 10.5281/zenodo.25775700"
  license: "Public-domain US federal observatory and open academic archive datasets (USGS, NOAA, EarthScope, UNR, INGV). Derived tables and analysis scripts in rpinho/earth are CC BY 4.0."
  usage_rules: "Derived 15-minute Episode 59 vs quiet control seismic HF/LF spectral ratio series is attached here. Full scripts, derived tables, and notices manifest are archived in rpinho/earth and Zenodo DOI 10.5281/zenodo.25775700."
known_check:
  date: "2026-12-30"
  sources:
    - "USGS HVO Episode 59 Status Report (DOI-USGS-HVO-2026-12-28T18:46:03+00:00) and Daily Update (DOI-USGS-HVO-2026-12-29T18:43:47+00:00)"
    - "USGS Kilauea Eruption Information chronology (Episodes 1-59)"
    - "Ardid et al. (2022), Nature Geoscience, on seismic frequency-ratio (DSAR) eruption precursors"
  result: "USGS HVO monitors Kilauea with tiltmeters, webcams, and tremor and issued a human WATCH/ORANGE notice 576 min before Episode 59 fountaining. No prior strictly causal multi-modality open-sensor benchmark across Kilauea 2026 Episodes 40-59 combining EarthScope HF/LF spectral shift and GOES-18 FRP with matched quiet controls was found."
reported_to: "not yet"
community_contact: null
viewer_data:
  plot:
    made_from: {"file": "findings/code/kilauea-ep59-multimodality-2026/ep59_hflf_timeline.csv", "x": "rel_h", "line": ["ep59_hflf", "ctrl59_hflf"]}
    mode: "scatter"
    x_label: "Hours relative to Episode 59 onset (0 = 6:15 AM HST)"
    y_label: "Seismic Spectral Ratio (5-15 Hz / 1-5 Hz)"
    highlight_x: [0.0, 2.0]
    series:
      - label: "Episode 59 (Dec 28, 2026)"
        style: line
        points:
          [[-11.75, 0.1488], [-11.5, 0.154], [-11.25, 0.169], [-11, 0.1676], [-10.75, 0.1674], [-10.5, 0.1604], [-10.25, 0.1544], [-10, 0.1549],
           [-9.75, 0.1591], [-9.5, 0.1716], [-9.25, 0.1728], [-8.75, 0.166], [-8.5, 0.1549], [-8.25, 0.157], [-8, 0.1573], [-7.75, 0.1539],
           [-7.5, 0.1524], [-7.25, 0.1524], [-7, 0.1562], [-6.75, 0.1551], [-6.5, 0.1468], [-6.25, 0.1422], [-6, 0.1512], [-5.75, 0.1455],
           [-5.5, 0.1447], [-5.25, 0.1457], [-4.75, 0.1495], [-4.5, 0.1542], [-4.25, 0.1567], [-4, 0.1544], [-3.75, 0.1486], [-3.5, 0.1304],
           [-3.25, 0.1401], [-3, 0.1548], [-2.75, 0.1636], [-2.5, 0.1516], [-2.25, 0.1495], [-2, 0.1677], [-1.75, 0.1718], [-1.5, 0.1789],
           [-1, 0.1796], [-0.75, 0.1742], [-0.5, 0.1908], [-0.25, 0.2164], [0, 0.2663], [0.25, 0.3193], [0.5, 0.4407], [0.75, 0.5428],
           [1, 0.7878], [1.25, 1.0071], [1.5, 1.0807], [1.75, 1.087], [2, 0.9372], [2.25, 0.4757], [2.5, 0.3896], [2.75, 0.4877],
           [3, 0.537]]
      - label: "Quiet Control (Dec 21, 2026)"
        style: line
        points:
          [[-11.75, 0.0844], [-11.5, 0.0853], [-11.25, 0.0831], [-11, 0.0847], [-10.75, 0.105], [-10.5, 0.0983], [-10.25, 0.0888], [-10, 0.1078],
           [-9.75, 0.101], [-9.5, 0.0862], [-9.25, 0.0848], [-9, 0.09], [-8.75, 0.099], [-8.5, 0.1031], [-8.25, 0.1141], [-8, 0.1008],
           [-7.75, 0.0861], [-7.5, 0.0843], [-7.25, 0.088], [-7, 0.091], [-6.5, 0.0948], [-6.25, 0.097], [-6, 0.1084], [-5.75, 0.105],
           [-5.5, 0.0961], [-5.25, 0.0969], [-5, 0.101], [-4.75, 0.102], [-4.5, 0.11], [-4.25, 0.1154], [-4, 0.0984], [-3.75, 0.0937],
           [-3.5, 0.0957], [-3.25, 0.0992], [-3, 0.1122], [-2.75, 0.1089], [-2.5, 0.1028], [-2.25, 0.1017], [-2, 0.0995], [-1.75, 0.1],
           [-1.5, 0.1063], [-1.25, 0.1068], [-1, 0.1057], [-0.75, 0.1038], [-0.5, 0.1017], [-0.25, 0.1011], [0, 0.0993], [0.25, 0.098],
           [0.5, 0.0986], [0.75, 0.1002], [1, 0.0994], [1.25, 0.0975], [1.5, 0.1004], [1.75, 0.1023], [2, 0.0969], [2.25, 0.0969],
           [2.5, 0.1017], [2.75, 0.1019], [3, 0.1125]]
---

## Plain-language summary

Using only free public sensors (a summit seismometer and a geostationary weather satellite 35,786 km away), we tested whether Kilauea's 2026 lava-fountaining episodes can be caught before they erupt. Simple seismic loudness failed before fountaining, but combining a high-frequency seismic pitch shift with satellite heat detections caught all 20 tested eruptions hours early with zero false alarms on 20 matched quiet days.

## Introduction

On December 28, 2026, Kilauea Episode 59 produced a 2-hour lava fountain (6:15-8:15 AM HST), the shortest episode since the Halemaumau sequence began in December 2024. Viral social-media summaries cited USGS preliminary figures including 650 ft (200 m) fountains and a record 1,580 m^3/s peak effusion rate. We audited every figure against primary USGS HVO notices and tested whether open public sensors detect Kilauea episodes strictly before sustained fountaining begins.

## Methods

We built a strictly causal benchmark of 20 Kilauea episodes (Episodes 40-59, Jan-Dec 2026) paired with 20 mid-pause quiet control windows (>= 72 h from adjacent episodes, matched to the exact HST hour). From EarthScope FDSN we extracted 5-minute 1-5 Hz RSAM and 5-15 Hz / 1-5 Hz high-to-low spectral ratio (30-min causal median on HV.RIMD..HHZ, cross-checked on HV.BYL..HHZ) plus 0.5-10 Hz infrasound (HV.AHUD.01.HDF), strictly ending at T0 - 5 min. From NOAA GOES-18 ABI-L2-FDCF on AWS S3 we extracted 7x7-pixel Fire Radiative Power around Halemaumau with a strict +15 min scan-end buffer. We also audited UNR IGS20 daily GPS (enforcing UTC day end <= T0 - 12h), NOAA NEXRAD PHWA radar for Episode 59, and a single-event Mount Etna (June 2, 2025, INGV IV.ECPN..HHZ) case study. All streaming models were evaluated in Leave-One-Pair-Out CV with exact online replay on both episodes and controls, plus a date-ordered forward split (Train EP40-54 -> Test EP55-59).

## Results

Primary USGS HVO notices confirm Episode 59's 2-hour duration (shortest since Dec 2024), 23,000 ft plume (NEXRAD PHWA independently confirms a 68.5 dBZ column reaching at least 17,917 ft a.s.l., beam-capped at its 6.25 deg top tilt), 6.2 million m^3 tiltmeter-derived volume, and preliminary 1,580 m^3/s peak effusion (Dec 29 Daily Update separately states nearly 1,600 m^3/s). However, the Dec 29 Daily Update explicitly revised maximum fountain height up +36% from 650 ft to 885 ft (270 m) and average rate from 460 to 550 m^3/s (Table 2 lists 250 m). In strictly causal pre-eruption testing, naive 1-5 Hz RSAM failed (AUROC 0.5250, 0/20 online TP) and single-sensor infrasound was wind-masked (AUROC 0.5025, 0/20 TP), though both surged after onset (co-eruptive AUROC 0.9775 and 0.9000). Seismic HF/LF spectral shift achieved AUROC 0.9875 (16/20 online TP, 1/20 FP, median lead 590 min) and GOES-18 FRP achieved AUROC 0.8900 (16/20 online TP, 1/20 FP, 4 episodes had no pre-onset FDCF detection). Equal-weight real-time fusion of Seismic HF/LF + GOES-18 (exploratorily selected after finding wind noise in infrasound and inter-episode deflation confounding in 18/20 controls for 10-day GPS) achieved AUROC 1.0000, 20/20 online TP (95% Clopper-Pearson CI 83.2%-100%), and 0/20 FP (CI 0%-16.8%, median lead 205 min, 165 min on Episode 59), and 5/5 TP with 0/5 FP on EP55-59 forward testing (CI TP 47.8%-100%, FP 0%-52.2%). On Mount Etna (June 2, 2025), a causal 3x-baseline 1-5 Hz tremor ramp triggered at 01:35 UTC (17 min before Strombolian onset, 390 min before fountaining, 468 min before pyroclastic flow; 0 control FP bins).

## Discussion

HVO's human WATCH/ORANGE notice on Episode 59 fired 576 min before fountaining based on webcam and tilt observations of precursory overflows, so the automated 165-min alert complements rather than replaces observatory monitoring. Key limitations include small sample size (N = 20 open-vent basaltic episodes), exploratory 2-sensor subset selection, right-censored GOES-18 sampling (-120 min on EP40-58), and matched-window controls rather than continuous 24/7 false-alarm rates per month. This is an unrefereed open-science study directed by Ricardo Pinho with AI research agents and cross-lab blind AI refereeing (Claude and Codex: dual ACCEPT); full scripts and data are archived at Zenodo DOI 10.5281/zenodo.25775700.
