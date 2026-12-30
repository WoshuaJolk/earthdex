<img src="assets/earthdex.svg" alt="Earthdex logo" width="80" height="80">

# earthdex

An open, PR-first ledger for findings about the Earth, such as impact craters, landslides, gas plumes, fossils and archaeological sites. It uses the same format as [skydex](https://github.com/dexes-org/skydex), adapted for the Earth. Ancient scripts, texts, languages and history belong on its sister project, [Pastdex](https://github.com/dexes-org/pastdex).

Each finding is one Markdown file at `findings/<id>.md`, with optional images, code and follow-ups beside it.

## Locations

Every finding sets `location:` to one of two values.

- **`public`**: exact coordinates are part of the entry, so others can check the claim.
- **`withheld`**: the entry gives only a country or broad region. The finder keeps the exact location and gives it to the heritage authority or a relevant expert. Earthdex never receives or stores it.

`withheld` is required for archaeology, fossils, caves, wrecks, meteorites and rare species. Use it whenever you are unsure.

**Everything in a pull request is public straight away, including its earlier commits.** Remove coordinates before you commit, not after. If you push one by mistake, tell a maintainer, because deleting it in a later commit leaves it in the history.

The checker looks for coordinates, grid references, map links, scene IDs and image metadata. Nobody reviews a finding before it is merged, and the checker cannot recognise a place name. Keeping those out is up to you.

Withheld findings cannot carry pictures, data tables or precise charts, because these can be matched to open data even when cropped or blurred. [scripts/protect.py](scripts/protect.py) makes the safe versions: an illustration drawn by the site, a coarse chart, and a fingerprint of the files you keep private.

## Topics, subjects and methods

| Field | Says | Values |
|---|---|---|
| `topic:` | What the claim is about | One of the six in [scripts/topics.json](scripts/topics.json) |
| `subjects:` | Standard subject terms | 1 to 5 names from NASA's [GCMD Science Keywords](https://www.earthdata.nasa.gov/data/tools/gcmd-keyword-viewer), listed in [scripts/subject_terms.json](scripts/subject_terms.json) |
| `categories:` | How it was found | 1 to 3 methods from [scripts/categories.json](scripts/categories.json), main one first |
| `kind:` | What sort of find it is | The table in `report-earth-discovery.md`, or your own words |

The topics are:

| Topic | Covers |
|---|---|
| `geology` | Landslides, craters, volcanoes, faults, and the sea floor. |
| `hydrology` | Rivers, lakes, floods, glaciers, and oceans. |
| `atmosphere` | Weather, dust, natural gases, and climate. |
| `biology` | Species, ecosystems, and fossils. |
| `environment` | Change caused by people, such as pollution, leaks, mining, and deforestation. |
| `archaeology` | Settlements, tombs, earthworks, rock art, and wrecks. |

Choose the topic by what the claim is about, not the evidence used:

- Change caused by people is `environment`.
- A site, building, burial, rock art or wreck is `archaeology`.
- What a text says, how a script or language works, an object already in a collection, and corrected historical records belong on [Pastdex](https://pastdex.org).

NASA's keywords are the usual subject list for Earth science data. Use the most specific ones that fit. Many names appear in more than one place, so those show where they belong, as in `Landslides (Natural hazards)`. If a landform is listed under both Land surface and Solid Earth, use Land surface. A few things have no keyword, such as shipwrecks. Use the closest one and put the exact type in `kind:`.

## Adding a finding

1. Read [report-earth-discovery.md](report-earth-discovery.md).
2. Turn on the pre-commit check, once per clone:
   ```bash
   python3 -m pip install pyyaml certifi
   git config core.hooksPath .githooks
   ```
3. Copy [findings/_template.md](findings/_template.md) to `findings/<your-id>.md` and fill it in.
4. Run the checker, then open a pull request:
   ```bash
   python3 scripts/check_finding.py --offline findings/<your-id>.md   # file, location and duplicate checks
   python3 scripts/check_finding.py findings/<your-id>.md             # also looks up public coordinates
   ```

For public locations, the second command sends the coordinates to Wikidata, Wikipedia, OpenStreetMap and the Smithsonian volcano database, and any `identifiers` to OpenAlex. Nothing about a finding without a public location is sent anywhere.

## Maintainer setup

- Repository variable `EARTHDEX_SITE_URL` and secret `EARTHDEX_REVALIDATE_SECRET` turn on preview links and site refreshes. Both are optional.
- The auto-merge workflow merges passing PRs, including from first-time contributors and for withheld locations. The checker blocks coordinates in withheld findings.
- GitHub holds workflows from people who are new to GitHub. The `check-unchecked-prs` workflow checks those PRs from `main`, so they need no approval. Accounts under 7 days old can auto-merge 3 new findings a day.
- Run the tests with `python3 -m unittest discover tests` (Python 3.11 or later).

## License

- **Findings, follow-ups, data tables and figures:** [CC BY 4.0](LICENSE-CONTENT)
- **Scripts, analysis code and tooling:** [MIT License](LICENSE-CODE)
- **`scripts/subject_terms.json`:** from NASA's [GCMD Science Keywords](https://www.earthdata.nasa.gov/data/tools/gcmd-keyword-viewer), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). We changed the capitals to sentence case and added the broader term to names that are used more than once. [scripts/build_subject_terms.py](scripts/build_subject_terms.py) rebuilds it.

By submitting a pull request, you agree to license your content under CC BY 4.0 and your code under the MIT License, and you keep the copyright to your work.
