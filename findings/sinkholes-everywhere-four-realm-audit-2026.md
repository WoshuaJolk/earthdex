---
id: "sinkholes-everywhere-four-realm-audit-2026"
name: "Four-realm sinkhole and void audit (USGS LiDAR, NOAA BlueTopo, FAA PIREPs, Gaia/SDSS)"
batch_count: null
short_description: "Real-data audit across land, ocean, air, and space exposes severe observational biases and reverses US turbulence ranks"
claim: "Auditing primary public datasets across four realms shows 5 USGS 1 m LiDAR tiles yield 0 newly certified karst discoveries (34.5% of blind leads suburban/pond-adjacent), 44 Wave-2 NOAA BlueTopo tiles reject 501/502 depressions via provenance/rim-seam gates leaving 1 rim-safe survivor (West PR, 23.57 m), normalizing 3.34M CONUS FAA PIREPs drops raw #1 Denver (7.85/1k) to #7 behind Los Angeles (17.38/1k; Banning Pass 76.04/1k), and Gaia DR3 dark nebulae drop optical star counts 93.2-99.5% by dust while BOSS DR12 cosmic voids span 508.3 Mly median."
claim_type: "confirmation"
kind: "landform"
topic: "geology"
subjects:
  - "Sinkholes (dolines) (Land surface)"
  - "Karst landscape"
  - "Turbulence (Wind dynamics)"
categories:
  - "lidar"
  - "sonar"
  - "sensor-records"
status: "multi-source"
vouched_by: null
location: "public"
region: "Florida, Kentucky, Puerto Rico shelf, and CONUS airspace"
location_reason: "All coordinates are public state/national parks, public NOAA BlueTopo seafloor tiles, and FAA ARTCC air-traffic regions; zero private caves, fossils, or archaeological sites are disclosed."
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
observed_dates: ["2024-01-01", "2026-12-27"]
identifiers:
  - "DOI:10.5281/zenodo.25704218"
  - "USGS 3DEP 1m LiDAR (5 tiles, 401.54 km2 valid)"
  - "NOAA OCS BlueTopo (101 tiles, 1.78 GB)"
  - "IEM FAA PIREPs (3,666,201 valid, 2024-2026)"
summary_rows:
  - label: "Land (5 USGS 1 m tiles)"
    value: "Devil's Millhopper 33.78 m"
    dim: "10/29 blind leads suburban/pond; 0 certified new karst"
  - label: "Ocean (101 BlueTopo tiles)"
    value: "501/502 rejected (99.8%)"
    dim: "1 rim-safe Wave-2 survivor: West PR 23.57 m (karst/scour ambig.)"
  - label: "Air (3.34M CONUS PIREPs)"
    value: "ZLA #1 (17.38/1k) vs ZDV #7"
    dim: "Banning Pass 76.04/1k (12.7x box avg 5.97/1k)"
  - label: "Space (Gaia DR3 + BOSS)"
    value: "Barnard 68 99.45% star drop"
    dim: "SDSS DR7 median 150.2 Mly; BOSS DR12 median 508.3 Mly"
  - label: "Specialist review"
    value: "None yet"
    dim: "3-model court (Opus 5.6 + GPT-6.3 Astra + Fable 5.2 ACCEPT_WITH_CAVEATS)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sinkholes-everywhere-four-realm-audit-2026/artcc_turbulence_rates.csv", "x": "rank", "y": ["sev_per_1k_pireps", "sev_per_1k_turb"]}
    mode: "scatter"
    x_label: "US ARTCC rank by rate (1=ZLA, 2=ZDC, 3=ZAB, 4=ZNY, 5=ZLC, 6=ZOA, 7=ZDV, 8=ZFW)"
    y_label: "Severe/Extreme turbulence per 1,000 PIREPs"
    series:
      - label: "SEV/EXTRM per 1,000 total PIREPs"
        style: points
        points:
          [[1, 17.38], [2, 11.82], [3, 11.69], [4, 10.74], [5, 10.54], [6, 8.64], [7, 7.85], [8, 7.33]]
      - label: "SEV/EXTRM per 1,000 turbulence PIREPs"
        style: points
        points:
          [[1, 49.99], [2, 26.84], [3, 16.73], [4, 26.80], [5, 18.26], [6, 30.89], [7, 9.74], [8, 14.47]]
  earth_map:
    points:
      - {lat: 29.71, lon: -82.39, label: "Devil's Millhopper, FL (33.78 m 1m LiDAR)"}
      - {lat: 30.32, lon: -84.35, label: "Big Dismal Sink, FL (18.78 m subaerial)"}
      - {lat: 18.05, lon: -67.41, label: "West Puerto Rico shelf survivor (23.57 m)"}
      - {lat: 33.50, lon: -116.50, label: "Banning Pass, ZLA (76.04/1k SEV PIREPs)"}
    caption: "Key public anchor locations across the Land (USGS 3DEP), Ocean (NOAA BlueTopo), and Air (FAA PIREP) realms."
reproduce:
  command: "python3 scripts/analyze_land_wave2.py && python3 scripts/analyze_ocean_wave2.py && python3 scripts/analyze_air_wave2.py && python3 scripts/analyze_space_wave2.py"
  files:
    - path: findings/code/sinkholes-everywhere-four-realm-audit-2026/artcc_turbulence_rates.csv
      label: Normalized US ARTCC severe turbulence rates (2024-2026)
  repo: "https://github.com/rpinho/earth/tree/main/sinkholes_everywhere_2026"
  data_inputs: "5 USGS 3DEP 1 m LiDAR GeoTIFFs, OpenStreetMap Overpass API, 101 NOAA OCS BlueTopo tiles, 72 half-month IEM FAA PIREP slices (2024-2026), ESA Gaia DR3 (VizieR I/355/gaiadr3), Douglass et al. (2023) SDSS DR7, and Mao et al. (2017) BOSS DR12."
credit:
  observed_by: "USGS 3DEP, OpenStreetMap, NOAA OCS BlueTopo, FAA/IEM PIREPs, ESA Gaia DR3, SDSS/BOSS collaborations"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho), with AI research agents"
data:
  source: "USGS 3DEP 1 m LiDAR, OSM Overpass, NOAA BlueTopo, IEM FAA PIREPs (2024-2026), ESA Gaia DR3, SDSS DR7, and BOSS DR12."
  release: "Wave 2 (DOI 10.5281/zenodo.25704218)"
  license: "US federal datasets are US public domain; ESA Gaia DR3 and repository scripts/figures are CC BY 4.0."
  usage_rules: "Only derived ARTCC turbulence rates are attached here. Full Wave 2 scripts, JSON outputs, and 3-model court logs are archived at Zenodo DOI 10.5281/zenodo.25704218."
known_check:
  date: "2026-12-28"
  sources:
    - "Tully et al. (2019, ApJ 880, 24) Local Void, Douglass et al. (2023) SDSS DR7, Mao et al. (2017) BOSS DR12"
    - "USGS 3DEP, Florida Geological Survey (HTTP 500 at query time), and NOAA BlueTopo documentation"
  result: "Individual realms have established literatures; this Wave-2 audit quantifies observational and reporting biases across all four primary public datasets under strict provenance and denominator normalization."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

People use "sinkhole" across land, ocean, air, and space, so we audited primary public datasets in all four realms to separate physical measurements from observational bias. Provenance and denominator controls reject 99.8% of raw seafloor depression leads, screen out a third of blind LiDAR leads as suburban basins, and reverse the US severe-turbulence map by dropping Denver from #1 raw count to #7 by rate behind Los Angeles.

## Introduction

Raw public geospatial catalogs routinely conflate physical phenomena with survey seams, urban retention ponds, and reporting volume. We audited 5 USGS 3DEP 1 m bare-earth LiDAR tiles (Florida and Kentucky), 101 NOAA OCS BlueTopo bathymetry tiles (1.78 GB), 3.67 million FAA pilot reports (2024 to 2026), and ESA Gaia DR3 / SDSS DR7 / BOSS DR12 catalogs to measure real anchor features and quantify artifact rates.

## Methods

On land, native 1 m D4 escape routing across 401.54 km2 of valid bare-earth pixels was paired with live OpenStreetMap Overpass screening (5/5 tiles HTTP 200; Florida Geological Survey returned HTTP 500 and is stored as null). In the ocean, 44 Wave-2 8 m BlueTopo tiles (Miami Terrace, Dry Tortugas, Puerto Rico/USVI) were swept uncapped with a 280 m deduplication radius and single-contributor D4 rim-seam and uncertainty gates. In the air, all 3,666,201 valid IEM FAA PIREPs (3,339,347 CONUS-box; 19,927 deduplicated SEV/EXTRM) were normalized by total and turbulence PIREP volume per ARTCC and 1x1 degree cell. In space, four Gaia DR3 dark nebulae were measured with 100%-contained control annuli alongside interior SDSS DR7 (N = 805) and BOSS DR12 (`Reff <= Dbound`, N = 1,106) voids.

## Results

On land, Devil's Millhopper measures 33.78 m (110.8 ft) full-tile D4 relief (57.9 deg max wall) and Big Dismal 18.78 m subaerial, while OSM screened 10/29 blind leads (34.5%) as suburban/pond-adjacent and 0 newly certified karst discoveries are claimed without field checks. In the ocean, strict provenance and rim-seam gates rejected 501/502 (99.8%) deduplicated >= 15 m depressions (531/532 without 280 m suppression), leaving 1 rim-safe single-survey survivor (`BF2JW2JD`, West Puerto Rico shelf, 23.57 m, u = 1.97 m, karst-or-scour ambiguous). In the air, raw #1 Denver (`ZDV`, 2,347 severe / 299,014 PIREPs = 7.85/1k) falls to #7 by rate while Los Angeles (`ZLA`) leads at 17.38/1k (CI 16.62 to 18.18; 49.99/1k turb PIREPs) and Banning Pass (`33.5 N, -116.5 E`) leads all 1x1 deg cells (`N >= 1,000`) at 76.04/1k (12.7x CONUS average). In space, dust clouds cut Gaia optical counts by 93.23% to 99.45% (Barnard 68: 4 stars in r < 1'), whereas true BOSS DR12 cosmic voids span a median 508.3 Mly (57.5% with `delta_min <= -0.80`).

## Discussion

Voluntary PIREPs underreport smooth air, so normalized rates measure severe share of pilot reports rather than hazard per flight-hour; incorporating FAA ADS-B flight-hour exposure would settle aviation rates, and ROV/sub-bottom profiling is needed to classify West Puerto Rico `BF2JW2JD`. This Wave-2 audit passed a 3-model adversarial court (Claude Opus 5.6, GPT-6.3 Astra, Claude Fable 5.2, `ACCEPT_WITH_CAVEATS`) under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25704218).
