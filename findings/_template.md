---
id: example-finding-001    # Must match the filename. No place names if the location is withheld
name: Example Feature Name
batch_count: null          # Optional integer >= 2 for catalog/batch submissions
short_description: "Plain-English one-liner shown under the title (e.g. '2 km impact crater candidate under desert sand')"
claim: One-sentence statement of the finding
claim_type: new discovery  # e.g. new discovery, change detection, rediscovery, confirmation, null-result
kind: unknown              # What it is, in your own words: impact-crater, landslide, methane-plume, decipherment...
topic: geology             # What the claim is about: geology | hydrology | atmosphere | biology | environment |
                           # archaeology | linguistics | history (see scripts/topics.json)
unesco:                    # 1-5 UNESCO Thesaurus terms, spelled as in scripts/unesco_terms.json
  - Geology
categories:                # How it was found. 1-3 values, main one first (see scripts/categories.json)
  - lidar
status: candidate          # candidate | multi-source | expert-reviewed | ground-confirmed | source-confirmed
vouched_by: null           # Required for expert-reviewed, ground-confirmed and source-confirmed: name, role and date
# withdrawn: true          # Optional: set only if withdrawing a previously published entry

# public:   exact coordinates are published below
# withheld: no coordinates anywhere in the entry, its files, or its git history.
#           Required for archaeology, fossils, caves, wrecks, meteorites and rare species. Use it when unsure.
# none:     only for linguistics and history finds that are not about a place, such as a word origin or a decipherment.
location: withheld
region: null               # Required if withheld: a country or broad region
# location_reason: ""      # Needed if a public or none entry mentions something sensitive: why nothing needs protecting
# location_commitment: ""  # Optional if withheld: hash from scripts/commit_location.py, to prove later that you knew the place

# For co-authors, include each GitHub handle inline so every author gets credit:
#   discoverer: "Alice Smith (@alice), Bob Jones (@bob)"
discoverer: "Your Name (@github-handle)"
discovered_date: "YYYY-MM-DD"

# Main panel (the cutout goes beside it):
#   data-plot        -> graph of measured data: elevation profile, spectrum, time series (viewer_data.plot.series)
#   before-after     -> two images of the same place at different dates (images.before and images.after)
#   satellite-cutout -> image only (images.cutout, or coords if the location is public)
#   earth-map        -> footprints and points on a world map (viewer_data.earth_map, public locations only)
#   figure           -> your own compressed figure (images.figure)
viewer: data-plot

# Optional images, <= 150 KB each, under findings/assets/<id>/ (512x512 WebP q=82 works well)
# If the location is withheld: crop tightly, remove landmarks, strip EXIF, and use WebP, PNG or JPEG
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

reported_to: "not yet"     # Authority or expert, and date as YYYY-MM-DD. Required if the location is withheld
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
