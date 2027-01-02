---
id: "bolide-seafloor-cross-correlator-2027"
name: "Global Bolide Airburst and Deep-Sea Hydrophone / Seismic Cross-Correlator (CNEOS, GMN, Raspberry Shake, EarthScope, NSF OOI)"
batch_count: 5
short_description: "4 keyless networks recover 4/4 CNEOS bolides (p_MC = 0.00010), veto a GMN fireball, and audit OOI hydrophones"
claim: "Combining four keyless Tier-A physical sensor networks (NASA CNEOS / GMN optical bolide catalogs, citizen Raspberry Shake and Boom microbarographs, EarthScope/IRIS broadband seismic and CTBTO infrasound arrays, and NSF OOI cabled seafloor hydrophones) with a gap-gated, site-grouped 3rd-largest order-statistic vespagram (T_3rd), signed array cross-correlation, and 10,000-trial off-event Monte Carlo null calibration recovers 4/4 recent North American CNEOS bolides (2026-05-30 Cape Cod, 2026-08-14 Central WA, 2025-06-26 Atlanta, 2026-03-17 Northern OH) at p_MC = 0.00010 (0/10,000 exceedances; 95% UB p < 3.0e-4) with 50 ms CTBTO wavefront triangle closure, achieves 0/100 false recoveries on blank 0.00 Pa 4-site injections (94% recovery at 1.00 Pa), cleanly rejects an uncataloged high-altitude Mojave GMN fireball (p_MC = 0.2804, array r_med = 0.244), and confirms a deep-sea null (SNR = 4.06) on NSF OOI AXBA1 (-2,607 m) for the 2022-06-07 offshore Mendocino bolide."
claim_type: "new discovery"
kind: "multi-sensor-analysis"
topic: "geology"
subjects:
  - "Meteorites"
  - "Seismic surface waves"
  - "Ocean acoustics"
  - "Atmosphere/surface interactions"
categories:
  - "seismic"
  - "sensor-records"
  - "atmospheric-sensing"
status: "candidate"
vouched_by: null
location: "public"
region: "North America and Northeast Pacific seafloor (Cape Cod MA, Central WA, Atlanta GA, Northern OH, Mojave Desert CA, Axial Seamount Base & Hydrate Summit OOI)"
location_reason: "Only public bolide atmospheric airburst coordinates and permanent public seismic/infrasound/oceanographic stations are referenced."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2027-01-02"
viewer: figure
images:
  cutout: null
  figure: "findings/assets/bolide-seafloor-cross-correlator-2027/figure.webp"
  figure_caption: "Multi-network bolide airburst recovery across 4 CNEOS positive controls, 1 rejected Mojave GMN fireball, 4-site Friedlander injection-recovery, and NSF OOI seafloor hydrophone audits."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2022-06-07", "2027-01-01"]
identifiers:
  - "NASA CNEOS"
  - "Global Meteor Network"
  - "Raspberry Shake FDSNWS"
  - "EarthScope IRIS FDSNWS"
  - "NSF OOI"
summary_rows:
  - label: "CNEOS Positive Controls"
    value: "4/4 confirmed (p_MC = 0.00010 each)"
    dim: "Cape Cod (1.10 kt), Central WA (0.13 kt, CTBTO 50 ms closure), Atlanta (0.48 kt), OH (0.37 kt)"
  - label: "Uncataloged GMN Mojave"
    value: "Cleanly rejected (p_MC = 0.2804)"
    dim: "2027-01-01 HtEnd = 69.4 km, 3.24e-3 kg · T_3rd = 0.629 · IM.I57US r_med = 0.244"
  - label: "4-Site Injection-Recovery"
    value: "0/100 blank (0.00 Pa) · 94/100 at 1.00 Pa"
    dim: "Friedlander N-wave pulses injected into 27 real quiet HDF/BDF traces (0.071 s RMSE)"
  - label: "NSF OOI Seafloor Hydrophones"
    value: "AXBA1 (-2,607 m) & HYS14 (-775 m)"
    dim: "2022-06-07 offshore Mendocino (597.3 km): SNR = 4.06 null; 0.54-0.56 HDH-HHZ ambient microseism"
  - label: "Independent Audit"
    value: "Red-teamed by GPT-6.3 Astra (6 fixes)"
    dim: "Gap QC <= 1%, site-grouped T_3rd, full-trace off-event MC, broadband 0.08-4.0 Hz yields"
reproduce:
  command: "python3 bolide_correlator.py && python3 make_figure.py"
  files: []
  repo: "https://github.com/rpinho/earth/tree/main/bolide_seafloor_cross_correlator_2027"
  data_inputs: "NASA CNEOS Fireball API (197 bolides), Global Meteor Network monthly trajectory summary, Raspberry Shake FDSNWS (AM HDF/EHZ), EarthScope/IRIS FDSNWS (UW/N4/NE/US/OH/CI/CC/IM/OO)."
credit:
  observed_by: "NASA/JPL CNEOS, Global Meteor Network, Raspberry Shake citizen network, EarthScope/IRIS, CTBTO IMS, NSF Ocean Observatories Initiative"
  measured_by: "Ricardo Pinho (@rpinho) with AI-assisted analysis and GPT-6.3 Astra cross-lab red-team audit"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  source: "NASA CNEOS, GMN, Raspberry Shake FDSNWS, and EarthScope/IRIS FDSNWS (including CTBTO IM and NSF OOI) public waveform archives (2022-2027)."
  release: "Accessed 2027-01-02; archived in rpinho/earth"
  license: "Public scientific waveform and catalog archives; derived scripts and outputs CC-BY-4.0."
  usage_rules: "Full reproducible pipeline, JSON results, and figure generator archived in rpinho/earth."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA CNEOS Fireball Catalog; Global Meteor Network"
    - "Ens et al. (2012) & Silber et al. (2025) infrasound bolide yield scaling"
  result: "Demonstrates a 100% keyless 4-network bolide cross-correlator with site-grouped T_3rd order statistics, 4-site blank-controlled injection-recovery, and pre/post seafloor coherence controls."
reported_to: "GitHub (rpinho/earth)"
community_contact: null
---

## Plain-language summary

We built a completely keyless cross-correlator that links optical meteor catalogs with citizen Raspberry Shake microbarographs, EarthScope broadband seismometers, CTBTO infrasound arrays, and NSF Ocean Observatories Initiative deep-sea hydrophones. The system recovers 4/4 recent North American CNEOS bolides at `p_MC = 0.00010`, cleanly rejects a high-altitude Mojave fireball that spoofed a naive single-array stack, and audits deep-sea hydrophone coupling at 2,607 m depth.

## Introduction

Detecting atmospheric bolide airbursts across heterogeneous citizen and professional sensor networks is vulnerable to local wind gusts, multi-element array vote-stuffing, silent data gaps, and short-window null biases. We designed a site-grouped, gap-gated cross-correlator calibrated against real pre-event background noise and tested it on both continental airbursts and an offshore Pacific bolide.

## Methods

Channels failing strict gap QC (`> 1%` missing samples, rejecting `CC.PALI.BDF` and `AM.R9203.HDF`) are excluded prior to filtering. Co-located `BDF+HHZ` sites and multi-element arrays (`IM.I56US`, `IM.I57US`) count as one independent site group each, scored by the 3rd-largest site statistic (`T_3rd`) against 10,000 off-event full-trace Monte Carlo shifts. Synthetic Friedlander N-wave pulses (`0.00` to `1.00 Pa`) are injected into 27 real quiet `HDF`/`BDF` traces across 4-site networks (`100` trials per amplitude).

## Results

- **4/4 CNEOS Positive Controls Confirmed (`p_MC = 0.00010`):** `2026-05-30` Cape Cod (`1.10 kt`, citizen `AM.R11C3` `34.1 Pa` matching EarthScope `N4.L64A` `5.94 Pa`), `2026-08-14` Central WA (`0.13 kt`, CTBTO `IM.I56US` median pairwise `r = 0.851` with `50 ms` triangle closure residual plus 5 citizen `HDF` detections at `SNR = 137-335`), `2025-06-26` Atlanta (`0.48 kt`), and `2026-03-17` Northern OH (`0.37 kt`). Matched `1.0-5.0 Hz` co-located air-to-ground coupling reaches `|r| = 0.700-0.754` (`lag = +0.08 s`).
- **Uncataloged GMN Mojave Null (`2027-01-01`):** High-altitude (`69.4 km`), low-mass (`3.24e-3 kg`) fireball `20270101130844_FyzGP` is cleanly rejected (`T_3rd = 0.629`, `p_MC = 0.2804`, `IM.I57US r_med = 0.244`).
- **Injection-Recovery:** `0/100` (`0.0%`) false recoveries at `0.00 Pa` blank control, rising monotonically to `45%` at `0.10 Pa`, `79%` at `0.20 Pa`, and `94%` (`0.071 s` RMSE) at `1.00 Pa`.
- **NSF OOI Seafloor Hydrophones:** Equal-duration pre/post `200 s` checks prove the `0.536-0.564` `HDH-HHZ` coherence (`0.2-1.0 Hz`) at `OO.AXBA1` (`-2,607.2 m`) is steady ambient Rayleigh-wave microseism coupling, and the `2022-06-07` offshore Mendocino bolide (`0.099 kt`, `597.3 km`) yields a clean deep-sea null (`SNR = 4.06`).

## Discussion

An independent cross-lab red-team audit (`GPT-6.3 Astra`) caught six v1 flaws (short-window MC null ceiling, array vote-stuffing, silent gap interpolation, filter-clipped yield periods, missing blank injection control, and OOI retry/coherence controls), all fixed and re-verified in v2. Not externally peer-reviewed.
