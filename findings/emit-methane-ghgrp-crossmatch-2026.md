---
id: "emit-methane-ghgrp-crossmatch-2026"
name: "NASA EMIT US methane plumes cross-matched against EPA GHGRP point facilities"
batch_count: 39
short_description: "39 of 305 quantified US EMIT methane plumes sit within 2 km of GHGRP sites reporting <30 days' worth or absent"
claim: "Cross-matching 305 quantified US NASA EMIT methane plumes (Aug 2022 to Aug 2026, EMITL2BCH4PLM v002) against EPA GHGRP point facilities (2010 to 2023) under a pre-registered 2 km rule finds 39 plume matches (31 where the site reported <30 days' worth of methane at the plume's lower-bound rate and 8 absent from the comparison-year list) versus ~7.5 expected by random 20 to 60 km spatial shift, with 6 having same-year 2022 to 2023 reports and 0 naming facilities."
claim_type: "confirmation"
kind: "gas-plume"
topic: "environment"
subjects:
  - "Methane emission rate"
  - "Methane (Carbon and hydrocarbon compounds)"
  - "Greenhouse gases"
categories:
  - "multispectral"
  - "atmospheric-sensing"
status: "multi-source"
vouched_by: null
location: "public"
region: "Contiguous United States"
location_reason: "Aggregate CONUS plume-to-facility counts only; no individual facility names, operators, or private coordinates are disclosed."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2022-08-01", "2026-08-31"]
identifiers:
  - "DOI:10.5281/zenodo.25244657"
  - "DOI:10.5067/EMIT/EMITL2BCH4PLM.002"
  - "US EPA GHGRP (2010-2023)"
summary_rows:
  - label: "Quantified US plumes"
    value: "305 (Aug 2022-Aug 2026)"
    dim: "255 additional US plumes had no emission rate"
  - label: "Within 2 km (A + B)"
    value: "39 plumes (31 low, 8 absent)"
    dim: "vs ~7.5 by 20-60 km random shift (9-15 short shift)"
  - label: "Same-year (2022-23)"
    value: "6 of 39 (5 Subpart W O&G)"
    dim: "3 plumes at 2 gas plants within 1 km"
  - label: "Unquantified plume bias"
    value: "42% vs 17% within 2 km"
    dim: "107/255 unquantified plumes sit on GHGRP sites"
  - label: "Cross-check & controls"
    value: "1,680/1,680 pairs match"
    dim: "95 MX/CA plumes match 0; injection control 85% (failed 95% bar)"
  - label: "Specialist review"
    value: "None yet"
    dim: "2 blind AI referee rounds (PASS round 2)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/emit-methane-ghgrp-crossmatch-2026/emit_ghgrp_counts.csv", "x": "period_idx", "y": ["absent_or_zero", "lt_30d_worth"]}
    mode: "scatter"
    x_label: "Comparison group (1=2022-23 same-yr, 2=2024-26 vs 2023, 3=total)"
    y_label: "Matched quantified US plumes within 2 km"
    series:
      - label: "Category A: absent from comparison-year GHGRP"
        style: points
        points:
          [[1, 1], [2, 7], [3, 8]]
      - label: "Category B: <30 days' worth at plume lower bound"
        style: points
        points:
          [[1, 5], [2, 26], [3, 31]]
  earth_map:
    footprints:
      - {label: "Contiguous United States EMIT/GHGRP study domain", lat_min: 24.5, lat_max: 49.5, lon_min: -125.0, lon_max: -66.5}
    caption: "Aggregate US study domain for the NASA EMIT v002 methane plume and EPA GHGRP point-facility cross-match (counts only; no individual facilities plotted)."
reproduce:
  command: "./fetch_data.sh && PY=python3 ./run_all.sh"
  files:
    - path: findings/code/emit-methane-ghgrp-crossmatch-2026/emit_ghgrp_counts.csv
      label: Aggregate plume match counts by category and period
  repo: "https://github.com/rpinho/emit-methane-ghgrp-crossmatch-2026"
  data_inputs: "NASA EMIT L2B methane plume complexes v002 (doi:10.5067/EMIT/EMITL2BCH4PLM.002, LP DAAC), US EPA GHGRP summary spreadsheets (2010-2023), and Natural Earth country outlines."
credit:
  observed_by: "NASA JPL EMIT imaging spectrometer (ISS) and US EPA Greenhouse Gas Reporting Program"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "NASA EMITL2BCH4PLM v002 (LP DAAC), US EPA GHGRP (2010-2023), and Natural Earth."
  release: "v1.0 (DOI 10.5281/zenodo.25244657)"
  license: "Source NASA EMIT and EPA GHGRP datasets are US public domain; derived counts and scripts are archived under Zenodo DOI 10.5281/zenodo.25244657."
  usage_rules: "Counts only are released here; no facility names, operators, or plume-facility attribution tables are published."
known_check:
  date: "2026-12-15"
  sources:
    - "Thorpe et al. (2023), Cusworth et al. (2022, 2024, 2026), Duren et al. (2019), Nesser et al. (2024), Menoud et al. (2025)"
  result: "Prior airborne and satellite studies compare methane inventories regionally; this pre-registered audit provides an aggregate, facility-anonymized spatial cross-match of EMIT v002 quantified US plumes against EPA GHGRP point reports with random-shift null baselines."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Cross-matching 305 quantified US methane plumes detected by NASA's EMIT spectrometer against EPA Greenhouse Gas Reporting Program point facilities finds 39 plumes within 2 km of facilities that reported less than 30 days' worth of methane at the plume's lower-bound rate (31) or were absent from the comparison-year list (8), compared with about 7.5 expected by chance alignment. This release reports aggregate counts only and names no facility or operator.

## Introduction

NASA's EMIT imaging spectrometer on the International Space Station publishes quantified methane plume complexes (EMITL2BCH4PLM v002), while the US EPA GHGRP publishes annual facility-level emissions through 2023. We tested how often quantified US EMIT plumes fall within 2 km of point facilities reporting little or no methane, separating real spatial clustering from chance alignment in dense industrial basins.

## Methods

Under a pre-registered protocol (`FREEZE.md`), we matched all quantified US EMIT v002 plumes (August 2022 to August 2026; 305 quantified, 255 unquantified) within 2 km of EPA GHGRP point facilities (2010 to 2023), comparing 2022 to 2023 plumes to same-year reports and 2024 to 2026 plumes to the latest public 2023 report. Controls included random 20 to 60 km plume shifts, 95 Mexico/Canada negative-control plumes, synthetic injection recovery, and an independent second matcher written solely from `FREEZE.md` (agreeing on 1,680 of 1,680 plume-radius pairs).

## Results

Thirty-nine of 305 quantified US plumes matched within 2 km of a GHGRP site in Categories A or B: 31 where annual reported methane was below 30 days' worth at the plume's lower-bound rate (5 same-year, 26 vs 2023) and 8 absent from the comparison-year list (1 same-year, 7 vs 2023; 5 of 8 last reported in 2015 before EPA shifted gathering and boosting to basin-level reporting). Zero matched a facility reporting explicit zero methane. Random 20 to 60 km shifts produced ~7.5 chance matches (9 to 15 at shorter shifts), and 95 Mexico/Canada plumes matched 0 US sites. Restricting to same-year Subpart W oil-and-gas facilities leaves 5 plumes across 4 overpasses (3 plumes at 2 gas processing plants within 1 km). Notably, 42% of unquantified US plumes (107/255) sit within 2 km of a GHGRP facility versus 17% of quantified plumes.

## Discussion

Spatial proximity within 2 km is a screening flag, not evidence of misreporting: an EMIT plume is a ~1-second snapshot, nearby wells or pipelines may be reported at basin level, and GHGRP reports are largely calculated rather than measured. The synthetic injection control recovered 85% at 40x against a frozen 95% bar (99.4% at isolated sites, lower in clusters; disclosed in Amendment A5), and no real-data positive control had a published EMIT rate. Publishing 2024 to 2026 EPA GHGRP reports and matching high-resolution wind-aligned plume origins to parcel boundaries would settle attribution. AI agents (Claude) ran the analysis and two blind AI referee rounds audited the release under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25244657).
