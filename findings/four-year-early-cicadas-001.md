---
id: "four-year-early-cicadas-001"
name: "Four-year acceleration in 17-year cicadas"
batch_count: null
short_description: "Warmer summers showed no clear link to reports of 17-year cicadas emerging four years early"
claim: "Across 194 US counties, summer warmth showed no clear link to sightings four years early (adjusted early-to-on-time ratio ×1.15 per °C, permutation p = 0.47). We ran the planned within-brood test even though the four-year rate exceeded our stopping threshold."
claim_type: "null-result"
kind: "null-result"
topic: "biology"
subjects:
- "Animal phenological changes"
- "Insects"
- "Air temperature"
categories:
- "field-observation"
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows broad regions and gives no locations for individual cicadas or observers."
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
- "iNaturalist Research-grade Observations, GBIF DOI 10.15468/ab3s5x"
- "USDA Forest Service Periodical Cicada Broods, Broods IX, X, XIII and XIV"
summary_rows:
- label: "Warmth test"
  value: "194 US counties across four broods"
- label: "Sightings in the test"
  value: "468 four years early and 18,763 on time"
- label: "Early-to-on-time ratio"
  value: "We estimated a factor of 1.15 per extra °C. Resampling whole states gave an interval of 0.76 to 1.78."
- label: "Chance comparison"
  value: "Shuffling temperatures gave a link at least as strong nearly half the time (p = 0.47)."
- label: "One year early"
  value: "For sightings one year early, the planned comparison gave a larger but still uncertain factor of 1.87 per °C (p = 0.10)."
- label: "Main weakness"
  value: "County air temperatures can miss the heat cicadas experience underground."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/four-year-early-cicadas-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Periodical cicada sightings per 1,000 insect records"
    mark: [4]
    rows:
      - "1 year early"
      - "2 years early"
      - "3 years early"
      - "4 years early"
      - "5 years early"
      - "6 years early"
      - "7 years early"
      - "8 years early"
    series:
      - label: "Sightings"
        values: [1.4, 0.44, 0.6, 5.8, 0.08, 0.69, 0.01, 0.14]
  earth_map:
    footprints:
    - label: "US counties in the warmth test"
      lat_min: 34.54
      lat_max: 43.3
      lon_min: -91.84
      lon_max: -69.92
    - label: "US counties in the timing comparison"
      lat_min: 32.35
      lat_max: 43.65
      lon_min: -98.83
      lon_max: -69.92
    caption: "The boxes enclose the counties used in each comparison, based on 2020 US Census boundaries. Only some counties inside each box contributed records."
reproduce:
  command: null
  files:
    - path: findings/code/four-year-early-cicadas-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/four-year-early-cicadas-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "iNaturalist Research-grade Observations via GBIF, DOI 10.15468/ab3s5x, accessed 2026-12-23. Cicada sightings and insect counts cover 2013 to 2026. USDA Forest Service, Periodical Cicada Broods by county (2013). NOAA NCEI monthly county air temperatures, climdiv v1.0.0-20261207. US Census county boundaries (2020) and population estimates (2021)."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "iNaturalist Research-grade Observations via GBIF, DOI 10.15468/ab3s5x, accessed 2026-12-23. Cicada sightings and insect counts cover 2013 to 2026. USDA Forest Service, Periodical Cicada Broods by county (2013). NOAA NCEI monthly county air temperatures, climdiv v1.0.0-20261207. US Census county boundaries (2020) and population estimates (2021)."
  release: ""
  license: "iNaturalist via GBIF is CC BY-NC overall. Each record retains its own licence. USDA Forest Service maps, NOAA NCEI temperatures and US Census boundaries are listed as US government data. For all three sources and the US Census population estimates, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Simon et al. (2022), review of the evolution and ecology of periodical cicadas, DOI 10.1146/annurev-ento-072121-061108."
  - "Cooley et al. (2018), study of four-year jumps and the origins of Brood V, DOI 10.7717/peerj.5282."
  - "Saito et al. (2025), study of emergence timing. An assistant read part of it. DOI 10.1098/rspb.2025.1306."
  result: "Four-year jumps were already well known. Cooley and colleagues proposed that longer growing seasons could speed development. Simon and colleagues reviewed work by White and Lloyd showing faster underground growth in warmer places. We found no direct test of whether warmer summers increase four-year jumps in the material we could check. We had only a partial account of Saito and colleagues’ paper. Two other papers were unavailable. We make no claim of priority. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Among early reports of 17-year cicadas, the sighting rate peaked four years ahead of schedule. We found no clear link to warmer summers, though we could have missed a modest effect.

## Introduction

Periodical cicadas emerge in groups called broods, each on its own schedule. Four-year jumps are well known. John Cooley and colleagues describe early choruses around Chicago in 1969. They suggest that longer growing seasons could help young cicadas finish growing sooner underground.

## Methods

We matched confirmed, openly licensed iNaturalist sightings from 2013 to 2026 to Forest Service brood maps. We excluded early sightings if another brood was due there or in a neighboring county. Our main control for reporting effort was the number of insect records for that county and year. Both counts covered April through July.

The chart covers eight years before scheduled emergence in counties with one mapped 17-year brood. We planned to stop if any off-year rate reached 5% of the on-time rate.

For the warmth test, we compared counties within Broods IX, X, XIII and XIV. Each county needed at least five on-time sightings. We compared sightings four years early with those on time, adjusting for reporting effort in both years. We averaged April through October air temperatures over the first 12 years underground.

## Results

Per 1,000 insect records, we counted 5.80 cicada sightings four years early, 1.40 one year early and 83.59 on time. Only the four-year rate crossed our limit, reaching 6.9% of the on-time rate. We then changed the rule and continued.

In the warmth test, 194 counties had 468 sightings four years early and 18,763 on time. The estimated early-to-on-time ratio was 1.15 times as high per extra degree Celsius. It rose in Brood X, fell in XIII and barely changed in XIV. Brood IX had no early sightings. Shuffling temperatures among states within each brood gave links at least as strong nearly half the time.

## Discussion

Ten counties supplied 73% of early sightings in this test. Some Kentucky sightings may belong to another brood due that year.

After seeing the results, we compared population densities in Broods X and XIII. In denser counties, the ratio rose almost as much for sightings one year early as for those four years early. City residents may report unexpected cicadas more often.

In simulations, the test detected a 1.4-fold increase per degree in 78% of trials. Real sightings varied more. County air temperatures can miss local soil warmth. We could measure soil temperature and count cicadas at fixed spots every year, even in quiet years.

AI read the source texts. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/cicada-primes/>.
