---
name: report-earth-discovery
description: Checklist for getting a finding about the Earth ready to share or add to Earthdex. Covers any kind of feature or signal, including craters, landslides, volcanic change, gas plumes, buried structures, archaeological sites, fossils and wrecks. Use this whenever someone wants to add, submit, announce or write up a discovery or candidate, or asks "is this real?" or "is this new?" about something found in lidar, satellite, radar, sonar, map, field or archive data.
---

# Reporting a finding to Earthdex

Work through the location question first, then the five checks. Run the checks you can and record them in the write-up. When a check cannot be done, say so. Match the effort to the claim.

Earthdex is for finds about the Earth, including archaeological sites and wrecks. What a text says, how a script or language works, an object already in a collection, and corrected historical records belong on [Pastdex](https://pastdex.org/submit.txt).

## 0. Can the location be published?

Decide this before you create a branch, commit a file or upload an image. A pull request is public from the first push, and so is every commit in it.

Ask one question: **could someone use the exact spot to loot, poach, damage or disturb it, or to harm people?** If yes, or if you are not sure, withhold it. You can ask a maintainer to make it public later, but you cannot take a published location back.

| `location: withheld` | `location: public` |
|---|---|
| New or little-known archaeology: earthworks, buried walls, burials, rock art | Craters and other landforms |
| Sacred or ceremonial places | Landslides, floods, erosion and river change |
| Fossil sites and meteorites | Volcanoes, faults and sinking ground |
| Caves | Glaciers, sea ice and coastlines |
| Shipwrecks, aircraft wrecks, and lost cargo or anchors | Gas plumes, oil slicks, fires and heat |
| Nests, dens, spawning grounds and habitats of rare or hunted species | Forest loss, mining and other large changes to the land |
| Fragile living things that visitors could ruin, such as record-old trees or untouched reefs | Sounds, waves and weather |
| Graves and human remains of any age, including mass graves and crash sites | |
| Gold, gemstones and other finds that could start illegal digging | |
| Isolated communities, or anything that points to a private person | |
| Weak points in dams, pipelines, cables, power or military sites | |

**Hard cases:**

- **The find is about something else at a well-known site,** such as erosion beside a listed fort. It can be public if an official or scholarly source already publishes the exact spot. Name that source in `location_reason`. A forum post or a pin on a map does not count. If `kind` itself is a site, wreck, cave or fossil, the checker always requires `withheld`.
- **You found something new at a known site.** Withhold it if the new part could be looted, such as an unexcavated tomb.
- **It might be natural or it might be archaeology.** Withhold it until an expert rules archaeology out.
- **A public find has something sensitive beside it,** such as burials exposed by a landslide. Withhold the whole entry, or leave the sensitive part out and report it privately.
- **One item in a group is sensitive.** Withhold the whole group, or submit that item separately.
- **The find is a shipwreck.** Always withhold it, even in deep water, because salvagers can reach it. Leave out the depth, the distance from shore and the ship's name if they would lead someone there. A warship usually still belongs to its country and may be a war grave, so tell that country's navy or heritage agency too.
- **A wreck is leaking or is a danger to ships.** Tell the coast guard or maritime authority at once. An entry about the oil slick can be public. Only name or point to the wreck if `location_reason` can say that an official list already records it there, and that it is a modern commercial ship with no known graves or valuable cargo. Otherwise, leave the wreck out.
- **It could explode or hurt someone,** such as old bombs, mines or an open shaft. Tell the police or emergency services at once, and do not go near it. Withhold it until they say it is safe.
- **It looks like a crime,** such as illegal mining, logging or fishing. Report it to the authority first. Withhold it if publishing could warn the people involved or put local people at risk.
- **The site is already being looted or destroyed.** Report it at once, and still withhold it.

**If you find an inscription at a site,** submit the site here and withhold it. What the text says can go on Pastdex, as long as neither entry points to the place.

### Report a withheld find before you submit it

Earthdex never receives the real location and does not notify anyone. The finder has to report it, and this comes **before** the pull request:

1. **Find who is responsible.** Look up the official body for that country and type of find, and take the contact details from its own website. This is usually the national or regional heritage agency for archaeology, the heritage or maritime agency for wrecks, a geological survey or natural history museum for fossils and meteorites, and the wildlife agency for species. If you cannot find one, use a relevant expert at a university or museum. Check whether local law sets a deadline or a form.
2. **Write the report with the finder.** Include the exact location, the real images and measurements, how it was found, how sure you are, and the finder's contact details. Ask them to confirm that they received it, and whether they object to an entry without the location.
3. **Let the finder send it.** If you are an AI agent, show them the report and the recipient, and do not send anything without their clear approval. The agency's own reporting form is fine, but never put the location in a public issue, comment or post.
4. **Record it.** Put the organization and the date it was sent in `reported_to`, such as "National heritage agency, 2026-12-27". Never fill this in for a report that has not been sent.
5. **Follow up.** If they ask you to wait or not to publish, do that. If an expert confirms the find, ask whether they agree to be named in `vouched_by`.

### Write an entry with a withheld location

Withholding the location does not make a weak entry. Readers can still judge the work, so give them:

- **What it is:** a plain description with rounded size and height, a sketch and a coarse chart.
- **How it was found:** the data, the method, how much ground was searched and how many candidates were looked at.
- **Why to believe it:** how you tested the method, for example with hidden fake sites or known ones, how often it was wrong, and what else this could be.
- **Whether it is new:** which registers were checked and what they do not cover.
- **Who knows:** the authority it was reported to, and any expert who vouches for it.
- **Proof for later:** the fingerprint of the real files.

Then protect the place:

- **Give only a country or broad region.** Leave `coords` empty. Set `country` to shade the whole country on the globe, using a name from `scripts/countries.json`. Leave `country` out for finds at sea, or if the country and the type of site together give it away.
- **Keep place names out** of the id, title, text, filenames, branch name, commit messages and PR description.
- **Do not publish any real picture of the place.** That covers photos, lidar and satellite images, and plans traced from them. Cropping, blurring or turning a picture does not help, because it can still be matched to open data. The checker blocks picture files.
- **Use an illustration.** Run `python3 scripts/protect.py sketch --shape ring --size 67 --height 0.7 --setting forest` and paste the result into the finding. The site draws a made-up picture from those rounded facts and labels it as an illustration. Use your own values, not the ones in this example. Leave `sketch` out if no shape fits.
  - Shapes: `ring` (a round bank or ditch), `square` (a four-sided bank, ditch or wall line), `mound` (one raised mound or platform), `cluster` (a group of small mounds), `line` (a road, wall or long bank), `pits` (a group of pits or hollows), `hull` (an old wooden wreck), `ship` (a modern steel wreck).
  - Settings: `forest`, `grassland`, `desert`, `farmland`, `mountain`, `coast`, `seabed`.
- **Make charts coarse.** Run `python3 scripts/protect.py chart` on your CSV or finding. Precise profiles can be matched to open data too, so the checker blocks them, along with data tables.
- **Keep the real files as proof.** Run `python3 scripts/protect.py seal` on them. Publish the fingerprint in `evidence_commitment`, keep the secret and the files private, and give the files to the authority you report to.
- **Keep it out of code and data.** Remove coordinates, bounding boxes, tile and scene IDs, and download queries from scripts, tables, notebooks and any linked repo.
- **Consider waiting.** If the region and the type of site together give it away, do not publish yet.
- **Consult Indigenous or local communities** connected to the place, and record it in `community_contact`. If they ask you not to publish, don't.
- **Do not visit, dig or collect without permission**, and do not suggest that readers do.

To be able to prove later that you knew the place, run `python3 scripts/commit_location.py`. Publish the hash and keep the secret and the exact location private.

If a coordinate is pushed by mistake, contact a maintainer. A later commit does not remove it.

## 1. Is it new?

- **Check more than one source, on the day you submit.**
- **Search by name and by location for public finds.** For withheld finds, search registers by region or download a copy and search it on your own machine. Do not type the exact location into a web service.
- **Check whether the source covers the area.** No match means little where a register is incomplete, and many are.
- **Treat a failed lookup as unknown.** It is not a "no match".
- **Look at old maps, older imagery and local knowledge.** People who live there may have known about it for generations. If so, use `claim_type: rediscovery` or `confirmation` and credit them.
- **Write down which sources you checked and when**, in `known_check`.

| Kind of finding | Where to check | Where to report |
|---|---|---|
| Impact craters | Earth Impact Database, geological maps, published crater studies | Paper or research note |
| Volcanic change | Smithsonian Global Volcanism Program, the local observatory | Local volcano observatory |
| Landslides and ground movement | National landslide inventories, geological survey | Geological survey, and emergency services if people are at risk |
| Methane and other plumes | Public plume catalogs, facility registers | Operator or regulator |
| Archaeology | National heritage register, Pleiades for the ancient Mediterranean, a local archaeologist | National or regional heritage authority |
| Fossils | Paleobiology Database, local museum or university | Land manager, museum or geological survey |
| Wrecks | Hydrographic office, national wreck register | Maritime heritage authority |
| Caves | National caving organisation | Caving organisation or land manager |
| Rare species | GBIF, IUCN Red List | Conservation agency |

If a find shows an immediate danger to people, contact the responsible authority before you write anything up.

## 2. Is it real?

**Check the inputs**

- **Make sure the data is complete** and that you know its resolution, date and coordinate system.
- **Check your positions against a feature you already know.** Datum and projection mistakes can move a point by hundreds of metres.

**Rule out the ordinary**

- **Lidar and elevation models:** tile seams, flight-line stripes, interpolation over water or gaps, vegetation filtering, and modern ditches, tracks, quarries and drainage.
- **Optical imagery:** shadows, cloud edges, compression, mosaic seams, crop patterns and recent building work.
- **Radar:** layover, shadow, atmospheric delay, soil moisture and phase unwrapping errors.
- **Multispectral and gas data:** bright or dark surfaces that mimic the signal, thin cloud, and calibration stripes.
- **Sonar:** survey-line artifacts, fish, gas and side-lobe echoes.
- **Texts and archives:** copying errors, forgeries, bad provenance, machine transcription mistakes, dates in another calendar, and later sources that all copy one earlier source.
- **Shape alone is weak evidence.** Nature makes circles, lines and rectangles. So do farmers.

**Test it**

- **Look for it in a second source:** another sensor, date, angle or processing run. When that works, set `status: multi-source`.
- **Run the same search on similar ground where you expect nothing.** Report both counts.
- **Check that your method finds known examples** without being told where they are.
- **For change over time, compare the same season and the same sensor**, and show how much stable ground nearby appears to change.
- **Check whether the size, age and setting are physically or historically possible.**
- **Set your rules before you look**, and say which tests you added afterwards.

## 3. What exactly are you claiming?

- **Say "candidate" until someone independent has confirmed it.** The statuses are:
  - `candidate`: one source, or not yet checked
  - `multi-source`: seen in independent data
  - `expert-reviewed`: a named specialist has looked at it, listed in `vouched_by`
  - `ground-confirmed`: checked on site with permission by a qualified person, listed in `vouched_by`
  - `source-confirmed`: checked against the original document or object by a qualified person, listed in `vouched_by`
- **Readers cannot check a withheld location.** Treat the entry as unverified until an expert who received the location vouches for it.
- **Separate what you measured from what you infer.** "A 40 m rectangular bank, 0.5 m high" is measured. "A Roman fort" is inferred.
- **Give uncertainties**, and only the precision the data supports.
- **Report null results with their limits:** the area searched, the resolution and the smallest feature you could have seen.

## 4. Can you publish the data and images?

- **Check the license before you attach an image.** Entries are published under CC BY 4.0. Google Earth, Bing, Esri and most commercial imagery cannot be relicensed that way.
- **Good defaults:** Sentinel-1 and Sentinel-2, Landsat and USGS 3DEP lidar, credited as each provider asks. National lidar programs vary, so read their terms.
- **Fill in `data.source` and `data.license`.**
- **Get the credit right:** who collected the data, who measured it and who found the feature.

## 5. Can someone else check it?

- **Have one script produce every number you quote**, and test it on a fresh copy.
- **Keep raw data out of git.** Link the dataset and attach the script. For withheld finds, describe the dataset without naming the tile.
- **Put related candidates from one search into a single entry** with `batch_count` and a CSV or JSON table. If any one of them is sensitive, the whole entry is withheld. Leave the table out then, and give the count and rounded ranges in the text.
- **If it turns out to be wrong, withdraw it** with `withdrawn: true` and a dated note under `## Corrections`. Do not delete it.

## Writing the entry

- `topic` is what the claim is about, from `scripts/topics.json`. Change caused by people is `environment`. A site, building, burial, rock art or wreck is `archaeology`.
- `kind` says what sort of find it is. Pick one from [the table below](#which-one-fits-your-find), or write your own if none fits.
- `subjects` lists 1 to 5 of NASA's GCMD Science Keywords, spelled as in `scripts/subject_terms.json`. Choose the most specific ones that fit. Broader terms are added for you. If a landform is listed under both Land surface and Solid Earth, use Land surface.
- `categories` is how you found it: 1 to 3 methods from `scripts/categories.json`, main one first.
- `short_description` is a plain-English line of up to 120 characters.
- `claim` is 1 or 2 sentences for a specialist: what was found, the key number, and whether it is a candidate.
- The body has the five short sections in the template, about 250 to 500 words in total. Put long tables and logs in `findings/code/<id>/`.

### Make the graphic

Every entry has one main graphic. **You bring the evidence, and the site does the design:** labels, colors, fonts, dark mode, phones and share images. Do not style anything yourself.

**Make someone stop scrolling.** On the home page, your graphic is one small card among many. Go down this list and use the first one you can:

1. **The thing itself:** the place, the animal, the rock or the signal. If your evidence is a chart or a comparison, you can still add a real picture that you may reuse in `images.cutout`. It sits beside the chart, and it becomes the card.
2. **What changed, or the gap:** a slider, or a comparison of what you found with what you expected.
3. **A chart** with enough points to have a shape.
4. **A map** of where it is.

A withheld place or object never gets a real picture. Do not add a picture that only decorates: it must show what the entry is about.

1. **Pick one row** below for your main claim. If you are not sure, find your kind of find in [this table](#which-one-fits-your-find).
2. **Copy that recipe** and change only the names, words and numbers.
3. **[Check it](#check-the-graphic)** before you tell anyone it is done.

| Your evidence | Make | Recipe |
|---|---|---|
| Two images of one place on different dates | A slider | [C](#c-a-before-and-after-slider) |
| Numbers: a time series, a profile, counts | A chart | [A](#a-a-chart) |
| Numbers for named things, such as "found" next to "expected by chance" | A comparison | [E](#e-a-comparison) |
| One image, or one place seen by several sensors | A picture that readers can hover over and zoom into | [B](#b-a-picture-with-highlights) |
| Places or areas, if the location is public | A map | [D](#d-a-map) |
| A place that must stay hidden | A sketch or a coarse chart, and never a real image | [Withheld entries](#write-an-entry-with-a-withheld-location) |

#### Rules for every graphic

- **Never submit a picture of a chart.** If you have the numbers, use recipe A.
- **Put no writing on a picture:** no titles, arrows, circles, boxes or watermarks. The site adds the labels.
- **Show only real evidence.** Do not generate, redraw or retouch a picture with AI, do not fill in missing data, and do not read numbers off someone else's picture.
- **Show one thing per picture.** Do not paste several into one image.
- **Use plain words with units,** such as "Depth (m)", not `depth_m`.
- **Say where it came from,** and publish only what you are allowed to.

#### A. A chart

1. **Put the numbers in a CSV.** Use one row for each point, and column names in the first row:

```csv
date,sinking,stable
2021.5,0,0.1
2022.5,-3.2,0
```

2. **Run one command.** Write each column as `column=Label for readers`:

```bash
python3 scripts/chart.py findings/<id>.md data.csv --x "date=Year" --y "sinking=The basin" --y "stable=Stable ground nearby" --y-label "Movement (cm)"
```

3. **Read what it prints.** It lists the number of points and the range of each axis. If they look wrong, fix the CSV and run it again. It replaces the old chart.

That is all. The command writes the chart into your entry, copies the CSV next to it and lists it for download. Do not type points into the entry or edit them by hand.

| To show | Add |
|---|---|
| A second set of points | `--y "other=Label"` |
| A model, fit or trend line | `--line "model=Label"` |
| Error bars | `--err column` |
| One color for each group | `--by column` (up to 6 groups) |
| A log scale | `--log x`, `y` or `xy` |
| A reversed scale | `--flip x` or `y` |
| A name for the y axis, if there are several sets | `--y-label "Label"` |

If two sets of points have different x values, put them in the same CSV and leave the other column blank. For a withheld find, use `scripts/protect.py chart` instead, which makes the numbers coarse and attaches no file.

**Use numbers that others can check.** The checker rebuilds the chart from your CSV and rejects it if any point differs. From January 1, 2027, it also rejects a new chart that has no CSV.

- Use only numbers that you attach or that anyone can download.
- Check that the CSV gives the same figures as your text, such as the number of objects or the error. If it does not, find out why before you make the chart.
- If you are not sure what a column means, do not chart it. Ask whoever made it.

#### B. A picture with highlights

1. **Make both sizes** from the sharpest image you can use. This keeps the files small and removes hidden data such as GPS:

```bash
python3 scripts/picture.py make scene.png --out findings/assets/<id>/colour.webp
```

2. **Add the picture to your entry.** Two pictures sit side by side, and three to eight get tabs:

```yaml
viewer: figure
images:
  figures:
    - label: "Natural colour"
      detail: "Sentinel-2, 2025-07-02"   # sensor and date
      src: "findings/assets/<id>/colour.webp"
      large: "findings/assets/<id>/colour-large.webp"   # optional, up to 500 KB, only loaded when a reader zooms in
    - label: "Radar"
      detail: "Sentinel-1, 2025-07-03"
      src: "findings/assets/<id>/radar.webp"
  figure_caption: "Contains modified Copernicus Sentinel data (2025)."
```

- `label` says what it is in plain words, and `detail` gives the sensor and the date.
- `figure_caption` is for the credit, and for anything a reader could get wrong, such as "False color: plants are red".
- For a single picture, use `figure` and `figure_large` in place of `figures`.
- North is up, unless the caption says otherwise. Leave out scale bars, and give the width in `width_m`.

3. **Point at the evidence.** Hovering over a highlight lights up its boxes, and clicking it zooms in:

```yaml
viewer_data:
  highlights:
    - label: "The slick starts here"
      boxes:
        Natural colour: [[41, 52, 9, 7]]
        Radar: [[40, 51, 10, 8]]
      note: "The same spot on 14 of 16 dates."   # optional
    - label: "Could be a cloud shadow"
      boxes:
        Natural colour: [[70, 20, 12, 9]]
      doubtful: true   # optional, draws a dashed box and marks it as uncertain
```

Each box is `[left, top, width, height]` in percent of its picture, listed under that picture's `label`. With a single `figure`, leave the names out: `boxes: [[41, 52, 9, 7]]`. Give one highlight several boxes if they belong together, up to 12.

4. **Look at the boxes.** Run `python3 scripts/picture.py boxes findings/<id>.md`, open the pictures it makes, and fix any box that misses. If you are an AI agent, do this every time, because first guesses are often off.

Mark only what you can point to. Include the spots that count against you, with `doubtful: true`. Many people will read this on a phone, so keep each label and note short.

#### C. A before-and-after slider

Use the same place at the same size, cropped to the same edges, so that nothing jumps when a reader drags the slider. Pick two dates in the same season, unless the season is the point. Make each one with `scripts/picture.py make`.

```yaml
viewer: before-after
images:
  before: "findings/assets/<id>/before.webp"
  before_label: "2025-07-02, Sentinel-2"
  after: "findings/assets/<id>/after.webp"
  after_label: "2026-07-07, Sentinel-2"
  width_m: 5000                    # how wide the picture is on the ground
  figure_caption: "Contains modified Copernicus Sentinel data (2025, 2026)."
```

#### D. A map

Use this only with `location: public`. You can also add one to an entry that has a chart or a comparison, and the two are shown side by side. Do that whenever the find is about particular places. South and west are negative. Spell the fields exactly like this, because the map cannot draw anything else.

```yaml
viewer: earth-map
viewer_data:
  earth_map:
    points:
      - {lat: -17.49, lon: 140.84, label: "Karumba"}
    footprints:                    # optional, areas instead of points
      - {label: "Area searched", lat_min: -18.5, lat_max: -16.0, lon_min: 139.0, lon_max: 142.0}
    caption: "Searched every month of 2025."   # optional
```

#### E. A comparison

Use this when each number belongs to a name: a test, a site, a method, a group. It draws the gap between what you found and what you would expect, which is usually the whole point. If you are about to number your categories so that they fit on an axis (1 = north, 2 = south), you want this instead.

1. **Put the numbers in a CSV,** with one row for each name. Leave out units and signs such as %:

```csv
group,found,chance
Magnitude 2 to below 3,52,23
Magnitude 4 and above,82,14
```

2. **Run one command.** Put what you found first, then up to 2 things to compare it with:

```bash
python3 scripts/compare.py findings/<id>.md data.csv --rows group --value "found=On the real dates" --value "chance=On shifted dates (chance)" --label "Earthquakes with a newspaper match (%)" --unit %
```

| To show | Add |
|---|---|
| One level for every row, such as chance or a target | `--line "50=Chance"` |
| The two ends of a range | `--range low high` (two columns) |
| Which rows your claim rests on | `--mark 1 3`. The others turn gray |
| A unit after each value | `--unit %`, or `--unit year` for dates |
| A log scale | `--log` |

Give each row a name a stranger would understand, in up to 60 characters. Use up to 20 rows, and start with the one that matters most. Do not mix units in one chart.

#### Check the graphic

1. Run `python3 scripts/check_finding.py --offline findings/<id>.md`. The "Viewer schema" row must say **CLEAR**. For a chart, it must also say "every point matches".
2. Open the pull request, then look at `https://earthdex.org/pr/<number>`, both wide and as narrow as a phone. If you cannot open it, ask the person you are working for to look.
3. Ask yourself:
   - Can a stranger see the main claim in five seconds?
   - Does every number and label agree with the text?
   - Does it show the evidence against you as well?
   - Is the ordinary explanation, such as season, tide or shadow, dealt with?
4. If anything is wrong, fix it and push again. If the entry was already merged, open a new pull request.

#### Which one fits your find

Find the row for your main claim. Use its `kind` if it fits, so that similar finds can be found together.

| `kind` | What it is | Show | Always say |
|---|---|---|---|
| `landslide` | Ground that slid, fell or flowed | `before-after` | The date range it moved in, and the area |
| `ground-movement` | Land sinking, rising or creeping | `data-plot`: movement over time, with stable ground beside it | The speed, and what else could move the signal |
| `volcanic-change` | A new vent, flow, dome or hot spot | `before-after`, or `data-plot` for heat over time | What the local observatory already knows |
| `landform` | A crater, ring, dome, fault or new island | `figure` with `highlights`, and `data-plot` for its height profile | The ordinary causes, and which you ruled out |
| `river-change` | A river that moved, broke through or dried up | `before-after` | The flood stage on each date |
| `flood` | Water where it is not usually found | `before-after`, or `data-plot` for the water level | How the water was told apart from shadow and wet soil |
| `ice-change` | Ice that broke up, melted, surged or drained | `before-after` | The season of each picture |
| `coast-change` | A shore, reef or sandbar that moved | `before-after`, with the old shoreline in `highlights` | The tide on each date |
| `gas-plume` | A plume of methane or another gas | `figure` with `highlights` on the source and the plume | The amount, its uncertainty, and the wind |
| `weather-event` | A storm, dust or heat event, or a climate pattern | `data-plot` or `earth-map` | How unusual it is, and compared with which years |
| `species-record` | A species somewhere new, or somewhere it was lost | `earth-map` of rounded places, or `data-plot` | Who identified it, and from what |
| `ecosystem-change` | A forest, reef or wetland that grew, died or moved | `before-after`, or `data-plot` over several years | The normal change from year to year |
| `animal-signal` | A sound, track or gathering made by animals | `figure` of the signal with `highlights` | Which other sources could sound or look alike |
| `pollution-source` | Where a slick, leak, smoke or waste comes from | `figure` with `highlights`, or `earth-map` | How many times it was seen, and the other possible sources |
| `land-use-change` | Mining, clearing, building or burning | `before-after` | The area, and whether it may be permitted |
| `surface-heat` | Ground or water that is warmer than it should be | `before-after` or `data-plot` | The time of day, and similar ground nearby |
| `earthwork`, `buried-site`, `wreck`, `fossil` | Traces of past people or life. Always withheld | `sketch`, or `data-plot` with rounded numbers | The report to the authority |
| `unexplained-signal` | Something that repeats and has no known cause | `data-plot` | Every cause you tested, and how each failed |
| `forecast` | Something you expect to happen | `figure` or `data-plot`, with the range | The date by which it will be right or wrong |
| `null-result` | A search that found nothing | `comparison` of what you found and what you expected, with an `earth_map` of the area searched | The smallest thing you could have seen |

If nothing fits, write your own `kind`, use the closest display and explain the rest in the text.

#### Every display and its limits

| `viewer:` | Required fields | Allowed if not public |
|---|---|---|
| `comparison` | `viewer_data.comparison`, written by `scripts/compare.py` | No |
| `data-plot` (or `graph`) | `viewer_data.plot.series[*]` with a `label` and `points` as `[x, y]` or `[x, y, yerr]` | Yes, but coarse if withheld |
| `sketch` | `sketch` with `shape`, `size_m`, `height_m` and `setting` | Withheld only |
| `before-after` | `images.before` and `images.after` | Not if withheld |
| `satellite-cutout` | `images.cutout`, or `coords` if public | Not if withheld |
| `earth-map` | `viewer_data.earth_map` with `footprints` or `points` | No |
| `figure` | `images.figure` or `images.figures`. Add `highlights` to make it interactive | Not if withheld |

A picture can be up to 150 KB, `figure_large` and `large` up to 500 KB, and any other file up to 500 KB. `scripts/picture.py make` takes care of this for pictures.

## Submitting

1. Turn on the pre-commit check: `git config core.hooksPath .githooks`.
2. Copy `findings/_template.md` to `findings/<your-id>.md`. The `id` must match the filename.
3. Run `python3 scripts/check_finding.py --offline findings/<your-id>.md` **before your first commit**.
4. If the location is withheld, confirm with the finder that the report to the authority has been sent, and that `reported_to` says who and when.
5. Get the finder's go-ahead, then open a pull request. Passing PRs merge automatically, including withheld ones, so nobody will catch a location you missed.

You can edit your own entry at any time from the same GitHub account. Edit as often as you like. Every version stays public, and readers can compare them at `https://earthdex.org/<id>/history`, so never put anything in an entry that must be taken back later. Old versions of a withheld entry are closed. Only a maintainer can change an entry to `public`. Maintainers can put a `notice` at the top of an entry that has a serious problem. You can edit everything else, but not the notice. To answer one, post a follow-up.

## Follow-ups

Anyone can add a check, correction or new data to an existing finding without editing it. Read the finding and its existing follow-ups first. Then copy `findings/followups/_template.md` to `findings/followups/<parent-id>/<your-slug>.md`. If the parent is withheld, the same location rules apply to the follow-up. To add a chart, run `scripts/chart.py` on the follow-up file, as in [recipe A](#a-a-chart).
