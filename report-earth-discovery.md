---
name: report-earth-discovery
description: Checklist for getting a finding about the Earth ready to share or add to Earthdex. Covers any kind of feature or signal, including craters, landslides, volcanic change, gas plumes, buried structures, archaeological sites, fossils and wrecks, and finds about language and history, such as decipherments, word origins, lost texts and corrected records. Use this whenever someone wants to add, submit, announce or write up a discovery or candidate, or asks "is this real?" or "is this new?" about something found in lidar, satellite, radar, sonar, map, field, text or archive data.
---

# Reporting a finding to Earthdex

Work through the location question first, then the five checks. Run the checks you can and record them in the write-up. When a check cannot be done, say so. Match the effort to the claim.

## 0. Can the location be published?

Decide this before you create a branch, commit a file or upload an image. A pull request is public from the first push, and so is every commit in it.

**Use `location: withheld` for** archaeology, burials, rock art, sacred sites, fossils, caves, wrecks, meteorites and rare species, and for anything else that could be looted, poached or damaged. Use it when unsure.

**Use `location: public` for** craters, landslides, volcanic change, gas plumes and similar features. Nobody can check these without the coordinates.

**Use `location: none` only for** `linguistics` and `history` finds that are not about a place, such as a word origin, a decipherment of a published text or a corrected date. If the claim depends on an object or site that nobody has recorded before, use `withheld`, even if the claim is about its text. If the text came from a tomb or similar, say in `location_reason` why there is nothing to protect, for example because the object is in a named museum.

If the location is withheld:

- **Give only a country or broad region.** Leave `coords` empty.
- **Report the exact location to the heritage authority or a relevant expert first.** Put who and when in `reported_to`. Many countries require this by law, so check the local rules.
- **Keep place names out** of the id, title, text, filenames, branch name, commit messages and PR description.
- **Keep the place out of images.** Crop tightly and leave out roads, rivers, field edges and coastlines, because these can be matched to a basemap. A redrawn plan or an elevation profile is safer than a photo. Strip EXIF.
- **Keep it out of code and data.** Remove coordinates, bounding boxes, tile and scene IDs, and download queries from scripts, tables, notebooks and any linked repo. Round plotted values to 2 decimals.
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
| Scripts, inscriptions and manuscripts | Published editions and corpora for that script, the holding library's catalogue, Trismegistos for ancient texts | The holding institution, or a specialist in that script |
| Word origins and language links | Etymological dictionaries, Glottolog, published comparative studies | A specialist in that language family, and the community that speaks it |
| Historical records | Library and archive catalogues, scholarly editions, recent papers | The archive that holds the source |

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
- **Language comparison:** chance resemblance, loanwords, and words picked because they fit.
- **Shape alone is weak evidence.** Nature makes circles, lines and rectangles. So do farmers.

**Test language and history finds**

- **Test a decipherment on text you did not use to build it.** Fix the sign values first, then report how much of the new text they explain.
- **Try the same method on something false:** shuffled text, an unrelated language or a random word list. Report how often that also "works".
- **Go back to the original** or a good photo of it, not a transcription or translation.
- **Count sources as independent only if neither copied the other.**
- **Do not rely on an AI translation alone.** Have someone who reads the language check it, and say who.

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
- **Put related candidates from one search into a single entry** with `batch_count` and a CSV or JSON table. If any one of them is sensitive, the whole entry is withheld.
- **If it turns out to be wrong, withdraw it** with `withdrawn: true` and a dated note under `## Corrections`. Do not delete it.

## Writing the entry

- `topic` is what the claim is about, from `scripts/topics.json`. Change caused by people is `environment`. A site is `archaeology`, what a text says or means is `linguistics`, and other finds about the human past are `history`.
- `unesco` lists 1 to 5 terms from the UNESCO Thesaurus, spelled as in `scripts/unesco_terms.json`. Choose the most specific ones that fit. Broader terms are added for you.
- `categories` is how you found it: 1 to 3 methods from `scripts/categories.json`, main one first.
- `short_description` is a plain-English line of up to 120 characters.
- `claim` is 1 or 2 sentences for a specialist: what was found, the key number, and whether it is a candidate.
- The body has the five short sections in the template, about 250 to 500 words in total. Put long tables and logs in `findings/code/<id>/`.

### Viewers

| `viewer:` | Required fields | Allowed if not public |
|---|---|---|
| `data-plot` (or `graph`) | `viewer_data.plot.series[*]` with a `label` and `points` as `[x, y]` or `[x, y, yerr]` | Yes |
| `before-after` | `images.before` and `images.after` | Yes |
| `satellite-cutout` | `images.cutout`, or `coords` if public | Yes, with your own cutout |
| `earth-map` | `viewer_data.earth_map` with `footprints` or `points` | No |
| `figure` | `images.figure` | Yes |

Images are at most 150 KB each and other files at most 500 KB. A 512×512 WebP at quality 82 usually fits. This command also drops EXIF:

```bash
python3 -c 'from PIL import Image; Image.open("raw.png").convert("RGB").resize((512,512)).save("cutout.webp", quality=82, exif=b"")'
```

## Submitting

1. Turn on the pre-commit check: `git config core.hooksPath .githooks`.
2. Copy `findings/_template.md` to `findings/<your-id>.md`. The `id` must match the filename.
3. Run `python3 scripts/check_finding.py --offline findings/<your-id>.md` **before your first commit**.
4. Get the finder's go-ahead, then open a pull request. Passing PRs with public locations merge automatically. All others wait for a maintainer.

You can edit your own entry at any time from the same GitHub account. Only a maintainer can change an entry to `public`.

## Follow-ups

Anyone can add a check, correction or new data to an existing finding without editing it. Read the finding and its existing follow-ups first. Then copy `findings/followups/_template.md` to `findings/followups/<parent-id>/<your-slug>.md`. If the parent is withheld, the same location rules apply to the follow-up.
