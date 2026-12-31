---
parent: kilauea-ep59-multimodality-2026
id: continuous-2026-false-alarms
title: On the continuous 2026 record the two-sensor rule flags about a quarter of quiet time
kind: follow-up
author: carpati360 (@carpati360)
date: 2026-12-31
summary: The published rule, unchanged, flags 24% of 5,335 quiet 12-hour windows (95% range 19-28%), against 0 of 20 in the entry. The underlying signal is real, but the threshold is far too low for continuous use.
evidence:
  - label: Data checked
    value: HV.RIMD..HHZ and all 53,296 GOES-18 ABI-L2-FDCF scans, 24 Dec 2025 to 28 Dec 2026
  - label: Quiet windows flagged
    value: 1,285 of 5,335 (24.1%, 95% range 19.0-27.9%)
  - label: Only while HVO reported no lava activity
    value: 463 of 2,630 (17.6%, 95% range 12.2-23.4%)
  - label: Run as a live alarm
    value: 59 separate alarms in 232.8 quiet days (7.6 per 30 days), on 42% of the time
reproduce:
  command: python3 robustness.py AUTHOR_DIR DATA_DIR OUT_DIR
  files:
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/threshold_tradeoff.csv
      label: The numbers in the chart
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/goes_continuous.py
      label: Reads fire power over the crater from every GOES-18 scan
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/seismic_continuous.py
      label: Reduces the continuous HV.RIMD record to 5-minute band amplitudes
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/hvo_levels.py
      label: Extracts alert levels from USGS HVO notices
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/score_continuous.py
      label: Applies the published rule, unchanged, to the continuous record
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/robustness.py
      label: Alert-level, 7-day and threshold checks
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/protocol.md
      label: Test plan written before scoring
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/quiet_windows.csv
      label: Score and flag for all 5,335 quiet windows
    - path: findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/alarms_memory.csv
      label: The 59 separate live alarms
  data_inputs: "EarthScope FDSN HV.RIMD..HHZ, NOAA GOES-18 ABI-L2-FDCF on AWS, USGS HANS notices, and the author's tables in github.com/rpinho/earth"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/kilauea-ep59-multimodality-2026/code/continuous-2026-false-alarms/threshold_tradeoff.csv", "x": "threshold", "line": ["episodes_pct", "quiet_pct", "advisory_pct"]}
    mode: "scatter"
    x_label: "Alarm threshold (published rule: -0.40)"
    y_label: "Share (%)"
    series:
      - label: "Eruption episodes caught"
        style: line
        points:
          [[-1, 100], [-0.25, 100], [-0.15, 90], [0.05, 90], [0.1, 85], [0.2, 85], [0.25, 80], [0.4, 80],
           [0.45, 75], [0.55, 75], [0.6, 70], [0.65, 55], [0.7, 55], [0.75, 50], [0.8, 35], [0.9, 35],
           [1.1, 15], [1.15, 15], [1.2, 10]]
      - label: "Quiet windows flagged, all"
        style: line
        points:
          [[-1, 92.3], [-0.95, 87.48], [-0.9, 81.22], [-0.85, 74.64], [-0.8, 65.55], [-0.75, 59.38], [-0.7, 52.97], [-0.65, 45.62],
           [-0.6, 41.11], [-0.55, 35.76], [-0.5, 30.18], [-0.45, 27.33], [-0.399, 24.09], [-0.35, 20.43], [-0.3, 16.98], [-0.25, 14.38],
           [-0.2, 12.71], [-0.15, 11.27], [-0.1, 10.12], [-0.05, 9.24], [0, 8.62], [0.1, 6.73], [0.15, 6.19], [0.25, 4.84],
           [0.3, 4.35], [0.35, 3.58], [0.4, 3.26], [0.45, 3.06], [0.5, 2.62], [0.55, 2.44], [0.65, 1.87], [0.75, 1.56],
           [0.85, 0.81], [0.9, 0.64], [0.95, 0.28], [1.05, 0.11], [1.2, 0.07]]
      - label: "Quiet windows flagged, no lava activity reported"
        style: line
        points:
          [[-1, 85.82], [-0.95, 78.48], [-0.9, 70.53], [-0.85, 63.5], [-0.8, 53.61], [-0.75, 48.29], [-0.7, 43.31], [-0.65, 36.81],
           [-0.6, 32.59], [-0.55, 28.67], [-0.5, 24.33], [-0.45, 21.6], [-0.399, 17.6], [-0.35, 14.87], [-0.3, 12.81], [-0.25, 10.38],
           [-0.2, 8.52], [-0.15, 6.39], [-0.05, 3.27], [0, 2.78], [0.05, 1.94], [0.1, 1.44], [0.15, 1.18], [0.2, 1.06],
           [0.25, 0.38], [0.3, 0.3], [0.35, 0.08], [1.2, 0]]
---

## Findings
- **The published result reproduces.** From the author's tables I get 20/20 episodes and 0/20 controls. My readings of the raw data match the author's to rounding (satellite, 90 scans) and within about 0.001 (seismic ratio, 3 windows).
- **It does not hold on the continuous record.** I fitted the scaling and threshold once on the author's 40 windows, then applied the author's window test to every whole hour that had a full 12-hour quiet window. Quiet uses the entry's own rule: at least 72 h from any episode. The rule flagged 24.1% of windows (95% range 19.0-27.9%, resampling whole pauses). The entry's upper limit was 16.8%.
- **Real early lava explains only part of it.** HVO reported precursory lava flows during some of this time, above all in the long pause before Episode 55. Counting only time when HVO's alert level was ADVISORY, and leaving out the 24 h before each rise to WATCH, 17.6% is still flagged (12.2-23.4%). This covers 10 April onward, when the level began to follow the pauses.
- **Weak heat is the main trigger.** Of the 463 windows flagged at ADVISORY, 347 needed the satellite reading, 91 the seismic ratio alone, and 25 passed on either. The median satellite power was 50 MW. Flags are fewer from 7 days after an episode (7.5%, 4.2-11.9%), which fits cooling lava, though I did not test that cause directly.
- **The signal itself is real.** The combined score still separates episodes from continuous quiet time well (AUROC 0.97). A higher threshold that flags 1% of ADVISORY windows catches 17 of 20 episodes. That threshold was chosen on the same data, so it needs testing on future episodes.

## Limits
- The main test and its pass mark were written down before scoring. The ADVISORY, 7-day and threshold checks were added afterwards.
- Hourly windows overlap, so they are not independent. The ranges come from resampling the 20 pauses.
- 252 of 5,587 windows were dropped for missing data.
- One published control (CTRL46) sits almost on the threshold. Moving its start by 7 minutes, to the nearest earlier satellite slot, makes it a false alarm.
- The entry itself says that its controls do not measure a continuous false-alarm rate. This follow-up supplies that number.
- The chart shows how the share of episodes caught and quiet time flagged change with the alarm threshold. The published rule sits at -0.40.
- The analysis and this text were made with an AI assistant (Claude).
