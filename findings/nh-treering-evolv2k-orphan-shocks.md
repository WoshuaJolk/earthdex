---
id: nh-treering-evolv2k-orphan-shocks
name: Northern Hemisphere Tree-Ring vs. eVolv2k v4 Orphan Shock Audit (750-1898 CE)
batch_count: null
short_description: "No record-wide significant eVolv2k v4 orphan shocks in NH tree rings (750-1898 CE); 1699 CE is top delayed cold extreme"
claim: "Across 1,144 eligible years (750-1898 CE) in NTREND2015 and 1,149 in Schneider 2015 pure MXD, zero narrow-window eVolv2k v4 orphan cooling shocks clear heteroscedastic VAR(1) FWER (p < 0.05), while 1699 CE (+4 yr post-1695) is the strongest descriptive delayed cold extreme (Z_cov = -3.996)."
claim_type: null-result
kind: null-result
topic: atmosphere
subjects:
  - Paleoclimate indicators
  - Tree rings (Vegetation)
  - Air temperature
  - Aerosols
categories:
  - lab-dating
  - sensor-records
status: multi-source
vouched_by: null
location: public
region: Northern Hemisphere extratropics (30-75 deg N)
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: null
  figure_caption: null
coords:
  lat_deg: 55.0
  lon_deg: 10.0
  uncertainty_m: 3000000
observed_dates:
  - "0750-01-01"
  - "1898-12-31"
identifiers:
  zenodo_doi: "10.5281/zenodo.25773630"
  evolv2k_v4_doi: "10.1594/PANGAEA.971968"
  ntrend2015_doi: "10.25921/kztr-jd59"
  schneider2015_noaa: "18875"
summary_rows:
  - label: "Search window"
    value: "750-1898 CE"
    dim: "1,144 NTREND / 1,149 MXD yrs"
  - label: "Significant orphans (Het-VAR1)"
    value: "0 / 5 specs"
    dim: "min p_orph = 0.1764"
  - label: "Top narrow-window candidate"
    value: "1699 CE"
    dim: "Z_cov = -3.996 (+4 yr post-1695)"
  - label: "Wide-window unmatched (Z <= -3)"
    value: "0 / 12 NTREND"
    dim: "4 / 12 if VSSI >= 3 TgS"
viewer_data:
  plot:
    made_from: {"file": "findings/code/nh-treering-evolv2k-orphan-shocks/earthdex_chart_data.csv", "x": "year", "y": ["ntrend_z_cov", "schneider_z_cov"]}
    mode: "scatter"
    x_label: "Calendar Year (CE)"
    y_label: "Covariance-Adjusted Cooling Shock (Z_cov)"
    series:
      - label: "NTREND2015 (5 NH regions, Z_cov)"
        style: points
        points:
          [[1690, 0.362], [1691, 1.669], [1692, 1.277], [1693, 2.19], [1694, 0.466], [1695, -1.276], [1696, -0.943], [1697, -1.428],
           [1698, -3.176], [1699, -3.996], [1700, -1.559], [1701, -1.813], [1702, -0.713], [1703, 1.484], [1704, 1.637]]
      - label: "Schneider 2015 Pure MXD (Z_cov)"
        style: points
        points:
          [[1690, -0.822], [1691, 1.533], [1692, 1.507], [1693, 0.883], [1694, -0.052], [1695, -2.448], [1696, -0.581], [1697, -1.184],
           [1698, -2.844], [1699, -3.173], [1700, -0.544], [1701, -0.937], [1702, -0.195], [1703, 2.268], [1704, 1.941]]
reproduce:
  command: "python3 scripts/run_full_audit.py"
  files:
    - path: findings/code/nh-treering-evolv2k-orphan-shocks/earthdex_chart_data.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/earth"
  data_inputs: "NOAA NCEI Studies 19743 (NTREND2015), 18875 (Schneider 2015 MXD), 21171 (PAGES 2k v2.0.0), guillet2017, buentgen2021; PANGAEA 10.1594/PANGAEA.971968 (eVolv2k v4)."
credit:
  observed_by: "NTREND Consortium, Schneider et al. (2015), PAGES 2k Consortium, Sigl & Toohey (2024)"
  measured_by: "Ricardo Pinho"
  found_by: "Ricardo Pinho"
data:
  source: "NOAA NCEI Paleoclimatology Archive & PANGAEA"
  release: "NTREND2015 / eVolv2k v4 (2024)"
  license: "CC BY 4.0 / Public Domain (NOAA)"
  usage_rules: "Cite original NOAA NCEI and PANGAEA DOIs."
known_check:
  date: "2026-12-29"
  sources:
    - "eVolv2k v4 (Sigl & Toohey 2024, PANGAEA 10.1594/PANGAEA.971968)"
    - "D'Arrigo et al. (2020), J. Volcanol. Geotherm. Res., 389, 106746"
    - "Wilson et al. (2016), Schneider et al. (2015), Guillet et al. (2017), Buntgen et al. (2021)"
  result: "No undocumented isolated orphan eruption survives heteroscedastic FWER; the 1698-1700 cold pulse was previously analyzed by D'Arrigo et al. (2020)."
reported_to: "not applicable (public paleoclimate archive null result)"
community_contact: null
---

## Plain-language summary
We searched 1,149 years (750-1898 CE) of Northern Hemisphere tree-ring records for sudden multi-continental cooling shocks missing from the eVolv2k v4 ice-core volcanic catalog. Once changing historical tree-ring site coverage is accounted for, no unmatched "orphan" shock clears record-wide significance, and the strongest delayed cold extreme (1699 CE, four years after the 1695 eruption) matches previously studied late Maunder Minimum cooling.

## Introduction
Major stratospheric eruptions leave both sulfate spikes in polar ice cores and abrupt cooling rings in extratropical trees. Testing whether any continent-spanning tree-ring cooling shocks are missing from the eVolv2k v4 ice-core catalog checks catalog coverage and isolates delayed or non-volcanic climate extremes.

## Methods
We aggregated 36 non-gridded NTREND2015 tree-ring chronologies into five Northern Hemisphere macro-regions (plus a 6-region Europe split and an overlapping 15-site Schneider 2015 pure-MXD sensitivity network) and computed high-pass cooling shocks standardized into a covariance-adjusted composite index ($Z_{\text{cov}}$, accounting for non-volcanic inter-regional correlation, mean $r = 0.030$). Record-wide family-wise error rates (FWER) were calibrated with 20,000 draws of homoscedastic and replication-dependent heteroscedastic multivariate VAR(1) nulls; volcanic enrichment was tested via 1,149-shift circular volcanic-calendar displacement with pooled 6-test Holm-Bonferroni correction.

## Results
Zero of five specifications yield a narrow-window (`[E-2, E+3]`) orphan shock clearing heteroscedastic FWER ($p < 0.05$). Across the pooled 6-test Holm family, 3/3 re-estimated circular tests pass in Schneider 2015 pure MXD ($p = 0.01567, 0.02176, 0.02785$) and 0/3 in NTREND2015 ($0.05222, 0.12185, 0.12359$); under fixed-$Z_{\text{cov}}$ alignment alone, only Schneider $Z_{\text{cov}} \le -2.5$ passes Holm. Under the wider `[E-2, E+5]` window, 0/12 NTREND and 0/10 Schneider shocks with $Z_{\text{cov}} \le -3.0$ remain unmatched (4/12 and 2/10 if restricted to VSSI $\ge 3$ TgS). The strongest narrow-window candidate is 1699 CE ($Z_{\text{cov}} = -3.996$, rank #1 in NTREND M1 5-region; 30/33 raw sites and 17/17 M1 MXD sites negative; 14/17 MXD negative and $-1.054^\circ\text{C}$ relative to the 1680-1692 pre-eruption baseline; heteroscedastic $p_{\text{orph}} = 0.1764$, $p_{\text{all}} = 0.4099$; catalog-matched under `[E-2, E+5]` at +4 yr post-1695).

## Discussion
In the primary NTREND M1 5-region composite, all six canonical volcanic positive controls (including 1453, 1601 Huaynaputina, 1259 Samalas, 1783 Laki, and 1816 Tambora) also fail record-wide FWER under both nulls, so this null bounds detectability within this composite's power rather than proving physical completeness. Consistent with D'Arrigo et al. (2020), the 1699 CE cold extreme remains compatible with ocean-sea-ice amplification after the 1693+1695 cluster, a polar-ice-undersampled ~1698 eruption, or internal circulation variability; high-resolution sub-annual Greenland/Antarctic cryptotephra screening across 1697-1699 ice layers would test the volcanic hypothesis directly.
