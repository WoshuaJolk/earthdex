<img src="assets/earthdex.svg" alt="Earthdex logo" width="80" height="80">

# earthdex

An open, PR-first ledger for findings about the Earth and the people who have lived on it, such as impact craters, landslides, gas plumes, archaeological sites, deciphered scripts and corrected historical records. It uses the same format as [skydex](https://github.com/macrogrants/skydex), adapted for the Earth.

Each finding is one Markdown file at `findings/<id>.md`, with optional images, code and follow-ups beside it.

## Locations

Every finding sets `location:` to one of three values.

- **`public`**: exact coordinates are part of the entry, so others can check the claim.
- **`withheld`**: the entry gives only a country or broad region. The finder keeps the exact location and gives it to the heritage authority or a relevant expert. Earthdex never receives or stores it.
- **`none`**: the find is not about a place, such as a word origin or a decipherment. Only `linguistics` and `history` entries can use it. A newly found object or site is `withheld`, even if the claim is about its text.

`withheld` is required for archaeology, fossils, caves, wrecks, meteorites and rare species. Use it whenever you are unsure.

**Everything in a pull request is public straight away, including its earlier commits.** Remove coordinates before you commit, not after. If you push one by mistake, tell a maintainer, because deleting it in a later commit leaves it in the history.

The checker looks for coordinates, grid references, map links, scene IDs and image metadata. It cannot recognise a landmark in an image, so a maintainer reviews every finding without a public location before it is merged.

## Topics, UNESCO terms and methods

| Field | Says | Values |
|---|---|---|
| `topic:` | What the claim is about | One of the eight in [scripts/topics.json](scripts/topics.json) |
| `unesco:` | Official subject terms | 1 to 5 names from the [UNESCO Thesaurus](https://vocabularies.unesco.org/thesaurus), listed in [scripts/unesco_terms.json](scripts/unesco_terms.json) |
| `categories:` | How it was found | 1 to 3 methods from [scripts/categories.json](scripts/categories.json), main one first |
| `kind:` | Exactly what it is | Your own words |

The topics are:

| Topic | Covers |
|---|---|
| `geology` | Landslides, craters, volcanoes, faults, and the sea floor. |
| `hydrology` | Rivers, lakes, floods, glaciers, and oceans. |
| `atmosphere` | Weather, dust, natural gases, and climate. |
| `biology` | Species, ecosystems, and fossils. |
| `environment` | Change caused by people, such as pollution, leaks, mining, and deforestation. |
| `archaeology` | Settlements, tombs, earthworks, and rock art. |
| `linguistics` | Scripts, decipherments, inscriptions, and the history of words and languages. |
| `history` | Wrecks, lost places, past events, and corrected records. |

Choose the topic by what the claim is about, not the evidence used:

- Change caused by people is `environment`.
- A site is `archaeology`. What a text says or means is `linguistics`. Other finds about the human past are `history`.

The thesaurus has no term for some things, such as impact craters and shipwrecks. Use the closest one and put the exact type in `kind:`.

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
- The auto-merge workflow merges passing PRs that have public locations, including from first-time contributors. All other findings wait for you.
- GitHub holds workflows from people who are new to GitHub. The `check-unchecked-prs` workflow checks those PRs from `main`, so they need no approval. Accounts under 7 days old can auto-merge 3 new findings a day.
- Run the tests with `python3 -m unittest discover tests` (Python 3.11 or later).

## License

- **Findings, follow-ups, data tables and figures:** [CC BY 4.0](LICENSE-CONTENT)
- **Scripts, analysis code and tooling:** [MIT License](LICENSE-CODE)
- **`scripts/unesco_terms.json`:** from the [UNESCO Thesaurus](https://vocabularies.unesco.org/thesaurus) by UNESCO, [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/). We kept the English labels and broader terms and converted them to JSON.

By submitting a pull request, you agree to license your content under CC BY 4.0 and your code under the MIT License, and you keep the copyright to your work.
