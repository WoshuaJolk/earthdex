---
id: bolivia-river-breakthroughs-2021-2025
name: Predicted Ichilo River breakthrough at Puerto Villarroel, Bolivia
batch_count: 4
short_description: "Two Bolivian rivers broke through four of their own bends, one at a spot flagged years earlier"
claim: >-
  Between December 2021 and November 2025, the Mamoré and Ichilo rivers in Bolivia broke through four narrow strips of land
  and moved to channels 6.2 to 12.9 km shorter. The four old bends are blocked at one end but not sealed: river water can
  still get in.
claim_type: change detection
kind: river-cutoff
topic: hydrology
subjects:
  - Meander (Land surface)
  - Rivers/streams (Surface water features)
categories:
  - satellite-imagery
  - radar
status: multi-source
vouched_by: null

location: public
region: "Beni and Cochabamba, Bolivia"

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-24"

viewer: before-after

images:
  cutout: "findings/assets/bolivia-river-breakthroughs-2021-2025/puerto-villarroel-old-mouths-2026.webp"
  cutout_label: "Puerto Villarroel: mouths of the old bend, 20 Dec 2026 (1.4 km wide)"
  cutouts:
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/puerto-villarroel-old-mouths-2026.webp"
      label: "Puerto Villarroel: mouths of the old bend, 20 Dec 2026 (1.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-before.webp"
      label: "Monterrey: 18 Jul 2024, before (6.6 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-after.webp"
      label: "Monterrey: 28 Sep 2026, after (6.6 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-old-mouths-2026.webp"
      label: "Monterrey: mouths of the old bend, 20 Dec 2026 (1.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-before.webp"
      label: "Mamoré north: 3 Jul 2024, before (5.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-after.webp"
      label: "Mamoré north: 12 Aug 2026, after (5.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-old-mouths-2026.webp"
      label: "Mamoré north: mouths of the old bend, 10 Nov 2026 (1.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-before.webp"
      label: "Mamoré south: 24 Jul 2021, before (5.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-after.webp"
      label: "Mamoré south: 17 Sep 2022, after (5.4 km wide)"
    - src: "findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-old-mouths-2026.webp"
      label: "Mamoré south: mouths of the old bend, 10 Nov 2026 (1.4 km wide)"
  before: "findings/assets/bolivia-river-breakthroughs-2021-2025/puerto-villarroel-before.webp"
  before_label: "Puerto Villarroel: 18 Jul 2024"
  after: "findings/assets/bolivia-river-breakthroughs-2021-2025/puerto-villarroel-after.webp"
  after_label: "Puerto Villarroel: 13 Sep 2025"
  width_m: 1400
  figure: null
  figure_caption: null

# Puerto Villarroel. The other three are in summary_rows and sites.csv.
coords:
  lat_deg: -16.8650
  lon_deg: -64.7690
  uncertainty_m: 50

observed_dates: ["2021-11-21", "2021-12-21", "2022-02-09", "2025-02-27", "2025-03-11", "2025-06-03", "2025-06-05", "2025-11-12", "2025-11-18", "2026-12-20"]

identifiers: []

summary_rows:
  - label: Puerto Villarroel (Ichilo)
    value: "-16.8650, -64.7690"
    dim: "27 Feb to 11 Mar 2025"
  - label: Monterrey (Ichilo)
    value: "-17.0743, -64.5451"
    dim: "12 to 18 Nov 2025"
  - label: Mamoré north
    value: "-15.4790, -64.7955"
    dim: "3 to 5 Jun 2025"
  - label: Mamoré south
    value: "-15.6102, -64.7772"
    dim: "21 Dec 2021 to 9 Feb 2022"

viewer_data: {}

reproduce:
  command: "python3 findings/code/bolivia-river-breakthroughs-2021-2025/reproduce.py"
  files:
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/reproduce.py
      label: Lengths, strip widths, dates, old-bend test and distance to published cutoffs
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/expected_output.txt
      label: Output of reproduce.py on 2026-12-24
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/sites.csv
      label: All four locations and dates
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/search-rules.md
      label: Search rules, with amendments
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/search_hits_2021_2026.csv
      label: Search hits, 2021 to 2026
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/control_hits_2017_2021.csv
      label: Control hits, 2017 to 2021
    - path: findings/code/bolivia-river-breakthroughs-2021-2025/stable_reach_hits_2021_2026.csv
      label: Hits on a stable river, 2021 to 2026
  repo: null
  data_inputs: "Sentinel-2 L2A on Earth Search, Sentinel-1 RTC and Landsat Collection 2 on Planetary Computer, and the Amazon cutoff census (doi:10.5281/zenodo.18340214)"

credit:
  observed_by: "Copernicus Sentinel-1 and Sentinel-2; Landsat 8 (USGS/NASA)"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model). K. R. Arnez Ferrel (Hokkaido University, 2021) flagged the Puerto Villarroel strip before it broke"

data:
  source: "Copernicus Sentinel-2 L2A and Sentinel-1 RTC; Landsat 8 Collection 2 Level-2; Li et al. 2026 Amazon cutoff census"
  release: "Accessed 2026-12-24"
  license: "Sentinel: free, full and open Copernicus terms. Landsat: public domain. Cutoff census: CC BY 4.0"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2021 to 2026' and 'Landsat courtesy of the U.S. Geological Survey'"

known_check:
  date: "2026-12-24"
  sources:
    - "Li et al. 2026, Amazon cutoff census, 1,132 cutoffs, 1985 to 2021 (doi:10.5281/zenodo.18340214)"
    - "Arnez Ferrel 2021, Hokkaido University thesis (https://eprints.lib.hokudai.ac.jp/repo/huscap/all/81392/Kattia_Rubi_ARNEZ_FERREL.pdf)"
    - "OpenStreetMap"
    - "Web and news searches in English and Spanish"
  result: "None of the four is in the census, whose nearest entries are 2.1 to 4.5 km away, and searches found no report of them. The thesis predicted Puerto Villarroel but predates the break. Unchecked: Bolivian agency records, social media, and the full text of the thesis's journal version (doi:10.1002/esp.5058)."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In 2021, a researcher flagged a thin strip of land at Puerto Villarroel, Bolivia, as a place where the Ichilo River could soon break through. In March 2025 it did, and we found three more breakthroughs on the Ichilo and Mamoré that we could not find reported anywhere.

## Introduction
Winding rivers sometimes cut through the neck of a bend and take a shorter course. The published Amazon list of these cutoffs stops in 2021, so we searched the Mamoré basin for later ones.

## Methods
We traced each river through Sentinel-2 water maps from 2021 and 2026 and looked for skipped bends. Single Sentinel-2 images and Sentinel-1 radar or Landsat then narrowed the dates. Run on 2017 to 2021, the same search found 10 of 13 known cutoffs, but 3 of its 14 hits were false.

## Results

| | Puerto Villarroel | Monterrey | Mamoré north | Mamoré south |
|---|---|---|---|---|
| Opened | 27 Feb to 11 Mar 2025 | 12 to 18 Nov 2025 | 3 to 5 Jun 2025 | 21 Dec 2021 to 9 Feb 2022 |
| Route shorter by | 9.2 km | 12.9 km | 6.4 km | 6.2 km |
| Last measured strip width (±10 to 20 m) | 26 m | 110 m | 26 m | 51 m |

None of the old bends is sealed. On five dates from August to December 2026, one end of each was blocked by 310 m or more of dry land. The other end was open water on two dates at Puerto Villarroel, three at Monterrey and four at Mamoré north. At Mamoré south a thin channel is visible, but our water map is too coarse to measure it.

Pictures of the other sites: Monterrey [before](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-before.webp), [after](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-after.webp), [old bend](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/monterrey-old-mouths-2026.webp); Mamoré north [before](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-before.webp), [after](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-after.webp), [old bend](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-north-old-mouths-2026.webp); Mamoré south [before](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-before.webp), [after](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-after.webp), [old bend](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/mamore-south-old-mouths-2026.webp). Also the [old bend at Puerto Villarroel](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthroughs-2021-2025/puerto-villarroel-old-mouths-2026.webp).

## Discussion
**The date of Mamoré south is uncertain.** Optical images show the strip whole on 21 November 2021 and open on 9 February 2022. Radar still shows two separate channels on 21 December, but it does not show the break clearly, so that limit is weaker. It may have opened in 2021, the census's last year.

The thesis measured 96 m left at Puerto Villarroel in May 2019. We matched its site to ours from its map. People living nearby surely know of these changes; what appears new is a dated public record.

We saw no ditch at any of the four before they opened, but one narrower than about 10 m could be missed. At Monterrey, 110 m of land went within days, so late digging cannot be ruled out. We left out one hit on another river because a straight trench appeared there first.

Of nine search hits, five were dropped, partly by eye. Local river records or a site visit would settle the causes and the uncertain date.
