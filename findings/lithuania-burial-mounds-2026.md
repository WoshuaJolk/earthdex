---
id: lithuania-burial-mounds-2026
name: "29 possible burial mound sites in Lithuania"
batch_count: 29
short_description: "A rebuilt lidar search of Lithuania left 29 places that may be unrecorded burial mounds. About half may be real"
claim: >-
  A second computer search of about 99% of the land of Lithuania, with small neural networks in place of shape measurements, left 29 places that may be unrecorded burial mounds.
  They are candidates by shape only. We expect about half of them to be real barrows.
claim_type: new discovery
kind: earthwork
topic: archaeology
subjects:
  - Archaeological areas
  - Temperate mixed forest
  - Digital elevation/terrain model (DEM)
categories:
  - lidar
  - historical-maps
  - aerial-photography
status: candidate
vouched_by: null

location: withheld
region: "Lithuania"
country: Lithuania

discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-31"

viewer: data-plot

viewer_data:
  plot:
    x_label: "False alarms (% of random forest places)"
    y_label: "Known burial sites found (% of 43, rounded)"
    series:
      - label: "First version"
        points: [[2, 60], [5, 65], [10, 70]]
      - label: "New version"
        points: [[2, 90], [5, 95], [10, 95]]

images:
  cutout: null
  before: null
  after: null
  figure: null

sketch:
  shape: cluster
  size_m: 60
  height_m: 0.5
  setting: forest

evidence_commitment:
  - 33ce5722441c3df2948febb2c671b735e387c60107fa0e42bc58e009bbdfb0b8

coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null

observed_dates: []
identifiers: []

summary_rows:
  - label: "Area searched"
    value: "about 99% of Lithuania"
    dim: "64,421 km2 in 65,246 lidar tiles"
  - label: "Candidates left"
    value: "29"
    dim: "our odds that each is real: 25% to 65%"
  - label: "Blind test"
    value: "40 of 43"
    dim: "known sites found, 27 with the first version"
  - label: "First 50 places of the list"
    value: "30 already known"
    dim: "barrow sites that archaeologists know but our first copy of the register did not have"
  - label: "False marks in the country"
    value: "3,100"
    dim: "146,000 with the first version, when half of the small known sites are found"
  - label: "Checked on the ground"
    value: "No"

reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "National airborne lidar of Lithuania (Lidar_DR_LT, 2019-2026). Tile names are left out to protect the places."

credit:
  observed_by: "National Land Service of Lithuania (lidar)"
  measured_by: "Danielius Stasiulis, with Claude (Anthropic)"
  found_by: "Danielius Stasiulis, with Claude (Anthropic)"

data:
  source: "Lidar_DR_LT national airborne lidar, 2019-2026, from geoportal.lt"
  release: "Downloaded December 2026"
  license: "Public state data. The metadata name no specific licence, so this entry contains no lidar image or data."
  usage_rules: "Name the source: Lidar_DR_LT, National Land Service of Lithuania, 2026-12."

known_check:
  date: "2026-12-31"
  sources:
    - "Lithuanian Cultural Heritage Register, copies from two state portals, searched on our own machine"
    - "Seven articles on newly found burial mounds in the yearbook of Lithuanian archaeology, 2017 to 2024, searched on our own machine"
    - "Old maps from the 1860s and 1930s, aerial photographs and the state map of buildings"
  result: "No match for the 29 places. Three more places turned out to be published already and were taken out. The register is incomplete, and experts may know places that they have not published. We expect about 11 of the 29 to be both real and new."

reported_to: "Kultūros paveldo departamentas (Department of Cultural Heritage, Lithuania), 2026-12-31"
community_contact: null
---

## Plain-language summary
Laser scans from planes show the ground under the trees. A computer went through the scans of almost all of Lithuania and looked for old burial mounds that are not in the state register. After our first search we rebuilt the method. The new version finds more of the known sites and raises far fewer false alarms. It left 29 places, and we expect about half of them to be real.

## Introduction
Lithuania has hundreds of registered barrow sites, and many of them lie under forest. Our first search (entry lithuania-mounds-hillforts-2026) found 27 of 43 known sites in a blind test. We wanted to know if a better method could find more.

## Methods
The first version measured the shape of every small bump. The new version is a set of five small neural networks. They look at the picture of each bump, up close and with 240 m of surroundings. They learned from registered sites and from their own worst mistakes in the whole country. Every place was scored by networks that had not seen it in training. Neighbouring mounds and the distance to known barrow sites then helped to rank the places. An AI (Claude) looked at the best ones, and we compared them with aerial photographs, old maps, the heritage register and lists of recent finds.

## Results
- Known sites: 40 of 43 registered barrow sites that the first version had not known were found, against 27 before, at the same level of false alarms.
- False marks: 3,100 in the whole country at the score where half of 526 small registered sites are found, against 146,000 before.
- Top of the list: we took the first 50 places in the country that were missing from our first copy of the register. Archaeologists already know 30 of them as barrow sites. In the area of a field survey published in 2025 it is 21 of 25. No network had seen the place that it scored.
- Other countries, without a single local example: 70% of the tested mound groups in Poland, 68% in the Netherlands and 44% in England, when 1 in 100 other bumps is wrongly marked.

All tests are described in the paper, which has not been peer reviewed: https://doi.org/10.5281/zenodo.25824096

## Discussion
The 29 places are candidates by shape only. Old charcoal-burning places, natural hummocks and military earthworks can look the same. The ranking prefers areas with many known barrows, so a lone mound elsewhere can be missed. In 42% of the small registered sites no clear mound is visible any more, and no method can find those. We have not checked the 29 places on the ground. A visit by a qualified person, with permission, would settle each place. Please do not search for, visit or dig at them.
