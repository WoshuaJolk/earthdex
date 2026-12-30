---
id: "florida-bluetopo-blue-holes-audit-2026"
name: "NOAA BlueTopo audit of West Florida Shelf and Pourtales Terrace submarine depressions"
batch_count: 9
short_description: "57 NOAA BlueTopo tiles miss known West Florida Shelf blue holes and isolate 7 ambiguous Pourtales Terrace depressions"
claim: "Auditing 57 public NOAA OCS BlueTopo bathymetry tiles (946.6 MB) across all three native bands (elevation, uncertainty, survey provenance) shows public BlueTopo fails to resolve known West Florida Shelf blue holes (Amberjack Hole, Green Banana, Jewfish Sink) due to 1950s interpolated smooth sheets and 4 m lidar limits, while modern Pourtales Terrace multibeam reproduces Marathon Sinkhole (61.0 m) and isolates 9 real depressions (C1-C9, 14.8-68.1 m), of which cross-lab red-teaming kills 2 as scour moats and leaves 7 karst-or-scour ambiguous (0 verified new karst)."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
  - "Bathymetry/seafloor topography"
  - "Karst landscape"
  - "Sinkholes (dolines) (Solid Earth)"
categories:
  - "sonar"
  - "lidar"
status: "candidate"
vouched_by: null
location: "public"
region: "West Florida Shelf and Pourtales Terrace, Straits of Florida"
location_reason: "All coordinates are public NOAA OCS BlueTopo seafloor bathymetry and published USGS/NOAA calibration sites in federal waters; no archaeological sites, wrecks, or terrestrial caves are disclosed."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: 24.7739
  lon_deg: -80.4198
  uncertainty_m: 100
observed_dates: ["2011-09-01", "2026-12-24"]
identifiers:
  - "NOAA OCS BlueTopo (57 tiles, scheme 2026-12-24)"
  - "NOAA Ship Nancy Foster W00424 / W00406"
  - "USGS Field Activities 2019-328-FA & 2020-317-FA"
summary_rows:
  - label: "WFS calibration gap"
    value: "0/3 known holes resolved"
    dim: "Amberjack & Green Banana sit on 1950s smooth sheets"
  - label: "Marathon control"
    value: "61.0 m measured vs 61 m pub."
    dim: "NOAA Ship Nancy Foster W00424 modern multibeam"
  - label: "Pourtales sweep (1,095 raw)"
    value: "9 real depressions (C1-C9)"
    dim: "14.8 to 68.1 m relief at 206 to 263 m water depth"
  - label: "Red-team verdict"
    value: "0 verified new karst"
    dim: "2 scour moats killed (C6, C8); 7 karst-or-scour ambiguous"
  - label: "Top follow-up targets"
    value: "C1 (68.1 m) & C4 (31.4 m)"
    dim: "C4 aspect 1.15, 29.0 m escape closure"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab GPT-6.3 Astra raw-GeoTIFF verification"
viewer_data:
  plot:
    made_from: {"file": "findings/code/florida-bluetopo-blue-holes-audit-2026/pourtales_depressions.csv", "x": "cand_idx", "y": ["relief_16m_m", "escape_closure_min_m"]}
    mode: "scatter"
    x_label: "Pourtales Terrace modern-multibeam depression (C1 to C9)"
    y_label: "Depth metric (m)"
    series:
      - label: "16 m background-referenced relief (m)"
        style: points
        points:
          [[1, 68.1], [2, 56.5], [3, 58.3], [4, 31.4], [5, 28.8], [6, 31.2], [7, 21.9], [8, 23.0], [9, 14.8]]
      - label: "Minimum escape closure (m)"
        style: points
        points:
          [[1, 19.6], [2, 12.3], [3, 40.7], [4, 29.0], [5, 19.2], [6, 18.3], [7, 18.3], [8, 7.8], [9, 13.7]]
  earth_map:
    points:
      - {lat: 27.2874, lon: -83.1603, label: "Amberjack Hole USGS control (unresolved in BlueTopo)"}
      - {lat: 27.1371, lon: -83.4399, label: "Green Banana USGS control (unresolved in BlueTopo)"}
      - {lat: 24.2559, lon: -80.9053, label: "Marathon Sinkhole control (61.0 m resolved)"}
      - {lat: 24.7739, lon: -80.4198, label: "C1 top follow-up target (68.1 m, karst/scour ambig.)"}
      - {lat: 24.7445, lon: -80.4433, label: "C4 top follow-up target (31.4 m, aspect 1.15)"}
    caption: "West Florida Shelf calibration controls (unresolved in legacy BlueTopo) and Pourtales Terrace modern-multibeam controls and follow-up targets."
reproduce:
  command: "python3 scripts/download_tiles.py && python3 scripts/multiscale_karst_audit.py && python3 scripts/astra_redteam.py"
  files:
    - path: findings/code/florida-bluetopo-blue-holes-audit-2026/pourtales_depressions.csv
      label: Native 16 m relief and escape closure for C1-C9
  repo: "https://github.com/rpinho/ocean/tree/main/blue_holes_2026"
  data_inputs: "57 public NOAA Office of Coast Survey (OCS) BlueTopo GeoTIFF + .aux.xml RAT tiles (AWS S3 noaa-ocs-nationalbathymetry-pds, scheme 2026-12-24), USGS Field Activities 2019-328-FA and 2020-317-FA, and Reed et al. (2005) Pourtales controls."
credit:
  observed_by: "NOAA Office of Coast Survey (BlueTopo, NOAA Ship Nancy Foster) and USGS"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho), with AI research agents"
data:
  source: "NOAA OCS BlueTopo (57 tiles, 946.6 MB, AWS S3) and USGS/Reed et al. (2005) calibration controls."
  release: "Tile scheme 2026-12-24 (rpinho/ocean/blue_holes_2026)"
  license: "NOAA BlueTopo and USGS datasets are US public domain; repository scripts and audit reports are CC BY 4.0."
  usage_rules: "Only derived native 16 m relief and escape closure metrics for C1-C9 are attached here. Full reproduction scripts and GPT-6.3 Astra verification outputs are in rpinho/ocean/blue_holes_2026."
known_check:
  date: "2026-12-26"
  sources:
    - "Reed et al. (2005) on Marathon and Jordan Sinkholes, Pourtales Terrace"
    - "2011 FLoSEE II Leg 2 ROV control Kraken 2-19 (-247.8 m, 48.5 m relief interpreted as Florida Current scour)"
    - "USGS Field Activity records 2019-328-FA (Amberjack Hole) and 2020-317-FA (Green Banana)"
  result: "Known WFS holes and Pourtales controls are documented; we found no prior Band-3 provenance-audited BlueTopo sweep quantifying both the WFS 1950s smooth-sheet coverage gap and native-16 m escape-closure verdicts on Pourtales Terrace."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We audited 57 public NOAA BlueTopo seafloor elevation tiles across the West Florida Shelf and Pourtales Terrace to test whether public national bathymetry resolves submarine karst blue holes. Known shallow West Florida Shelf blue holes (Amberjack Hole, Green Banana, Jewfish Sink) are invisible in BlueTopo because those tiles rely on interpolated 1950s smooth sheets or 4 m lidar, while modern multibeam on the Pourtales Terrace resolves 9 real deep depressions that remain ambiguous between karst collapse and Florida Current scour without submersible inspection.

## Introduction

NOAA's BlueTopo national bathymetry mosaic combines modern multibeam sonar, airborne lidar, and legacy hydrographic smooth sheets in a single grid. Searching it for submarine sinkholes without auditing Band-3 survey provenance risks mistaking survey seams for karst or assuming absence of evidence means absence of sinkholes. We calibrated BlueTopo against five known Florida blue holes and swept 57 tiles (946.6 MB) under strict provenance filters.

## Methods

We downloaded 57 NOAA OCS BlueTopo tiles (4 m, 8 m, and 16 m grids) spanning the West Florida Shelf and Florida Keys / Pourtales Terrace, auditing Band 1 (elevation), Band 2 (vertical uncertainty), and Band 3 (contributor survey ID linked to `.tiff.aux.xml` Raster Attribute Tables). After verifying five known controls (catching 34.7 km and 51.5 km Wikipedia coordinate errors against official USGS records), we filtered 1,095 raw closed depressions to modern full-coverage multibeam (`>= 95%` inside and outside the rim, diameter `>= 40 m`, drop `>= 10 m`), and ran independent native 16 m lattice verification with `GPT-6.3 Astra`.

## Results

Public BlueTopo failed to resolve 0/3 known West Florida Shelf holes: Amberjack Hole (`27.2874 N, -83.1603 W`, 0.50 m local drop) and Green Banana (`27.1371 N, -83.4399 W`, 1.24 m drop) sit on interpolated 1950s smooth sheets (`H07793.interpolated`, `H08013.interpolated` with <10 real sounding cells per 4 km2), and Jewfish Sink's 4.6 m shaft is unresolved in 2020 4 m lidar. Conversely, modern *Nancy Foster* multibeam (`W00424`) reproduced Marathon Sinkhole's published 61 m relief (61.0 m measured) and isolated 9 real seafloor depressions (`C1`-`C9`, 14.8 to 68.1 m relief at 206 to 263 m depth). Independent native-16 m auditing confirmed 0 artifact kills, killed 2 as Florida Current scour moats (`C6`, `C8`), and classified 7 (`C1`-`C5`, `C7`, `C9`) as `REAL_KARST_OR_SCOUR_AMBIGUOUS`, yielding 0 verified new karst discoveries with `C1` (68.1 m drop) and `C4` (31.4 m drop, aspect 1.15, 29.0 m escape closure) as top follow-up targets.

## Discussion

Because a nearby ROV control (`Kraken 2-19`, -247.8 m) exhibits 48.5 m relief and 32.2 deg walls interpreted as Florida Current scour, bathymetry alone cannot certify karst collapse on the Pourtales Terrace. Acquiring sub-bottom chirp seismic profiles and ROV visual/backscatter surveys over `C1` and `C4` would distinguish collapsed carbonate strata from current-scour unconformities. This study was directed by Ricardo Pinho with AI research agents and independent raw-GeoTIFF red-teaming by GPT-6.3 Astra (`rpinho/ocean/blue_holes_2026`).
