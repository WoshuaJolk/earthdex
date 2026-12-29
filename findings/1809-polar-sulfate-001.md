---
id: "1809-polar-sulfate-001"
name: "1809 volcanic sulfate layer"
batch_count: null
short_description: "Our polar ice test couldn’t tell which side of the equator the 1809 sulfate came from"
claim: "We rejected the 1809 latitude estimate because our 90% ranges covered 17 of 18 known eruptions but missed Tambora, a required control. An exploratory comparison of 13 tropical eruptions found no clear link between latitude and Greenland’s share of sulfate deposition (Spearman ρ = 0.28, p = 0.35)."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
- "Volcanic deposits (Ice core records, Paleoclimate)"
- "Volcanic eruptions"
- "Sulfate"
categories:
- "sensor-records"
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the global coverage of a published eruption catalogue and gives no individual sampling locations."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "10.1594/PANGAEA.971968"
- "eVolv2k v4, 1809 event"
- "10.1029/2020JD033578"
- "10.5194/cp-10-1707-2014"
summary_rows:
- label: "Greenland’s share in 1809"
  value: "56% of the sum of the Greenland and Antarctic sulfate readings"
- label: "Known eruptions"
  value: "The 90% ranges included 17 of 18 true latitudes. The method scored better than shuffled readings (p ≈ 0.001)."
- label: "Main weakness"
  value: "Krakatau passed. Tambora lies at 8°S, outside its range of 11°S to 75°S. Both had to pass."
- label: "Exploratory comparison"
  value: "We found no clear link between latitude and Greenland’s share in 13 tropical eruptions."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/1809-polar-sulfate-001/chart-data.csv", "x": "latitude", "y": ["share"], "line": ["reference"]}
    mode: "scatter"
    x_label: "Volcano latitude (°, negative south)"
    y_label: "Greenland’s share of combined sulfate readings (%)"
    series:
      - label: "Known tropical eruptions"
        style: points
        points:
          [[-16.8, 35.7], [-16.6, 67.1], [-8.4, 58.8], [-8, 45.6], [-6, 62.9], [0.3, 70.6], [1.4, 42.2], [4.9, 44.4],
           [6.1, 73.4], [13, 66.3], [13.7, 35.1], [15.1, 65.8], [19.5, 91.4]]
      - label: "1809 share (56%, latitude unknown)"
        style: line
        points:
          [[-16.8, 56], [19.5, 56]]
  earth_map:
    footprints:
    - label: "Worldwide eruption records in eVolv2k"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "The eVolv2k catalogue covers eruptions worldwide. The sulfate readings come from Greenland and Antarctica. The source of the 1809 layer remains unknown."
reproduce:
  command: null
  files:
    - path: findings/code/1809-polar-sulfate-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Michael Sigl and Matthew Toohey (2024), eVolv2k v4, PANGAEA 971968, supplied the 1809 record and 12 chart points. We calculated the Pinatubo share from measurements by Sigl and colleagues (2015). Lauren R. Marshall and colleagues quoted them in their 2021 paper (DOI 10.1029/2020JD033578). We used their volcanic forcing and sulfate deposition tool on 2026-12-23. A. Guevara-Murua and colleagues (2014) analysed the Bogotá and Lima accounts (DOI 10.5194/cp-10-1707-2014). William Hutchison and colleagues described the ash chemistry in a 2024 COT-INTIMATE-THM conference abstract."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Michael Sigl and Matthew Toohey (2024), eVolv2k v4, PANGAEA 971968, supplied the 1809 record and 12 chart points. We calculated the Pinatubo share from measurements by Sigl and colleagues (2015). Lauren R. Marshall and colleagues quoted them in their 2021 paper (DOI 10.1029/2020JD033578). We used their volcanic forcing and sulfate deposition tool on 2026-12-23. A. Guevara-Murua and colleagues (2014) analysed the Bogotá and Lima accounts (DOI 10.5194/cp-10-1707-2014). William Hutchison and colleagues described the ash chemistry in a 2024 COT-INTIMATE-THM conference abstract."
  release: ""
  license: "eVolv2k v4 is CC BY 4.0. We converted its Greenland fractions to percentages. The Marshall tool uses the GNU Affero General Public License, version 3. The Marshall paper is CC BY. The Guevara-Murua paper is CC BY 3.0. For the original Pinatubo measurements, licence not recorded in our notes. For the Hutchison abstract, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "We read the full study by Guevara-Murua and colleagues (2014) on the December 1808 observations in Bogotá and Lima."
  - "We read the 2024 conference abstract by Hutchison and colleagues on sulfur and ash in polar ice and searched for later work."
  - "We checked the Smithsonian Global Volcanism Program catalogue for large tropical eruptions with and without historical accounts."
  - "We made 15 searches of old books in the Internet Archive. These included searches for descriptions of the lunar eclipse of 3 November 1808."
  - "We checked The Climate of London, Belfast Monthly Magazine, CLIWOC 2.1 ship logs and historical American newspapers at the Library of Congress for weather observations."
  result: "Guevara-Murua and colleagues had already argued for a tropical eruption. Hutchison and colleagues suggested several eruptions. We found no full paper on their 1809 results. The notes do not list every source searched for later work. Our regional estimate relied on two eruptions without historical accounts in the Smithsonian catalogue. We had no fair control for it. We found no description of the November eclipse and saw only a search excerpt from the Columbia Journals. The London diary, ship haze reports and newspaper searches also failed to pick out Tambora. We could not test the Belfast reports against Tambora. The two ships in the 1809 tropical temperature sample disagreed."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In December 1808, people in Bogotá mistook the dim sun for the moon. Our ice test couldn’t tell whether the haze came from north or south of the equator.

## Introduction

Volcanic sulfur can form tiny particles that dim sunlight. Some sulfur settles on Greenland and Antarctica as a compound called sulfate. For an eruption of unknown date, the year in the ice record marks when sulfate levels began to rise. The 1809 layer could therefore record an eruption in late 1808.

## Methods

Latitude measures how far north or south a place lies. We hid the latitude of each of 18 known eruptions. Marshall and colleagues used a climate model to predict how much sulfate would reach each ice sheet. We worked backwards from the sulfate readings and the eruption month to estimate a range of latitudes.

We aimed to cover the true latitude 90% of the time. We decided in advance that two controls, Krakatau and Tambora, had to fall inside their own ranges. We shuffled the pairs of readings among eruptions to test against chance.

## Results

The method scored better than the shuffled trials. The broad ranges covered 17 of 18 true latitudes, including Krakatau’s. Tambora lies at 8°S. Its range ran from 11°S to 75°S.

For the 1809 layer, assuming a December eruption gave a range entirely south of the equator. Leaving the month open gave a range that crossed the equator. We rejected both estimates because the method placed Tambora too far south.

After missing Tambora, we chose to compare 13 known tropical eruptions recorded on both ice sheets. For each, we divided Greenland’s reading by the sum of both readings. Two eruptions on opposite sides of the equator gave similar shares. Nicaragua’s was 66.3% and Peru’s was 67.1%. The chart line marks the 1809 share of 56%.

## Discussion

In this exploratory test, we saw no clear rise in Greenland’s share farther north. We did not establish how small a trend this sample could detect.

Guevara-Murua and colleagues argued in 2014 that reports from Bogotá and Lima in the same weeks pointed to a tropical eruption. The cone of light in Lima could also have been zodiacal light, a natural glow after sunset. The authors may have had reasons we cannot see for interpreting it as volcanic. We have not contacted them. AI read the published accounts and searched historical texts. No specialist checked those readings.

In a 2024 conference abstract, Hutchison and colleagues reported signs of different types of ash in ice from around 1809. Several eruptions may have contributed. Matching the chemistry of those grains to ash from known volcanoes could identify one or more sources.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/mystery-eruption/>.
