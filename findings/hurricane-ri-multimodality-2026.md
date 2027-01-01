---
id: "hurricane-ri-multimodality-2026"
name: "North Atlantic hurricane rapid intensification multi-modality sensor audit (2020-2024)"
batch_count: null
short_description: "Adding GOES-16 GLM lightning to best-track lifts 5-year out-of-sample hurricane RI AUROC from 0.7038 to 0.7491"
claim: "Across 1,338 over-water six-hourly North Atlantic tropical cyclone fixes (2020-2024, 91 storms, 101 rapid intensification fixes >=30 kt/24h across 29 storms; 17,952 official NOAA files / 9.80 GB), adding GOES-16 GLM lightning features to HURDAT2 best-track persistence lifts 5-fold leave-one-season-out AUROC from 0.7038 to 0.7491 (Delta AUROC = +0.0453, B=10,000 storm-clustered bootstrap p = 0.0010, BH-FDR q = 0.0045) with gains in 5/5 seasons, whereas full 21-feature 3-sensor fusion (GLM + ABI rainfall + OISST) improves 2023-2024 chronological holdout (0.7998 vs 0.6766, p = 0.0110, q = 0.0420, at 18.9% realized FPR vs 6.8% for B0+GLM) but is not significant in pooled 5-year LOSO (0.7305, p = 0.5021)."
claim_type: "new discovery"
kind: "weather-event"
topic: "atmosphere"
subjects:
  - "Tropical cyclones (Weather events)"
  - "Lightning (Atmospheric electricity)"
  - "Precipitation (Atmosphere)"
  - "Sea surface temperature"
categories:
  - "sensor-records"
  - "atmospheric-sensing"
status: "candidate"
vouched_by: null
location: "public"
region: "North Atlantic tropical cyclone basin (GOES-16 operational view, 5-45 N, 20-115 W)"
location_reason: "Basin-wide meteorological audit of public NOAA NHC HURDAT2 tracks, GOES-16 satellite products, and NCEI OISST ocean temperatures over open Atlantic waters."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-30"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: 21.7
  lon_deg: -91.6
  uncertainty_m: 100000
observed_dates: ["2020-05-18", "2024-11-18"]
identifiers:
  - "DOI:10.5281/zenodo.25776249"
  - "NOAA NHC HURDAT2 (1851-2024)"
  - "NOAA GOES-16 GLM-L2-LCFA"
  - "NOAA GOES-16 ABI-L2-RRQPEF"
  - "NOAA NCEI OISST v2.1"
summary_rows:
  - label: "Dataset scope"
    value: "1,338 fixes, 91 storms (2020-2024)"
    dim: "101 RI fixes (>=30 kt/24h) across 29 storms; 17,952 NOAA files (9.80 GB)"
  - label: "Headline LOSO lift (B0 + GLM)"
    value: "AUROC 0.7491 vs 0.7038 (+0.0453)"
    dim: "B=10,000 storm-clustered p = 0.0010, BH-FDR q = 0.0045; beats B0 in 5/5 seasons"
  - label: "Full 3-sensor fusion (LOSO)"
    value: "AUROC 0.7305 (+0.0267, p = 0.5021)"
    dim: "Null in pooled 5-year LOSO; 0.7998 (q = 0.0420) in 2023-24 holdout at 18.9% FPR"
  - label: "Matched negative controls"
    value: "99 RI vs 198 non-RI (53 storms)"
    dim: "Exploratory all-storm bootstrap: none clears BH-FDR (min q = 0.1362)"
  - label: "Nonlinear tree check (HGB)"
    value: "B0+GLM 0.7374 vs B0 0.7172 (+0.0201)"
    dim: "Borderline p = 0.0680; FULL_Fusion_HGB 0.6651 (p = 0.1859)"
  - label: "Specialist review"
    value: "None yet"
    dim: "3-round cross-lab Claude Opus 5.6 + GPT-6.3 Astra double ACCEPT"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/hurricane-ri-multimodality-2026/comparison.csv", "rows": "row", "value": ["value"], "range": ["low", "high"]}
    x_label: "Forecast skill, AUROC (bars: range in the data file)"
    line: {"at": 0.5, "label": "Chance"}
    mark: [1, 6]
    rows:
      - "Storm track alone"
      - "Lightning alone (GLM)"
      - "Cloud imagery alone (ABI)"
      - "Sea temperature alone (OISST)"
      - "All three sensors, no track"
      - "Track + lightning"
      - "Track + cloud imagery"
      - "Track + sea temperature"
      - "Track + imagery + sea temperature"
      - "Everything"
    series:
      - label: "AUROC"
        values: [0.7038, 0.4977, 0.6364, 0.599, 0.7034, 0.7491, 0.7266, 0.6741, 0.6885, 0.7305]
        low: [0.6092, 0.4334, 0.5791, 0.5008, 0.6234, 0.667, 0.6497, 0.5775, 0.5978, 0.6477]
        high: [0.7813, 0.5635, 0.6952, 0.6935, 0.7792, 0.8179, 0.7967, 0.7549, 0.7722, 0.8047]
reproduce:
  command: "python3 scripts/05_analyze_multimodality.py && python3 scripts/06_rigor_checks.py"
  files:
    - path: findings/code/hurricane-ri-multimodality-2026/comparison.csv
      label: The numbers in the chart
    - path: findings/code/hurricane-ri-multimodality-2026/loso_ablation.csv
      label: 5-fold LOSO AUROC, PR-AUC, Recall@10%FPR, and storm-clustered bootstrap p/q values for all 10 models
  repo: "https://github.com/rpinho/earth/tree/main/catastrophe_multimodality_2026"
  data_inputs: "NOAA NHC HURDAT2 (1851-2024), NOAA GOES-16 GLM-L2-LCFA (16,533 files), NOAA GOES-16 ABI-L2-RRQPEF (1,098 files), and NOAA NCEI OISST v2.1 AVHRR (320 daily files)."
credit:
  observed_by: "NOAA National Hurricane Center, NOAA NESDIS GOES-16, and NOAA NCEI"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "NOAA NHC HURDAT2, AWS Open Data noaa-goes16 (GLM-L2-LCFA, ABI-L2-RRQPEF), and NOAA NCEI OISST v2.1."
---

## Summary

We audited whether fusing three independent spaceborne physical sensor modalities (GOES-16 GLM optical lightning, GOES-16 ABI-L2-RRQPEF convective rainfall, and prior-day NCEI OISST v2.1 sea surface temperature) improves 24-hour North Atlantic hurricane rapid intensification (`RI >= 30 kt/24h`) detection over HURDAT2 best-track persistence across 2020-2024 (`1,338` over-water 6-hourly fixes, `91` storms, `101` RI fixes across `29` storms, `17,952` NOAA files totaling `9.80 GB`).

## Key Results

1. **Best-Track + GOES-16 GLM (`B0_plus_GLM`)** lifts 5-fold Leave-One-Season-Out AUROC from `0.7038` to `0.7491` (`Delta AUROC = +0.0453`, `B = 10,000` fixed-prediction storm-clustered bootstrap `p = 0.0010`, BH-FDR `q = 0.0045` across 9 ablations), beating `B0_Track` in all 5 seasons (`2020-2024`), raising Recall at 10% FPR from `25.7%` to `35.6%`, and lifting RI-onset-only AUROC (`29` first RI fixes) from `0.6280` to `0.6874`.
2. **Negative Lightning Weights & Exploratory Matched Controls:** Lightning alone (`M1_GLM_only`) is chance (`0.4977`). Conditional on track and intensity, `B0_plus_GLM` assigns negative weights to inner-core `log10(1 + energy * 1e12)` (`-0.6045`) and outer-band flash rate (`-0.3338`). In 1:2 matched negative controls (`99` RI vs `198` non-RI fixes across `53` unique storms; unmatched prior 12-hour intensification `10.00 vs 5.57 kt`), all-storm cluster resampling yields nominal `p < 0.05` differences for 8-octant active-rain coverage (`+0.1092, p = 0.0212`), outer lightning rate (`-1.8235/min, p = 0.0372`), and `log10` inner-core lightning energy (`-0.0452, p = 0.0400`), none of which survives 12-feature BH-FDR (`q = 0.1362`).
3. **Full 21-Feature Fusion Null in Pooled LOSO & Holdout Calibration Drift:** `FULL_Fusion` improves the chronological 2023-2024 holdout (`0.7998 vs 0.6766, p = 0.0110, q = 0.0420`), catching `17/24` RI fixes across all five major 2024 RI hurricanes (Beryl, Helene, Kirk, Milton, Rafael) vs `12/24` for `B0_plus_GLM` and `8/24` for `B0_Track` using 2020-2022 training thresholds, but at a `18.9%` realized holdout FPR (vs `6.8%` for `B0_plus_GLM` and `7.0%` for `B0_Track`). In pooled 5-fold LOSO, `FULL_Fusion` (`0.7305, p = 0.5021`) is not significant.

## Limitations

- `HURDAT2` and `OISST v2.1` are final retrospective analyses rather than real-time operational advisories or preliminary SSTs.
- Requiring tropical status at `t+24h` excludes `292` of `1,698` fixes (`96` missing `t+24h`, `196` non-tropical).
- No atmospheric vertical wind shear or SHIPS baseline is included, so the GLM signal may partly proxy environmental shear.
- Cross-lab audited across 3 rounds by Claude Opus 5.6 and GPT-6.3 Astra (both `VERDICT: ACCEPT`).
