---
id: "antarctic-seamount-2026"
name: "Uncataloged ~1.1-1.4 km West Antarctic seamount (DS26-SMT-71.2S-130.3W)"
batch_count: null
short_description: "A 1.1-1.4 km isolated seamount off West Antarctica sits in NBP1210 multibeam and GEBCO but is absent from catalogs"
claim: "Auditing GEBCO 2026, GMRT ship multibeam (NBP1210), and Scripps vertical gravity gradient against five global seamount catalogs and three gazetteers identifies an uncataloged isolated edifice at 71.227 S, 130.285 W (summit 2,595 m depth) with 1,139 m GEBCO and 1,180 m GMRT closed-contour relief within 15 km (95% multibeam core coverage, 22.1 E / SNR 3.16 summit gravity), plus five plausible secondary uncataloged candidates."
claim_type: "new discovery"
kind: "landform"
topic: "geology"
subjects:
  - "Seamounts"
  - "Bathymetry/seafloor topography"
categories:
  - "sonar"
  - "geophysics"
status: "multi-source"
vouched_by: null
location: "public"
region: "Amundsen Sea / Marie Byrd Seamounts margin, off West Antarctica"
location_reason: "Public deep-sea bathymetric seamount (>2,500 m depth) in international waters, already present in public GEBCO and GMRT multibeam grids."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: -71.227
  lon_deg: -130.285
  uncertainty_m: 500
observed_dates: ["2012-01-01", "2026-12-12"]
identifiers:
  - "DOI:10.5281/zenodo.25105098"
  - "DS26-SMT-71.2S-130.3W"
  - "IBCSO v2 source 11114 (NBP1210.xyz)"
summary_rows:
  - label: "Robust summit (#2)"
    value: "71.227 S, 130.285 W"
    dim: "Summit depth 2,595 m; 95% GMRT core (NBP1210)"
  - label: "Closed relief (<=15 km)"
    value: "1,139 m GEBCO / 1,180 m GMRT"
    dim: "GEBCO H 1,164 m; GMRT median-bg H 1,392 m"
  - label: "Summit gravity (VGG)"
    value: "22.1 E (SNR 3.16)"
    dim: "Scripps curv_34.1 vertical gravity gradient"
  - label: "Catalog separation"
    value: "35.7 km to Y11 knoll"
    dim: "173 km to SCUFN name; 0 SCAR/NZ names <=50 km"
  - label: "Secondary candidates"
    value: "5 plausible uncataloged"
    dim: "10 cataloged-knoll revisions, 6 weak, 1 mapped, 2 excl."
  - label: "Specialist review"
    value: "None yet"
    dim: "6 rounds independent AI referee review"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/antarctic-seamount-2026/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Closed-contour relief within 15 km (m)"
    mark: [1]
    rows:
      - "Seamount #2 (robust)"
      - "Seamount #14 (plausible)"
      - "Seamount #22 (plausible)"
      - "Seamount #5 (plausible)"
      - "Seamount #10 (plausible)"
      - "Seamount #11 (plausible)"
    series:
      - label: "All GEBCO 2026 cells"
        values: [1139, 1142, 1022, 1158, 1132, 1007]
      - label: "Multibeam cells only (TID 11)"
        values: [1086, 948, 1022, 1145, 1120, 376]
  earth_map:
    points:
      - {lat: -71.227, lon: -130.285, label: "#2 Robust: DS26-SMT-71.2S-130.3W (1,180 m GMRT)"}
      - {lat: 27.698, lon: 176.148, label: "#14 Plausible (1,142 m GEBCO / 997 m GMRT)"}
      - {lat: -35.840, lon: -156.115, label: "#22 Plausible (1,022 m GEBCO / 897 m GMRT)"}
      - {lat: -15.710, lon: -170.044, label: "#5 Plausible (1,158 m GEBCO / 403 m GMRT)"}
      - {lat: -55.331, lon: 132.198, label: "#10 Plausible (1,132 m GEBCO / 1,120 m TID11)"}
      - {lat: 15.094, lon: 177.344, label: "#11 Plausible (1,007 m GEBCO / 376 m TID11)"}
    caption: "Locations of the robust West Antarctic uncataloged seamount (#2) and five secondary plausible uncataloged candidates."
reproduce:
  command: "python verify_release.py"
  files:
    - path: findings/code/antarctic-seamount-2026/comparison.csv
      label: The numbers in the chart
    - path: findings/code/antarctic-seamount-2026/seamount_relief.csv
      label: Closed-contour relief for robust and plausible candidates
  repo: "https://github.com/rpinho/antarctic-seamount-2026"
  data_inputs: "GEBCO 2026 and 2022 15-arcsec grids (CEDA OPeNDAP), GMRT GridServer topo-mask, Scripps topo_27.1 and curv_34.1, IBCSO v2 source-IDs (NBP1210.xyz), Gevorgian et al. (2023), Kim & Wessel (2011), Yesson et al. (2011, 2020), SCUFN, SCAR, and LINZ gazetteers."
credit:
  observed_by: "RV Nathaniel B. Palmer cruise NBP1210, IBCSO v2, GEBCO Compilation Group, GMRT, and Scripps Institution of Oceanography"
  measured_by: "AI coding assistants (Claude and Gemini), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI coding assistants"
data:
  source: "GEBCO 2026/2022, GMRT GridServer, Scripps topo_27.1/curv_34.1, IBCSO v2, and five global seamount catalogs."
  release: "v2 (DOI 10.5281/zenodo.25105098)"
  license: "Code and tables are MIT; text and figures are CC BY 4.0."
  usage_rules: "Only derived closed-contour relief metrics for the 6 uncataloged candidates are attached here. Full scripts and audit tables are archived at Zenodo DOI 10.5281/zenodo.25105098."
known_check:
  date: "2026-12-12"
  sources:
    - "Gevorgian et al. (2023), Kim & Wessel (2011), Yesson et al. (2011 seamounts & knolls), Yesson et al. (2020)"
    - "IHO-IOC GEBCO SCUFN Gazetteer, SCAR Composite Gazetteer of Antarctica (40,571 records), New Zealand Gazetteer (54,796 records)"
    - "Kipf et al. (2014) on the Marie Byrd Seamounts province (abstract checked; full text not read)"
  result: "No catalog entry lies within 25 km of #2 (nearest Y11 knoll 35.7 km; nearest SCUFN name 173 km; 0 SCAR/NZ names within 50 km). It is an existing public-grid feature (present in GEBCO 2022) absent from global seamount catalogs."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A global audit of public seafloor bathymetry grids and satellite gravity maps identified a 1.1 to 1.4 km tall isolated seamount off West Antarctica (71.227 S, 130.285 W) that is well imaged by ship multibeam sonar (NBP1210) yet missing from five major global seamount catalogs and three polar/oceanic gazetteers. Five additional plausible uncataloged candidates are also cataloged with lower multibeam support.

## Introduction

Global seamount catalogs built from older satellite-gravity grids often miss edifices later resolved by ship multibeam surveys integrated into GEBCO and GMRT. We audited public global bathymetry and gravity grids to identify >= 1,000 m deep-sea edifices absent from Gevorgian et al. (2023), Kim & Wessel (2011), Yesson et al. (2011, 2020), and SCUFN, then subjected all 25 initial candidates to six rounds of adversarial review.

## Methods

Two search channels scanned Scripps 1-arcminute `topo_27.1`/`curv_34.1` (80,299 raw peaks -> 629 stratified seeds) and GEBCO 2026 15-arcsecond grids along 2024 to 2026 GMRT swath tiles (5,727 raw peaks -> 207 seeds), yielding 25 de-duplicated candidates. Release v2 applied exact priority-flood closed-contour relief within r <= 15 km at full GMRT resolution (holes <= 0.25 km filled), saddle-based knoll-on-edifice checks against every Yesson et al. (2011) knoll within 25 km across GEBCO 2022 and 2026, IBCSO/EMODnet/R2R cruise provenance tracing, and SCAR/NZ gazetteer lookups, alongside 50 held-out multibeam benchmarks (end-to-end recall 22/50) and 160 negative-control points (0/160 passes).

## Results

Only one candidate (#2, `DS26-SMT-71.2S-130.3W`, 71.227 S, 130.285 W, summit depth 2,595 m) survived as `UNCATALOGED_ROBUST`: NBP1210 multibeam (IBCSO v2 source 11114) covers 95% of its r <= 5 km core, closed-contour relief within 15 km is 1,139 m in GEBCO 2026 and 1,180 m from GMRT soundings alone (660 / 1,180 / 1,308 m at 0 / 0.25 / 0.5 km hole fill; GEBCO height 1,164 m, GMRT median-background height 1,392 m), and summit gravity is 22.1 E (SNR 3.16), with no catalog entry within 25 km (nearest Y11 knoll 35.7 km; nearest SCUFN feature 173 km; 0 SCAR/NZ names within 50 km). Five other candidates (#14, #22, #5, #10, #11) are `UNCATALOGED_PLAUSIBLE` (1,007 to 1,158 m GEBCO closure, < 1,000 m GMRT closure), while 10 are cataloged Y11 knoll revisions, 6 are weak, 1 was previously mapped (Picard et al. 2018), and 2 were excluded.

## Discussion

This is an existing public-grid feature (present in GEBCO 2022 at similar height), not new survey data, and Stage-2 benchmark height MAE is 44 to 225 m across draws. Because Kipf et al. (2014) on the Marie Byrd Seamounts province was checked at abstract level only, reading its full text and raw NBP1210 swath logs is the next check to confirm #2 has never been individually described. AI coding assistants (Claude and Gemini) produced the pipeline and six rounds of blind AI referee review audited release v2 under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25105098).
