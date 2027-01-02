---
id: "planetary-multimessenger-tomography-2027"
name: "Planetary Multi-Messenger Solar-Ionosphere-Ground Tomography Across 4 Solar Cycle 25 Storms (2024-2025)"
batch_count: 4
short_description: "5 keyless networks across 4 G4/G5 storms quantify ICME drag (1.44x), cosmic-ray lag (+165m), and MLAT bias"
claim: "Stitching 100% keyless calibrated time series from 5 independent global physical hardware networks (NOAA GOES-16 XRS, e-CALLISTO solar radio spectrometers, NASA SPDF High-Res OMNI L1, NMDB cosmic-ray neutron monitors, and 12 INTERMAGNET vector magnetometers) across 4 major Solar Cycle 25 storms (Mar 2024 G4, May 2024 G5 Gannon, Oct 2024 G4, Jan 2025 G4) recovers a 4-stage propagation chain: e-CALLISTO bursts up to 310.13 sigma within +/-11.7 min of GOES X-ray peaks, heliospheric ICME aerodynamic drag of 1.239x to 1.944x (mean 1.439x), ring-current SYM-H lagging L1 Ey_south by median +100.0 min and NMDB Forbush decreases lagging SYM-H by median +165.0 min (r = 0.6507 to 0.8411, 0/500 AR(1) null exceedances), and 0.0 min hemispheric conjugate synchrony with persistent N/S |dH/dt| ratios > 1.0 (1.243x to 1.573x) explained by IGRF dipole latitude (MLAT) offset relative to the auroral oval."
claim_type: "new discovery"
kind: "multi-sensor-analysis"
topic: "atmosphere"
subjects:
  - "Geomagnetic activity"
  - "Geomagnetic storm category"
  - "Ionosphere/magnetosphere dynamics"
  - "Cosmic rays"
categories:
  - "geophysics"
  - "sensor-records"
  - "atmospheric-sensing"
status: "candidate"
vouched_by: null
location: "public"
region: "Global ground-based and spaceborne observatory networks (12 INTERMAGNET stations, 6 NMDB neutron monitors, e-CALLISTO, GOES-16, L1 OMNI)"
location_reason: "Only public permanent geophysical observatories and spaceborne solar-wind monitors are referenced."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  cutout: null
  figure: "findings/assets/planetary-multimessenger-tomography-2027/figure.webp"
  figure_caption: "Four-stage solar-to-ground propagation tomography across four Solar Cycle 25 G4/G5 geomagnetic storms stitched from 5 keyless hardware networks."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2024-03-22", "2025-01-03"]
identifiers:
  - "NOAA GOES-16 XRS"
  - "NASA SPDF OMNI"
  - "INTERMAGNET HAPI 3.1"
  - "NMDB"
  - "e-CALLISTO"
summary_rows:
  - label: "Networks & Storms"
    value: "5 keyless hardware networks · 4 G4/G5 storms"
    dim: "Mar 2024 G4, May 2024 G5 (-518 nT), Oct 2024 G4 (-390 nT), Jan 2025 G4 (-239 nT)"
  - label: "Sun -> L1 ICME Drag"
    value: "1.239x to 1.944x (mean 1.439x)"
    dim: "32.68-37.77 h transit; e-CALLISTO bursts up to 310.13 sigma within +/-11.7m of GOES"
  - label: "L1 -> SYM-H -> Forbush Lag"
    value: "+100.0m (Ey->SYM-H) · +165.0m (SYM-H->FD)"
    dim: "All 4 FD lags positive (r = 0.651-0.841; 0/500 AR(1) null pairs >= 0.65)"
  - label: "N/S |dH/dt| & MLAT Bias"
    value: "N/S = 1.243x-1.573x (0.0m lag)"
    dim: "ABK (+66.31 MLAT, peak oval) vs MAW (-73.01 MLAT) & SBA (-79.12 MLAT, polar cap)"
  - label: "Bootstrap & Null Calibration"
    value: "98.5% empirical 95% CI coverage (200 trials)"
    dim: "Lag bias -1.50m, RMSE 45.20m; red-teamed by GPT-6.3 Astra (v2)"
reproduce:
  command: "python3 src/fetch_data.py && python3 src/analyze_tomography.py && python3 src/build_reports.py"
  files: []
  repo: "https://github.com/rpinho/earth/tree/main/planetary_multimessenger_tomography_2027"
  data_inputs: "NOAA GOES-16 XRS L2 (1-min), e-CALLISTO FITS dynamic spectra (0.25-s), NASA SPDF High-Res OMNI (1-min), NMDB 6 stations (10-min), INTERMAGNET HAPI 3.1 12 stations (1-min)."
credit:
  observed_by: "NOAA/NCEI GOES, e-CALLISTO Network, NASA SPDF/OMNI, NMDB Neutron Monitor Database, INTERMAGNET"
  measured_by: "Ricardo Pinho (@rpinho) with AI-assisted analysis and GPT-6.3 Astra cross-lab red-team audit"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  source: "NOAA GOES-16 XRS, e-CALLISTO, NASA SPDF High-Res OMNI, NMDB, and INTERMAGNET HAPI 3.1 public archives (2024-2025)."
  release: "Accessed 2027-01-02; archived in rpinho/earth"
  license: "Public scientific archives (NOAA/NASA US public domain; NMDB/INTERMAGNET/e-CALLISTO open scientific attribution); derived code and outputs CC-BY-4.0."
  usage_rules: "Full deterministic fetcher, analysis pipeline, raw/processed datasets, and audit logs archived in rpinho/earth."
known_check:
  date: "2027-01-02"
  sources:
    - "Solar Cycle 25 Gannon Superstorm (May 2024) space weather literature"
    - "IGRF-13/14 centered dipole coordinate conventions"
  result: "Provides an end-to-end 100% keyless 5-network reproducible benchmark across 4 G4/G5 storms with AR(1) bootstrap calibration and quantitative demonstration of geographic vs geomagnetic MLAT bias in N/S |dH/dt| hazard comparisons."
reported_to: "GitHub (rpinho/earth)"
community_contact: null
---

## Plain-language summary

We stitched five independent, completely open physical sensor networks spanning from the Sun to Earth's surface (spaceborne X-ray monitors, ground solar radio telescopes, L1 solar-wind spacecraft, cosmic-ray neutron monitors, and vector magnetometers) across four major 2024-2025 geomagnetic storms. The unified dataset tracks solar eruptions end-to-end and shows why matching northern and southern magnetometers by geographic latitude systematically biases ground geomagnetic-hazard (`|dH/dt|`) comparisons unless stations are paired in geomagnetic dipole latitude (`MLAT`).

## Introduction

Space-weather storms couple solar flares, coronal mass ejections, magnetospheric ring currents, galactic cosmic-ray modulation, and ground geomagnetically induced currents across vastly different timescales. Reproducibly quantifying cross-network lags and hemispheric ground-hazard asymmetries requires objective shock timing, autocorrelation-calibrated statistics, and strict data-coverage gating.

## Methods

We fetched 1-minute NOAA GOES-16 XRS fluxes, 0.25-second e-CALLISTO FITS radio spectrograms, 1-minute NASA SPDF High-Res OMNI L1 solar wind and `SYM-H`, 10-minute NMDB cosmic-ray count rates across 6 rigidity cutoffs (`0.10-8.28 GV`), and 1-minute INTERMAGNET HAPI 3.1 vector magnetograms across 12 observatories (`DRV` returned HTTP 400). Cross-correlation lags were calibrated with 200 synthetic AR(1) injection-recovery trials (`phi = 0.90`, `98.5%` empirical 95% CI coverage, `-1.50 min` bias) and 500 uncoupled AR(1) null trials (`r_99 = 0.4580` for `+/-36` bins, `0.4984` for `+/-72` bins). Ground `|dH/dt|` ratios enforced a `>= 75%` 36-hour post-shock coverage gate plus exact common-minute matching.

## Results

1. **Photon synchronization:** e-CALLISTO bursts up to `310.13 sigma` (May 10) and `298.53 sigma` (Oct 9) match GOES-16 `X1.1-X3.9` peaks within `+/-11.7 min`.
2. **Heliospheric drag:** Flare-to-L1-shock transits (`32.68-37.77 h`, ballistic `1100.3-1271.4 km/s`) exceed peak in-situ L1 speeds (`578.8-1025.9 km/s`) by `1.239x-1.944x` (mean `1.439x`).
3. **Ring current & Forbush decrease:** `SYM-H` (peaking at `-518.0 nT` in May 2024) lags L1 `Ey_south` by `+40` to `+150 min` (median `+100.0 min`; `r = 0.6445-0.8357` in 3 sustained-sheath storms), while NMDB Forbush decreases lag `SYM-H` by `+20` to `+310 min` (median `+165.0 min`, `r = 0.6507-0.8411`, `0/500` null pairs `>= 0.65`). Rigidity scaling yields `R^2 = 0.8006-0.9260` (`gamma_app = 0.113-0.249`, flattened by mountain-altitude stations `JUNG` and `MXCO`).
4. **Hemispheric geometry confounder:** High-latitude `N/S` envelopes synchronize at `0.0 min` lag (`r = 0.3845-0.7964`), yet `N/S` RMS `|dH/dt|` stays `> 1.0` in all 4 seasons (`1.243x-1.573x`, including Southern summer solstice `1.499x` complete / `1.245x` common-minute) because `ABK` (`+66.31 deg MLAT`) sits inside the peak auroral electrojet oval while `MAW` (`-73.01 deg`) and `SBA` (`-79.12 deg`) lie poleward into the polar cap.

## Discussion

An independent cross-lab red-team audit (`GPT-6.3 Astra`) caught two v1 P0 defects (an early March 2024 shock pick and a January 2025 `MAW` year-boundary data gap at `19.0%` coverage), both fixed via objective shock scoring, strict `>= 75%` coverage gating, and programmatic JSON-to-Markdown report generation. Three of four conservative single-storm 95% CIs on `SYM-H -> FD` lag span zero, so the directional consistency across all 4 independent storms is reported transparently alongside full bootstrap bounds. Not externally peer-reviewed.
