---
id: "roman-road-detours-001"
name: "Itiner-e (2024)"
batch_count: null
short_description: "A walking model spotted Roman roads we hid but struggled with gaps suggested by maps or milestones"
claim: "For 3,789 detours on Itiner-e (2024), the model scored 0.61 AUC for predicting support from older maps (95% interval 0.45 to 0.75) and 0.51 for milestones (0.35 to 0.67). Both intervals include chance (0.5), and straight-line distance alone scored higher on both tests."
claim_type: "null-result"
kind: "null-result"
topic: "archaeology"
subjects:
- "Roads"
- "Archaeological areas"
- "Terrain elevation"
categories:
- "historical-maps"
- "elevation-models"
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only a broad study region and gives no positions for individual sites, stones or stretches of road."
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
- "Itiner-e 2024, Zenodo 17122148"
- "LIST v1.2, Zenodo 10473706"
summary_rows:
- label: "Hidden roads"
  value: "AUC of 0.87 for 4,864 hidden connections compared with 3,789 existing detours."
- label: "Control comparisons"
  value: "Detour alone scored 0.846 and cross-country walking time alone scored 0.555. Shuffling the answers gave 0.48 to 0.51."
- label: "Older maps"
  value: "11 walks met the rule. The model scored 0.61 (95% interval 0.45 to 0.75). Straight-line distance alone scored 0.833."
- label: "Milestones"
  value: "26 walks met the rule. The model scored 0.51 (95% interval 0.35 to 0.67). Straight-line distance alone scored 0.71."
- label: "Looser map rule"
  value: "After the original tests failed, the loosest rule gave 425 walks. The model scored 0.52 at similar distances (95% interval 0.48 to 0.56)."
- label: "Main weakness"
  value: "Few walks met either original rule. Neither clue confirms that a road ran there."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-road-detours-001/chart-data.csv", "x": "pairs", "y": ["hidden", "maps", "stones", "looser"], "line": ["chance"]}
    mode: "scatter"
    x_label: "Pairs with a hidden road or a clue (count)"
    y_label: "Ranking score (AUC)"
    series:
      - label: "Hidden roads"
        style: points
        points:
          [[4864, 0.87]]
      - label: "Older maps"
        style: points
        points:
          [[11, 0.61]]
      - label: "Milestones"
        style: points
        points:
          [[26, 0.51]]
      - label: "Looser map rule chosen later, similar distances"
        style: points
        points:
          [[425, 0.52]]
      - label: "Guessing"
        style: line
        points:
          [[11, 0.5], [4864, 0.5]]
  earth_map:
    footprints:
    - label: "Roman road study area in Europe, North Africa and western Asia"
      lat_min: 22.5
      lat_max: 57
      lon_min: -10.5
      lon_max: 46
    caption: "The box shows where we selected ancient places from Pleiades. We tested neighbouring pairs 8 to 60 km apart, each place within 2 km of an Itiner-e road."
reproduce:
  command: null
  files:
    - path: findings/code/roman-road-detours-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We downloaded the datasets on 2026-12-23. We used Itiner-e (2024 release, Zenodo 17122148), DARMC (2008) and DARE for Roman roads. The 2025 Itiner-e paper describes coverage (DOI 10.1038/s41597-025-06140-z). LIST v1.2 (EDH and EDCS inscriptions, Zenodo 10473706) supplied milestone records. Pleiades supplied ancient places and GeoNames supplied modern place names. We used AWS terrain tiles for elevation and Natural Earth for land boundaries."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We downloaded the datasets on 2026-12-23. We used Itiner-e (2024 release, Zenodo 17122148), DARMC (2008) and DARE for Roman roads. The 2025 Itiner-e paper describes coverage (DOI 10.1038/s41597-025-06140-z). LIST v1.2 (EDH and EDCS inscriptions, Zenodo 10473706) supplied milestone records. Pleiades supplied ancient places and GeoNames supplied modern place names. We used AWS terrain tiles for elevation and Natural Earth for land boundaries."
  release: ""
  license: "LIST v1.2 is CC BY 4.0. Itiner-e is open access (licence not recorded in our notes). For DARMC and DARE, licence not recorded in our notes. AWS terrain tiles require attribution (licence not recorded in our notes). The notes tentatively list Pleiades as CC BY 3.0, GeoNames as CC BY 4.0 and Natural Earth as public domain. Check these terms before reuse."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Itiner-e (2024 release), checked for detours and distances from recorded milestones."
  - "DARE and the 2008 DARMC map, checked for roads through gaps in Itiner-e."
  - "LIST v1.2, Latin inscriptions checked for milestone records far from mapped roads."
  - "University of Bologna, Falerio Picenus project page, checked for earlier accounts of roads and milestones in Marche."
  - "A search summary about Antonine road XIX in Galicia. We could not open the study."
  - "Cornwall Council conservation report on a Roman inscribed stone (ADS cornwall2-102169), checked for evidence that such stones marked roads."
  result: "The University of Bologna places Falerio on the Via Salaria Gallica in Marche and reports six milestones nearby. The search summary suggested that a study placed Antonine road XIX near a stone in Galicia. We could not verify the full text. Cornwall Council questioned whether such stones marked roads. We found no route we could confidently call new. We did not check the live Itiner-e map. Most locations still need individual checks against regional catalogues."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A model of walking times often spotted Roman roads we erased from a map. For routes suggested by older maps or milestones, we could not tell whether it beat chance.

## Introduction

Two ancient towns in Italy’s Marche region lie 29 km apart in a straight line. On Itiner-e’s 2024 map of Roman roads, the shortest trip covers 105 km, including walks to and from the roads. Could such detours reveal missing roads? This example fell outside the model tests.

## Methods

We estimated the quickest walks between neighbouring places 8 to 60 km apart. We used slopes from a grid with cells about 470 m wide. The model used cross-country time, elevation changes per kilometre and the ratio of road time to cross-country time.

For the main control, we hid 4,864 mapped connections one at a time. We compared them with 3,789 existing detours in regions left out of training.

For the original detours, we checked each cross-country walk against older maps. At least 70% of its points had to lie within 5 km of a DARE or DARMC road. Fewer than 40% could be that close to Itiner-e roads. We also looked for milestones, Roman distance markers. Records had to place them within 3 km of the walk and over 5 km from Itiner-e roads.

## Results

The ranking score (AUC) measures how often a random pair with a hidden road or clue outranks one without it. Guessing scores 0.5. The model scored 0.87 for hidden roads. Detour alone scored 0.846.

Only 11 walks met the map rule and 26 met the milestone rule. The model scored 0.61 for maps and 0.51 for milestones. Both uncertainty ranges included chance. Ranking by straight-line distance alone scored higher on both tests.

## Discussion

Erasing roads might leave telltale dead ends. We did not test this. After both tests failed, we allowed more of each walk near Itiner-e roads. Under the loosest rule, 425 walks qualified. Comparing pairs at similar distances gave 0.52.

We also added a place-name check. It left 111 recorded milestone locations over 5 km from roads on all three maps. Most still need individual checks. People move stones. Some records give only a village.

We found no route we could confidently call new. The University of Bologna already describes our strongest lead, the Via Salaria Gallica. The Itiner-e authors flagged gaps in Marche. They may have reasons we cannot see for omitting this stretch. We have not contacted them.

Check the locations against the live map and regional milestone catalogues to see which gaps remain. AI read the sources and drafted this entry. No specialist checked the readings or analysis.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/roman-roads/>.
