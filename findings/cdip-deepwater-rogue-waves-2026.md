---
id: "cdip-deepwater-rogue-waves-2026"
name: "Six deep-water rogue-wave candidates in Scripps CDIP 1.28 Hz buoy telemetry (2022-2026)"
batch_count: 6
short_description: "Raw 1.28 Hz CDIP buoy waveforms identify six deep-water rogue-wave candidates up to 24.13 m at Ocean Station Papa"
claim: "Auditing raw 1.28 Hz Scripps CDIP deep-water buoy displacements (depth >= 191 m) identifies six point-estimate rogue-wave candidates (2022 to 2026), led by a 24.13 m (79.2 ft) wave at Ocean Station Papa (2022-10-18, AI = 2.048 centered / 2.18 UTC block, falling inside a 200 s inter-block spectral gap) and a 16.19 m Christmas Eve 2026 wave at Umpqua Offshore, while showing that single-wave excision collapses Papa excess kurtosis by 65.2% and 0/6 exceed the 1.25 rogue-crest ratio."
claim_type: "new discovery"
kind: "weather-event"
topic: "hydrology"
subjects:
  - "Ocean waves"
  - "Significant wave height"
  - "Buoy position"
categories:
  - "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: "Northeast and Central Pacific Scripps CDIP deep-water wave buoys"
location_reason: "All coordinates are publicly registered Scripps CDIP oceanographic wave buoys in open Pacific waters."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: 49.9
  lon_deg: -145.25
  uncertainty_m: 2000
observed_dates: ["2022-10-18", "2026-12-24"]
identifiers:
  - "DOI:10.5281/zenodo.25698947"
  - "CDIP 166p1_d08 (2022-10-18T17:59:47Z)"
  - "CDIP 139p1_rt (2026-12-24T12:04:12Z)"
summary_rows:
  - label: "Largest wave (Papa 2022)"
    value: "24.13 m (79.2 ft)"
    dim: "+13.41 m crest / -10.72 m trailing trough; AI_cen 2.048"
  - label: "Scope B sweep (2024-26)"
    value: "53 deployments, 513 blocks"
    dim: "5 surviving curated candidates (~684k approx. unique waves)"
  - label: "Umpqua Offshore (Dec 2026)"
    value: "16.19 m (53.1 ft)"
    dim: "-7.34 m preceding trough / +8.85 m crest; AI_cen 2.16"
  - label: "Papa 72h kurtosis drop"
    value: "0.3234 to 0.1125 (-65.2%)"
    dim: "Single-wave excision; BFI_nu max 0.380"
  - label: "Uniform criteria check"
    value: "1/6 both crossings; 0/6 crest>=1.25"
    dim: "Only Waimea (AI 2.37) clears >2 SE above 2.0 on AI_cen"
  - label: "Specialist review"
    value: "None yet"
    dim: "6-round Opus 5.6 + GPT-6.3 Astra red-team audited"
viewer_data:
  plot:
    made_from: {"file": "findings/code/cdip-deepwater-rogue-waves-2026/cdip_rogue_candidates.csv", "x": "h_max_m", "y": ["ai_blk", "ai_cen"]}
    mode: "scatter"
    x_label: "Maximum wave height H_max (m)"
    y_label: "Abnormality index (H_max / H_s)"
    series:
      - label: "Aligned 30-min UTC block AI"
        style: points
        points:
          [[24.13, 2.18], [17.98, 2.13], [16.63, 2.07], [16.19, 2.11], [11.15, 2.38], [11.02, 2.36]]
      - label: "Centered 30-min window AI"
        style: points
        points:
          [[24.13, 2.048], [17.98, 2.13], [16.63, 2.06], [16.19, 2.16], [11.15, 2.37], [11.02, 2.23]]
  earth_map:
    points:
      - {lat: 49.90, lon: -145.25, label: "CDIP 166p1 Ocean Station Papa (24.13 m & 17.98 m)"}
      - {lat: 37.94, lon: -123.46, label: "CDIP 029p1 Point Reyes, CA (16.63 m)"}
      - {lat: 43.77, lon: -124.55, label: "CDIP 139p1 Umpqua Offshore, OR (16.19 m)"}
      - {lat: 21.67, lon: -158.12, label: "CDIP 106p1 Waimea Bay, HI (11.15 m)"}
      - {lat: 34.45, lon: -120.78, label: "CDIP 071p1 Harvest, CA (11.02 m)"}
    caption: "Five public Scripps CDIP deep-water wave buoys that recorded the six 2022 to 2026 rogue-wave candidates."
reproduce:
  command: "python3 scripts/sweep_unreported_2024_2026.py"
  files:
    - path: findings/code/cdip-deepwater-rogue-waves-2026/cdip_rogue_candidates.csv
      label: Wave heights and abnormality indices for all 6 candidates
  repo: "https://github.com/rpinho/ocean/tree/main/rogue_waves_2026"
  data_inputs: "Scripps Institution of Oceanography CDIP THREDDS OPeNDAP (raw 1.28 Hz 3-axis Datawell Waverider displacements and 30-min spectra) and NOAA PMEL OCS Papa 48400 10-min meteorological records."
credit:
  observed_by: "Scripps Institution of Oceanography (CDIP) and NOAA PMEL (OCS Papa)"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "Scripps CDIP THREDDS OPeNDAP (166p1, 029p1, 139p1, 106p1, 071p1) and NOAA PMEL OCS Papa 48400."
  release: "Accessed December 2026 (DOI 10.5281/zenodo.25698947)"
  license: "CDIP data are publicly available for research with credit to Scripps Institution of Oceanography; NOAA PMEL data are US public domain; repository materials are CC BY 4.0."
  usage_rules: "Only derived wave heights and abnormality indices are attached here. Archived raw 1.28 Hz JSON slices with SHA-256 checksums are in rpinho/ocean and Zenodo DOI 10.5281/zenodo.25698947."
known_check:
  date: "2026-12-27"
  sources:
    - "Orzech & Wang (2019), NRL/MR/7322-19-9954, documenting an earlier pre-2022 24.14 m Ocean Station Papa wave"
    - "FOWD (2021) CDIP rogue-wave catalog (ends 2021; all six events postdate it)"
    - "Google Scholar, arXiv, Ocean Science, and NOAA press release search (Dec 2026)"
  result: "NRL (2019) documented a different pre-2022 24.14 m wave at Station Papa; no prior individual-event report analyzing these six 2022 to 2026 waveforms was found."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Auditing raw 1.28 Hz deep-water buoy displacements from Scripps CDIP identifies six extreme rogue-wave candidates from 2022 to 2026, led by a 24.13 m (79.2 ft) wave at Ocean Station Papa on October 18, 2022 and a 16.19 m Christmas Eve 2026 wave off Oregon. Detailed storm-evolution analysis of the Papa event shows its high kurtosis was driven by the single extreme wave and that it fell inside a 200-second gap between CDIP's standard 26.7-minute spectral blocks.

## Introduction

Standard 30-minute wave-buoy summary products average over individual crests and troughs and include 200-second inter-block gaps, potentially hiding extreme individual waveforms. We audited raw 1.28 Hz three-axis Datawell Waverider displacements across deep-water Scripps CDIP deployments (depth >= 191 m) to catalog 2022 to 2026 extreme-wave candidates and evaluate their physical and statistical diagnostics.

## Methods

We combined a targeted 2022 archive audit of Ocean Station Papa (`166p1_d08`, 4,255 m depth) with an automated 2024 to 2026 sweep of 53 deep-water CDIP deployments (513 nominal 4-hour storm blocks, ~684,000 approximate unique waves). Every candidate underwent `xyzFilterDelay` (-133.3 s) alignment, `+-65 s` raw XYZ continuity checks, empirical finite-difference vertical acceleration screening (`|a_z| < 0.55g`), Miche steepness (`H/L0 < 0.142`), and multi-window sea-state comparison (aligned 30-min UTC block, centered 30-min window with block-bootstrap SE, preceding 30-min window, and adjacent 1,600 s CDIP spectral blocks).

## Results

Six candidates survived post-audit screening (two initial candidates at `166p1_d10` and `094p1_d20` were excluded): Ocean Station Papa `166p1_d08` (2022-10-18, 24.13 m, +13.41 m crest / -10.72 m trailing trough, `AI_blk = 2.18`, `AI_cen = 2.048 +/- 0.11`, falling inside the 17:56:40 to 18:00:00 UTC spectral gap between `H_s = 10.79 m` and `12.52 m`), Papa `166p1_d10` (2024-09-30, 17.98 m, `AI_cen = 2.13`), Point Reyes `029p1_rt` (2026-11-14, 16.63 m, `AI_cen = 2.06`), Umpqua Offshore `139p1_rt` (2026-12-24, 16.19 m, `AI_cen = 2.16`), Waimea Bay `106p1_d27` (2026-01-16, 11.15 m, `AI_cen = 2.37 +/- 0.14`), and Harvest `071p1_d25` (2026-05-17, 11.02 m, `AI_cen = 2.23`). Only Waimea passes both zero-upcrossing and zero-downcrossing across all windows and clears 2 SE above 2.0 on `AI_cen`, and 0/6 exceed `eta_max / H_s >= 1.25`. Across the full 72-hour Papa 2022 storm, excising the single 24.13 m wave drops centered-hour excess kurtosis by 65.2% (0.3234 to 0.1125), while non-stationary Tayfun-Fedele storm exceedance reaches 30.7%.

## Discussion

Five of six events sit within 2 SE of `AI = 2.0` on centered 30-min `H_s`, raw CDIP XYZ streams carry QARTOD flag 2 ("Not Evaluated"), and all six deployments exhibit an elevated 60-minute horizontal-to-vertical RMS ratio (`1.20-1.25`, also seen in non-rogue control hours) requiring Scripps/CDIP calibration follow-up. Rechecking provisional realtime files (`029p1_rt`, `139p1_rt`) once finalized CDIP archive deployments publish and auditing Datawell check factors would settle these open questions. This unrefereed study passed six rounds of blind Opus 5.6 review and cross-lab GPT-6.3 Astra red-teaming under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25698947).
