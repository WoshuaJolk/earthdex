---
id: "global-seismic-precursor-audit-2026"
name: "Global matched-control audit of three short-term earthquake precursors"
batch_count: 48
short_description: "Across 48 M>=6.5 quakes and 96 matched controls, foreshock rate passes at 150 km while migration and b-value fail"
claim: "In a retrospective epicenter-conditioned audit of 48 symmetric-eligibility M >= 6.5 mainshocks versus 96 location- and completeness-matched controls across 7 USGS ComCat regions (2015 to 2026), the 30-day foreshock rate ratio clears Benjamini-Hochberg FDR in 95.5% of 200 control draws at R = 150 km (primary AUROC 0.5972, q = 0.0327; 200-draw median 0.6421), whereas epicentral migration (AUROC 0.5863, q = 0.1070, 9.0% of draws) and Gutenberg-Richter b-value drop (AUROC 0.4091, q = 0.8004, 0.0% of draws) fail."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
  - "Earthquake occurrences"
  - "Earthquake predictions"
  - "Earthquake magnitude/intensity"
categories:
  - "seismic"
status: "candidate"
vouched_by: null
location: "public"
region: "Seven USGS ComCat tectonic regions (California/Nevada, Alaska, Japan, Chile, New Zealand, Mediterranean, Iceland)"
location_reason: "Only broad public tectonic study regions from the USGS ComCat earthquake catalog are mapped."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2014-01-01", "2026-12-28"]
identifiers:
  - "DOI:10.5281/zenodo.25704946"
  - "USGS ComCat FDSNWS"
summary_rows:
  - label: "Catalog & cohort"
    value: "48 mainshocks / 96 controls"
    dim: "317,648 raw USGS events across 7 regions"
  - label: "Foreshock rate ratio"
    value: "AUROC 0.5972 (q = 0.0327)"
    dim: "200-draw median 0.6421; 95.5% draws q < 0.05"
  - label: "Epicentral migration"
    value: "AUROC 0.5863 (q = 0.1070)"
    dim: "200-draw median 0.5676; 9.0% draws q < 0.05"
  - label: "b-value drop (N >= 10)"
    value: "AUROC 0.4091 (q = 0.8004)"
    dim: "11/22 matched pairs; 0.0% draws q < 0.05"
  - label: "Interior >=300 km check"
    value: "AUROC 0.5899 (q = 0.1844)"
    dim: "26/52 pairs; 20.5% of 200 draws q < 0.05"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab AI audited (Opus 5.6 + GPT-6.3 Astra)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/global-seismic-precursor-audit-2026/seismic_auroc.csv", "x": "mainshocks", "y": ["auroc"], "err": "ci95_half_width", "by": "test"}
    mode: "scatter"
    x_label: "Matched mainshocks in test (count)"
    y_label: "Discrimination (AUROC, +/- 95% CI half-width)"
    series:
      - label: "Foreshock rate ratio (primary, R=150 km)"
        style: points
        points:
          [[48, 0.5972, 0.0925]]
      - label: "Foreshock rate ratio (shallow <=70 km)"
        style: points
        points:
          [[39, 0.607, 0.0998]]
      - label: "Foreshock rate ratio (interior >=300 km)"
        style: points
        points:
          [[26, 0.5899, 0.1376]]
      - label: "Epicentral migration (primary, R=150 km)"
        style: points
        points:
          [[33, 0.5863, 0.1159]]
      - label: "Gutenberg-Richter b-value drop (primary, N>=10)"
        style: points
        points:
          [[11, 0.4091, 0.2025]]
  earth_map:
    footprints:
      - {label: "California / Nevada", lat_min: 32.0, lat_max: 42.5, lon_min: -125.5, lon_max: -114.0}
      - {label: "Alaska", lat_min: 51.0, lat_max: 72.0, lon_min: -179.9, lon_max: -130.0}
      - {label: "Japan", lat_min: 29.0, lat_max: 46.0, lon_min: 128.0, lon_max: 146.5}
      - {label: "Chile", lat_min: -46.0, lat_max: -17.5, lon_min: -76.5, lon_max: -66.5}
      - {label: "New Zealand", lat_min: -48.0, lat_max: -34.0, lon_min: 165.0, lon_max: 179.9}
      - {label: "Mediterranean", lat_min: 34.0, lat_max: 47.0, lon_min: 6.0, lon_max: 30.0}
      - {label: "Iceland", lat_min: 62.5, lat_max: 67.5, lon_min: -25.5, lon_max: -12.0}
    caption: "The seven USGS ComCat regional bounding boxes audited from 2014 to 2026 (2014 used strictly for completeness calibration; 2015 to 2026 for testing)."
reproduce:
  command: null
  files:
    - path: findings/code/global-seismic-precursor-audit-2026/seismic_auroc.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/earth/tree/main/seismic_precursor_audit_2026"
  data_inputs: "Official USGS ComCat FDSNWS earthquake catalogs (2014-01-01 to 2026-12-28) across seven tectonic regions (317,648 raw events; 204,310 events >= regional 2014 M_c). Archived release: Zenodo DOI 10.5281/zenodo.25704946."
credit:
  observed_by: "U.S. Geological Survey (USGS ComCat / NEIC and contributing regional seismic networks)"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "USGS ComCat FDSNWS earthquake catalogs across California/Nevada, Alaska, Japan, Chile, New Zealand, Mediterranean, and Iceland (2014 to 2026)."
  release: "Accessed 2026-12-28; Zenodo DOI 10.5281/zenodo.25704946"
  license: "USGS ComCat data are US public domain (contributing regional networks retain their own attribution rules). Derived scripts and results in rpinho/earth are CC BY 4.0."
  usage_rules: "Only derived AUROC summary values are attached here. Full reproduction scripts and exact regional CSV download commands are archived in rpinho/earth and Zenodo DOI 10.5281/zenodo.25704946."
known_check:
  date: "2026-12-28"
  sources:
    - "Gulia & Wiemer (2019), Nature, on real-time discrimination of foreshocks and aftershocks using b-value changes"
    - "Brodsky (2019) and Dascher-Cousineau et al. (2020) on statistical testing of b-value and foreshock precursors"
    - "Moutote et al. (2021) and Marsan & Enescu (2012) on foreshock rate increases prior to large earthquakes"
  result: "Prior studies debated foreshock acceleration, migration, and b-value drops mainly on regional or case-study sequences. We found no prior multi-region symmetric-eligibility 1:2 matched-control audit combining strictly historical 2014 M_c calibration, exact conditional permutation DP, and 200-draw control stability."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We tested three widely claimed 30-day earthquake precursors across 48 large earthquakes (magnitude 6.5 or greater) and 96 matched quiet periods worldwide. Elevated foreshock rates showed a modest statistical signal at a 150 km radius, while epicentral migration and Gutenberg-Richter b-value drops failed to beat chance.

## Introduction

Short-term earthquake precursor claims often evaluate windows around known mainshocks without matched non-mainshock controls or leak future catalog completeness into threshold choices. We audited three canonical precursors (foreshock rate ratio, epicentral migration toward the eventual epicenter, and b-value drop) under a symmetric matched-control design with zero look-ahead.

## Methods

We downloaded 317,648 USGS ComCat events (2014 to 2026) across seven tectonic regions and calibrated regional completeness M_c strictly on 2014 data (yielding 204,310 events after 0.1-unit magnitude rounding). From 80 raw M >= 6.5 earthquakes (2015 to 2026), causal Gardner-Knopoff declustering and a symmetric 365-day, 300 km exclusion of prior M >= 6.5 shocks yielded 48 mainshocks, each paired 1:2 with 96 same-coordinate, non-mainshock control windows. We computed exact conditional within-triplet permutation p-values, Benjamini-Hochberg FDR q-values, and 200-draw control stability across 30-day pre-event windows against 335-day baselines.

## Results

At R = 150 km, the foreshock rate ratio achieved primary AUROC 0.5972 (triplet 95% CI 0.5064 to 0.6914, exact p = 0.0109, q = 0.0327) and cleared q < 0.05 in 95.5% of 200 control draws (median AUROC 0.6421), though conditional false-alarm rates remained high (33.3% FPR at 50% recall). Epicentral migration failed (AUROC 0.5863, N = 33/63, q = 0.1070, 9.0% of draws), and discrete-MLE b-value drop failed with no directional support (AUROC 0.4091, N = 11/22, q = 0.8004, 0.0% of draws). Sensitivity checks weakened the foreshock signal at R = 100 km (AUROC 0.5758, q = 0.0943) and in the fully covered interior subset >= 300 km from region borders (AUROC 0.5899, N = 26/52, q = 0.1844, 20.5% of draws).

## Discussion

Because windows are centered on the eventual epicenter, these metrics measure retrospective discrimination rather than operational forecasting. Outside California/Nevada (M_c = 1.8) and Alaska (M_c = 2.2), global PDE completeness (M_c = 4.3 to 4.7) limits b-value power to 11 matched cases, leaving low-magnitude b-value behavior untested in Japan, Chile, New Zealand, and the Mediterranean. Repeating the exact symmetric protocol on dense national catalogs (such as JMA and GeoNet) with globally padded boundaries would settle both the interior attenuation and b-value power limits. This is an unrefereed open-science audit directed by Ricardo Pinho with AI research agents and cross-lab AI red-teaming (Claude Opus 5.6 and GPT-6.3 Astra); full scripts and results are archived at Zenodo DOI 10.5281/zenodo.25704946.
