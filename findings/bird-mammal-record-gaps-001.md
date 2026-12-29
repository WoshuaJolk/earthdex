---
id: "bird-mammal-record-gaps-001"
name: "GBIF bird and mammal records"
batch_count: null
short_description: "Our forecast missed its target for identifying rediscovered birds and mammals"
claim: "Our forecast from GBIF records missed the preset AUC target of 0.70, scoring 0.572 for 61 rediscovered species versus 73 listed as extinct. Time missing alone scored 0.748, but long gaps also influence extinction assessments."
claim_type: "null-result"
kind: "null-result"
topic: "biology"
subjects:
- "Birds"
- "Mammals"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The worldwide footprint reveals no individual sightings, habitats or search sites."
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
- "GBIF occurrence search, 2026-12-23"
- "IUCN Red List category EX as supplied by GBIF"
- "doi:10.1371/journal.pone.0022531, Table S1"
summary_rows:
- label: "Gap in GBIF records"
  value: "1,545 bird and mammal species had records before 1960 and none from 1960 through 1989."
- label: "Recorded again, 1990 to 2025"
  value: "893 of 1,545 species (58%)"
- label: "Predicting later records"
  value: "The main forecast scored 0.683. A second method used as a cross-check scored 0.713. The target was 0.70."
- label: "Identifying rediscoveries"
  value: "The forecast scored 0.572. Counting only preserved specimens and material samples raised the score to 0.666. The target was 0.70."
- label: "Time missing alone"
  value: "This scored 0.748 on rediscoveries. Long gaps also influence extinction assessments."
- label: "Main weakness"
  value: "Of 73 species listed as extinct, 13 had later records. A new entry alone cannot establish survival."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/bird-mammal-record-gaps-001/chart-data.csv", "x": "apparent", "y": ["all_records", "samples"], "line": ["gap", "target", "chance"]}
    mode: "scatter"
    x_label: "Species listed as extinct with later records (out of 73)"
    y_label: "Score for ranking rediscovered species above those listed as extinct"
    series:
      - label: "Any qualifying record"
        style: points
        points:
          [[13, 0.572]]
      - label: "Preserved specimens or material samples only"
        style: points
        points:
          [[5, 0.666]]
      - label: "Time missing alone"
        style: line
        points:
          [[5, 0.748], [13, 0.748]]
      - label: "Preset target"
        style: line
        points:
          [[5, 0.7], [13, 0.7]]
      - label: "Chance"
        style: line
        points:
          [[5, 0.5], [13, 0.5]]
  earth_map:
    footprints:
    - label: "Worldwide GBIF records"
      lat_min: -90
      lat_max: 90
      lon_min: -180
      lon_max: 180
    caption: "GBIF collects sightings and museum records worldwide. The map shows the scope of the collection. The records cannot tell us how hard people searched."
reproduce:
  command: null
  files:
    - path: findings/code/bird-mammal-record-gaps-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "GBIF occurrence search for birds and mammals, including IUCN Red List categories, 23 December 2026. Scheffers and colleagues (2011), The World's Rediscovered Species: Back from the Brink? PLOS ONE, Table S1, accessed 23 December 2026."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "GBIF occurrence search for birds and mammals, including IUCN Red List categories, 23 December 2026. Scheffers and colleagues (2011), The World's Rediscovered Species: Back from the Brink? PLOS ONE, Table S1, accessed 23 December 2026."
  release: ""
  license: "GBIF records retain their publishers’ licences (CC0, CC BY or CC BY-NC). For IUCN Red List categories supplied by GBIF, licence not recorded in our notes. Scheffers and colleagues (2011), article and Table S1, CC BY. Only aggregate results are shown."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Scheffers and colleagues (2011), PLOS ONE, doi:10.1371/journal.pone.0022531. We consulted the article and Table S1 on rediscovered species."
  - "Fisher and Blomberg, Correlates of rediscovery and the detectability of extinction in mammals, doi:10.1098/rspb.2010.1579. We read only the abstract."
  - "Lindken and colleagues (2024), Global Change Biology, doi:10.1111/gcb.17107. We read only the abstract."
  - "We tried to download the species tables from Lindken and colleagues on Dryad, including doi:10.5061/dryad.v6wwpzh31. Access required a login."
  result: "Scheffers and colleagues documented rediscoveries. Fisher and Blomberg found that mammals were more often wrongly considered extinct after habitat loss than after hunting or the introduction of predators. The closest study we found was by Lindken and colleagues. It covered 856 lost and 424 found species. We could not check their Dryad tables. PubMed Central also blocked automated access. This search left open whether anyone had run the same forecast."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

After gaps of at least 30 years, 58% of the bird and mammal species studied had another record. Our forecast missed its target for identifying species found alive.

## Introduction

GBIF collects sightings and museum records worldwide. It has a dodo record dated 1936 and three more dated between 1990 and 2025. On paper, even the dodo returned. Could older records guide searches for missing animals?

## Methods

We required a record before 1960 and none from 1960 through 1989. One qualifying record dated 1990 through 2025 counted as a return. We lacked data for 76 of 865 eligible mammals.

We trained the forecast on species with similar gaps by 1960, using outcomes through 1989. For the 1990 test, we used only earlier records. Clues included gap length, record counts, countries and reports of related species. Our main control ranked shorter gaps first. We also shuffled the training outcomes to see how chance would score.

We kept the list by Scheffers and colleagues out of training. We compared 61 species rediscovered in 1990 or later with 73 listed as extinct in GBIF’s IUCN Red List data.

Our score (AUC) measures how often species with later records outranked those without. The rediscovery test measured how often a species found alive outranked one listed as extinct. Ties count for half. Chance scores 0.5. We set a target of 0.70 for both tests.

## Results

Of 1,545 species, 893 had later records. The forecast scored 0.683 (95% range 0.657 to 0.710). Its gain over the control was uncertain at 0.014 (95% range −0.008 to 0.037). Shuffling gave 0.500. A second method, planned only as a cross-check, scored 0.713.

On rediscoveries, the forecast scored 0.572 and time missing alone scored 0.748.

Of 73 species listed as extinct, 13 (18%) had later records, above our 5% limit. As planned, we repeated both tests counting only preserved specimens and material samples. Even then, 5 of 73 (7%) had later records. The rediscovery score rose to 0.666. For later records the forecast scored 0.676, beating the control by 0.041 (95% range 0.016 to 0.063).

## Discussion

Long gaps influence extinction assessments, giving the control an advantage. Gaps may reflect little searching or missing online records. Old names or incorrect dates could explain apparent returns. We have not checked individual records or contacted the authors or data providers. They may have reasons we cannot see for their choices.

We added no forecast tests after seeing results. We recommended no candidates. We would check apparent returns and old names, then test once at a different cutoff year under preset rules.

AI read the sources. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/lazarus-species/>.
