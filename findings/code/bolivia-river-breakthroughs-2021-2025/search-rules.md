# Hit rules, written 2026-12-24T18:53:37Z, before any imagery was opened

Search area: Mamore basin lowlands, Bolivia, lon -66.0..-64.3, lat -17.3..-14.5 (Mamore, Ichilo, Chapare, Grande, Secure and joined tributaries where wide enough).
Why: densest cluster in the published cutoff census (Zenodo 10.5281/zenodo.18340214), which ends in 2021.
Search window: dry season (1 Jul - 15 Oct) 2021 -> dry season 2026. Control window: 2017 -> 2021, same area, same code.

Automatic hit (all needed):
1. Sentinel-2 water mask, 20 m, cloud-masked same-season composite. MNDWI (B03,B11) > 0 = water.
2. River centreline = least-cost path through water between fixed upstream and downstream points, separately for each year.
3. The later path skips at least 1000 m AND at least 5 channel widths of the earlier path, and the replacement path is at most 1/2 the skipped length.
4. Mean channel width of the skipped reach in the early year >= 60 m (3 pixels).
5. The replacement path lies mostly (>50%) on ground that was not water in the early year.

Kept as a candidate only if also:
6. Persistence: replacement channel is water in at least two separate later dry seasons, or in 2026 on two or more dates.
7. Date bracket: last dry season with the old path only, first with the new path open, then narrowed with individual scenes.
8. Independent sensor: Sentinel-1 backscatter shows the same before/after change. Landsat shows no open channel there before the window.
9. Not a water-level effect: old path was the only through-channel in every dry season 2017-2021, compared at similar stage.
10. Not in the census (nearest census bend within 1 km with year >= 2017 = known).

Controls:
- Known: run 2017->2021 without census positions in the code, then compare with census events dated 2018-2021 on the traced rivers. Report recall both ways.
- Empty ground: same code on 2021->2022-type short gap is not empty; use instead a stable reach: the Mamore/Guapore/Itenez clear-water shield reach or other low-migration river with few census cutoffs. Report hits per 100 km.

# Amendment 1, 2026-12-24T19:17:21Z, after the 2017->2021 control, before any 2021->2026 output existed
Control missed two real cutoffs (census rows 1054, 323) because a trickle 1-2 pixels wide already crossed the neck in 2017 and the tracer followed it.
Change: channels narrower than a per-river minimum half-width (Mamore 3 px, Grande and Ichilo 2 px, others none) cost 150 per pixel instead of ~1-5. No threshold on hits was changed.

# Notes added 2026-12-24T21:00:16Z, after seeing results
- Rule 5 (>50% new ground) was in the original rules but the detector only printed it; it is applied when scoring. It removes the only hit on the stable reach, one search hit (on the Secure) and one true control hit (census 467).
- The eight remaining search hits were judged by eye. Kept: the four in this entry. Dropped: one on the Ichilo where the old bend still carries the main flow, two on the traced "isiboro" line that are ordinary bank movement, and one on the Chipiriri where a straight trench was visible before the opening. The trench check was added after seeing the candidates.
- The `river` column in the hit tables is the name of the traced line, not always the river. The two hits near -16.87 and -17.07 on the "grande" line are on the Ichilo, and the hit near -16.60 on the "isiboro" line is on the Chipiriri (names checked on OpenStreetMap).

# Added 2026-12-25 (UTC), after human review of the pictures
- Test of whether the old bends are sealed: on five clear Sentinel-2 dates in 2026, metres of dry land along the easiest path from the far side of each old bend to the river, separately for each arm.
- MNDWI uses the 20 m short-wave infrared band, so channels narrower than about 20 to 30 m can be missed. The one still feeding the old bend at mamore-south is an example.
