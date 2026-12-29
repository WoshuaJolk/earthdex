---
id: "australian-post-office-saturday-rain-001"
name: "Australian post office rain gauges"
batch_count: null
short_description: "Australian gauges named for post offices reported fewer wet Saturdays than expected from early 1974"
claim: "At Australian gauges named for post offices, the ratio of reported wet Saturdays to those expected from nearby gauges fell from 1.00 to 0.78. The best fit for 1968 to 1980 gives 9 March 1974 as a candidate date for the change."
claim_type: "new reading"
kind: "weather-event"
topic: "atmosphere"
subjects:
- "Rain (Atmosphere)"
- "24 Hour precipitation amount"
- "Precipitation anomalies"
categories:
- "sensor-records"
status: "candidate"
vouched_by: null
location: "public"
region: null
location_reason: "The map shows only the broad extent of weather stations already listed in NOAA’s public station catalogue."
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
- "GHCN-Daily"
- "10.7289/V5D21VHZ"
- "GHCN-Daily PRCP"
summary_rows:
- label: "Gauges selected"
  value: "720 Australian stations named for post offices"
- label: "Period searched"
  value: "1968 to 1980"
- label: "Best split date"
  value: "9 March 1974"
- label: "Wet Saturdays reported / expected"
  value: "1.00 before the split and 0.78 from that date onward"
- label: "Change on other days"
  value: "Splitting the record improved the fit most for Saturday. The score for improvement was 594 for Saturday and 2 to 42 for the other days."
- label: "Main weakness"
  value: "We chose this group after seeing a national pattern. Only search summaries gave the reported closing date."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/australian-post-office-saturday-rain-001/chart-data.csv", "x": "year", "y": ["saturday", "wednesday"], "line": ["expected"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Wet days reported / expected"
    series:
      - label: "Saturdays"
        style: points
        points:
          [[1968, 1.02], [1969, 1.03], [1970, 0.96], [1971, 1], [1972, 0.99], [1973, 0.99], [1974, 0.82], [1975, 0.79],
           [1976, 0.76], [1977, 0.79], [1978, 0.77], [1979, 0.79], [1980, 0.82]]
      - label: "Wednesdays"
        style: points
        points:
          [[1968, 1.03], [1969, 1.03], [1970, 1.05], [1971, 1.04], [1972, 1.04], [1973, 1.03], [1974, 1.03], [1975, 1.02],
           [1976, 1.02], [1977, 1.05], [1978, 0.99], [1979, 1.01], [1980, 1.05]]
      - label: "Reported equals expected"
        style: line
        points:
          [[1968, 1], [1980, 1]]
  earth_map:
    footprints:
    - label: "Australian post office rain gauges"
      lat_min: -43.2319
      lat_max: -10.7
      lon_min: 113.65
      lon_max: 153.4542
    caption: "The box covers all 720 Australian stations named for post offices in NOAA’s catalogue. The number reporting varied by day."
reproduce:
  command: null
  files:
    - path: findings/code/australian-post-office-saturday-rain-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "NOAA Global Historical Climatology Network Daily (GHCN-Daily), Australian station catalogue, daily precipitation (PRCP) and multiday totals (MDPR). Dataset DOI 10.7289/V5D21VHZ. The separate US test used NOAA ISD-Lite hourly airport rainfall. Both datasets were accessed on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "NOAA Global Historical Climatology Network Daily (GHCN-Daily), Australian station catalogue, daily precipitation (PRCP) and multiday totals (MDPR). Dataset DOI 10.7289/V5D21VHZ. The separate US test used NOAA ISD-Lite hourly airport rainfall. Both datasets were accessed on 2026-12-23."
  release: ""
  license: "NOAA GHCN-Daily, licence not recorded in our notes. NOAA ISD-Lite, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Viney and Bates (2004) on missed weekend rain readings in Australia. Only the abstract was available."
  - "Hunziker (2017) on skipped weekend observations."
  - "Guijarro (2025), a workshop presentation on detecting and correcting weekend effects in daily rain records."
  - "Sanchez-Lorenzo and colleagues (2012), a review of weekly cycles in weather."
  - "Bell and colleagues (2008) on midweek summer rain in the inland US Southeast."
  - "Search summaries of the 1974 Australian government inquiry on post office hours. Both sites hosting the report blocked automated access."
  result: "Viney and Bates had already described missed weekend readings in Australia. Guijarro discussed how office schedules can affect rain records. The brief search found no earlier estimate of when the Saturday drop appeared at Australian post office gauges. We could not check the full Australian study or the original inquiry. Priority and the closing date remain uncertain."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

From early 1974 through 1980, Australian post office gauges recorded about 78% of the wet Saturdays expected from nearby gauges. A change in opening hours is one possible explanation.

## Introduction

Viney and Bates had already described missed weekend rain readings in Australia. In the early 1960s, Sundays looked unusually dry in the national records. By the 1970s, Saturdays did too.

A separate test looked at summer storms in the inland US Southeast. Airport gauges showed the midweek peak Bell and colleagues reported for 1998 to 2005. Both studies covered the same storms. Our planned test found no clear Tuesday afternoon peak from 2006 to 2025. A smaller effect could have escaped detection.

## Methods

We selected 720 Australian stations with “POST OFFICE” in their names. The number reporting varied by day. A reading of at least one millimetre counted as wet.

Our main control was a group of other gauges in the same area. We excluded any comparison gauge with unusually few reports or wet readings on a particular weekday. Each area covered three degrees of latitude and longitude. We required at least three comparison gauges per area each day.

For each Saturday from 1968 through 1980, we calculated the fraction of comparison gauges reporting rain in each area. We multiplied that fraction by the number of post office gauges reporting there. We divided the total wet readings by the total expected. A ratio of 1 means they agree.

We looked for the Saturday that best split the record into two periods with different ratios. We tested each other day in turn.

## Results

The best split fell on 9 March 1974. The ratio was 1.00 before that Saturday and 0.78 from then on. No other day showed as sharp a change. The chart compares Saturdays and Wednesdays by year. The 1974 figures span both periods.

## Discussion

We chose the post office test after seeing the national pattern. Search summaries of a government inquiry put the start of Saturday closures at most branches on 23 February 1974. Main city branches were reportedly exempt. We knew that date before the test. It ranked among the three best fits without special weighting. We need the original inquiry to check the date and exceptions.

A different mix of stations could also explain the drop. In a 1950s Australian sample, some Monday readings covered several days. The archive stores these totals separately, so wet days can disappear from daily counts. Local instructions may explain how observers recorded rain. We have not contacted the observers, the archive or the authors.

An AI read the research notes and search summaries. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/weekday-rain/>.
