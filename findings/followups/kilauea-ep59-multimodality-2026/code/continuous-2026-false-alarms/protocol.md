# Continuous test of the Kilauea two-sensor warning rule

Written 2026-12-31, before any continuous data were downloaded or scored.
Finding under test: https://earthdex.org/kilauea-ep59-multimodality-2026
Author's code: https://github.com/rpinho/earth (volcano_multimodality_kilauea_2026)

## Question
How often does the published rule alarm in quiet time on the continuous 2026 record?

## Rule, frozen from the author's code
- Seismic: HV.RIMD..HHZ, 5-min RMS, 5-15 Hz / 1-5 Hz, causal 30-min median (6 bins, at least 3).
- Thermal: GOES-18 ABI-L2-FDCF, sum of fire power in 7x7 pixels, log1p, available 15 min after nominal scan start.
- Score: mean of the two z-scores. Scaler and threshold (highest control score) are fitted once on
  the author's 40 windows and never refitted here.
- The rule looks at the running maximum of each input over a 12-h window ending 5 min before T0.

## Quiet time
From the end of episode 39 to the start of episode 59, at least 72 h after an episode ends and at least
72 h before the next begins. This is the author's own definition of a quiet control.
Episode times: USGS table, as in the author's file.

## Tests
1. PRIMARY, window level. Take every whole hour in quiet time as a pretend T0 whose full 12-h window is
   quiet, and apply the author's window feature unchanged, with satellite samples at -120, -60 and -30 min.
   Report the share of windows flagged, and compare with the published 0/20 (upper limit 16.8%).
   Overlapping windows are correlated, so the uncertainty comes from resampling whole pauses.
2. Continuous alarm. Trailing 12-h maxima with every available satellite scan. Report separate alarms
   per 30 quiet days (alarms less than 12 h apart are merged) and the share of quiet time in alarm.
3. Sensitivity check: the same with both inputs at their current value, no 12-h memory
   (satellite memory 105 min).
4. Time within 72 h before an episode is reported separately, never as a false alarm.

## Checks before trusting it
- Reproduce the published 20/20 and 0/20 from the author's tables with this code.
- Reproduce the author's per-window seismic and satellite values from raw data.
- Missing seismic or satellite data is counted as missing, not as quiet.
- Look at the largest quiet-time alarms and name the likely cause where the data show one.

## Reading of the result, fixed now
- Upper 95% limit of the primary share below 5%: the no-false-alarm claim holds up on the full record.
- Lower 95% limit above 5%: the rule gives real false alarms that the 20 windows missed.
- Otherwise: inconclusive.
