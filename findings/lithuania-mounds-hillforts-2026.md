---
id: lithuania-mounds-hillforts-2026
name: "11 possible burial mound sites and hillforts in Lithuania"
batch_count: 11
short_description: "A lidar search of 99% of Lithuania left 11 places that may be unrecorded burial mounds or hillforts"
claim: >-
  A computer search of 65,246 one-kilometre lidar tiles, which cover about 99% of the land of Lithuania, left 11 places that may be unrecorded burial mounds or hillforts.
  They are candidates by shape only. We expect two or three of them to be real.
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
discovered_date: "2026-12-27"

viewer: sketch

images:
  cutout: null
  before: null
  after: null
  figure: null

sketch:
  shape: cluster
  size_m: 60
  height_m: 1
  setting: forest

evidence_commitment:
  - 562d3279652c2ad48c86935bb2f5ff521068046caf89d98606bc8fab285d04ac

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
  - label: "Places an AI looked at one by one"
    value: "about 1,550"
  - label: "Candidates left"
    value: "11"
    dim: "our odds that each is real: 5% to 60%, updated 2026-12-31"
  - label: "Blind test, barrows"
    value: "27 of 43"
    dim: "known sites scored high, 6% of random forest spots"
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
  usage_rules: "Credit the National Land Service of Lithuania."

known_check:
  date: "2026-12-27"
  sources:
    - "Lithuanian Cultural Heritage Register, full copy, searched on our own machine"
    - "Lists of newly found hillforts and burial mounds, 2017 to 2024, searched on our own machine"
    - "Old maps from the 1860s to 1993, aerial photographs and the state map of buildings"
  result: "No match for the 11 places. The register is incomplete, and experts may know places that they have not published."

reported_to: "Kultūros paveldo departamentas (Department of Cultural Heritage, Lithuania), 2026-12-30"
community_contact: null
---

## Plain-language summary
Laser scans from planes show the ground under the trees. A computer went through the scans of almost all of Lithuania and looked for old burial mounds and hillforts that are not in the state register. After all checks, 11 places are left.

## Introduction
Lithuania has close to 900 registered hillforts and many burial mounds, and a lot of them lie under forest. Experts still find new ones, so we wanted to know what a search of the whole country would show.

## Methods
We made ground maps with 1 m detail from 65,246 tiles. The lidar data miss about 1% of the land. One program marked steep hills and a second one marked small round mounds. Both learned from registered sites and ranked everything they marked. An AI (Claude) then looked at pictures of about 1,550 places, one by one. The interesting ones were compared with aerial photographs, old maps, the heritage register and lists of recent finds.

## Results
The programs marked 507,155 hill shapes and 13.5 million small mounds, so the ranking matters most. We tested it on real sites that the model did not know:

- 43 registered barrow sites that were missing from our first copy of the register: 27 got a high score, against 6% of random places in nearby forest.
- 52 barrow sites found by an archaeologist and listed in the 2024 yearbook of Lithuanian archaeology: 27 got a high score, against 1% of random places in nearby forest.
- 67 hillforts that archaeologists found in 2022 to 2024: 27 were among the top 2% of all hills, against 1% of random places.

## Discussion
A high score is not proof. More than 86,000 unregistered groups of mounds also got one, and almost all of them are surely not barrows. In a blind test on pictures the AI could not tell real barrows from look-alikes such as charcoal-burning sites, dunes and stone heaps. Nobody has checked the 11 places on the ground, and this search does not show that nothing else is left to find. A visit by a qualified person, with permission, would settle each place. Please do not search for, visit or dig at them.

## Corrections
- 2026-12-31: A better method scored the five possible barrow sites of this entry again. Three now look better (50% to 60% instead of 10% to 35%), two look worse (5% instead of 10%). The six possible hillforts were not scored again. We now expect two or three of the 11 places to be real, not one or two. The new search is in the entry lithuania-burial-mounds-2026.
