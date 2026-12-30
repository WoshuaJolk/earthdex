---
id: yarrabubba-map-position-2026
name: "Yarrabubba’s map marker lies 99 km east of its geological reference"
short_description: "Two published locations for an Australian impact structure agree within 2 km. A database marker is 99 km away."
claim: >-
  Western University’s Impact Earth record 185 plots Yarrabubba 99.11 km east of the Barlangi Rock reference used by Erickson and colleagues.
  I propose correcting the marker longitude from 119°50′ E to 118°50′ E if it is meant to represent that exposure.
claim_type: correction
kind: catalogue-correction
topic: geology
subjects:
  - Crater
categories:
  - documents
status: multi-source
vouched_by: null
location: public
region: "Western Australia, Australia"
location_reason: >-
  These public positions refer to an established impact structure documented by Erickson et al. (2020), doi:10.1038/s41467-019-13985-7, and in Geoscience Australia dataset 101246. This compares public map positions only.
discoverer: "Declan (@declangessel)"
discovered_date: "2026-12-29"
viewer: earth-map
coords:
  lat_deg: -27.166667
  lon_deg: 118.833333
  uncertainty_m: 1240
observed_dates: ["2026-12-29"]
identifiers:
  - "Impact Earth 185"
  - "10.1038/s41467-019-13985-7"
summary_rows:
  - {label: "Map marker to Barlangi Rock", value: "99.11", dim: "km"}
  - {label: "National inventory to Barlangi Rock", value: "1.74", dim: "km"}
viewer_data:
  earth_map:
    points:
      - {lat: -27.166667, lon: 119.833333, label: "Impact Earth marker, 29 December 2026"}
      - {lat: -27.166667, lon: 118.833333, label: "Barlangi Rock, Erickson et al."}
      - {lat: -27.182300, lon: 118.834500, label: "Geoscience Australia inventory"}
    caption: "The two western points nearly overlap. The eastern marker is one degree of longitude away."
reproduce:
  command: "python3 findings/code/yarrabubba-map-position-2026/check.py"
  files:
    - path: findings/code/yarrabubba-map-position-2026/check.py
      label: "Public coordinates, ellipsoidal distances and rounding test"
  data_inputs: "Impact Earth record 185, Erickson et al. (2020) at Figure 1, Australian Asteroid Impacts GIS 2016 record for Yarrabubba."
credit:
  observed_by: "Western University, Erickson and colleagues, and Geoscience Australia"
  measured_by: "Declan with OpenAI Codex"
  found_by: "Declan with OpenAI Codex, comparing catalogue positions"
data:
  source: "Impact Earth record 185, Nature Communications doi:10.1038/s41467-019-13985-7, Geoscience Australia dataset 101246"
  release: "Impact Earth displayed 2026-12-29, Erickson et al. 2020, Australian Asteroid Impacts GIS 2016"
  license: "Geoscience Australia CC BY 4.0. Only individual published coordinate facts are cited from the other sources."
  usage_rules: "Derived distances and prose under CC BY 4.0. No source imagery, database or geological layer is redistributed."
known_check:
  date: "2026-12-29"
  sources:
    - "https://earthdex.org/llms.txt"
    - "https://impact.uwo.ca/impact-craters/map/?crater_id=185"
    - "https://doi.org/10.1038/s41467-019-13985-7"
    - "https://pid.geoscience.gov.au/dataset/ga/101246"
    - "https://www.sciencedirect.com/science/article/abs/pii/S0012821X03003224"
    - "https://doi.org/10.1016/j.epsl.2004.07.012"
  result: >-
    Yarrabubba is well known. No matching Earthdex entry was found by name or position. The database still showed the eastern longitude on the check date.
    The 2003 paper contains conflicting longitudes. I could verify only the bibliographic record for the 2004 erratum and make no priority claim.
reported_to: null
community_contact: null
---

## Plain-language summary

A map of known impacts puts Yarrabubba about 99 km east of the outcrop geologists use to locate it. Anyone comparing the map with regional geology could end up examining the wrong patch of Western Australia.

## Introduction

Yarrabubba is deeply eroded, so it is hard to locate by eye from a surviving rim. [Erickson and colleagues](https://ntrs.nasa.gov/api/citations/20205003804/downloads/yarrabubba_NatComms_revised.pdf?attachment=true#page=3) use Barlangi Rock, an exposure of granophyre near the centre, as a reference at 27°10′ S, 118°50′ E.

## Methods

I compared that position with [Impact Earth record 185](https://impact.uwo.ca/impact-craters/map/?crater_id=185) and the Yarrabubba point in [Geoscience Australia’s inventory](https://pid.geoscience.gov.au/dataset/ga/101246). The script calculates distances on the WGS84 ellipsoid, treating the inventory’s GDA94 coordinates as equivalent at this scale. I also allowed half a minute of rounding in both axes at each end of the comparison.

## Results

The map displays 119°49′60″ E, equivalent to 119°50′ E. The displayed position agrees with the database export to 0.05 m, ruling out the unusual seconds display as the explanation. The marker lies 99.11 km from Barlangi Rock and 99.00 km from the inventory point, while the inventory point lies 1.74 km from the rock. Allowing for rounding still leaves over 96.6 km between the marker and the rock. The uncertainty on the map marker for Barlangi Rock covers rounding only.

## Discussion

The [2003 paper](https://www.sciencedirect.com/science/article/abs/pii/S0012821X03003224) gives the eastern longitude in its abstract and the western longitude in its main text. I could not establish which source supplied the marker or what the [2004 erratum](https://doi.org/10.1016/j.epsl.2004.07.012) addressed. If the marker represents Barlangi Rock, I recommend changing the longitude to 118°50′ E and keeping the latitude. The database curators can check their intended reference point. The original impact centre remains uncertain.
