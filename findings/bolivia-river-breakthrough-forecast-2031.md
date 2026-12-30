---
id: bolivia-river-breakthrough-forecast-2031
name: Mamorecillo River bend likely to break through by 2031, Bolivia
batch_count: 8
short_description: "Forecast: seven Bolivian river bends that may soon be cut off, and one to watch"
claim: >-
  Seven narrow strips of land on the Mamoré, Mamorecillo and Chipiriri rivers in Bolivia are likely places for the next river
  breakthroughs. We expect about three of them, and at least one, to break by the end of 2031. An eighth strip, on the
  Isiboro just below the Sécure, is thinner but shrinking slowly, so it is on a watch list.
claim_type: forecast
kind: river-cutoff
topic: hydrology
subjects:
  - Meander (Land surface)
  - Rivers/streams (Surface water features)
categories:
  - satellite-imagery
  - radar
status: candidate
vouched_by: null

location: public
region: "Beni and Cochabamba, Bolivia"

discoverer: "coleski (@coleski)"
discovered_date: "2026-12-24"

viewer: before-after

images:
  cutout: "findings/assets/bolivia-river-breakthrough-forecast-2031/bend1-newest.webp"
  cutout_label: "Bend 1: 20 Dec 2026 (800 m wide)"
  before: "findings/assets/bolivia-river-breakthrough-forecast-2031/bend1-2021.webp"
  before_label: "Bend 1: 4 Jul 2021, 310 m left"
  after: "findings/assets/bolivia-river-breakthrough-forecast-2031/bend1-2026.webp"
  after_label: "Bend 1: 28 Sep 2026, 77 m left"
  width_m: 800
  figure: null
  figure_caption: null

# Bend 1. The other seven are in summary_rows and bends.json.
coords:
  lat_deg: -16.6568
  lon_deg: -64.7610
  uncertainty_m: 50

observed_dates: ["2017-08-29", "2021-07-04", "2026-08-12", "2026-09-28", "2026-11-10", "2026-12-14", "2026-12-20"]

identifiers: []

summary_rows:
  - label: "1. Mamorecillo"
    value: "-16.6568, -64.7610"
    dim: "63 m left"
  - label: "2. Mamorecillo"
    value: "-16.0494, -64.7104"
    dim: "84 m left"
  - label: "3. Mamoré"
    value: "-15.6407, -64.7615"
    dim: "130 m left"
  - label: "4. Mamoré"
    value: "-15.7080, -64.7739"
    dim: "110 m left"
  - label: "5. Mamoré"
    value: "-15.7953, -64.7745"
    dim: "71 m left"
  - label: "6. Chipiriri"
    value: "-16.5298, -65.2595"
    dim: "112 m left"
  - label: "7. Mamoré"
    value: "-15.6545, -64.7683"
    dim: "239 m left"
  - label: "8. Isiboro–Sécure, watch list"
    value: "-15.6480, -65.1364"
    dim: "34 m left"

viewer_data: {}

reproduce:
  command: "python3 findings/code/bolivia-river-breakthrough-forecast-2031/reproduce.py"
  files:
    - path: findings/code/bolivia-river-breakthrough-forecast-2031/reproduce.py
      label: Strip widths, yearly loss, years left, radar widths and look-back score
    - path: findings/code/bolivia-river-breakthrough-forecast-2031/expected_output.txt
      label: Output of reproduce.py on 2026-12-24
    - path: findings/code/bolivia-river-breakthrough-forecast-2031/bends.json
      label: The eight bends, their traced river points and image ids
    - path: findings/code/bolivia-river-breakthrough-forecast-2031/lookback_2021_2026.csv
      label: All 46 strips in the look-back test
    - path: findings/code/bolivia-river-breakthrough-forecast-2031/forecast-rules.md
      label: Forecast rules, with amendments and corrections
  repo: null
  data_inputs: "Sentinel-2 L2A on Earth Search and Sentinel-1 RTC on Planetary Computer"

credit:
  observed_by: "Copernicus Sentinel-1 and Sentinel-2"
  measured_by: "Claude (Anthropic AI model), directed by @coleski"
  found_by: "@coleski with Claude (Anthropic AI model)"

data:
  source: "Copernicus Sentinel-2 L2A and Sentinel-1 RTC; river names from OpenStreetMap"
  release: "Accessed 2026-12-24"
  license: "Sentinel: free, full and open Copernicus terms. OpenStreetMap: ODbL"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2017 to 2026' and '© OpenStreetMap contributors'"

known_check:
  date: "2026-12-24"
  sources:
    - "Web searches in English and Spanish"
    - "Lombardo 2016, full text (doi:10.5194/esd-7-453-2016)"
    - "Arnez Ferrel 2021, Hokkaido University thesis on the Ichilo (https://eprints.lib.hokudai.ac.jp/repo/huscap/all/81392/Kattia_Rubi_ARNEZ_FERREL.pdf)"
    - "EGU25-18580 conference abstract (doi:10.5194/egusphere-egu25-18580)"
  result: "No published forecast found for any of the eight. Lombardo 2016 expects the Isiboro to change course within a decade or two but names no bends. Unchecked: Bolivian agency records."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
At seven bends in the Bolivian Amazon, two arms of a river are eating into the same strip of land. We expect about three of them to break through by the end of 2031, and we are publishing the list now so anyone can check it later.

## Introduction
Winding rivers sometimes cut through the neck of a bend and take a shorter course. After [finding four recent breakthroughs](https://earthdex.org/bolivia-river-breakthroughs-2021-2025) in these rivers, we asked which strips could go next.

## Methods
We measured each strip on one clear dry-season Sentinel-2 image a year. Years left is the 2026 dry-season width divided by the average yearly loss since 2021. A strip is flagged at five years or less.

## Results

| Bend | Newest width (±10 to 20 m) | Loss per year | Years left | River skipped |
|---|---|---|---|---|
| 1 | 63 m | 41 m | 1.9 | 8.8 km |
| 2 | 84 m | 42 m | 2.1 | 4.1 km |
| 3 | 130 m | 53 m | 2.5 | 7.7 km |
| 4 | 110 m | 43 m | 2.7 | 8.1 km |
| 5 | 71 m | 29 m | 2.8 | 6.1 km |
| 6 | 112 m | 36 m | 3.2 | 1.9 km |
| 7 | 239 m | 88 m | 2.8 | 3.6 km |
| 8 (watch list) | 34 m | 4 m | 7.3 | 4.2 km |

All eight were still whole in Sentinel-1 radar up to 14 to 20 December 2026.

**Tested on the past, the rule is useful but often wrong.** Using only 2017 and 2021 maps, it flagged 7 of 46 strips, and 3 of those opened by 2026. Of the 39 it did not flag, 4 opened too, so it missed 4 of the 7 breakthroughs. We already knew about the three it caught, so the test was not blind.

Pictures: bend 1 [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend1-newest.webp); bend 2 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend2-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend2-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend2-newest.webp); bend 3 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend3-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend3-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend3-newest.webp); bend 4 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend4-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend4-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend4-newest.webp); bend 5 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend5-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend5-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend5-newest.webp); bend 6 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend6-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend6-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend6-newest.webp); bend 7 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend7-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend7-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend7-newest.webp); bend 8 [2021](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend8-2021.webp), [2026](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend8-2026.webp), [newest](https://github.com/dexes-org/earthdex/blob/main/findings/assets/bolivia-river-breakthrough-forecast-2031/bend8-newest.webp).

## Discussion
**This forecast can fail.** At the look-back rate, the chance that at least one breaks is about 94%, but that rests on seven past cases and treats the bends as independent.

- **Bend 1:** radar reads about twice the optical width, and land just north looks newly cleared.
- **Bend 2:** this shape formed only around 2020.
- **Bend 4:** the rule flagged it in 2021 too, and it held.
- **Bend 6:** it is blunt and may slide sideways. Two cuts that look dug are a few kilometers away.
- **Bend 7:** it is the widest, grew until 2021, and is part of bend 3's loop, so a break there could end the pressure.

We saw no straight ditch at any of the eight, but one under about 10 m wide could be missed. Rivers under 60 m wide were left out.

**How to score it:** a bend counts as broken if the main river runs through the strip by 31 December 2031.
