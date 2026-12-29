---
id: "bermuda-triangle-multimodality-audit-2026"
name: "Bermuda Triangle multi-modality audit of aviation, magnetism, waves, and drift"
batch_count: null
short_description: "Four US datasets refute Bermuda Triangle aviation, compass, and wave myths while measuring rapid Gulf Stream drift"
claim: "Auditing four primary US government datasets shows the Bermuda Triangle has 59% lower offshore NTSB aviation accident density than pooled US comparison waters (1.97 vs 4.75 per 100k km2, RR = 0.4148, 95% CI 0.2458 to 0.6734), no geomagnetic anomaly (the 0-degree agonic line exited the polygon in 1964.73 and sits 737.9 miles west in 2026), and 4.2x lower >6 m wave exceedance than sampled US North Atlantic buoys (13.57 vs 56.82 hrs/10k), while Florida Current gateway drifters travel a median 95.8 miles in 72 hours (70.8% overall and 80.3% drogued exiting a 50-mile radius)."
claim_type: "null-result"
kind: "null-result"
topic: "hydrology"
subjects:
  - "Ocean currents"
  - "Significant wave height"
  - "Magnetic declination"
  - "Geomagnetism"
categories:
  - "sensor-records"
  - "geophysics"
status: "multi-source"
vouched_by: null
location: "public"
region: "Western North Atlantic (Miami, Bermuda, San Juan) and US comparison waters"
location_reason: "All coordinates are public geographic vertices, NOAA buoy stations, and broad ocean comparison regions."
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
observed_dates: ["1900-01-01", "2026-12-28"]
identifiers:
  - "DOI:10.5281/zenodo.25735566"
  - "DOI:10.25921/7ntx-z961"
  - "NOAA WMM2025 / IGRF-14"
  - "NOAA NDBC"
  - "NTSB avall.mdb"
summary_rows:
  - label: "NTSB offshore aviation"
    value: "1.97 vs 4.75 / 100k km2"
    dim: "59% lower than pooled US controls (RR = 0.415)"
  - label: "0-deg agonic line exit"
    value: "1964.73 (west of Miami)"
    dim: "2026 position: 91.987 W (737.9 mi west)"
  - label: "NDBC waves > 6 m"
    value: "13.57 vs 56.82 hrs/10k"
    dim: "US North Atlantic is 4.2x rougher (1.00M buoy-hrs)"
  - label: "Florida Current 72h drift"
    value: "95.8 mi median (244.2 p90)"
    dim: "70.8% (80.3% drogued) exit 50-mi radius"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab AI audited (Opus 5.6 + GPT-6.3 Astra)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/bermuda-triangle-multimodality-audit-2026/bermuda_declination_1900_2026.csv", "x": "year", "line": ["miami_declination_deg", "triangle_center_declination_deg"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Magnetic declination (degrees)"
    series:
      - label: "Miami (western edge)"
        style: line
        points:
          [[1900, 2.002], [1905, 1.915], [1910, 1.789], [1915, 1.673], [1920, 1.611], [1925, 1.516], [1930, 1.444], [1935, 1.413],
           [1940, 1.392], [1945, 1.421], [1950, 1.229], [1955, 1.023], [1960, 0.543], [1965, -0.031], [1970, -0.703], [1975, -1.405],
           [1980, -2.184], [1985, -2.929], [1990, -3.619], [1995, -4.371], [2000, -4.975], [2015, -6.414], [2020, -6.836], [2026, -7.328]]
      - label: "Triangle center (25 N, 71 W)"
        style: line
        points:
          [[1900, -2.559], [1905, -2.906], [1910, -3.352], [1915, -3.842], [1920, -4.252], [1925, -4.633], [1930, -5.024], [1935, -5.347],
           [1940, -5.614], [1945, -5.669], [1950, -5.898], [1955, -6.364], [1960, -6.776], [1965, -7.387], [1970, -7.848], [1975, -8.397],
           [1980, -9.088], [1985, -9.736], [1990, -10.302], [1995, -10.908], [2000, -11.283], [2005, -11.529], [2010, -11.709], [2015, -11.91],
           [2020, -12.071], [2026, -12.326]]
  earth_map:
    points:
      - {lat: 25.76, lon: -80.19, label: "Miami (western vertex)"}
      - {lat: 32.3, lon: -64.78, label: "Bermuda (northern vertex)"}
      - {lat: 18.47, lon: -66.11, label: "San Juan (southern vertex)"}
      - {lat: 25.0, lon: -71.0, label: "Triangle center (-12.33 deg in 2026)"}
      - {lat: 25.0, lon: -91.99, label: "2026 0-deg agonic line at 25 N"}
    footprints:
      - {label: "Florida Current gateway", lat_min: 25.0, lat_max: 30.0, lon_min: -80.2, lon_max: -79.0}
    caption: "Bermuda Triangle vertices, Triangle center, Florida Current gateway box, and the 2026 position of the 0-degree agonic line in the Gulf of Mexico."
reproduce:
  command: null
  files:
    - path: findings/code/bermuda-triangle-multimodality-audit-2026/bermuda_declination_1900_2026.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/ocean/tree/main/bermuda_triangle_v2_2026"
  data_inputs: "NTSB avall.mdb aviation accident database (2008 to 2026, 27,025 valid geocoded events), NOAA NCEI WMM2025 and IGRF-14 geomagnetic models (1900 to 2026), NOAA NDBC standard meteorological buoy data (2015 to 2024, 14 buoys, 1,002,840 wave hours), and NOAA AOML Global Drifter Program (DOI 10.25921/7ntx-z961, 2019 to 2024, 324,736 6-hour fixes). Archived release: Zenodo DOI 10.5281/zenodo.25735566."
credit:
  observed_by: "NTSB and NOAA (NCEI, NDBC, and AOML Global Drifter Program)"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "NTSB avall.mdb (2008 to 2026), NOAA WMM2025 and IGRF-14 (1900 to 2026), NOAA NDBC buoys (2015 to 2024), and NOAA AOML Global Drifter Program (2019 to 2024)."
  release: "Accessed December 2026; Zenodo DOI 10.5281/zenodo.25735566"
  license: "US federal datasets (NTSB, NOAA NCEI, NOAA NDBC, NOAA AOML) are US public domain. Derived scripts and audit tables in rpinho/ocean are CC BY 4.0."
  usage_rules: "Only derived 1900 to 2026 IGRF-14/WMM2025 magnetic declination values are attached here. Full reproduction scripts and SHA-256 checksums for all 165 raw files are archived in rpinho/ocean and Zenodo DOI 10.5281/zenodo.25735566."
known_check:
  date: "2026-12-28"
  sources:
    - "NOAA National Ocean Service explainer on the Bermuda Triangle"
    - "Kusche (1975) historical critique of Bermuda Triangle disappearances"
    - "Prior shipping-only audit by the same author (Zenodo DOI 10.5281/zenodo.25134699)"
  result: "NOAA and prior skeptics attribute Bermuda Triangle lore to weather, navigation error, and the Gulf Stream, but we found no prior unified quantitative audit combining NTSB offshore spatial density, 1900 to 2026 IGRF-14/WMM2025 agonic-line tracking, 1 million NDBC buoy-hours, and AOML 72-hour drifter dispersion."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We tested four popular claims about the Bermuda Triangle using public US aviation, geomagnetic, wave-buoy, and ocean-drifter datasets. Aviation risk, compass declination, and severe wave rates are all ordinary or lower than in nearby US waters, whereas the Florida Current along the Triangle's western edge rapidly carries floating debris away.

## Introduction

Popular accounts attribute Bermuda Triangle losses to anomalous plane crashes, compass failures where true and magnetic north align, or uniquely violent seas. We evaluated each physical mechanism directly against primary US federal archives and matched US coastal comparison regions.

## Methods

We analyzed four independent datasets: (1) 27,025 valid geocoded NTSB aviation accidents (2008 to 2026), filtering strictly >5 km offshore and removing 11 suspected ocean placeholder coordinates; (2) NOAA WMM2025 and IGRF-14 spherical harmonic models (1900 to 2026), verified to 0.000 degrees against the NOAA API at 25 N, 71 W; (3) 1,002,840 hourly NOAA NDBC wave observations (2015 to 2024) across 14 buoys in the Triangle, Gulf of Mexico, and US North Atlantic; and (4) 324,736 six-hour fixes from the NOAA AOML Global Drifter Program (2019 to 2024) measuring 72-hour non-overlapping displacement.

## Results

Offshore NTSB accident density inside the Triangle was 1.97 per 100k km2 (22 accidents, 5 fatal) versus 4.75 pooled across three US comparison regions (59% lower, RR = 0.4148, 95% CI 0.2458 to 0.6734), driven by the Gulf of Mexico (6.49) and California Coast (6.29), while Northeast Atlantic alone (1.16, p = 0.31) was statistically unresolved. The 0-degree agonic line crossed 25 N at the western edge in 1957.27, exited west of Miami in 1964.73, and sits 737.9 miles west in 2026 (91.987 W), with smooth Triangle declination (-7.32 to -14.41 deg) and normal spatial gradient (0.400 vs 0.393 deg/100 km). Sampled US North Atlantic buoys logged 4.2x more >6 m wave hours (56.82 vs 13.57 hrs/10k inside the Triangle). Conversely, Florida Current gateway drifters (161 windows, 70 drifters) moved a median 95.8 miles in 72 hours (90th percentile 244.2 miles), with 70.8% (80.3% drogued) exiting a 50-mile radius versus 18.2% in the Sargasso interior and 6.1% off California.

## Discussion

NTSB density is normalized by ocean area rather than flight-hours, which are not publicly available by polygon, and WMM2025/IGRF-14 capture main-field declination rather than localized crustal anomalies or geomagnetic storms. Incorporating FAA ADS-B flight-hour exposure would settle the aviation rate denominator. This is an unrefereed open-science audit directed by Ricardo Pinho with AI research agents and cross-lab AI red-teaming (Claude Opus 5.6 and GPT-6.3 Astra); full scripts and data checksums are archived at Zenodo DOI 10.5281/zenodo.25735566.
