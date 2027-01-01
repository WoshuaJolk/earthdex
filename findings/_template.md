---
id: example-finding-001    # Must match the filename. No place names if the location is withheld
name: Example Feature Name
batch_count: null          # Optional integer >= 2 for catalog/batch submissions
short_description: "Plain-English one-liner shown under the title (e.g. '2 km impact crater candidate under desert sand')"
claim: One-sentence statement of the finding
claim_type: new discovery  # e.g. new discovery, change detection, rediscovery, confirmation, null-result
kind: unknown              # Pick one from "Which one fits your find" in report-earth-discovery.md: landslide, river-change, gas-plume...
topic: geology             # What the claim is about: geology | hydrology | atmosphere | biology | environment |
                           # archaeology (see scripts/topics.json)
subjects:                  # 1-5 NASA GCMD Science Keywords, spelled as in scripts/subject_terms.json
  - Landslides (Natural hazards)
categories:                # How it was found. 1-3 values, main one first (see scripts/categories.json)
  - lidar
status: candidate          # candidate | multi-source | expert-reviewed | ground-confirmed | source-confirmed
vouched_by: null           # Required for expert-reviewed, ground-confirmed and source-confirmed: name, role and date
# withdrawn: true          # Optional: set only if withdrawing a previously published entry

# public:   exact coordinates are published below
# withheld: no coordinates anywhere in the entry, its files, or its git history.
#           Required for archaeology, fossils, caves, wrecks, meteorites and rare species. Use it when unsure.
#           The full list is in section 0 of report-earth-discovery.md.
# Finds that are not about a place, such as a word origin or a decipherment, belong on Pastdex (https://pastdex.org).
location: withheld
region: null               # Required if withheld: a country or broad region
# country: null            # Optional if withheld: shades the country on the globe. Names are in scripts/countries.json
# location_reason: ""      # Needed if a public entry mentions something sensitive: why nothing needs protecting
# location_commitment: ""  # Optional if withheld: hash from scripts/commit_location.py, to prove later that you knew the place

# For co-authors, include each GitHub handle inline so every author gets credit:
#   discoverer: "Alice Smith (@alice), Bob Jones (@bob)"
discoverer: "Your Name (@github-handle)"
discovered_date: "YYYY-MM-DD"

# Main panel (the cutout goes beside it):
#   (To make the graphic, copy a recipe from "Make the graphic" in report-earth-discovery.md)
#   data-plot        -> graph of measured data: elevation profile, spectrum, time series (run scripts/chart.py, which fills in viewer_data.plot for you)
#   before-after     -> two images of the same place at different dates (images.before and images.after)
#   satellite-cutout -> image only (images.cutout, or coords if the location is public)
#   earth-map        -> footprints and points on a world map (viewer_data.earth_map, public locations only)
#   comparison       -> named things on one scale, such as found next to expected (run scripts/compare.py, which fills it in)
#   figure           -> your own compressed figure (images.figure)
#   sketch           -> illustration drawn by the site (withheld locations only, see `sketch` below)
# Withheld locations can use data-plot or sketch. With data-plot, a sketch is shown beside the chart
viewer: data-plot

# Optional images, <= 150 KB each, under findings/assets/<id>/ (512x512 WebP q=82 works well)
# If the location is withheld: no pictures at all. Leave these null and use `sketch` below
images:
  cutout: null             # e.g. "findings/assets/example-finding-001/cutout.webp"
  cutout_label: null       # e.g. "Lidar hillshade, 1 m"
  # cutouts:               # Optional sequence
  #   - src: "findings/assets/example-finding-001/epoch1.webp"
  #     label: "2025-07-02"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null            # Ground width of the cutout in metres
  figure: null
  figure_caption: null
  # No writing on pictures: the site draws the labels
  # figures:               # Instead of `figure`, for 2 to 8 pictures. Two sit side by side, more get tabs
  #   - label: "Natural colour"              # what it is, in plain words
  #     detail: "Sentinel-2, 2025-07-02"     # sensor and date
  #     src: "findings/assets/example-finding-001/colour.webp"
  #     large: "findings/assets/example-finding-001/colour-large.webp"   # optional
  # figure_large: null     # Optional sharper copy of the figure for zooming into highlights, <= 500 KB, name ends in -large.webp

# Withheld locations only: the site draws an illustration from these rounded facts.
# Make it with `python3 scripts/protect.py sketch --help`. Shapes and settings are in scripts/sketch.json
# sketch:
#   shape: ring
#   size_m: 70
#   height_m: 0.5
#   setting: forest
# evidence_commitment: []  # Optional: fingerprints of private files, from `python3 scripts/protect.py seal`

# Public locations only (WGS84). Leave every value null if the location is withheld
coords:
  lat_deg: null            # -90..+90
  lon_deg: null            # -180..+180
  uncertainty_m: null

observed_dates: []         # Dates the source data was collected, e.g. ["2019-06-01", "2025-06-03"]

# Optional: names or catalog IDs (list of strings OR any key: value map)
identifiers: []

# Optional: compact key/value rows shown on the card
summary_rows: []
#  - label: diameter
#    value: "2.1 km"
#    dim: "±0.1 km"

# Optional: structured viewer payload (fields per viewer are in report-earth-discovery.md)
viewer_data: {}
#  highlights:             # Optional with `viewer: figure`: hovering a label lights up its boxes, clicking zooms in
#    - label: "The slick starts here"
#      note: "Shown when zoomed in"            # optional, as is `doubtful: true`
#      boxes: [[41, 52, 9, 7]]                 # [left, top, width, height] in percent of the picture

# Optional: scripts and derived tables under findings/code/<id>/, <= 500 KB each (no GeoTIFF, LAS or NetCDF)
reproduce:
  command: null            # e.g. "python3 findings/code/example-finding-001/analyze.py"
  files: []
  #  - path: findings/code/example-finding-001/analyze.py
  #    label: Main calculation and control checks
  repo: null               # Optional external repo URL pinned to a commit/tag
  data_inputs: null        # Public dataset or archive query for large raw inputs

credit:
  observed_by: ""
  measured_by: ""
  found_by: ""

data:
  source: ""               # e.g. "USGS 3DEP lidar"
  release: ""
  license: ""              # License of the source data and imagery
  usage_rules: ""

known_check:
  date: "YYYY-MM-DD"
  sources: []
  result: ""

reported_to: "not yet"     # Authority or expert, and the date it was sent (YYYY-MM-DD). Required if withheld. Only after the report is sent
community_contact: null    # Indigenous or local community consulted, if relevant
---

## Plain-language summary
2 sentences: what was found and why it matters to a curious non-specialist.

## Introduction
1-2 sentences: the scientific question and why this place or signal stands out.

## Methods
2-3 sentences: the datasets, the main analysis steps, and the main control check.

## Results
2-3 sentences (plus an optional compact table): the main measurements with uncertainties.

## Discussion
2-3 sentences: caveats, other explanations, anything left out, and the one check that would settle it.
