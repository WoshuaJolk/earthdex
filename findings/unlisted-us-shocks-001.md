---
id: "unlisted-us-shocks-001"
name: "American Stories"
batch_count: null
short_description: "US newspaper search leaves 15 candidate earthquakes absent from checked catalogues"
claim: "A search of 2.95 million US newspaper pages from 1850 to 1889 left 15 candidate earthquake reports east of 105° W without a match in the catalogues checked. The strongest candidate links four papers reporting shaking in Tennessee and Illinois in April 1874, possibly on different dates."
claim_type: "confirmation"
kind: "unexplained-signal"
topic: "geology"
subjects:
- "Earthquake occurrences"
- "Earthquake magnitude/intensity"
categories:
- "documents"
- "seismic"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map uses public places from the 2020 US Census gazetteer and identifies no individual homes or people."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "American Stories"
- "NUREG-2115, vol. 4, table B-1"
- "NRC ML12048A858"
- "CEUS-SSC Rev7"
- "USGS ComCat"
- "USGS OFR 84-225"
summary_rows:
- label: "Pages searched"
  value: "2.95 million US newspaper pages, 1850 to 1889"
- label: "Candidates"
  value: "15 total, with good support for one, fair support for three and weak support for eleven"
- label: "Strongest case"
  value: "Western Tennessee and Cairo, Illinois, April 1874"
- label: "Location test"
  value: "Only 4 of 9 known shocks placed within 300 km"
- label: "Main weakness"
  value: "Reprints can make one account look like several witnesses. No original page images were checked."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/unlisted-us-shocks-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Listed earthquakes with a newspaper match (%)"
    unit: "%"
    rows:
      - "Magnitude 2 to below 3"
      - "Magnitude 3 to below 4"
      - "Magnitude 4 and above"
    series:
      - label: "On the real dates"
        values: [52, 61, 82]
      - label: "On shifted dates (chance)"
        values: [23, 22, 14]
  earth_map:
    points:
    - lat: 36.05
      lon: -89.38
      label: "Dyersburg, TN"
    - lat: 36.34
      lon: -89.16
      label: "Troy, TN"
    - lat: 36.01
      lon: -88.42
      label: "Huntingdon, TN"
    - lat: 37.01
      lon: -89.18
      label: "Cairo, IL"
    - lat: 32.47
      lon: -93.79
      label: "Shreveport, LA"
    - lat: 42.5
      lon: -90.71
      label: "Dubuque, IA"
    - lat: 35.97
      lon: -83.95
      label: "Knoxville, TN"
    - lat: 27.97
      lon: -82.47
      label: "Tampa, FL"
    - lat: 34.18
      lon: -82.38
      label: "Abbeville, SC"
    - lat: 34.97
      lon: -80.08
      label: "Wadesboro, NC"
    - lat: 30.27
      lon: -98.88
      label: "Fredericksburg, TX"
    - lat: 41.09
      lon: -73.92
      label: "Nyack, NY"
    - lat: 40.22
      lon: -74.0
      label: "Asbury Park, NJ"
    - lat: 43.23
      lon: -71.71
      label: "Contoocook, NH"
    - lat: 40.49
      lon: -94.41
      label: "Grant City, MO"
    - lat: 42.1
      lon: -79.24
      label: "Jamestown, NY"
    caption: "Dots mark towns in newspaper accounts. Centres are unknown. Four April 1874 points are tentative. Kentucky (23 November 1856) and East Tennessee (18 December 1879) are omitted because only regions were given."
reproduce:
  command: null
  files:
    - path: findings/code/unlisted-us-shocks-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/unlisted-us-shocks-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Accessed 2026-12-23. American Stories, machine transcription of the Library of Congress Chronicling America newspapers, 1800 to 1889, with 1850 to 1889 used for testing. 2020 US Census gazetteer of places. Central and Eastern United States Seismic Source Characterization (CEUS-SSC), NUREG-2115, volume 4, table B-1, and the Electric Power Research Institute master earthquake catalogue, revision 7. US Geological Survey (USGS) ComCat, US events from 1800 to 1899, and United States Earthquake Data File, Open-File Report 84-225. Rockwood, Notices of Recent American Earthquakes, American Journal of Science, 1872 to 1886. Holden, A Catalogue of Earthquakes on the Pacific Coast, 1769 to 1897, published in 1898."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Accessed 2026-12-23. American Stories, machine transcription of the Library of Congress Chronicling America newspapers, 1800 to 1889, with 1850 to 1889 used for testing. 2020 US Census gazetteer of places. Central and Eastern United States Seismic Source Characterization (CEUS-SSC), NUREG-2115, volume 4, table B-1, and the Electric Power Research Institute master earthquake catalogue, revision 7. US Geological Survey (USGS) ComCat, US events from 1800 to 1899, and United States Earthquake Data File, Open-File Report 84-225. Rockwood, Notices of Recent American Earthquakes, American Journal of Science, 1872 to 1886. Holden, A Catalogue of Earthquakes on the Pacific Coast, 1769 to 1897, published in 1898."
  release: ""
  license: "American Stories is CC BY 4.0. The CEUS-SSC master catalogue project-site licence allows reuse, as recorded in our notes. Licences for the 2020 US Census gazetteer, NUREG-2115, USGS ComCat, USGS Open-File Report 84-225, Rockwood and Holden are not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "N. Moran’s 2025 seismology meeting abstract on newspaper evidence for earthquakes in the New Madrid region."
  - "NUREG-2115, volume 4, table B-1, the printed central and eastern US earthquake catalogue."
  - "USGS ComCat, a national earthquake catalogue searched for US events from 1800 to 1899."
  - "CEUS-SSC revision 7, the full regional master catalogue including records omitted from the printed table."
  - "USGS Open-File Report 84-225, a data file of earthquakes felt in the United States."
  - "Rockwood’s Notices of Recent American Earthquakes, historical reports searched by date for 1872 to 1886."
  - "Holden’s 1898 Pacific Coast earthquake catalogue, a historical date check with limited relevance to eastern reports."
  result: "Moran had already reported the general finding. Whether the same events appeared in that work is unknown. The printed table deliberately leaves out some smaller shocks. The master catalogue accounted for four cases reported in 13 to 19 papers each. The 15 remaining candidates had no match in the modern lists checked. Rockwood’s list for 1874 had no matching April shock. We did not check state or Canadian lists separately or inspect original page images. Catalogue compilers may have other reasons for exclusions that we cannot see. We have not contacted the catalogue compilers."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

US newspapers from 1850 to 1889 contain reports of 15 possible earthquakes missing from the lists we checked. The strongest case comes from Tennessee, but the papers may describe shaking on different Sundays.

## Introduction

Small earthquakes can leave a record in local news even when they escape national lists. N. Moran reported this in the New Madrid region in 2025. How often could copied stories or mistaken dates fool a wider search?

## Methods

We searched 2.95 million pages of machine-transcribed newspapers in American Stories. We looked for earthquake mentions near words like “felt” or “shook.” We grouped accounts by date and place and screened out likely misdated copies. We kept groups with at least two distinct texts or two towns. East of 105° W, 211 groups had no match in the initial earthquake lists. An AI read excerpts from all 211. No specialist checked the readings. We saw no original pages.

Our main control shifted earthquake dates by months to measure accidental matches. We also tested whether the search could locate nine large known earthquakes without seeing their catalogue entries.

## Results

The search dated eight of nine shocks to within a day but placed only four within 300 km of their known centres. It missed Charleston in 1886 by 591 km.

The chart groups eastern earthquakes by magnitude, a measure of size. For magnitudes from 2 to below 3, 52% matched newspaper reports, compared with 23% after shifting dates. For 3 to below 4 the figures were 61% and 22%. For 4 and above they were 82% and 14%.

After further checks, 15 cases still lacked a match. We judged one candidate well supported, three fair and eleven weak. Four papers described shaking in western Tennessee and Cairo, Illinois, in April 1874. The *Whig and Tribune* text says “Sunday the 18th” for Dyersburg and Huntingdon. Sunday fell on April 19. The Troy account appears in text dated April 17, and a similar Cairo story already appeared on April 14.

## Discussion

After seeing the initial results, we reviewed all 211 groups instead of a random 60. We then added another US Geological Survey list and the full regional catalogue. The full catalogue accounted for four widely reported shocks.

We also measured how often newspaper groups matched listed earthquakes. Depending on newspaper count, shifting dates left 22% to 57% of the original match rate. Our target was below 20%. Accidental matches could hide unlisted shocks. We left western groups and single reports unread. We cannot estimate how many earthquakes went unlisted.

Blasts can mimic shaking. Eight papers reporting the Dubuque shock appear to repeat one telegram. To settle whether the April reports describe the same day, compare the original pages with the *Troy Signal* account cited by *The Milan Exchange*.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/newspaper-quakes/>.
