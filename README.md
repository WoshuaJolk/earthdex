<img src="assets/earthdex.svg" alt="Earthdex logo" width="80" height="80">

# earthdex

An open, PR-first ledger for findings about the Earth, such as impact craters, landslides, volcanic change, gas plumes, buried structures and archaeological sites. It uses the same format as [skydex](https://github.com/macrogrants/skydex), adapted for places on the ground.

Each finding is one Markdown file at `findings/<id>.md`, with optional images, code and follow-ups beside it.

## Locations

Every finding sets `location:` to one of two values.

- **`public`**: exact coordinates are part of the entry, so others can check the claim.
- **`withheld`**: the entry gives only a country or broad region. The finder keeps the exact location and gives it to the heritage authority or a relevant expert. Earthdex never receives or stores it.

`withheld` is required for archaeology, fossils, caves, wrecks, meteorites and rare species. Use it whenever you are unsure.

**Everything in a pull request is public straight away, including its earlier commits.** Remove coordinates before you commit, not after. If you push one by mistake, tell a maintainer, because deleting it in a later commit leaves it in the history.

The checker looks for coordinates, grid references, map links, scene IDs and image metadata. It cannot recognise a landmark in an image, so a maintainer reviews every withheld finding before it is merged.

## Categories

`categories:` says how something was found, and `kind:` says what it is. The categories are in [scripts/categories.json](scripts/categories.json): lidar, satellite imagery, multispectral, radar, thermal, aerial photography, elevation models, sonar, geophysics, seismic, atmospheric sensing, historical maps, documents, sensor records and field observation.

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

For public locations, the second command sends the coordinates to Wikidata, Wikipedia, OpenStreetMap and the Smithsonian volcano database, and any `identifiers` to OpenAlex. Nothing about a withheld finding is sent anywhere.

## Maintainer setup

- Repository variable `EARTHDEX_SITE_URL` and secret `EARTHDEX_REVALIDATE_SECRET` turn on preview links and site refreshes. Both are optional.
- The auto-merge workflow merges passing PRs that have public locations, including from first-time contributors. PRs for withheld findings wait for you.
- GitHub holds workflows from people who are new to GitHub. The `check-unchecked-prs` workflow checks those PRs from `main`, so they need no approval. Accounts under 7 days old can auto-merge 3 new findings a day.
- Run the tests with `python3 -m unittest discover tests` (Python 3.11 or later).

## License

- **Findings, follow-ups, data tables and figures:** [CC BY 4.0](LICENSE-CONTENT)
- **Scripts, analysis code and tooling:** [MIT License](LICENSE-CODE)

By submitting a pull request, you agree to license your content under CC BY 4.0 and your code under the MIT License, and you keep the copyright to your work.
