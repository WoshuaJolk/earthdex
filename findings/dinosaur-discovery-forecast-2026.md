---
id: "dinosaur-discovery-forecast-2026"
name: "Paleobiology Database non-avian dinosaur genus discovery forecast audit (2006-2025)"
batch_count: null
short_description: "Dinosaur genus discovery ran 2.3-2.6x faster than the 2006 Wang & Dodson forecast, with 703 valid genera named"
claim: "Scoring Wang & Dodson (2006, PNAS 103:13601) against Paleobiology Database records from 2006 to 2025 shows 703 valid non-avian dinosaur genera were named (~35/yr), outpacing their preferred forecast (272) by 2.58x (2.30x rescaled to their stricter count), bringing the cumulative total to 1,296 (70% of their ~1,844 total with no slowdown) while demonstrating that ACE-1/Chao1 total-richness estimators do not converge (783 in 1989, 1,980 in 2005, 5,439 in 2025)."
claim_type: "correction"
kind: "forecast"
topic: "biology"
subjects:
  - "Macrofossils (Biological records)"
  - "Biodiversity functions"
categories:
  - "documents"
status: "candidate"
vouched_by: null
location: "public"
region: "Global Paleobiology Database fossil record"
location_reason: "Worldwide Paleobiology Database genus discovery counts reveal no individual fossil localities or excavation sites."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2006-01-01", "2025-12-31"]
identifiers:
  - "DOI:10.5281/zenodo.25133724"
  - "Paleobiology Database (PBDB data1.2 API, 2026-12-12)"
  - "DOI:10.1073/pnas.0606028103"
summary_rows:
  - label: "2006-2025 valid genera"
    value: "703 named (~35/yr)"
    dim: "2.58x Wang & Dodson W curve (272); 2.30x rescaled"
  - label: "Cumulative valid genera"
    value: "1,296 by end of 2025"
    dim: "70% of 2006 ~1,844 total; no slowdown (34.6 vs 35.7/yr)"
  - label: "1990 hindcast (C2)"
    value: "63-66 predicted vs 263 actual"
    dim: "Under-forecast 4.0-4.2x (no skill)"
  - label: "Non-converging ACE-1"
    value: "783 (1989) -> 1,980 (2005) -> 5,439 (2025)"
    dim: "Matured 2005 genera drop 1,980 to 1,135"
  - label: "Specialist review"
    value: "None yet"
    dim: "2 blind AI referee rounds (ACCEPT_WITH_EDITS)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/dinosaur-discovery-forecast-2026/dino_genera_2016_2025.csv", "x": "year", "y": ["actual_genera"], "line": ["wd2006_rate"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "New valid non-avian dinosaur genera"
    series:
      - label: "PBDB valid genera named"
        style: points
        points:
          [[2016, 30], [2017, 39], [2018, 35], [2019, 45], [2020, 40], [2021, 37], [2022, 32], [2023, 25],
           [2024, 37], [2025, 37]]
      - label: "Wang & Dodson (2006) ~12/yr benchmark"
        style: line
        points:
          [[2016, 12], [2025, 12]]
  earth_map:
    footprints:
      - {label: "Worldwide PBDB non-avian dinosaur records", lat_min: -90, lat_max: 90, lon_min: -180, lon_max: 180}
    caption: "Global Paleobiology Database taxonomic record used to score the 2006 dinosaur discovery forecast (no individual fossil sites shown)."
reproduce:
  command: "sh run_all.sh"
  files:
    - path: findings/code/dinosaur-discovery-forecast-2026/dino_genera_2016_2025.csv
      label: Annual PBDB valid genera counts (2016-2025)
  repo: "https://github.com/rpinho/dinosaur-discovery-forecast-2026"
  data_inputs: "Paleobiology Database (PBDB data1.2 API, accessed 2026-12-12, CC BY 4.0) and published forecast curves from Wang & Dodson (2006, PNAS 103:13601)."
credit:
  observed_by: "Paleobiology Database contributors; original forecast by Steve C. Wang and Peter Dodson (2006)"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "Paleobiology Database (PBDB data1.2 API, 2026-12-12) and Wang & Dodson (2006)."
  release: "v1.0.0 (DOI 10.5281/zenodo.25133724)"
  license: "PBDB data and derived tables are CC BY 4.0; code is MIT."
  usage_rules: "Only annual summary counts are attached here. Full reproduction scripts and derived author-free PBDB tables are archived at Zenodo DOI 10.5281/zenodo.25133724."
known_check:
  date: "2026-12-12"
  sources:
    - "Wang & Dodson (2006), PNAS 103:13601"
    - "Tennant et al. (2018) on publication-history shifts in stage-level dinosaur diversity"
    - "Henderson (2026, PeerJ) qualitative note that dinosaur discovery jumped after 2006"
  result: "Henderson (2026) noted qualitatively that discovery accelerated after 2006; we found no prior pre-registered numerical scoring of Wang & Dodson's 2006 curves, 1990 hindcast, and abundance-maturation bias audit."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In 2006, Wang and Dodson estimated that roughly 1,844 non-avian dinosaur genera existed in the fossil record and forecast the pace of future discoveries. Scoring their forecast 20 years later against the Paleobiology Database shows that paleontologists named 703 valid genera between 2006 and 2025, running 2.3 to 2.6 times faster than predicted with no sign of slowing down.

## Introduction

Wang & Dodson (2006) counted 527 valid non-avian dinosaur genera, estimated ~1,844 total genera using abundance-based coverage estimation (ACE-1), and projected discovery rates into the 21st century. Twenty years of subsequent global fieldwork provide a direct out-of-sample test of both the forecast curves and the stability of total-richness estimators on paleontological databases.

## Methods

Under a pre-registered protocol (`FREEZE.txt`), we pulled the Paleobiology Database snapshot (data1.2 API, 2026-12-12) and scored 2006 to 2025 valid non-avian dinosaur genus descriptions against Wang & Dodson's weighted (W), unweighted (U), and 12-genera/year forecasts, alongside sensitivity sets (all coined names, avialans excluding Aves, and strict body-fossil filters). We ran synthetic recovery controls (C0), 2005 baseline checks (C1a-C1d), a 1990 hindcast predicting 1990 to 2005 (C2), and a post-hoc maturity check tracking 2005-known genera as their PBDB occurrences accumulated through 2025.

## Results

Between 2006 and 2025, 703 valid non-avian dinosaur genera were named (~35/year: 34.6/year in 2006 to 2015 and 35.7/year in 2016 to 2025), exceeding Wang & Dodson's weighted forecast (272) by 2.58x (2.30x after rescaling PBDB's 593 pre-2006 count to their stricter 527; 4.04x unweighted; 2.93x at 12/yr). Cumulative valid genera reached 1,296 (70% of 1,844). In the 1990 hindcast (C2), the same procedure estimated 783 total genera and forecast 63 to 66 new genera for 1990 to 2005 against 263 actually named (4.0 to 4.2x too low). Across 1989, 2005, and 2025 cuts, ACE-1 rose from 783 to 1,980 to 5,439 (range 3,070 to 7,000 across Chao1/ACE/ACE-1 and abundance units), whereas letting 2005-known genera accumulate post-2005 PBDB occurrences caused the 2005 ACE-1 estimate to fall from 1,980 to 1,135, below the 1,296 genera already named.

## Discussion

Total dinosaur richness is not identifiable from current PBDB occurrence counts because newly named genera are predominantly singletons (83% of 2011 to 2025 genera have one PBDB occurrence) and synthetic control C0 showed ACE/Chao1 read low under strong sampling heterogeneity. PBDB uses occurrences rather than individuals and reflects modern taxonomy. Re-running richness estimation with individual-specimen counts and fieldwork-effort covariates would test whether any asymptote is identifiable. AI agents (Claude) ran the analysis under Ricardo Pinho's direction, and two blind AI referee rounds audited the study (Zenodo DOI 10.5281/zenodo.25133724).
