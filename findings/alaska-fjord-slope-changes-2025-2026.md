---
id: alaska-fjord-slope-changes-2025-2026
name: "Candidate slope failures near Lafayette Glacier and Northwestern Fiord, Alaska"
batch_count: 2
short_description: "A green wall lost its vegetation signal in 2025. A pale chute appeared near tidewater in June 2026."
claim: "Sentinel-2 shows two candidate slope failures on steep Alaska fjord walls. The vegetation signal remained low near Lafayette Glacier for 14 screened post-change dates and partly recovered at Northwestern Fiord."
claim_type: change detection
kind: landslide
topic: geology
subjects:
  - Landslides (Erosion/sedimentation)
  - Geomorphic landforms/processes (Land surface)
  - Topography
categories:
  - satellite-imagery
  - multispectral
  - elevation-models
status: candidate
vouched_by: null
location: public
region: null
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"

viewer: figure
images:
  width_m: 1600
  figure_caption: >-
    The first four frames show Lafayette and the last two show Northwestern.
    EPSG:3413 grid north is up. True north points 102.79° clockwise from up at Lafayette and 105.06° at Northwestern.
    Each frame spans about 1,600 projected meters. The Sentinel-2 natural-color views enlarge 160 × 160 samples at nominal 10 m spacing with one common stretch.
    The shaded 2 m mosaic shows terrain only. Contains modified Copernicus Sentinel data 2023–2026.
    DEM courtesy of the Polar Geospatial Center.
  figures:
    - label: "Lafayette before"
      detail: "Sentinel-2 • August 11, 2025"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2025-08-11.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2025-08-11-large.webp
    - label: "Lafayette after"
      detail: "Sentinel-2 • September 17, 2025"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2025-09-17.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2025-09-17-large.webp
    - label: "Lafayette next summer"
      detail: "Sentinel-2 • August 23, 2026"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2026-08-23.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-2026-08-23-large.webp
    - label: "Lafayette terrain"
      detail: "ArcticDEM v4.1 • 2 m shaded relief"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-relief.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/lafayette-relief-large.webp
    - label: "Northwestern before"
      detail: "Sentinel-2 • June 5, 2026 • some snow"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/northwestern-2026-06-05.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/northwestern-2026-06-05-large.webp
    - label: "Northwestern after"
      detail: "Sentinel-2 • June 25, 2026"
      src: findings/assets/alaska-fjord-slope-changes-2025-2026/northwestern-2026-06-25.webp
      large: findings/assets/alaska-fjord-slope-changes-2025-2026/northwestern-2026-06-25-large.webp

coords:
  lat_deg: 61.03892
  lon_deg: -147.78814
  uncertainty_m: null
observed_dates:
  - "2023-07-30"
  - "2024-08-23"
  - "2025-08-04"
  - "2025-08-11"
  - "2025-09-17"
  - "2026-06-05"
  - "2026-06-10"
  - "2026-06-25"
  - "2026-08-23"
  - "2026-10-08"
  - "2026-10-17"
identifiers:
  - "S2A_6VVN_20240823_0_L2A"
  - "S2C_6VVN_20250811_0_L2A"
  - "S2C_6VVN_20250917_0_L2A"
  - "S2C_6VVN_20260823_0_L2A"
  - "S2B_5VPG_20260605_0_L2A"
  - "S2C_5VPG_20260610_0_L2A"
  - "S2B_5VPG_20260625_0_L2A"
  - "48_09_1_2_2m_v4.1_dem"
  - "49_08_2_2_2m_v4.1_dem"
summary_rows:
  - label: Lafayette Glacier
    value: "Aug 11 – Sep 17, 2025"
    dim: "≈0.0212 km² horizontal"
  - label: Northwestern Fiord
    value: "Jun 5 – Jun 25, 2026"
    dim: "≈0.0245 km² horizontal"
  - label: Lafayette vegetation index
    value: "+0.8754 → +0.0858"
    dim: "16 before and 14 after"
  - label: Northwestern vegetation index
    value: "+0.276 → +0.441"
    dim: "Jun 25 to Oct 8, 2026"

viewer_data:
  highlights:
    - label: "Persistent loss of vegetation signal"
      note: "Compare the green patch in August 2025 with the gray surface in September and the following August. The terrain tab locates the same footprint on the slope."
      boxes:
        "Lafayette before": [[41.5, 44, 17, 15.75]]
        "Lafayette after": [[41.5, 44, 17, 15.75]]
        "Lafayette next summer": [[41.5, 44, 17, 15.75]]
        "Lafayette terrain": [[41.5, 44, 17, 15.75]]
    - label: "Pale chute above Northwestern Fiord"
      note: "Look for the diagonal strip that becomes pale by June 25. Only the lower part was visible on June 10. The vegetation index rose later that summer."
      boxes:
        "Northwestern before": [[40.875, 40.875, 20.75, 17]]
        "Northwestern after": [[40.875, 40.875, 20.75, 17]]

reproduce:
  command: "python3 findings/code/alaska-fjord-slope-changes-2025-2026/reproduce.py --fetch"
  files:
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/reproduce.py
      label: "Check the tables locally or read all source windows with --fetch"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/candidates.csv
      label: "Both sites, UTC brackets, terrain and registration comparisons"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/scene_manifest.csv
      label: "Earth Search scene IDs, tiles, source URLs, exclusions and solar angles"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/masks.json
      label: "Native grids, detector crop transforms, seeds, footprints and controls"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/verified_timeseries.csv
      label: "Whole scar, clear subset, eroded core and control measurements by date"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/paired_pixels.csv
      label: "NDVI by row-major cell index for paired dates and the June partial view"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/search_records.json
      label: "Selection rules, sector counts, individual injections and sampled controls"
    - path: findings/code/alaska-fjord-slope-changes-2025-2026/catalog_checks.json
      label: "Inventory coverage, feature distances, spatial queries and ComCat events"
  repo: null
  data_inputs: >-
    Earth Search sentinel-2-l2a items and PGC ArcticDEM v4.1 mosaics.
    The script header lists tested dependencies. Omit --fetch for offline checks or add --plates DIRECTORY to rebuild the figures in a new directory.

credit:
  observed_by: "European Union Copernicus Sentinel-2 mission (ESA) and Polar Geospatial Center (ArcticDEM)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  source: "Copernicus Sentinel-2 L2A via Earth Search and Polar Geospatial Center ArcticDEM"
  release: "sentinel-2-l2a (2023–2026) and ArcticDEM 2 m mosaic v4.1, accessed December 30, 2026"
  license: "Contains modified Copernicus Sentinel data 2023–2026. Porter et al., ArcticDEM – Mosaics, Version 4.1, DOI 10.7910/DVN/3VDC4W, CC BY 4.0."
  usage_rules: >-
    Cropped and reprojected optical reflectance, common inverse hyperbolic sine stretch and lossless WebP.
    Cropped and resampled DEM, hillshade and local relief. DEMs provided by the Polar Geospatial Center under NSF-OPP awards 1043681, 1559691, 1542736, 1810976, and 2129685.
    PGC geospatial support also acknowledges NSF-OPP award 2434541.
    See https://ewds.climate.copernicus.eu/licences/ec-sentinel and https://www.pgc.umn.edu/guides/user-services/acknowledgement-policy/

known_check:
  date: "2026-12-30"
  sources:
    - "Higman et al. (2023), 10.5066/P9XGMHHP. Western Prince William Sound before February 2023. Two polygon edges 5.244 and 5.286 km from the Lafayette point. Nearest polygon centroid 5.319 km."
    - "Kennedy et al. (2024), 10.5066/P14MQPGO. Central Chugach, 1984–2024. Nearest edge 18.846 km from Lafayette and 145.95 km from Northwestern."
    - "Schaefer et al. (2024), 10.3133/ofr20231099. Nearest table points 15.605 and 62.306 km, respectively."
    - "Belair et al. (2026), 10.5066/P13FCEHC. Mapping predates May 2025. Both points lie outside coverage by 22.32 and 168.13 km."
    - "USGS National v3 (February 2025), 10.5066/P14AJF8I. No point or polygon within 500 m at either site. Two Higman polygons within 5.3 km of Lafayette."
    - "Alaska DGGS DDS 23 (September 2025), 10.14509/31697. Same two Lafayette deposits. Three deposits and two points within 5.3 km of Northwestern. Nearest edge 2.667 km and point 3.280 km."
    - "NPS Kenai Fjords monitoring and repeat photography. Park boundary confirmed, incomplete 2026 incident coverage."
    - "USGS ComCat, 30 km, inclusive UTC days. Lafayette had 10 earthquakes and 3 ice quakes. Northwestern had one earthquake. Zero landslide-coded detections in either window."
    - "Consensus, Crossref, arXiv and targeted web searches. OpenAlex returned HTTP 429. A broader DataCite and Zenodo lookup timed out."
  result: "No matching event was identified in the named sources as of December 30, 2026; coverage is incomplete."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A patch of green mountainside beside Lafayette Glacier turned gray in 2025 and stayed gray the next summer. A pale chute appeared above Northwestern Fiord in June 2026, then partly regained its vegetation signal.

## Introduction

Both changes could help fill gaps in landslide inventories. The question is whether each patch changed more than nearby ground as snow melted and plants changed color.

## Methods

The original search summed 1,699.24 eligible projected km² across 11 Alaska fjord sectors. Overlap can inflate this sum. It required slopes ≥25°, a second change score ≥4.2, two confirming dates and ≥15,000 projected m². Of 61 groups, 59 remained after merging nearby detections. Review attributed 19 to illumination, 12 to browning, six to existing scree and six to snowmelt. Nine low-ranked groups had no visual review. Five segments represented two known events, leaving two candidates.

[Surprise Inlet](https://doi.org/10.1029/2025GL115911) was a development control. Four [Tracy Arm](https://doi.org/10.1126/science.aec3187) segments traced scour from one event. [Trial records](code/alaska-fjord-slope-changes-2025-2026/search_records.json) show 18/20 injections recovered. Blackstone/Cochrane missed injections 01 and 08 (0.0247 and 0.0341 projected km²). None of 40 sampled squares triggered. Their stability was unverified, so the population false-positive rate remains uncertain.

For follow-up, I projected [Sentinel-2 scenes](code/alaska-fjord-slope-changes-2025-2026/scene_manifest.csv) directly onto the detector grid using bilinear reflectance and nearest-neighbor classifications. The visible and near-infrared bands sample 10 m, the shortwave infrared bands and classification 20 m. I multiplied positive counts by 0.0001 because the provider had already applied the offset. I calculated each index per pixel, then took medians across the footprint and separately across clear ring cells. The ring excludes other seeds and lies between four and fourteen steps of four-neighbor expansion. Dates could retain some snow or cloud. I compared the same clear cells across dates as a further check.

## Results

The map pin represents Lafayette. Both coordinates are approximate. Times bracket the change between usable views. Each footprint is a four-connected group of flagged cells. The ranges show sensitivity to removing or adding one cell around the boundary. Horizontal areas and Horn slopes account for projection scale.

| Candidate and representative point | Optical bracket (UTC) | Verified cells (sensitivity) and approximate horizontal area | Median / 90th percentile slope and ArcticDEM tile | Registered NDVI |
|---|---|---|---|---|
| Lafayette Glacier wall, College Fjord, western Prince William Sound (NHD 18868821) · 61.03892° N, 147.78814° W | 2025-08-11 21:28:43.075 → 2025-09-17 21:18:39.400 | 227 (118–333) · 0.0212 km² | 38.8° / 53.8° · `48_09_1_2_2m_v4.1_dem.tif` | Persistent loss, +0.8754 → +0.0858 |
| Northwestern Fiord wall, Kenai Fjords National Park · 59.80619° N, 150.06443° W | 2026-06-05 21:38:38.763 → 2026-06-25 21:38:39.919 | 265 (174–356) · 0.0245 km². Detector group including fragments, 287 cells · 0.0265 km² | 50.1° / 60.5° · `49_08_2_2_2m_v4.1_dem.tif` | Partial recovery, 0.276 → 0.441. Recheck summer 2027. |

**Lafayette.** Cloud obscured all 14 intervening dates. Median normalized difference vegetation index (NDVI) fell from +0.8754 on 16 screened dates to +0.0858 on 14 screened post-change dates through October 17, 2026. Comparing August 23, 2024 with August 23, 2026, median matched ΔNDVI was −0.8264 on the scar and +0.0014 in the ring. Drops exceeding 0.45 occurred in 199/225 versus 5/525 cells.

**Northwestern.** The June 5 screen flagged 44 cells for snow and 10 for cloud. Six intermediate dates were cloudy. On June 10, only 109/265 cells passed the screen. Those lower-chute cells had median NDVI 0.605, 0.635 and 0.301 on June 5, 10 and 25. The upper chute stayed obscured on June 10. Across 13 screened post-change dates, whole-footprint NDVI rose from 0.276 on June 25 to 0.476 on August 29 and eased to 0.441 on October 8. Red reflectance and normalized burn ratio in the one-cell-eroded core were 0.0428/0.5920 on August 4, 2025, 0.0950/0.1991 on June 5, 2026 and 0.1882/0.0499 on June 25. Five views placed the nearest classified water pixel centers 50–78 projected meters from the footprint. This horizontal measure depends on tide and classification.

**Registration check.** The [two-site table](code/alaska-fjord-slope-changes-2025-2026/candidates.csv) separates these results from the earlier grid, offset by about one cell. Replaying that placement gives Lafayette NDVI +0.8667 → +0.0796 and matched August ΔNDVI −0.8088 versus +0.0009. Northwestern gives 112 usable June 10 cells, NDVI 0.281 → 0.445 from June 25 to October 8 and water distances of about 41–83 projected meters.

## Discussion

The contrast with nearby ground supports real disturbance. Adjacent cells are correlated and selection favored large changes. Snow, shadow, haze and viewing angle complicate interpretation. Rockfall, debris sliding, snow avalanches or erosion could leave similar traces. [Catalog checks](code/alaska-fjord-slope-changes-2025-2026/catalog_checks.json) found no matching event through December 30, 2026, with incomplete coverage. Neither a trigger nor transport into water is established. The static relief provides no contemporaneous elevation difference. Repeat topography could test for material loss. Summer 2027 imagery is needed to check whether the Northwestern change persists.

[Contains modified Copernicus Sentinel data 2023–2026](https://ewds.climate.copernicus.eu/licences/ec-sentinel). [Porter et al., ArcticDEM – Mosaics, Version 4.1](https://doi.org/10.7910/DVN/3VDC4W), PGC, accessed December 30, 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
