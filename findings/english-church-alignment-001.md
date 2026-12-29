---
id: "english-church-alignment-001"
name: "English church alignments"
batch_count: null
short_description: "Across England, listed churches tend to angle further south where other buildings do too"
claim: "Across 8,293 listed churches in England, alignment turned south from west to east by an average of 0.93° per degree of longitude (95% interval 0.45° to 1.36°), a trend Hinton had already reported. Street layout is a candidate explanation, but the test of nearby buildings fell short."
claim_type: "confirmation"
kind: "unexplained-signal"
topic: "archaeology"
subjects:
- "Buildings"
- "Cultural features"
- "Digital elevation/terrain model (DEM)"
categories:
- "documents"
- "elevation-models"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only a broad area covering England, and the chart gives averages without individual church locations or identifiers."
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
- "National_Heritage_List_for_England_NHLE_v02_VIEW"
- "Geofabrik OpenStreetMap England extract"
- "AWS elevation-tiles-prod (Terrarium)"
summary_rows:
- label: "Sample"
  value: "8,293 Grade I and Grade II* churches in England"
- label: "Far east compared with the rest of England"
  value: "4.6° further south on average (95% range 2.8° to 7.0°)"
- label: "After allowing for hills and nearby and district building angles"
  value: "2.2° further south (95% range 0.2° to 4.8°)"
- label: "Planned test of nearby buildings"
  value: "For 6,102 churches the west-to-east trend fell by 24%. We had set a target of more than a third."
- label: "Separate test on smaller samples"
  value: "The real building map reduced the eastern gap by 32% to 35%. Moved maps averaged 1% to 2%. A few did as well or better."
- label: "Main weakness"
  value: "Modern buildings cannot tell us whether churches followed streets or helped shape them."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/english-church-alignment-001/chart-data.csv", "x": "buildings", "y": ["churches"], "by": "region"}
    mode: "scatter"
    x_label: "Local buildings (° from east)"
    y_label: "Grade I and II* churches (° from east)"
    series:
      - label: "Rest of England"
        style: points
        points:
          [[23.32, 5.92], [-19.06, -9.96], [-4.22, -4.38], [-25.2, -7.41], [-0.68, -3.05], [-6.19, -3.42], [-2.41, -3.25], [-13.49, -7.67],
           [-3.7, 2.32], [-4.12, -11.15], [-20.25, -7.33], [-5.46, 0.45], [-15.8, -0.8], [-26.32, -1.54], [-21.91, -7.82], [-0.47, -4.43],
           [-5.44, -0.27], [-5.43, -5.51], [-8.19, -6.71], [-7.55, -6.12], [-0.36, -3.42], [8.11, -4.16], [-8.61, -4.15], [-23.86, -10.61],
           [-20.29, -5.82], [-6.52, -7.4], [25.2, -10.96], [-10.81, -11.94], [-33.84, -15.02], [-17.23, -7.24], [-17.88, -3.91], [2.96, -4.74],
           [-5.46, -5.77], [-11.67, -7.67], [-0.02, -5.47], [0.49, -2.81], [-12.67, -8.37], [-22.54, -11.66], [-19.56, -4.87], [-10.5, -4.25],
           [4.71, -2.94], [-2.32, -6.18], [-16.37, -7.79], [-6.13, -6.75], [-10.85, -4.85], [-17.47, -6.77], [2.08, -5.35], [-10.82, -8.77],
           [-13.15, -5.69], [0.62, -1.3], [-0.05, -3.35], [11.44, -0.58], [8.72, -4.81], [-14.72, -6.59], [-1.27, -3.35], [-7.34, -7],
           [-3.84, -8.29], [11.05, 3.27], [-0.14, 1.98], [-14.69, -6.6], [-0.28, -3.01], [-6.85, -4.55], [-3.84, -2.1], [-12.56, -8.09],
           [-5.25, -8.11], [-22.03, -6.82], [-2.92, -5.46], [-1.64, -5.31], [-4.88, -4.23], [-8.93, -4.89], [-15.98, -3.61], [-2.3, -6.44],
           [-3.59, -5.45], [-16.35, -10.22], [-3.85, -5.06], [-16.93, -3.03], [-16.97, -9.89], [-11.54, -10.18], [2.38, -4.91], [5.6, -7.91],
           [-0.15, -6.27], [-3.83, -5.58], [3.73, -5.78], [-4.66, -6.39], [12.6, -2.13], [-33.82, -8.34], [-0.8, -4.66], [-1.25, -2.15],
           [3.82, -7.15], [-5.5, -4.92], [-3.97, -4.17], [-8.87, -7.74], [-9.85, -9.69], [5.6, -0.01], [-4.25, -4.3], [-2.86, -4.37],
           [-11.53, -7.44], [-37.16, -11.61], [-1.08, -6.01], [-12.1, -5.16], [-8.03, -4.15], [5.52, -2.29], [-1.45, -3.17], [-8.17, -4.09],
           [-11.8, -7.59], [-13.53, -7.78], [-8.67, -4.1], [4.13, 0.17], [4.42, -4.51], [-17.6, -9.38], [-9.88, -6.38], [-6.34, -7.37],
           [7.6, -2.11], [9.46, -2.21], [-8.45, -9.55], [-6.08, -3.16], [-11.64, -6.94], [-11.74, -6.05], [-3.15, -1.04], [-8.01, -4.49],
           [34.87, -2.52], [15.03, -2.1], [-0.06, -0.56], [-11.71, -8], [-7.68, -6.91], [40.27, -6.13], [3.16, -2.57], [2.68, -2.09],
           [7.63, -0.68], [-17.39, -6.65], [-14.42, -8.71]]
      - label: "Far east of England"
        style: points
        points:
          [[-2.12, -2], [20.23, 4.86], [-0.96, -4.23], [-11.29, -6.08], [-1.44, -3.57], [-5.55, -2.19], [-7.97, -5.96], [-4.46, -0.55],
           [31.27, 3.8], [36.32, 11.66], [0.3, -3.24], [-5.88, -3.37], [4.54, -0.45], [2.98, -0.45], [4.81, -0.91], [2.08, 1.13],
           [2.8, -0.1], [2.27, 0.07]]
  earth_map:
    footprints:
    - label: "England"
      lat_min: 49
      lat_max: 56
      lon_min: -6
      lon_max: 2
    caption: "The box covers the sample in England. Each chart point shows a square about 30 km across with at least 10 eligible churches. Negative angles run north of east and positive angles south."
reproduce:
  command: null
  files:
    - path: findings/code/english-church-alignment-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "OpenStreetMap building outlines for England via Geofabrik (2026-12-22 extract). Historic England, National Heritage List for England, listed buildings (2026-12-23). AWS/Mapzen Terrarium elevation tiles (used 2026-12-23). Natural Earth administrative boundaries (used 2026-12-23). Ian David Hinton’s 2010 thesis is cited for the trend it reported. None of its measurements appear here."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "OpenStreetMap building outlines for England via Geofabrik (2026-12-22 extract). Historic England, National Heritage List for England, listed buildings (2026-12-23). AWS/Mapzen Terrarium elevation tiles (used 2026-12-23). Natural Earth administrative boundaries (used 2026-12-23). Ian David Hinton’s 2010 thesis is cited for the trend it reported. None of its measurements appear here."
  release: ""
  license: "Building outlines © OpenStreetMap contributors, Open Database Licence (ODbL). Listed buildings © Historic England. Contains Ordnance Survey data © Crown copyright and database right. The notes list Open Government Licence v3 for the listings, subject to verification. AWS/Mapzen terrain tiles are described as open (licence not recorded in our notes). Natural Earth boundaries are public domain. Hinton’s thesis is under copyright and asks for written consent before reuse. We reproduce no text or measurements from it."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Ian David Hinton, Aspects of the Alignment and Location of Medieval Rural Churches, PhD thesis, University of East Anglia (2010). Read for its compass survey and discussion of earlier work."
  result: "Hinton had already reported the west-to-east trend in church alignment. The thesis cites L. Butler, The evolution of towns planted after 1066 (1976), on churches following streets in planned medieval towns. We know that work only through Hinton. The recorded review leaves open whether anyone had compared churches with ordinary buildings across England."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Where local buildings angle further south, listed churches in England tend to do the same. Most of the change from west to east comes in the far east, from Kent to Norfolk.

## Introduction

Ian Hinton’s compass survey found a southward turn from west to east in both medieval and later churches. The thesis cites L. Butler’s work on churches that followed streets in planned medieval towns. Could streets and plots help explain the wider pattern?

## Methods

We matched OpenStreetMap outlines to Historic England listings. We used Grade I and Grade II* as a rough guide to age. We took the direction of the long side of a rectangle fitted around each church. We kept 8,293 elongated churches within 45° of east. As a check we compared our angles with Hinton’s survey on foot. That thesis asks for written consent before its data are reused, so we leave out the figures.

We measured the angles of other buildings 30 to 400 metres from each church. Buildings can stand along a street or end on to it. We counted buildings at right angles as sharing an alignment. We also used buildings around other churches 3 to 25 km away.

For the main control, we held smaller samples of churches fixed. We turned, flipped or shifted the map of building angles.

## Results

The southward turn from west to east was uneven. From Cornwall to Greenwich we found no clear shift south.

At 6,102 churches, nearby buildings lined up clearly. Allowing for their angles reduced the trend in this group by 24%. Our target was more than a third. District averages for churches and other buildings still varied together when we left out the far east.

Churches in the far east averaged 4.6° further south than those elsewhere (95% interval 2.8° to 7.0°). Hills alone reduced the gap by 6%. Adding nearby and district building angles brought it to 2.2° (0.2° to 4.8°).

In the control, the real map reduced the gap by 32% to 35%. Moved maps averaged 1% to 2%. A few matched or exceeded the real map.

For 5,518 churches, sunrise on the patron saint’s feast day matched church angles no better than dates shuffled within each area. We excluded St Mary because she has several feast days. One of about a dozen checks suggested a link in the separate Grade II group, likely by chance.

## Discussion

We chose the eastern boundary after seeing the pattern. We tested districts and then hills after the local test fell short. The remaining gap could be near zero or as large as the original estimate.

Churches may have shaped the streets that modern buildings follow. To check, we need to compare dated churches with roads or parish boundaries known to be older.

AI read the source texts. No specialist checked that reading. We have not contacted the authors.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/church-compass/>.
