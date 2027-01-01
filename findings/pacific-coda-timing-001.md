---
id: pacific-coda-timing-001
name: Pacific sperm whale click timing
batch_count: null
short_description: In 2,559 matched records, one table puts twice as much time between every pair of successive
  clicks.
claim: In this candidate archive comparison, 13,520 of 16,079 comparable pairs agree and 2,559 have every interval
  twice as long in S7 as in the Pacific CSV, within one nanosecond per gap. The correct physical time scale
  is unknown.
claim_type: pattern
kind: archive-comparison
topic: biology
subjects:
- Toothed whales
- Ocean acoustics
categories:
- sensor-records
status: candidate
vouched_by: null
region: null
discoverer: Carson Olafson (@carson-olaf)
discovered_date: '2026-12-27'
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
reported_to: not yet
community_contact: null
location: public
location_reason: The map gives only ocean-scale context for the Eastern Tropical Pacific study area already
  named in the paper. No encounter, individual, tag, track or sampling position is identified.
identifiers:
- 10.1038/s41598-019-48909-4, Supplementary File S7
- nplresearch/social-learning-nonhuman-communications 7befe71e97594743fe3309b2661bdb7b8036df1c, pacific_coda_data.csv
summary_rows:
- label: Comparable pairs
  value: 16,079
- label: Pairs with equal gaps
  value: 13,520
- label: Pairs with double gaps in S7
  value: 2,559 (15.92%)
viewer: comparison
viewer_data:
  comparison:
    made_from: {"file": "findings/code/pacific-coda-timing-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Comparable pairs of records"
    mark: [2]
    rows:
      - "Same gaps in both tables"
      - "Double the gaps in table S7"
    series:
      - label: "Pairs"
        values: [13520, 2559]
  earth_map:
    footprints:
    - label: Tropical eastern Pacific, regional context
      lat_min: -25
      lat_max: 25
      lon_min: -150
      lon_max: -75
    caption: Approximate regional context for the Eastern Tropical Pacific collection. The illustrative rectangle
      conveys no recording positions, tracks or survey boundaries.
reproduce:
  command: python3 findings/code/pacific-coda-timing-001/compare.py pacific_coda_data.csv 41598_2019_48909_MOESM3_ESM.xlsx
  files:
  - path: findings/code/pacific-coda-timing-001/comparison.csv
    label: The numbers in the chart
  - path: findings/code/pacific-coda-timing-001/compare.py
    label: Verify the two source files and compare every usable gap
  - path: findings/code/pacific-coda-timing-001/counts.csv
    label: Aggregate counts by timing ratio
  repo: null
  data_inputs: Use Python 3.10+ and authorized local copies of pacific_coda_data.csv (https://github.com/nplresearch/social-learning-nonhuman-communications/blob/7befe71e97594743fe3309b2661bdb7b8036df1c/src/Data/pacific_coda_data.csv)
    and Supplementary File S7, 41598_2019_48909_MOESM3_ESM.xlsx (https://pmc.ncbi.nlm.nih.gov/articles/PMC6715799/).
    If using the copy preserved as ETP.xlsx (https://github.com/morganrivers/whale-ici-data/blob/e1bfe28d443658f8a39f1933840810cccbc0f6cb/data/raw/ETP.xlsx),
    pass that path as the second argument. The script checks both SHA-256 hashes, reports exclusions and gap
    counts on standard error, and prints the two-row chart CSV on standard output. From the repository root,
    append ` | diff -u findings/code/pacific-coda-timing-001/counts.csv -` to the command. A successful run
    with no differences reproduces the chart.
credit:
  observed_by: Eastern Tropical Pacific recording teams credited by Bermant et al. (2019) and Hersh et al.
    (2022)
  measured_by: Bermant et al. supplied S7. Leitão et al. provide the Pacific CSV and credit Hersh et al. for
    the underlying Pacific collection. Morgan Rivers previously linked records by date and interval fingerprint.
  found_by: Carson Olafson directed the comparison. AI agents wrote and independently replayed the calculation
    and helped draft this report.
data:
  source: Bermant et al. (2019), S7, https://pmc.ncbi.nlm.nih.gov/articles/PMC6715799/. Pacific CSV in the
    Leitão et al. repository, https://github.com/nplresearch/social-learning-nonhuman-communications/blob/7befe71e97594743fe3309b2661bdb7b8036df1c/src/Data/pacific_coda_data.csv.
    Leitão et al. (https://elifesciences.org/reviewed-preprints/96362v3) credit the Pacific collection of Hersh
    et al. (2022), https://doi.org/10.1073/pnas.2201692119.
  release: S7 (2019, MOESM3). Pacific CSV at revision 7befe71e97594743fe3309b2661bdb7b8036df1c. Both SHA-256
    values are in the script.
  license: Bermant et al. (2019) is CC BY 4.0 subject to the article’s credit lines. We could not establish
    a separate data licence for the Pacific CSV.
  usage_rules: The submission includes original text, code and two aggregate counts. The input datasets retain
    their own terms. We include no source rows, audio, animal identifiers or recording positions.
known_check:
  date: '2026-12-30'
  sources:
  - Rivers, Pacific archive notes, https://github.com/morganrivers/whale-ici-data/blob/e1bfe28d443658f8a39f1933840810cccbc0f6cb/README.md#L149-L174
  - Bermant et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC6715799/
  - Leitão et al., https://github.com/nplresearch/social-learning-nonhuman-communications/blob/7befe71e97594743fe3309b2661bdb7b8036df1c/src/Data/pacific_coda_data.csv
  - Hersh et al., Pacific collection, https://doi.org/10.1073/pnas.2201692119
  - Leitão et al., data availability, https://elifesciences.org/reviewed-preprints/96362v3
  - Earthdex, Dominica vowel study, https://earthdex.org/coda-vowel-switching-001
  - Earthdex catalogue, https://github.com/dexes-org/earthdex/tree/4690b4a3f2456180ab95073044175881e6e702fa/findings
  result: Rivers reports 13,520 links by date and interval fingerprint. Our Pacific comparison uses coda numbers
    instead of intervals for linkage. The same count need not mean the same records. The Earthdex analysis
    of Dominica recordings addresses a different question. We make no priority claim.
---

## Plain-language summary

Sperm whales make short patterns of clicks called codas. For 2,559 pairs of records with the same date and coda number, playing the pattern from one table would take twice as long as playing it from the other.

## Introduction

Can researchers combine these tables to study how fast whales click? [Morgan Rivers](https://github.com/morganrivers/whale-ici-data/blob/e1bfe28d443658f8a39f1933840810cccbc0f6cb/README.md#L149-L174) matched 13,520 records using the date and the pattern of gaps between clicks. We wanted to compare the gaps without using them to decide which records belong together.

## Methods

We compared 16,995 rows in [Bermant et al.’s Supplementary File S7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6715799/) with 24,237 in [the Pacific CSV](https://github.com/nplresearch/social-learning-nonhuman-communications/blob/7befe71e97594743fe3309b2661bdb7b8036df1c/src/Data/pacific_coda_data.csv). [Leitão et al.](https://elifesciences.org/reviewed-preprints/96362v3) credit [Hersh et al.](https://doi.org/10.1073/pnas.2201692119) for the underlying Pacific collection. We excluded 36 incomplete dates and one conflicting year from the CSV. We matched by calendar date and by the exact text of each coda number, requiring each combination to occur once per table.

Both rows had to report the same number of clicks, at least three, with a positive, finite interval in seconds between successive clicks. For each pair the script tests two possibilities. Every S7 gap must match the corresponding Pacific gap or every S7 gap must be twice as long. The script stops if neither or both fit.

## Results

We linked 16,219 pairs across 137 dates. Of these, 135 required more than S7’s eleven gap columns and five more contained an interval of zero seconds. Five pairs with unequal click counts were already among these exclusions.

| S7 timing relative to the Pacific CSV | Comparable pairs | Gaps |
| --- | ---: | ---: |
| Same | 13,520 | 62,660 |
| Twice as long | 2,559 | 8,826 |

All 16,079 comparable pairs fit exactly one of the two tests. Tightening the allowed difference from two microseconds to one nanosecond per gap left all 71,486 comparisons unchanged. A second AI agent knew the question and reproduced the counts with separate code before seeing our totals.

## Discussion

Pooling these intervals as recorded could distort comparisons of tempo. A shared date and number do not prove that two rows represent the same recording. Even our 13,520 equal pairs could differ from the set Rivers matched.

We would preserve both versions and check the source of each interval before combining them. Tracing one doubled pair and one equal pair back through the annotations and exports to the audio could distinguish a timing conversion from a mistaken match.

Carson Olafson directed the comparison. AI agents wrote the code, ran the checks and drafted the report.
