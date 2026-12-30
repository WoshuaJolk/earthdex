---
id: "calipso-hunga-tonga-plume-2026"
name: "NASA CALIPSO space LiDAR audit of the 2022 Hunga Tonga stratospheric plume (2015-2023)"
batch_count: null
short_description: "Hunga Tonga reached 29.7 km in zonal CALIPSO LiDAR scans and remained 2.65x above baseline 16 months past peak"
claim: "Across 193 NASA CALIPSO L2 V5-00 nighttime orbits (Jan 10-31, 2022) and 100 monthly L3 V2-00 stratospheric profiles (Jan 2015-Jun 2023), the January 15, 2022 Hunga Tonga plume drifted west at 20.78 +/- 4.46 deg/day (~90.6 km/h, 96.4% low-PDR spherical particles, 0/74 pre-eruption control false positives), reached an operational 5-sigma zonal detection height of 29.71 km (9.3-11.1 km higher than Australian Black Summer, Calbuco, and Raikoke), and remained 2.65x above the pre-Ambae reference baseline 16 calendar months past peak."
claim_type: "confirmation"
kind: "volcanic-plume"
topic: "atmosphere"
subjects:
  - "Aerosol backscatter"
  - "Aerosol depolarization"
  - "Aerosol optical depth/thickness"
  - "Aerosol vertical distribution"
categories:
  - "lidar"
  - "atmospheric-sensing"
status: "multi-source"
vouched_by: null
location: "public"
region: "South Pacific and Global Tropical Stratosphere (35S-5N)"
location_reason: "Hunga Tonga-Hunga Ha'apai is a well-known active submarine volcano in Tonga (20.54S, 175.38W) and all data are public NASA CALIPSO stratospheric profiles."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: -20.54
  lon_deg: -175.38
  uncertainty_m: 1000
observed_dates: ["2015-01-01", "2023-06-30"]
identifiers:
  - "DOI:10.5281/zenodo.25774916"
  - "DOI:10.5067/CALIOP/CALIPSO/CAL_LID_L2_05kmAPro-Standard-V5-00"
  - "DOI:10.5067/CALIOP/CALIPSO/LID_L3_STRATOSPHERIC_APRO-STANDARD-V2-00"
summary_rows:
  - label: "Pre-eruption control"
    value: "0 / 74 orbits (0 / 53 pre-Jan 13)"
    dim: "True >=20-profile contiguous run detector (95% upper bound 3.97%)"
  - label: "Westward drift (Jan 16-19)"
    value: "20.78 deg/day (~90.6 km/h)"
    dim: "All-5-orbit OLS (p=0.019, R^2=0.88); daily-max 23.62 deg/day"
  - label: "Particle shape (532 nm PDR)"
    value: "96.4% spherical (PDR < 0.05)"
    dim: "Median PDR 0.0111; high-PDR lower in 5/5 orbits (+0.81 km, suggestive)"
  - label: "5-sigma zonal det. height"
    value: "29.71 km (@0.10 ASR)"
    dim: "vs 20.37 km Australia Fires, 19.29 km Calbuco, 18.57 km Raikoke"
  - label: "Persistence (+16 mo post-peak)"
    value: "2.65x baseline (Jun 2023)"
    dim: "vs 1.18x-1.27x for lower-stratospheric events (t1/2 2.9-4.3 mo)"
  - label: "Specialist review"
    value: "None yet"
    dim: "Dual blind AI referees (Opus 5.6 + GPT-6.3 Astra: ACCEPT)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/calipso-hunga-tonga-plume-2026/calipso_plume_persistence.csv", "x": "cal_months_post_peak", "y": ["hunga_tonga_ratio", "australia_fires_ratio", "raikoke_ratio", "calbuco_ratio"]}
    mode: "line"
    x_label: "Calendar months after peak zonal sAOD"
    y_label: "Zonal 532 nm sAOD / reference baseline (x)"
    series:
      - label: "Hunga Tonga 2022 (2.65x at +16 mo; Apr-Aug 2022 L3 dropout at +2..+6)"
        style: line
        points:
          [[0, 5.461], [1, 5.204], [2, 2.551], [3, 1.33], [4, 1.969], [5, 2.285], [6, 2.105], [7, 2.867], [8, 3.081], [10, 3.142], [11, 3.094], [12, 2.901], [13, 2.859], [14, 2.868], [15, 2.714], [16, 2.645]]
      - label: "Australia Black Summer 2020 (t1/2 = 4.26 mo)"
        style: line
        points:
          [[0, 2.656], [1, 2.453], [2, 2.179], [3, 1.94], [4, 1.881], [5, 1.763], [6, 1.8], [7, 1.763], [8, 1.646], [9, 1.474], [10, 1.344], [11, 1.198], [12, 1.092], [13, 0.992], [14, 0.935], [15, 0.963], [16, 1.107], [17, 1.179]]
      - label: "Raikoke 2019 (t1/2 = 3.33 mo)"
        style: line
        points:
          [[0, 2.835], [1, 2.516], [2, 2.216], [3, 2.005], [4, 1.789], [5, 1.705], [6, 1.743], [7, 1.62], [8, 1.343], [9, 1.038], [10, 0.918], [11, 0.966], [12, 1.133], [13, 1.15], [14, 1.304], [15, 1.27]]
      - label: "Calbuco 2015 (t1/2 = 2.87 mo)"
        style: line
        points:
          [[0, 2.228], [1, 2.094], [2, 1.926], [3, 1.698], [4, 1.541], [6, 1.169], [7, 1.136], [8, 1.157], [9, 1.217]]
  earth_map:
    footprints:
      - {label: "Hunga Tonga tropical/SH CALIPSO audit band (35S-5N)", lat_min: -35.0, lat_max: 5.0, lon_min: -180.0, lon_max: 180.0}
    caption: "Hunga Tonga-Hunga Ha'apai source (20.54S, 175.38W) and the 35S-5N tropical/SH stratospheric band audited in NASA CALIPSO L2 V5-00 and L3 V2-00."
reproduce:
  command: "python3 scripts/01_download_calipso.py && python3 scripts/02_analyze_l2_orbits.py && python3 scripts/03_analyze_l3_comparative.py && python3 scripts/06_generate_report.py"
  files:
    - path: findings/code/calipso-hunga-tonga-plume-2026/calipso_plume_persistence.csv
      label: True calendar-month zonal sAOD/baseline persistence ratios for four major stratospheric plumes
  repo: "https://github.com/rpinho/earth/tree/main/calipso_stratospheric_plume_2026"
  data_inputs: "NASA ASDC CALIPSO L2 V5-00 (193 nighttime orbits, DOI 10.5067/CALIOP/CALIPSO/CAL_LID_L2_05kmAPro-Standard-V5-00) and CALIPSO L3 Stratospheric V2-00 (100 monthly granules, Jan 2015-Jun 2023, DOI 10.5067/CALIOP/CALIPSO/LID_L3_STRATOSPHERIC_APRO-STANDARD-V2-00)."
credit:
  observed_by: "NASA/CNES CALIPSO spaceborne CALIOP 532 nm LiDAR"
  measured_by: "AI agents (Gemini, Claude Opus 5.6, GPT-6.3 Astra), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents"
data:
  source: "NASA ASDC CALIPSO L2 V5-00 and L3 Stratospheric V2-00 via Earthdata OPeNDAP DAP4."
  release: "v1.0 (DOI 10.5281/zenodo.25774916)"
  license: "Source NASA CALIPSO datasets are US public domain; derived scripts, JSON audits, manifest, and figures are archived under CC-BY-4.0 at Zenodo DOI 10.5281/zenodo.25774916."
  usage_rules: "Reproducible public NASA Earthdata audit with per-file SHA-256 manifest."
known_check:
  date: "2026-12-29"
  sources:
    - "Legras et al. (2022, ACP), Khaykin et al. (2020, 2022, Comm Earth Environ), Carn et al. (2022, Front Earth Sci), Proud et al. (2022, Science), Carr et al. (2022, GRL), Kloss et al. (2020, JGR), Malinina et al. (2021, ACP), Duchamp et al. (2026, AMT)"
  result: "Confirms and quantifies Hunga Tonga's spherical-particle dominance, westward stratospheric transport, and multi-year persistence in a single homogeneous CALIPSO V5-00/V2-00 archive alongside four comparative extreme injections, while explicitly documenting the Apr-Aug 2022 L3 coverage dropout and pre-Ambae baseline sensitivity."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A space LiDAR shoots green laser pulses from orbit to slice vertically through Earth's atmosphere. Auditing 193 nighttime NASA CALIPSO orbits (January 10-31, 2022) and 100 monthly stratospheric scans (January 2015 to June 2023) shows zero false-positive plumes in 74 pre-eruption control orbits, rapid westward drift of the Hunga Tonga aerosol layer at about 91 km/h across the Coral Sea, Australia, and the Indian Ocean, 96.4% low-depolarization spherical particles, and an operational 5-sigma zonal detection height of 29.71 km, nearly 10 km higher in monthly zonal scans than the 2020 Australian Black Summer wildfire plume, 2015 Calbuco, and 2019 Raikoke. Sixteen calendar months past its February 2022 peak, Hunga Tonga remained 2.65 times above the pre-Ambae quiet baseline.

## Introduction

The January 15, 2022 submarine eruption of Hunga Tonga-Hunga Ha'apai injected an extraordinary plume into the stratosphere and mesosphere. While individual CALIPSO overpasses show striking single-pass aerosol layers, quantifying transport speed, particle shape, and multi-year persistence requires a strict pre-eruption negative control, true along-track contiguity filtering, event-free reference baselines, and explicit accounting for satellite data gaps.

## Methods

We downloaded 193 nighttime CALIPSO L2 V5-00 orbits (74 control orbits in the Jan 10-14 CMR window, 43 Jan 16-19 transit orbits prior to CALIOP's Jan 18 and Jan 20-26 solar-activity outages, and 76 Jan 26-31 post-outage orbits) and all 100 available monthly CALIPSO L3 V2-00 granules from Jan 2015 through Jun 2023 (100 of 102 calendar months; 2016-02 and 2022-11 are absent in NASA ASDC). Orbits qualified only under an uninterrupted along-track run of at least 20 consecutive profiles with 532 nm backscatter > 0.005 km^-1 sr^-1 above max(18 km, tropopause + 1.5 km), with all derived centroids, peaks, and depolarization statistics restricted strictly to qualifying runs. L3 comparative persistence used true elapsed calendar months against a 21-month pre-Ambae SH/tropical reference (2016-07 to 2018-03) and a 29-month NH reference excluding the August 2017 Pacific NW/BC wildfire pyroCb.

## Results

Zero of 74 control orbits (and 0 of 53 strictly pre-Jan 13 15:20 UTC via `Profile_UTC_Time`; 95% upper bound 3.97% / 5.50%) triggered the contiguous plume detector. Five of 43 Jan 16-19 orbits intercepted contiguous runs of 25-98 profiles (peak run sAOD 2.268, peak backscatter 0.0264 km^-1 sr^-1), drifting west at 20.78 +/- 4.46 deg/day (90.6 km/h at 20S, p = 0.0186, R^2 = 0.879; 3-point daily-max OLS 23.62 deg/day = 103.0 km/h). Within qualifying runs, 96.37% of non-negative PDR bins (2,366/2,455; median PDR 0.0111) had PDR < 0.05, indicating predominantly spherical particles; rare high-PDR bins (>= 0.10, n = 16) sat lower in all 5 of 5 orbits (pooled median +0.81 km), though the orbit-clustered 95% CI spans zero ([-0.63, +2.51] km). In L3 V2-00, Hunga Tonga reached a 5-sigma zonal detection height of 29.71 km (@0.10 ASR; 29.35 km @0.15) versus 20.37 km (Australia Black Summer), 19.29 km (Calbuco), and 18.57 km (Raikoke). After accounting for an Apr-Aug 2022 L3 valid-bin coverage dropout (48.2-72.3% valid at 18-27 km), Hunga Tonga remained 2.65x above baseline in June 2023 (+16 calendar months post-peak, normal 82.5% coverage), compared with 1.18x-1.27x for Australia (t1/2 = 4.26 mo), Raikoke (3.33 mo), and Calbuco (2.87 mo).

## Discussion

Operational 5-sigma zonal detection heights measure monthly band-averaged detectability rather than localized plume overshoots (Hunga Tonga locally reached 55-58 km in stereo imagery and Black Summer's smoke vortex locally reached 35 km). Likewise, CALIOP depolarization measures particle sphericity rather than chemical composition directly, and the May 2022 L3 trough (0.0074) coincides with and is likely dominated by the Apr-Aug 2022 L3 coverage dropout, making an all-month single exponential invalid (R^2 = 0.093; post-hoc dropout-screened sensitivity t1/2 = 9.96 mo, R^2 = 0.900). The May-Jun 2023 Canadian wildfire pyroCb is right-censored prior to CALIPSO's August 1, 2023 end of science operations. Dual blind cross-lab AI referees (Claude Opus 5.6 and GPT-6.3 Astra) audited all scripts, manifests, and outputs to dual VERDICT: ACCEPT under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25774916).
