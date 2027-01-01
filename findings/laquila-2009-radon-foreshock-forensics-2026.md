---
id: "laquila-2009-radon-foreshock-forensics-2026"
name: "L'Aquila 2009 foreshock forensics and INGV IRON radon precursor audit (2005-2026)"
batch_count: null
short_description: "INGV IRON radon shows no network-wide quake skill, and L'Aquila's seismic signature gives 80% false alarms over 21 yr"
claim: "Auditing 7 Central Apennines INGV IRON radon stations (15,561 station-days, 2009 to 2021) finds seasonal/meteorological covariates explain up to 59.9% of OOS log1p(Rn) variance and 0/6 raw (mean ASS +0.0227) and 0/7 Dobrovolsky (mean ASS -0.0268) stations pass BH-FDR, while auditing 257,387 INGV ISIDe earthquakes (2005 to 2026) shows L'Aquila's own post-M4 b-value drop signature triggers 4 false alarms vs 1 in-sample hit (PPV 20.0%, FAR 80.0%, 0/4 leave-L'Aquila-out) and misses 2016 Amatrice (Mw 6.0)."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
  - "Earthquake predictions"
  - "Earthquakes (Tectonics)"
  - "Atmospheric radon"
categories:
  - "seismic"
  - "sensor-records"
status: "multi-source"
vouched_by: null
location: "public"
region: "Central Apennines, Italy (L'Aquila and INGV IRON network)"
location_reason: "All coordinates are public INGV seismic catalog bounds and published INGV IRON geophysical monitoring stations."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-28"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2005-04-01", "2026-11-01"]
identifiers:
  - "DOI:10.5281/zenodo.25717423"
  - "DOI:10.1038/s41597-025-04735-0"
  - "INGV ISIDe EventID 1895389"
summary_rows:
  - label: "IRON radon (15,561 d)"
    value: "0/6 raw, 0/7 Dobrovolsky BH"
    dim: "Meteo/season explains up to 59.9% OOS variance"
  - label: "Detrended FRME caveat"
    value: "p_fk = 0.036, q = 0.216"
    dim: "n = 5 post-gap days; fails fixed-k FDR, raw & Dobrovolsky"
  - label: "L'Aquila 2009 b-value"
    value: "1.067 -> 0.736 (p = 0.0042)"
    dim: "Mar 31 cutoff 0.731 (p = 0.0092); ML-only 0.853 (p = 0.048)"
  - label: "21-yr Rule 3 base rate"
    value: "PPV 20% (1/5), FAR 80%"
    dim: "0/4 leave-L'Aquila-out; misses 2016 Amatrice Mw 6.0"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab AI audited (Opus 5.6 + GPT-6.3 Astra + Fable 5.2)"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/laquila-2009-radon-foreshock-forensics-2026/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Forecast skill score of each radon station"
    line: {"at": 0, "label": "No skill"}
    rows:
      - "CTTR"
      - "CMPL"
      - "FRME"
      - "MURB"
      - "NRCA"
      - "SSFR"
    series:
      - label: "Raw radon"
        values: [-0.036, 0.1064, -0.0107, -0.0453, 0.1112, 0.0109]
      - label: "Season and weather removed"
        values: [-0.0211, 0.1283, 0.2379, 0.0794, 0.0088, -0.0463]
  earth_map:
    points:
      - {lat: 42.35, lon: 13.38, label: "L'Aquila 2009 Mw 6.1 (INGV 1895389)"}
      - {lat: 42.70, lon: 13.23, label: "Amatrice 2016 Mw 6.0 (no M>=4 foreshock)"}
    footprints:
      - {label: "Central Apennines 21-yr ISIDe scan box", lat_min: 41.5, lat_max: 43.5, lon_min: 12.5, lon_max: 14.2}
    caption: "Central Apennines 21-year INGV ISIDe seismic scan box (257,387 earthquakes) and the two independent M >= 5.9 sequences."
reproduce:
  command: "python3 scripts/analyze_iron_radon_molchan.py && python3 scripts/analyze_laquila_2009.py && python3 scripts/analyze_apennines_21yr_ppv.py"
  files:
    - path: findings/code/laquila-2009-radon-foreshock-forensics-2026/comparison.csv
      label: The numbers in the chart
    - path: findings/code/laquila-2009-radon-foreshock-forensics-2026/iron_radon_molchan.csv
      label: Station-level Molchan Area Skill Scores for INGV IRON
  repo: "https://github.com/rpinho/earth/tree/main/laquila_2009_radon_forensics_2026"
  data_inputs: "INGV FDSNWS ISIDe seismic catalogs (2005-2026, 257,387 earthquakes), INGV IRON radon network (Figshare DOI 10.6084/m9.figshare.27292554.v1), MN.AQU 100 Hz HHZ miniSEED waveforms, and Open-Meteo Historical Weather API."
credit:
  observed_by: "Istituto Nazionale di Geofisica e Vulcanologia (INGV ISIDe & IRON) and Open-Meteo"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho), with AI research agents"
data:
  source: "INGV ISIDe (2005-2026), INGV IRON (2009-2021, Figshare 27292554), MN.AQU waveforms, and Open-Meteo."
  release: "v1.0 (DOI 10.5281/zenodo.25717423)"
  license: "INGV ISIDe/IRON and repository scripts/figures are CC BY 4.0."
  usage_rules: "Only derived station-level Molchan ASS values are attached here. Full scripts and audit outputs are archived at Zenodo DOI 10.5281/zenodo.25717423."
known_check:
  date: "2026-12-28"
  sources:
    - "Jordan et al. (2011) ICEF Report, Cicerone et al. (2009), Plastino et al. (2010), Woith (2015)"
    - "INGV IRON dataset publication (Nature Scientific Data 2025, DOI 10.1038/s41597-025-04735-0)"
  result: "Prior reviews critiqued Giuliani's 2009 claims qualitatively; this audit adds a causal Molchan and calendar-shift evaluation of the 2009 to 2021 INGV IRON dataset paired with a 21-year Central Apennines foreshock-rule base-rate audit."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Two narratives dominate debate over the 2009 L'Aquila earthquake: that radon gas predicted it, or that nothing unusual appeared in the seismic catalog beforehand. Auditing 15,561 station-days of Italy's official INGV IRON radon network finds no generalizable forecasting skill, while auditing 257,387 Central Apennines earthquakes over 21 years shows that L'Aquila did exhibit a measurable pre-mainshock b-value drop by March 31, yet applying that exact signature across 21 years yields an 80% false-alarm rate and misses the 2016 Amatrice disaster.

## Introduction

On April 6, 2009, an Mw 6.1 (USGS Mw 6.3) earthquake struck L'Aquila, Italy, eight days after a public radon warning for Sulmona (~55 km away) and six days after an Mw 4.0 foreshock. We tested both radon-precursor skill across the post-2009 INGV IRON monitoring network and the operational false-alarm rate of L'Aquila's foreshock signature across 21 years of Central Apennines seismicity.

## Methods

In Track 1, we paired 7 long-running Central Apennines INGV IRON stations (15,561 observed radon days, 2009 to 2021) with Open-Meteo daily meteorological covariates and expanding-window causal Ridge detrending, scoring 14-day causal alarms against declustered `M >= 4.0` (100 km) and Dobrovolsky-radius earthquakes via exact Molchan Area Skill Scores (`ASS`) and up to 2,000 calendar-day circular shifts preserving missing-data gaps. In Track 2, we audited 8,937 L'Aquila 2008 to 2009 earthquakes, 40/40 origin-aligned 100 Hz `MN.AQU HHZ` waveforms, and 257,387 Central Apennines earthquakes (2005 to 2026) using strictly fixed causal daily checkpoints `[t0, t0+7d]` outside active `M >= 5.5` aftershock zones.

## Results

Seasonal harmonics and weather explained up to 59.9% of out-of-sample `log1p(Rn)` variance (6-station mean 35.5%). Raw radon passed BH-FDR at 0/6 stations (mean `ASS = +0.0227`), and Dobrovolsky scaling passed at 0/7 stations (mean `ASS = -0.0268`). For detrended 100 km targets, 5/6 stations were null (`CTTR`, 10.9 km from Amatrice, scored `ASS = -0.0211`, `p = 0.614`), while the lone unconditional BH-FDR pass (`FRME`, `n = 5` post-gap target days after a 13-month temperature outage) failed fixed-target-count circular-shift FDR (`p_fixed_k = 0.036`, `q = 0.216`), raw testing (`p = 0.567`), and Dobrovolsky testing (`q = 0.448`). Retrospectively at L'Aquila, discrete MLE `b`-value (`M >= 1.5`) dropped from `1.067` to `0.736` after March 30 (`p = 0.0042`; `0.731` by the March 31 16:30 UTC Commission cutoff, `p = 0.0092`; weakening to `0.853`, `p = 0.0478` on `ML`-only and `p = 0.099` at `M_c = 1.8`). Across 21 years (2005 to 2026), L'Aquila's full signature (Rule 3: 90-day swarm `>= 30` + `M >= 4.0` + `<= 5 km` clustering + `b < 0.90`) triggered 5 episodes: 1 in-sample hit (L'Aquila) and 4 false alarms with zero `M >= 5.5` quake (`PPV = 20.0%`, 95% CI 0.5% to 71.6%, `FAR = 80.0%`, `0/4` leave-L'Aquila-out), while missing 2016 Amatrice (`Mw 6.0`, recall 50%).

## Discussion

Because IRON began operating in late 2009 and per-station target counts are small (3 to 27 days), Track 1 demonstrates absence of reliable network-wide skill rather than a mathematical impossibility proof. In Track 2B, only 2 independent `M >= 5.9` Central Apennines sequences occurred in 21 years, leaving wide binomial intervals, and post-March-30 rate decay (28.9 to 12.3/day) overlapped ordinary Omori aftershock decay. Prospective multi-decade testing of probabilistic Operational Earthquake Forecasting models rather than deterministic alarm rules is needed. This study was directed by Ricardo Pinho with AI research agents and cross-lab AI auditing (Zenodo DOI 10.5281/zenodo.25717423).
