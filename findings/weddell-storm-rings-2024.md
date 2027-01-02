---
id: weddell-storm-rings-2024
name: "The mark a storm left on the Weddell Sea ice"
batch_count: null
short_description: "In July 2024 a storm crossed the frozen Weddell Sea and left a broken ring hundreds of kilometres wide on the ice"
claim: >-
  Curved bands forming a broken ring, roughly 650 to 850 km across and open to the west, appeared in microwave maps of Weddell Sea
  ice near 64° S, 15° W as a storm crossed on 22-24 July 2024. They stayed and drifted with the ice until at least 28 July. One storm, cause not shown.
claim_type: new discovery
kind: ice-change
topic: hydrology
subjects:
  - Sea ice (Cryosphere)
  - Extratropical cyclones
categories:
  - satellite-imagery
status: multi-source
vouched_by: null

location: public
region: "Weddell Sea, off Antarctica"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-02"

viewer: figure

images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: 1040000
  figure: "findings/assets/weddell-storm-rings-2024/rings.webp"
  figure_caption: "The mark on July 26, 2024, in a microwave satellite map. Look for the pale curve across the top, down the right side and along the bottom. Pale and dark show differences in the snow and ice surface, not warm and cold. Dark blue is open sea. North is up at the middle. AMSR2 data from JAXA, through NASA GIBS."

# The middle of the ring, averaged over July 24 to 28
coords:
  lat_deg: -64.3
  lon_deg: -15.2
  uncertainty_m: 80000

observed_dates: ["2024-07-20", "2024-07-21", "2024-07-22", "2024-07-24", "2024-07-25", "2024-07-26", "2024-07-27", "2024-07-28", "2024-07-30"]

identifiers: []

summary_rows:
  - label: "Width"
    value: "650-850"
    dim: "km, roughly"
  - label: "Stayed on the ice until at least"
    value: "July 28"
    dim: "2024, storm on July 22 to 24"
  - label: "Drift of the mark"
    value: "11"
    dim: "km a day east (ice-drift map: 7)"

reproduce:
  command: "python3 findings/code/weddell-storm-rings-2024/reproduce.py"
  files:
    - path: findings/code/weddell-storm-rings-2024/README.md
      label: How to run it, every test we tried, limits and credits
    - path: findings/code/weddell-storm-rings-2024/reproduce.py
      label: Prints the measured numbers
    - path: findings/code/weddell-storm-rings-2024/drift.py
      label: Whether the mark stays, and how it moves
    - path: findings/code/weddell-storm-rings-2024/storm_path.py
      label: The storm's path
    - path: findings/code/weddell-storm-rings-2024/ring_size.py
      label: Follows the ring round, on storm days and ordinary days
    - path: findings/code/weddell-storm-rings-2024/what_changed.py
      label: How the microwaves changed, and the weather on the ring
    - path: findings/code/weddell-storm-rings-2024/early_tests.py
      label: Three other ring scores we tried
    - path: findings/code/weddell-storm-rings-2024/other_ice.py
      label: Ring score for other days and other ice (optional, 4 GB)
    - path: findings/code/weddell-storm-rings-2024/pictures.py
      label: Makes the pictures
    - path: findings/code/weddell-storm-rings-2024/common.py
      label: Maps and downloads
    - path: findings/code/weddell-storm-rings-2024/requirements.txt
      label: Python packages needed
    - path: findings/code/weddell-storm-rings-2024/ring_tests.csv
      label: All 14 ring tests and how each came out
    - path: findings/code/weddell-storm-rings-2024/drift.csv
      label: Match and movement, map by map
    - path: findings/code/weddell-storm-rings-2024/what_changed.csv
      label: Microwaves on the ring against the ice beside it
    - path: findings/code/weddell-storm-rings-2024/ring_size.csv
      label: How much of the ring shows on each day
    - path: findings/code/weddell-storm-rings-2024/storm_path.csv
      label: The storm's path
    - path: findings/code/weddell-storm-rings-2024/expected_output.txt
      label: Output on 2027-01-03
  repo: null
  data_inputs: "NOAA SSMIS, AMSR2 and VIIRS through NASA GIBS, OSI SAF ice drift and ERA5 through Open-Meteo, read by the scripts without a login"

credit:
  observed_by: "DMSP F18 SSMIS, GCOM-W1 AMSR2 (JAXA), NOAA-20 VIIRS"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "NOAA/CSU SSMIS climate data record; NASA GIBS; EUMETSAT OSI SAF; ERA5 through Open-Meteo"
  release: "Accessed 2027-01-02 and 2027-01-03"
  license: "NOAA: no restrictions. NASA GIBS: open. OSI SAF: free with credit. Open-Meteo: CC BY 4.0"
  usage_rules: "Credit NOAA/CSU, JAXA, NASA EOSDIS GIBS, EUMETSAT OSI SAF, and Copernicus ERA5 through Open-Meteo"

known_check:
  date: "2027-01-03"
  sources:
    - "Web searches in English"
    - "Crossref"
    - "NSIDC Sea Ice Today, August 2020"
    - "Rückert and others 2023 (doi:10.1525/elementa.2023.00039), summary only"
    - "Rostosky and Spreen 2023 (doi:10.5194/tc-17-3867-2023), summary only"
    - "Langlois and others 2008 (doi:10.1029/2007JC004197), summary only"
    - "Willmes, Haas and Nicolaus 2011 (doi:10.1080/01431161003801344), title only"
    - "de Jager and Vichi 2022, on turning ice drift (doi:10.5194/tc-16-925-2022), summary only"
  result: "No earlier report found of this mark, or of a storm's ring-shaped mark drifting with sea ice for days after the storm. That storms change microwave maps of sea ice is well known. The papers were not read in full, and other languages and forums were not searched."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In July 2024 a big storm crossed the frozen sea off Antarctica. Afterwards, microwave satellite maps showed curved bands on the ice, forming a broken ring hundreds of kilometres wide. The mark wasn't there before the storm, and it drifted along with the ice for days. We don't know exactly what the storm did to the snow.

## Introduction
You'd expect a storm's shape to vanish when its clouds do. This one seems to have left part of its shape behind on the ice.

It shows in microwave maps. Satellites use microwaves to map sea ice because they work in the dark and through most cloud. They are also sensitive to the snow on top of the ice, so a change in the snow can show up.

## Methods
We compared half-day maps from an American satellite (F18) from before, during and after the storm, and measured how the pattern moved. Daily maps from a Japanese satellite (AMSR2) gave a sharper picture. We checked the clouds in pictures taken by moonlight, and took the storm's path and the weather from ERA5, a weather model fed with observations.

![Top row, by moonlight: cracked ice on July 21, a spiral storm on July 24, mostly clear sky on July 26. Bottom row, microwave maps: no ring, then a broken ring on July 24 and 26](https://github.com/dexes-org/earthdex/blob/main/findings/assets/weddell-storm-rings-2024/before-and-after.webp?raw=true)

*The same place before, during and after the storm. Top: by moonlight, where thin dark lines are cracks in the ice and the swirl is cloud. The slanting edges are where two satellite passes meet. Bottom: microwave maps (89 GHz). Look for the pale curves on the right and along the bottom on July 24 and 26. Pale and dark show differences in the surface, not warm and cold. Dark blue is open sea. We don't know what the black patch near the middle is. NOAA-20 VIIRS and JAXA AMSR2, through NASA GIBS.*

## Results
- **Not there before:** maps from July 20 and 21 barely match the pattern of July 24 (0.19 to 0.30, where 1 is identical).
- **There afterwards:** maps from July 25 and 26 match it at 0.80 to 0.87 at 37 GHz, and 0.51 to 0.61 at 91 GHz. On July 27 and 28 it was fading, at 0.61 to 0.79 and 0.35 to 0.50.
- **On the ice, not in the sky:** by July 26 the sky was mostly clear. The mark moved about 11 km a day east and 5 north. A separate ice-drift map gives 7 east and 2 south. That's only a rough match, but the wind would have carried a cloud hundreds of kilometres a day.
- **Where the storm was:** its lowest pressure, about 947 hPa, passed through the middle of the area on July 23.
- **Shape:** a broken ring, open to the west, roughly 650 to 850 km across. We could follow it through 270 to 300 of 360 degrees, with gaps. The same search on 29 ordinary days gave 75 degrees typically and 210 at most.
- **What changed:** along a broad curve on the eastern side, the ice looked about 13 degrees colder in one kind of microwave measurement (horizontal polarisation), and only 1 or 2 degrees colder in the other (vertical). The ice didn't really get that much colder. A difference like that points to a change in the top layer of the snow.

**How far to trust the ring shape:** eyes find rings easily, so we also scored it by computer, in 14 different ways. Four of them picked out the storm, but we chose those only after looking at the maps, and luck alone would give about one. So the scores don't prove a ring. We trust the mark for other reasons: it appeared with the storm, and it drifted with the ice.

## Discussion
We think the storm changed the snow in curved bands, and the bands then rode along on the ice. We don't know how it changed the snow. Three ideas fit:

- **Wind-packed snow.** The model gives winds of up to 16 metres a second, strong enough to pack snow into a harder layer.
- **Freezing drizzle.** Tiny drops could have left a thin crust. The model shows almost no rain, but it could miss drizzle.
- **New snow.** About 7 cm fell, perhaps more in some bands than in others.

An ordinary thaw looks unlikely, because the model never puts the air on the ring above -1.9 °C.

Why it matters: many maps of sea ice are made from these microwaves. A storm that changes the snow can make those maps wrong for a while, so it helps to know what its marks look like.

This is one storm. We don't know how often it happens.

It's already known that storms can change microwave maps of sea ice. In 2020 the US National Snow and Ice Data Center showed [a storm's spiral in Arctic ice maps](https://nsidc.org/sea-ice-today/analyses/steep-decline-sputters-out) from around the time it passed. [Janna Rückert and colleagues](https://doi.org/10.1525/elementa.2023.00039) linked warm, moist air to a glaze on Arctic snow, and [Philip Rostosky and Gunnar Spreen](https://doi.org/10.5194/tc-17-3867-2023) found effects on ice maps lasting up to 10 days. What caught our eye here is the storm's curved shape, still there after the sky had cleared.

**What would settle the cause:** snow measured on the ice after a storm like this.
