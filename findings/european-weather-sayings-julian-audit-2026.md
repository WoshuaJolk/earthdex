---
id: "european-weather-sayings-julian-audit-2026"
name: "Eight European weather sayings on 250-year daily records (Gregorian vs Julian dates)"
batch_count: 8
short_description: "None of eight classic European weather sayings holds up on Gregorian or Julian-shifted dates across 250-year records"
claim: "Testing eight classic European weather sayings (Ice Saints, Sheep Cold, Altweibersommer, Christmas thaw, Seven Sleepers, St Swithin, Medardus, and Buchan's spells) across up to 250 years of daily HadCET, HadEWP, and ECA&D records (Prague, Stockholm, Milan) under a pre-registered protocol finds 0 of 8 hold on either today's Gregorian dates or their +10/+11 day Julian-calendar dates after Benjamini-Hochberg control (15 tests; Julian sign-flip p = 0.47)."
claim_type: "null-result"
kind: "null-result"
topic: "atmosphere"
subjects:
  - "Atmospheric temperature"
  - "Precipitation (Atmosphere)"
  - "Weather events"
categories:
  - "sensor-records"
  - "documents"
status: "candidate"
vouched_by: null
location: "public"
region: "Central England, Prague, Stockholm, and Milan"
location_reason: "All coordinates are publicly registered long-running European national meteorological observatories (HadCET, HadEWP, ECA&D)."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["1756-01-01", "2025-12-31"]
identifiers:
  - "DOI:10.5281/zenodo.25134257"
  - "Met Office HadCET (1772-2025) & HadEWP (1931-2025)"
  - "ECA&D STAID 27 (Prague), 10 (Stockholm), 173 (Milan)"
summary_rows:
  - label: "Sayings passing BH-FDR"
    value: "0 of 8 (15 tests)"
    dim: "Neither Gregorian nor +10/+11d Julian dates stand out"
  - label: "Julian-shift twist test"
    value: "Not supported (p = 0.47)"
    dim: "Sign-flip across 5 feast-day sayings (3/16 w/o Christmas thaw)"
  - label: "Ice Saints (11-15 May)"
    value: "-0.02 C (49% hit, p = 0.58)"
    dim: "Julian 21-25 May: -0.01 C, p = 0.58"
  - label: "St Swithin (15 Jul)"
    value: "+0.8 wet d (51% hit, p = 0.54)"
    dim: "0/50 wet 15 Julys in England had >=36/40 wet days"
  - label: "Seven Sleepers (7 Jul)"
    value: "r = 0.32 (62% hit, p = 0.24)"
    dim: "Summer persistence is real (avg day 59%), date not special"
  - label: "Specialist review"
    value: "None yet"
    dim: "1 blind AI referee round (ACCEPT_WITH_EDITS)"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/european-weather-sayings-julian-audit-2026/comparison.csv", "rows": "row", "value": ["value", "comparison"], "log": true}
    x_label: "P-value against other calendar dates (log scale)"
    log: true
    caption: "Lower means harder to explain by chance. None passes once all 15 tests are counted."
    rows:
      - "Ice Saints"
      - "Sheep Cold"
      - "Altweibersommer"
      - "Christmas thaw"
      - "Seven Sleepers"
      - "St Swithin"
      - "Medardus"
      - "Buchan’s spells"
    series:
      - label: "Date as told today"
        values: [0.58, 0.52, 0.65, 0.34, 0.48, 0.54, 0.86, 0.028]
      - label: "Julian-shifted date"
        values: [0.58, 0.25, 0.045, 0.93, 0.24, 0.7, 0.25, 0.67]
  earth_map:
    points:
      - {lat: 52.40, lon: -1.90, label: "Central England (HadCET 1772-2025 / HadEWP)"}
      - {lat: 50.09, lon: 14.42, label: "Prague-Klementinum (ECA&D STAID 27, 1775-2025)"}
      - {lat: 59.35, lon: 18.05, label: "Stockholm (ECA&D STAID 10, 1756-2025)"}
      - {lat: 45.47, lon: 9.19, label: "Milan (ECA&D STAID 173, 1763-2017)"}
    caption: "Four long-running European daily meteorological series used to test eight weather sayings on Gregorian and Julian-shifted dates."
reproduce:
  command: "src/fetch_data.sh && python src/run_controls.py && python src/run_primary.py"
  files:
    - path: findings/code/european-weather-sayings-julian-audit-2026/comparison.csv
      label: The numbers in the chart
    - path: findings/code/european-weather-sayings-julian-audit-2026/weather_sayings_pvals.csv
      label: Calendar-comparison p-values for all 8 sayings
  repo: "https://github.com/rpinho/weather-lore-2026"
  data_inputs: "Met Office HadCET (1772-2025, OGL v3.0), HadEWP (1931-2025, OGL v3.0), and ECA&D blended daily temperature and precipitation for Prague-Klementinum (STAID 27), Stockholm (STAID 10), Milan (STAID 173), and Uppsala (STAID 426, secondary)."
credit:
  observed_by: "UK Met Office Hadley Centre (HadCET/HadEWP) and ECA&D (Klein Tank et al. 2002)"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "Met Office HadCET/HadEWP (OGL v3.0) and ECA&D blended daily series (quality flag 0)."
  release: "v1.0 (DOI 10.5281/zenodo.25134257)"
  license: "Code is MIT; text, results, and figures are CC BY 4.0; ECA&D raw series remain under ECA&D non-commercial terms."
  usage_rules: "Only derived saying-level p-values are attached here. Full scripts and sensitivity outputs are archived at Zenodo DOI 10.5281/zenodo.25134257."
known_check:
  date: "2026-12-12"
  sources:
    - "McIntosh (1953) on Buchan's spells; Godfrey et al. (2002) on false singularities; Matczak et al. (2020) on Polish weather proverbs"
    - "MeteoSwiss, meteoblue, and UK Met Office single-saying tests"
  result: "Single sayings have been tested previously; this pre-registered audit evaluates eight classic sayings simultaneously on 250-year daily records while explicitly testing the Julian-calendar shift hypothesis against calendar-wide controls."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We tested eight famous European weather sayings, including the Ice Saints, St Swithin, and Seven Sleepers, against up to 250 years of daily temperature and rainfall records from England, Prague, Stockholm, and Milan. None of the eight sayings stands out from ordinary calendar dates on either today's Gregorian dates or their 10-to-11-day shifted Julian-calendar feast dates.

## Introduction

Many European weather proverbs tie cold snaps, thaws, or rainy spells to fixed feast days. A classic explanation for why they appear to miss today's calendar is that the Gregorian calendar reform shifted feast days 10 to 11 days earlier in the season, predicting that any real seasonal singularity should now sit 10 to 11 days later. We pre-registered a unified test of eight sayings on both Gregorian and Julian-shifted dates.

## Methods

Using daily temperature (HadCET 1772 to 2025; ECA&D Prague 1775 to 2025, Stockholm 1756 to 2025, Milan 1763 to 2017) and daily rain (HadEWP 1931 to 2025; ECA&D 1804 to 2025), we computed each saying's statistic for every calendar day of the year under a frozen protocol (`FREEZE.txt`) and compared the saying's date (and its +10/+11 day Julian shift, with Buchan's 1869 spells as a negative control) against all dates 16 to 182 days away across the four pooled series (Benjamini-Hochberg FDR across 15 tests). Synthetic controls verified Seven Sleepers persistence (C1, `p ~ 3e-13`), family false-positive calibration (C2, 5.5% family FWER), and power (C3, 100% detection of a 0.5 C annual spell).

## Results

Zero of eight sayings passed Benjamini-Hochberg control on either Gregorian or Julian-shifted dates, and the Julian-shift sign-flip test was not supported (`p = 0.47`, or 3/16 excluding Christmas thaw). Ice Saints (11 to 15 May) averaged 0.02 C warmer than flanking 10-day windows (49% hit rate, `p = 0.58`; Julian 21 to 25 May `p = 0.58`). In 95 years of England & Wales rainfall, 15 July was wet 50 times and never followed by 36+ wet days out of 40 (max 33, average 22, `p = 0.54`). Seven Sleepers around 7 July showed real seasonal persistence (`r = 0.32`, 62% hit), but an average calendar date achieved 59% and 62 other dates beat 7 July (`p = 0.24`). Home-series-only checks (Prague, Milan, England & Wales) and secondary checks across three sub-periods, +8 to +13 day shifts, and alternative flanks yielded zero passing sayings.

## Discussion

This audit rules out an average Ice Saints cold spell larger than about 0.15 to 0.30 C across these four cities, though small localized microclimatic effects (such as Alpine stations not included here) could escape detection. The five-saying Julian sign-flip test has limited power by construction. Testing dense Alpine and Mediterranean station networks with the same calendar-wide control would check whether any regional saying holds locally. AI agents (Claude) ran the analysis and one blind AI referee round independently reproduced every primary number under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25134257).
