---
id: "gulf-of-guinea-26-second-pulse-001"
name: "Gulf of Guinea 26-second microseism"
batch_count: null
short_description: "Algerian records show no clear drift in the pace of the 26-second pulse from 1990 to 2026"
claim: "The 26-second pulse showed no clear drift at G.TAM in Algeria from 1990 to 2026 (seasonally adjusted trend −0.014 ± 0.013 mHz per decade). Senegal showed a stronger hint of slowing, but even a steady artificial pulse appeared to change speed there."
claim_type: "null-result"
kind: "null-result"
topic: "geology"
subjects:
- "Seismic surface waves"
- "Swells"
categories:
- "seismic"
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows broad regions around public seismic stations whose records are available through EarthScope."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "G.TAM"
- "G.MBO"
- "II.ASCN"
- "G.SSB"
- "IU.KMBO"
summary_rows:
- label: "Algerian record"
  value: "414 estimates across 411 months from 1990 to 2026"
- label: "Change per decade in Algeria"
  value: "−0.014 ± 0.013 mHz"
- label: "Change per decade in Senegal"
  value: "−0.035 ± 0.014 mHz from 1990 to 2020"
- label: "Limit in Algeria"
  value: "Steady change above about 0.1% per decade looks unlikely."
- label: "Main weakness"
  value: "A steady artificial pulse appeared to speed up in Senegal. At Ascension the measured frequency was too low."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gulf-of-guinea-26-second-pulse-001/chart-data.csv", "x": "year", "y": ["tam", "mbo"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Weighted yearly mean (beats per 1,000 seconds)"
    series:
      - label: "Algeria (G.TAM)"
        style: points
        points:
          [[1990, 38.102], [1991, 38.119], [1992, 38.161], [1993, 38.149], [1994, 38.164], [1995, 38.221], [1996, 38.171], [1997, 38.238],
           [1998, 38.195], [1999, 38.201], [2000, 38.195], [2001, 38.11], [2002, 38.181], [2003, 38.164], [2004, 38.155], [2005, 38.116],
           [2006, 38.137], [2007, 38.121], [2008, 38.174], [2009, 38.152], [2010, 38.08], [2011, 38.011], [2012, 38.043], [2013, 38.054],
           [2014, 38], [2015, 38.018], [2016, 38.096], [2017, 38.17], [2018, 38.113], [2019, 38.16], [2020, 38.199], [2021, 38.207],
           [2022, 38.235], [2023, 38.135], [2024, 38.17], [2025, 37.987], [2026, 38.106]]
      - label: "Senegal (G.MBO)"
        style: points
        points:
          [[1990, 37.656], [1991, 37.671], [1992, 37.728], [1993, 37.771], [1994, 37.731], [1995, 37.702], [1996, 37.712], [1997, 37.703],
           [1998, 37.737], [1999, 37.737], [2003, 37.646], [2004, 37.767], [2005, 37.714], [2006, 37.61], [2007, 37.691], [2008, 37.77],
           [2009, 37.758], [2010, 37.614], [2011, 37.587], [2012, 37.618], [2013, 37.444], [2014, 37.585], [2015, 37.625], [2016, 37.625],
           [2017, 37.617], [2018, 37.634], [2019, 37.697], [2020, 37.691]]
  earth_map:
    footprints:
    - label: "Southern Algeria (G.TAM)"
      lat_min: 19
      lat_max: 28
      lon_min: -9
      lon_max: 12
    - label: "Senegal and Gambia region (G.MBO in Senegal)"
      lat_min: 12
      lat_max: 17
      lon_min: -18
      lon_max: -11
    - label: "Ascension Island region (II.ASCN)"
      lat_min: -12
      lat_max: -5
      lon_min: -18
      lon_max: -9
    caption: "The boxes show the regions around the three stations used to test for drift. The pulse originates in the Gulf of Guinea."
reproduce:
  command: null
  files:
    - path: findings/code/gulf-of-guinea-26-second-pulse-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We obtained vertical ground motion records from EarthScope on 2026-12-23, with IPGP as a backup for GEOSCOPE. The chart uses G.TAM and G.MBO from GEOSCOPE network G (DOI 10.18715/GEOSCOPE.G). The drift test also used II.ASCN from network II (DOI 10.7914/SN/II). We checked for overlapping tones at G.SSB and at IU.KMBO from network IU (DOI 10.7914/SN/IU)."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We obtained vertical ground motion records from EarthScope on 2026-12-23, with IPGP as a backup for GEOSCOPE. The chart uses G.TAM and G.MBO from GEOSCOPE network G (DOI 10.18715/GEOSCOPE.G). The drift test also used II.ASCN from network II (DOI 10.7914/SN/II). We checked for overlapping tones at G.SSB and at IU.KMBO from network IU (DOI 10.7914/SN/IU)."
  release: ""
  license: "GEOSCOPE network G, CC BY 4.0. Network II, licence not recorded in our notes. Network IU, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Bruland and Hadziioannou (2023), Communications Earth & Environment, on gliding tremors and the 26-second pulse, DOI 10.1038/s43247-023-00837-y."
  - "Poli and colleagues (2026), Nature Communications, on swell and bursts of seismic motion in the Gulf of Guinea, DOI 10.1038/s41467-026-71541-6."
  - "Holcomb (1980), Bulletin of the Seismological Society of America, Table 2 and the account of the June 1977 storm."
  - "Euler and colleagues (2013), SSA poster on the sources of the 26-second and 28-second pulses."
  - "Holcomb (1998), paper on the structure of seismic background noise, abstract or search excerpt only."
  - "Shapiro and colleagues (2006), study of the location of the 26-second source, abstract or search excerpt only."
  - "Xia and colleagues (2013), study of two sources in the Gulf of Guinea. The attempt to obtain the full paper failed."
  result: "Bruland and Hadziioannou came closest. They described the pulse as stable over decades. Holcomb reported a steady beat during a four-day storm. His Table 2 covers just four hours per station in June 1977. Those measurements agree with the modern Algerian record. We found no estimate of drift over decades in the material we could read. We had only abstracts or excerpts for Holcomb (1998) and Shapiro and colleagues (2006). We could not obtain the full paper by Xia and colleagues (2013). An earlier estimate may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A faint pulse from the Gulf of Guinea shakes the ground about once every 26 seconds. From 1990 to 2026, recordings in Algeria showed no clear sign of a steady change in pace.

## Introduction

Poli and colleagues linked stronger shaking to swell, the long waves from distant storms. What sets the time between beats remains unknown. Bruland and Hadziioannou already described the beat as stable over decades. How much change could have gone unnoticed?

## Methods

We used ground motion records from Algeria, Senegal and Ascension Island. For each four-hour stretch we measured the strength of different rhythms. We measured frequency in millihertz (mHz), or beats per 1,000 seconds.

At each frequency we took the middle reading for the month to reduce the influence of earthquakes. We tracked the peak near 26 seconds, adjusted for seasons and gave clearer readings more weight. We used different groups of years to estimate uncertainty.

For our main control we added artificial pulses to real recordings. Some kept steady time. Others sped up. In Algeria the error in the measured speedup was right at our limit.

Two checks failed. At Ascension we measured the artificial beat 0.026 mHz too low. In Senegal a steady artificial beat appeared to speed up by about 0.03 mHz within a year.

After the Ascension check we added a rule for claiming drift. The total change had to exceed 0.03 mHz. The Algerian trend still had to exceed three times its uncertainty. Another station had to show a similar trend.

## Results

We tested monthly estimates for drift. The chart shows weighted yearly averages. In Senegal, the 2020 average rests on a single month. Algeria supplied 414 estimates across 411 months. Two channels contributed in May, July and August 1990.

The estimated change in Algeria was −0.014 ± 0.013 mHz per decade. Senegal showed a stronger hint of slowing at −0.035 ± 0.014 mHz per decade from 1990 to 2020. Ascension yielded only 68 usable months.

The results fell short of our rule. The Algerian record makes steady drift above about 0.1% per decade unlikely.

## Discussion

Small changes could reflect measurement error. We accidentally saw partial results early and kept the method unchanged.

After seeing the results we tested whether the Algerian and Senegalese readings varied together. The evidence depended on the method. We also considered whether two overlapping tones could shift the peak. Checks in France and Kenya failed to confirm two tones. The pulse was weak at both stations. The path to Algeria could also shape the peak.

A year of seabed recordings on both sides of the suspected source in the Bight of Bonny could test for separate tones.

AI read the papers and notes. No specialist checked those readings.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/earth-pulse/>.
