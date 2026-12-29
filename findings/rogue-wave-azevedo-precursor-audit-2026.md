---
id: "rogue-wave-azevedo-precursor-audit-2026"
name: "Global raw-waveform rogue wave atlas and Azevedo r precursor audit"
batch_count: 45
short_description: "Matched storm controls find no standalone lift for the Azevedo r rogue-wave precursor across 7.6 million ocean waves"
claim: "Across 15,906.0 storm buoy-hours (7,635,003 zero-upcrossing waves) from 127 CDIP deployments and 8 Australian IMOS buoys, 45 QC-passing rogue-wave candidates (AI_up >= 2.20) survived while 420 sensor glitches were rejected. Matching 43 CDIP rogue storms 1:2 to 85 same-deployment non-rogue storm controls (max AI_up < 1.85) finds no detectable standalone lift for the Azevedo et al. (2026) inverted-peak r precursor (58.1% vs 67.1%, station-clustered p = 0.308, BH-FDR q = 0.411), and 1-wave excess kurtosis collapse (-84.5%) matches a linear Gaussian JONSWAP selection null."
claim_type: "null-result"
kind: "null-result"
topic: "hydrology"
subjects:
  - "Ocean waves"
  - "Significant wave height"
  - "Wave spectra"
  - "Buoy position"
categories:
  - "sensor-records"
status: "multi-source"
vouched_by: null
location: "public"
region: "Pacific, Atlantic, Gulf/Caribbean, and Southern Ocean buoy networks"
location_reason: "All coordinates are publicly registered oceanographic wave buoys operated by Scripps CDIP and Australian IMOS AODN."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2009-12-09", "2026-03-26"]
identifiers:
  - "DOI:10.5281/zenodo.25703046"
  - "Scripps CDIP THREDDS"
  - "IMOS AODN Wave Buoys"
summary_rows:
  - label: "Exposure swept"
    value: "15,906.0 buoy-hours"
    dim: "7,635,003 waves across 135 deployments/stations"
  - label: "QC-passing rogues"
    value: "45 candidates"
    dim: "43 CDIP + 2 IMOS; 420 glitches rejected"
  - label: "Azevedo +/-36h r rule"
    value: "58.1% vs 67.1%"
    dim: "p_cluster = 0.308, BH-FDR q = 0.411"
  - label: "1-wave kurtosis drop"
    value: "+0.628 to +0.069"
    dim: "-84.5% median; Gaussian null +0.689 to +0.123"
  - label: "Specialist review"
    value: "None yet"
    dim: "Cross-lab AI audited (Opus 5.6 + GPT-6.3 Astra)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rogue-wave-azevedo-precursor-audit-2026/rogue_r_72h.csv", "x": "lag_h", "line": ["rogue_median", "ctrl_median"]}
    mode: "scatter"
    x_label: "Hours relative to event (h)"
    y_label: "Median crest-trough correlation r"
    series:
      - label: "Rogue storms (N=43)"
        style: line
        points:
          [[-36, 0.629], [-35, 0.6355], [-34, 0.6515], [-33, 0.6472], [-32, 0.6482], [-31, 0.6473], [-30, 0.6413], [-29, 0.6539],
           [-28, 0.6448], [-27, 0.6344], [-26, 0.634], [-25, 0.6277], [-24, 0.6292], [-23, 0.6199], [-22, 0.6315], [-21, 0.6208],
           [-20, 0.6216], [-19, 0.6125], [-18, 0.6305], [-17, 0.6249], [-16, 0.6361], [-15, 0.6291], [-14, 0.6352], [-13, 0.6184],
           [-12, 0.6413], [-11, 0.6432], [-10, 0.643], [-9, 0.656], [-8, 0.663], [-7, 0.6673], [-6, 0.6552], [-5, 0.6621],
           [-4, 0.6751], [-3, 0.6698], [-2, 0.6691], [-1, 0.6763], [0, 0.6624], [1, 0.6527], [2, 0.6566], [3, 0.6621],
           [4, 0.6579], [5, 0.6454], [6, 0.6461], [7, 0.6499], [8, 0.6475], [9, 0.645], [10, 0.6427], [11, 0.6475],
           [12, 0.6424], [13, 0.6463], [14, 0.6601], [15, 0.6493], [16, 0.6465], [17, 0.6498], [18, 0.6457], [19, 0.6438],
           [20, 0.6481], [21, 0.6423], [22, 0.6432], [23, 0.6359], [24, 0.6278], [25, 0.6388], [26, 0.6462], [27, 0.6369],
           [28, 0.617], [29, 0.6155], [30, 0.6204], [31, 0.6182], [32, 0.6101], [33, 0.6106], [34, 0.6082], [35, 0.6078],
           [36, 0.6191]]
      - label: "Matched storm controls (N=85)"
        style: line
        points:
          [[-36, 0.5728], [-35, 0.5721], [-34, 0.5788], [-33, 0.5962], [-32, 0.6036], [-31, 0.6055], [-30, 0.6054], [-29, 0.6014],
           [-28, 0.6137], [-27, 0.6131], [-26, 0.6217], [-25, 0.6267], [-24, 0.6141], [-23, 0.6059], [-22, 0.6084], [-21, 0.5938],
           [-20, 0.6128], [-19, 0.5983], [-18, 0.5989], [-17, 0.5955], [-16, 0.5992], [-15, 0.5921], [-14, 0.6073], [-13, 0.6062],
           [-12, 0.6138], [-11, 0.6154], [-10, 0.6238], [-9, 0.6262], [-8, 0.6326], [-7, 0.6488], [-6, 0.65], [-5, 0.6477],
           [-4, 0.6483], [-3, 0.6556], [-2, 0.6549], [-1, 0.66], [0, 0.6644], [1, 0.6508], [2, 0.6549], [3, 0.6598],
           [4, 0.6556], [5, 0.6535], [6, 0.6439], [7, 0.6437], [8, 0.6403], [9, 0.6452], [10, 0.6422], [11, 0.6367],
           [12, 0.6355], [13, 0.6412], [14, 0.6409], [15, 0.6383], [16, 0.627], [17, 0.6267], [18, 0.6353], [19, 0.6329],
           [20, 0.6338], [21, 0.632], [22, 0.6273], [23, 0.6302], [24, 0.6312], [25, 0.6222], [26, 0.6315], [27, 0.6333],
           [28, 0.6276], [29, 0.6313], [30, 0.6204], [31, 0.6258], [32, 0.6269], [33, 0.6232], [34, 0.62], [35, 0.6183],
           [36, 0.616]]
  earth_map:
    points:
      - {lat: 33.86, lon: -118.64, label: "CDIP 028p1"}
      - {lat: 37.94, lon: -123.46, label: "CDIP 029p1"}
      - {lat: 33.18, lon: -117.47, label: "CDIP 045p1"}
      - {lat: 34.04, lon: -120.09, label: "CDIP 087p1"}
      - {lat: 33.46, lon: -117.77, label: "CDIP 096p1"}
      - {lat: 21.41, lon: -157.68, label: "CDIP 098p1"}
      - {lat: 32.93, lon: -117.39, label: "CDIP 100p1"}
      - {lat: 33.98, lon: -119.0, label: "CDIP 102p1"}
      - {lat: 34.17, lon: -119.43, label: "CDIP 111p1"}
      - {lat: 32.87, lon: -117.26, label: "CDIP 122p1"}
      - {lat: 39.77, lon: -123.87, label: "CDIP 136p1"}
      - {lat: 42.8, lon: -70.17, label: "CDIP 160p1"}
      - {lat: 21.1, lon: -158.3, label: "CDIP 164p1"}
      - {lat: 49.9, lon: -145.25, label: "CDIP 166p1 (Papa)"}
      - {lat: 40.9, lon: -124.36, label: "CDIP 168p1"}
      - {lat: 44.5, lon: -63.41, label: "CDIP 176p1"}
      - {lat: 19.78, lon: -154.97, label: "CDIP 188p1"}
      - {lat: 48.84, lon: -126.01, label: "CDIP 195p1"}
      - {lat: 21.48, lon: -157.75, label: "CDIP 198p1"}
      - {lat: 59.6, lon: -151.83, label: "CDIP 204p1"}
      - {lat: 33.95, lon: -119.26, label: "CDIP 212p1"}
      - {lat: 33.58, lon: -118.18, label: "CDIP 213p1"}
      - {lat: 34.77, lon: -121.49, label: "CDIP 222p1"}
      - {lat: 21.48, lon: -157.76, label: "CDIP 225p1"}
      - {lat: 28.52, lon: -80.19, label: "CDIP 227p1"}
      - {lat: 21.32, lon: -158.15, label: "CDIP 238p1"}
      - {lat: 20.75, lon: -157.0, label: "CDIP 239p1"}
      - {lat: 24.41, lon: -81.97, label: "CDIP 244p1"}
      - {lat: 18.49, lon: -66.7, label: "CDIP 249p1"}
      - {lat: 5.24, lon: 163.0, label: "CDIP 276p1"}
      - {lat: 44.56, lon: -124.23, label: "CDIP 278p1"}
      - {lat: -38.36, lon: 141.27, label: "IMOS Cape Bridgewater"}
      - {lat: -37.15, lon: 139.67, label: "IMOS Robe"}
    caption: "The 33 public CDIP and Australian IMOS wave buoy stations that recorded the 45 QC-passing rogue-wave candidates (AI_up >= 2.20)."
reproduce:
  command: null
  files:
    - path: findings/code/rogue-wave-azevedo-precursor-audit-2026/rogue_r_72h.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/ocean/tree/main/global_rogue_wave_atlas_2026"
  data_inputs: "Scripps Institution of Oceanography CDIP THREDDS OPeNDAP (127 deployments, 1.28 Hz raw heave and 30-min 1D spectra) and Australian IMOS AODN THREDDS (8 Southern Ocean buoys, 2.50 Hz delayed-mode raw vertical displacements). Archived release: Zenodo DOI 10.5281/zenodo.25703046."
credit:
  observed_by: "Scripps Institution of Oceanography (CDIP) and Australian Integrated Marine Observing System (IMOS AODN)"
  measured_by: "Ricardo Pinho (@rpinho) with AI research agents"
  found_by: "Ricardo Pinho (@rpinho) with AI research agents"
data:
  source: "Scripps CDIP THREDDS OPeNDAP (127 ocean deployments, 1.28 Hz raw XYZ heave and 30-min spectra) and Australian IMOS AODN THREDDS (8 Southern Ocean buoys, 2.50 Hz delayed-mode raw displacements)."
  release: "Accessed December 2026; Zenodo DOI 10.5281/zenodo.25703046"
  license: "CDIP data are publicly available for research with credit to Scripps Institution of Oceanography. IMOS AODN wave buoy data are CC BY 4.0. Derived tables and scripts in rpinho/ocean are CC BY 4.0."
  usage_rules: "Only derived hourly medians from the matched-control audit are attached here. Full scripts and raw receipts are archived in rpinho/ocean and Zenodo DOI 10.5281/zenodo.25703046."
known_check:
  date: "2026-12-28"
  sources:
    - "Azevedo et al. (2026), Ocean Science 22, 367-386, on the inverted-peak crest-trough correlation r precursor in FOWD CDIP rogue waves"
    - "Fedele et al. (2016) and Fedele (2016) on rogue-wave excess kurtosis and bound nonlinearities"
    - "Google Scholar and Ocean Science search for matched-control false-positive evaluations of the Azevedo r precursor"
  result: "Azevedo et al. (2026) reported the inverted-peak r pattern in 61 of 81 rogue waves at four CDIP buoys and explicitly noted that false positives in non-rogue storms remained unquantified. No prior matched-control audit across 31 CDIP buoys was found."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Across 7.6 million ocean waves recorded by buoys in both hemispheres, we found 45 quality-checked rogue waves and matched them to calm-waveform control storms of the same height at the same buoys. A recently proposed spectral warning signal (the Azevedo inverted-peak r precursor) fired just as often during ordinary storms without rogue waves.

## Introduction

Azevedo et al. (2026) proposed that a dip and rebound in spectral crest-trough correlation r warns of rogue waves up to 36 hours ahead, noting that false positives in non-rogue storms had not yet been measured. Separately, high 30-minute surface kurtosis in rogue-wave records is often cited as evidence of nonlinear wave focusing. We tested both claims with same-buoy storm controls and a linear Gaussian simulation.

## Methods

We swept 15,906.0 non-overlapping storm buoy-hours (7,635,003 zero-upcrossing waves) across 127 Scripps CDIP deployments (1.28 Hz heave, H_s >= 2.0 m) and 8 Australian IMOS Southern Ocean buoys (2.50 Hz heave, H_s >= 2.5 m). Nine physical quality-control gates screened out saturation spikes, dropouts, spectral mismatches, and unphysical accelerations. Each of the 43 passing CDIP rogue storms (across 31 buoys) was matched 1:2 to 85 same-deployment non-rogue storm blocks (max AI_up < 1.85, H_s within 15%, separated by at least 72 hours), and we computed Azevedo's r(t) over [-36h, +36h] using station-clustered bootstrap intervals and Benjamini-Hochberg FDR across 12 metrics.

## Results

Automated quality control rejected 420 of 465 raw triggers (90.3%, mostly 319 Datawell 20.45 m saturation spikes), leaving 45 rogue-wave candidates (43 CDIP, 2 IMOS). The stated Azevedo +/-36h rule occurred in 25 of 43 rogue storms (58.1%, 95% Wilson CI 43.3% to 71.6%) versus 57 of 85 matched controls (67.1%, CI 56.5% to 76.1%; difference -8.9 percentage points, station-clustered p = 0.308, q = 0.411). Strictly antecedent windows (t <= 0 h) also showed no positive lift (44.2% vs 57.6%, q = 0.278), and 0 of 12 tested r metrics survived FDR. Excising the single rogue wave dropped median 30-minute excess kurtosis from +0.628 to +0.069 (-84.5%), closely matching a linear Gaussian JONSWAP Monte Carlo selection null (+0.689 to +0.123).

## Discussion

This is not a direct replication of Azevedo et al. (2026), who studied lower thresholds (AI > 2.0, H_m0 >= 1.0 m) at four buoys alongside spectral bandwidth and high-frequency energy shifts. Controls were verified on the target 30-minute block rather than across the full +/-36h window, and storm phase was not matched. Testing multi-parameter combinations on continuous multi-year buoy archives would settle whether bandwidth narrowing adds predictive skill. This is an unrefereed open-science audit directed by Ricardo Pinho with AI research agents and cross-lab AI red-teaming (Claude Opus 5.6 and GPT-6.3 Astra); full scripts and data are archived at Zenodo DOI 10.5281/zenodo.25703046.
