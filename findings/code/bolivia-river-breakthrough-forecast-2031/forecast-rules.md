# Forecast rules, written 2026-12-25T02:23:22Z, before any neck width was computed

Question: which bends of the traced Mamore-basin rivers (Mamore, Ichilo, Grande, Chapare/Chipiriri, Secure, Isiboro) are likely to be cut through next?
Already known when writing: the four 2021-2026 breakthroughs we published, one dug one, and one uncut thin neck on the Secure (-65.1365, -15.6482).

Neck: two points on the same year's river centreline whose along-river distance is >= 1000 m and >= 5 channel widths, at a local minimum of the bank-to-bank land gap.
Gap = straight distance between the points minus the two half-widths (20 m water map, so about +/- 20 m).
Nested necks: keep the narrowest within 500 m of each other.
Cut: in the later year's centreline, the distance along the river between the two sides is less than half of what it was. Each cut is then compared with the hits already judged by eye.

1. Fit on 2017 -> 2021: for gap bins 0-40, 40-80, 80-120, 120-200, 200-400 m, count necks and how many were cut.
2. Choose the widest limit at which at least 1 in 4 necks was cut (if none reaches that, the best bin is reported as it is).
3. Score the same limit, unchanged, on 2021 -> 2026. This is the honest test. Report hits, false alarms and misses.
4. Apply to 2026. Candidates are then measured on 10 m images each dry season 2017-2026 for width and yearly loss.
5. Drop: necks already open, gaps that have not narrowed since 2017, and any with a straight ditch visible.
6. A forecast states a place, a period and a chance taken from step 3, never "will".

# Amendment 1, 2026-12-25T02:23:43Z, after seeing the first automatic table, before viewing any picture
- Channels narrower than 60 m (3 pixels) are left out, the same limit the original search used. At 40 m wide the tracer jumps through trickles and the automatic "cut" label is not reliable.
- The automatic label is also wrong when the later river is far from the neck. So for gaps up to 200 m, every 2017 and 2021 neck is judged cut or not cut from before/after pictures.

# Amendment 2, 2026-12-25T02:24:17Z, before measuring any yearly widths
- Width alone fails: one of our published breakthroughs (Mamore north) had about 290 m left on the 2021 map. New main rule: years left = strip width / yearly loss.
- For every neck on the 2021 map with a gap up to 400 m and a river at least 60 m wide, measure the strip on 10 m dry-season images of 2017-2021 only. Yearly loss = straight-line fit. Flag it if years left <= 5.
- Then look at 2022-2026 and count how many flagged and unflagged necks opened. The four published breakthroughs are known already, so this test is blind only for the false alarms and for any other opening.
- The same rule, with 2021-2026 widths, gives the 2026 forecast list.

# Amendment 3, 2026-12-25T02:30:42Z, no yearly widths had been seen
- Yearly 10 m downloads for all necks were too large. The look-back test uses the 20 m dry-season maps of 2017, 2021 and 2026 instead: yearly loss = (width 2017 - width 2021) / 4. The rule itself (years left <= 5) is unchanged.
- Widths come from the water index interpolated to 5 m, so roughly +/- 10 to 20 m. Yearly 10 m images are used only for the 2026 shortlist.

# Amendment 4, 2026-12-25T02:31:11Z, after seeing the first look-back table
- Bug: on small bends the two arms met at the tip of the bend inside the window, giving 0 m in every year. Each arm is now limited to the river within 700 m, or 30% of the loop, of the neck. The <=5 years rule is unchanged.
- Duplicate necks on the same bend (within 1.5 km, overlapping loops) are merged, keeping the narrowest.
- A neck already at 0 m in the start year is "already open or too thin to measure" and is not scored.
- Outcome (opened or not by 2026) is judged by eye for every flagged neck and every automatic "cut".

# Result of the look-back test, 2026-12-25T02:33:46Z (judged by eye on maps and colour images)
- 46 necks in 2021. Flagged (<=5 years left): 7, of which 3 opened by 2026 (Monterrey, Mamore south, Mamore north). Not flagged: 39, of which 3 opened (Puerto Villarroel, and two loops of about 1 km at -16.2903,-65.5245 and -16.3193,-65.2191).
- The first three were already known to us, so this shows the rule is useful, not that it was blind.

# 10 m yearly widths for the shortlist, rule written before measuring
- One clear dry-season Sentinel-2 image per year, 2017-2026, plus the newest clear image. Water/land limit = halfway between the local water and forest values of (green-nir)/(green+nir). Rate = straight-line fit over 2021-2026.
- The Secure neck is measured too because @coleski asked for it, although the 20 m rule does not flag it (56 m in 2021, 48 m in 2026).

# Correction, 2026-12-25T02:50:10Z
- Crops that crossed an image-tile edge were shifted. All 84 optical width measurements were checked: none crossed an edge. Three look-back pictures were remade.
- Some 2026 radar passes are in UTM zone 19 and had been read with zone 20 coordinates. All passes are now reprojected to zone 20 and radar widths were remeasured.
- Radar passes used for the newest check: 14 to 20 December 2026. All eight strips whole.

# Recheck of the look-back test, 2026-12-25T05:33:24Z
- All 39 unflagged strips were viewed again as 2021 and 2026 colour pictures. One more had opened: Chapare, -16.8986, -65.2021, whole on 13 September 2025 and open on 28 September 2026. Not flagged: 4 of 39 opened, not 3. We do not know whether it was natural.
- Flagged: still 3 of 7. At two of the four that held, the river cut off a neighbouring loop instead: a small one beside the upper Secure strip (too short for our 1 km rule), and the loop above the Mamore strip at -15.6383, which the Mamore south break skipped.
