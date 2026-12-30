---
id: "sea-giants-forecast-2026"
name: "Large (>2 m) marine animal species description forecast audit (1996-2026)"
batch_count: null
short_description: "14 new >2 m marine species were described in 1996-2026, far exceeding the 3.4 forecast by Solow & Smith (2005)"
claim: "Auditing FishBase, SeaLifeBase, WoRMS, and Society for Marine Mammalogy taxonomy for 1996 to 2026 finds 14 verified newly described >2 m pelagic/benthopelagic marine species (SET_B; 16 in broader SET_A; ~9 strictly open-water), exceeding Solow & Smith's (2005) forecast of 3.4 (95% PI 1-6) and Paxton's (1998) rate of 5.8 (2-11), while the Solow-Smith likelihood fails its own 1995 hindcast (5.2 expected vs 14 observed) and has an exact non-identifiable parameter twin."
claim_type: "correction"
kind: "forecast"
topic: "biology"
subjects:
  - "Marine mammals"
  - "Cetaceans"
  - "Fish"
categories:
  - "documents"
status: "candidate"
vouched_by: null
location: "public"
region: "Global oceans (FishBase, SeaLifeBase, WoRMS, SMM)"
location_reason: "Worldwide marine taxonomic description counts reveal no individual rare-species localities or habitats."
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
observed_dates: ["1996-01-01", "2026-12-12"]
identifiers:
  - "DOI:10.5281/zenodo.25134223"
  - "DOI:10.1017/S0025315400044611"
  - "DOI:10.1098/rspb.2004.2955"
summary_rows:
  - label: "1996-2026 verified >2 m"
    value: "14 species (SET_B)"
    dim: "7 cetaceans, 6 elasmobranchs, 1 bony fish; 16 in SET_A"
  - label: "Solow & Smith (2005)"
    value: "3.4 expected (95% PI 1-6)"
    dim: "ABOVE (robust even at strict open-water count of 9)"
  - label: "Paxton (1998) rate"
    value: "5.8 expected (95% PI 2-11)"
    dim: "ABOVE (fragile; consistent at strict count of 9)"
  - label: "1995 hindcast (C2)"
    value: "FAIL (5.2 expected vs 14)"
    dim: "M1 also fails C0 coverage (73.6%) & C3 fidelity"
  - label: "Specialist review"
    value: "None yet"
    dim: "1 blind AI referee round (ACCEPT_WITH_EDITS)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sea-giants-forecast-2026/sea_giants_cumul_1996_2026.csv", "x": "year", "y": ["observed_cumul"], "line": ["solow_smith_2005", "paxton_1998"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Cumulative new >2 m marine species (SET_B)"
    series:
      - label: "Observed verified SET_B"
        style: points
        points:
          [[1996, 0], [2002, 1], [2003, 2], [2004, 3], [2005, 4], [2008, 5], [2010, 6], [2014, 7],
           [2015, 8], [2016, 9], [2017, 10], [2019, 11], [2021, 13], [2025, 14], [2026, 14]]
      - label: "Solow & Smith (2005) rate"
        style: line
        points:
          [[1996, 0], [2002, 0.7], [2005, 1], [2008, 1.4], [2014, 2], [2015, 2.2], [2021, 2.8], [2025, 3.3],
           [2026, 3.4]]
      - label: "Paxton (1998) rate"
        style: line
        points:
          [[1996, 0], [2002, 1.1], [2021, 4.9], [2025, 5.6], [2026, 5.8]]
  earth_map:
    footprints:
      - {label: "Global marine taxonomic databases", lat_min: -90, lat_max: 90, lon_min: -180, lon_max: 180}
    caption: "Global marine taxonomic records (FishBase, SeaLifeBase, WoRMS, SMM) audited for 1996 to 2026 >2 m species descriptions."
reproduce:
  command: "bash src/fetch_data.sh && .venv/bin/python src/run_analysis.py"
  files:
    - path: findings/code/sea-giants-forecast-2026/sea_giants_cumul_1996_2026.csv
      label: Cumulative verified >2 m species vs published rates
  repo: "https://github.com/rpinho/sea-giants-forecast-2026"
  data_inputs: "FishBase and SeaLifeBase v25.04 (rfishbase parquet mirror), WoRMS REST API (doi:10.14284/170, queried 2026-12-12), Society for Marine Mammalogy Taxonomy List (April 2026), and hand-verified post-1995 primary descriptions."
credit:
  observed_by: "FishBase, SeaLifeBase, WoRMS Editorial Board, and Society for Marine Mammalogy; original forecasts by C.G.M. Paxton (1998) and A.R. Solow & W.K. Smith (2005)"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "FishBase/SeaLifeBase v25.04, WoRMS (2026-12-12), and SMM Taxonomy List (April 2026)."
  release: "v1.0 (DOI 10.5281/zenodo.25134223)"
  license: "Code is MIT; text and figures are CC BY 4.0; derived tables are CC BY-NC 4.0 per FishBase/SeaLifeBase terms."
  usage_rules: "Only cumulative species counts are attached here. Full reproduction scripts and verified species notes are archived at Zenodo DOI 10.5281/zenodo.25134223."
known_check:
  date: "2026-12-12"
  sources:
    - "Paxton (1998), J. Mar. Biol. Assoc. UK 78:1389-1391"
    - "Solow & Smith (2005), Proc. R. Soc. B 272:285-287"
    - "Link (2003), Biometrics 59:1123-1130 on non-identifiability under heterogeneous detection"
  result: "Neither the author nor the blind referee found any prior scoring of Paxton (1998) or Solow & Smith (2005) against the full 1996 to 2026 marine species description record."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In 1998 and 2005, classic discovery-curve studies estimated that only about 10 large (>2 m) open-water marine animals remained undescribed, forecasting roughly 3 to 6 new species over the next 30 years. Auditing modern marine taxonomy databases for 1996 to 2026 finds 14 verified new >2 m species (including 7 cetaceans such as Omura's whale and Rice's whale), showing that the original discovery-curve model under-predicted new descriptions and failed its own hindcasts.

## Introduction

Paxton (1998) extrapolated description dates of large (>2 m) open-water marine animals to estimate at most 47 undescribed species (about one every 5.3 years), and Solow & Smith (2005) refitted his curve with a Poisson likelihood to get roughly 10 remaining (95% upper bound 16). Thirty years later, we tested both forecasts against newly described marine species and audited the statistical properties of the Solow-Smith model.

## Methods

Under a frozen protocol (`FREEZE.txt`), we rebuilt the >2 m free-swimming marine species list from FishBase and SeaLifeBase v25.04, WoRMS (2026-12-12), and the April 2026 Society for Marine Mammalogy list, pre-declaring a broader set (SET_A, 319 species) and a pelagic/benthopelagic set closer to Paxton's pre-1996 counts (SET_B, 204 species). Every post-1995 candidate was hand-verified against its primary description (removing 9 database errors including three 10x FishBase length typos). We ran synthetic recovery (C0), 1950 and 1995 hindcasts (C1, C2), and Paxton-record fidelity checks (C3).

## Results

From 1996 to 2026, 14 verified new >2 m species were described in SET_B (16 in SET_A), including 7 cetaceans, 6 sharks/rays, and *Mola tecta* (about 9 under a strict ecological open-water filter). This exceeds Solow & Smith's 3.4 forecast (95% PI 1 to 6; ABOVE even at 9 species) and Paxton's 5.8 rate (PI 2 to 11; fragile at strict count 9). The Solow-Smith model failed its own 1995 hindcast on SET_B (5.2 expected, PI 1 to 10 vs 14 observed) and SET_A (8.4 vs 16), failed C0 upper-bound coverage (73.6% vs 80% bar), and possesses an exact likelihood twin where opposing effort-trend signs fit identically with different asymptotic totals. Because controls C0, C2, and C3 failed, the frozen rule classifies the study as failed-validation and withholds a headline new total (refitted m-hat is 69 on SET_B, bootstrap 5 to 112).

## Discussion

Several of the 14 newly described species were taxonomic splits of previously observed animals (such as Atlantic manta and Ramari's beaked whale) rather than wholly unseen megafauna, and Paxton's original 1998 species list is unpublished so SET_B is an approximation. Separating cryptic genetic splits from genuinely new field encounters in a unified taxonomic effort model would clarify how many large marine species remain. AI agents (Claude) ran the analysis under Ricardo Pinho's direction, and one blind AI referee round audited the release (Zenodo DOI 10.5281/zenodo.25134223).
