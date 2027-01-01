---
id: "french-cave-sign-pairs-001"
name: "French Ice Age cave-sign inventory"
batch_count: null
short_description: "No pair of French Ice Age cave signs stood out after accounting for region and period"
claim: "In 143 French sites, shuffles that preserved site richness and regional sign frequencies gave an overall p = 0.006. Adding broad periods gave a null result (overall p = 0.33, lowest familywise p = 0.28 across 231 pairs), with little power to detect weak links."
claim_type: "null-result"
kind: "null-result"
topic: "archaeology"
subjects:
- "Archaeological areas"
- "Cave/subterranean"
- "Caves (Land surface)"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map gives only the country and the entry omits all site names, identifiers and coordinates."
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
identifiers: []
summary_rows:
- label: "Inventory"
  value: "143 French sites and 26 sign types. We tested the 22 types found at 5 or more sites."
- label: "Overall pattern"
  value: "The share of shuffles at least as uneven as the records rose from 0.6% with region alone to 33% with region and period."
- label: "Most unusual pair"
  value: "In the main test, p = 0.28 after accounting for all 231 pairs."
- label: "Dots and hand stencils"
  value: "18 shared sites versus 13.9 expected (one-sided p = 0.013). The same records suggested the pair."
- label: "Failed control"
  value: "Roof and club shapes shared about as many sites as expected. We had predicted fewer."
- label: "Main weakness"
  value: "To detect a planted pair 80% of the time, we had to raise its overlap from about 8 sites to about 15."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/french-cave-sign-pairs-001/comparison.csv", "rows": "row", "value": ["value", "comparison"], "log": true}
    x_label: "P-value (log scale)"
    mark: [3]
    log: true
    caption: "Lower means harder to explain by chance."
    rows:
      - "Sign counts only"
      - "Sign counts plus region"
      - "Sign counts plus region and period"
    series:
      - label: "Overall pattern"
        values: [0.016, 0.006, 0.33]
      - label: "Most unusual pair"
        values: [0.24, 0.22, 0.28]
  earth_map:
    caption: "Only the country is shown. The study covered French caves and rock shelters."
    country: "France"
reproduce:
  command: null
  files:
    - path: findings/code/french-cave-sign-pairs-001/comparison.csv
      label: The numbers in the chart
    - path: findings/code/french-cave-sign-pairs-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Genevieve von Petzinger (2009), Making the Abstract Concrete: The Place of Geometric Signs in French Upper Paleolithic Parietal Art, University of Victoria MA thesis, Appendix B and maps. EuroPreArt, University of Liège, French site records. Both accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Genevieve von Petzinger (2009), Making the Abstract Concrete: The Place of Geometric Signs in French Upper Paleolithic Parietal Art, University of Victoria MA thesis, Appendix B and maps. EuroPreArt, University of Liège, French site records. Both accessed 2026-12-23."
  release: ""
  license: "Genevieve von Petzinger holds the copyright to the thesis. Reuse licence not recorded in our notes. EuroPreArt authors retain copyright and prohibit commercial use. Only aggregate results are included."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Genevieve von Petzinger's 2009 University of Victoria MA thesis, page 138 on sign pairs and Appendix B on the site inventory."
  result: "Von Petzinger proposed comparing signs across sites. The thesis had already found dots and hand stencils together at 11 of 27 Gravettian sites. A brief search found no later test. The notes give no search terms or list of sources for that search. Its coverage is unknown."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Across 143 French Ice Age sites, no pair of signs stood out once we accounted for region and period. The test could easily miss weaker links.

## Introduction

In a 2009 thesis, Genevieve von Petzinger listed the signs at each cave or rock shelter. The thesis found dots and hand stencils together at 11 of 27 sites from a period called the Gravettian. Did any signs share sites unusually often across the full inventory?

## Methods

Of 26 sign types, 22 appeared at five or more sites. We counted how often each of the 231 possible pairs shared a site.

We planned the main control before counting pairs. We shuffled signs between sites in the same region and broad period. We pooled small groups within regions. Each site kept its count of sign types. Each sign stayed equally common within its group.

One control failed. Roof and club shapes shared about as many sites as expected by chance. We had predicted fewer. We dropped that check before the main test.

The pair test gave false alarms in 3.7% of shuffled lists at a 5% threshold. To detect a planted pair 80% of the time, we had to raise its overlap from about 8 sites to about 15.

## Results

The p-value measures how often shuffles matched or beat the real pattern. With region alone, 0.6% of shuffles produced a pattern at least as uneven as the real one. With period included, 33% did. Even the most unusual real pair had a match or a more extreme example in 28% of shuffles. This leaves little evidence for strong pairing.

Dots and hand stencils shared 18 sites against 13.9 expected. The same records suggested the pair, so they cannot confirm it independently.

## Discussion

We tried six variations after seeing the results. Of 135 sites also in EuroPreArt, 15 had both dots and stencils in the thesis. Grouping sites further by mentions of painting raised the expected overlap from 12 to 13.6. Surviving paint might make both signs easier to find.

In one variation, feather shapes and finger marks shared unusually few sites (p = 0.04). With six tries, this could be chance.

The thesis used EuroPreArt, so the lists are not independent. They sometimes disagree. The authors may have reasons we cannot see. We have not contacted them.

Dating art by style could hide a link if the signs helped set the dates. Sharing a cave need not mean sharing a wall or a visit. Two researchers could independently record each panel in France and Spain and date the marks directly.

AI read the sources and drafted this entry. No specialist has checked that work.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/cave-signs/>.
