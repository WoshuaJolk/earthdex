# Hit rules, fixed before viewing any result
Area: lon -81.90..-81.45, lat 36.15..36.55 (Johnson TN, western Ashe NC, northern Watauga NC). Sentinel-2 tile 17SMA.
(Amended before any result was seen: first draft named the wrong tile and a larger area; cut for download speed.)
Pre 2024-09-22. Post A 2024-10-12, Post B 2024-10-22. One year later: 2025-10-09 (2025-09-19 was blank here).
A pixel changes if: pre NDVI >= 0.70; NDVI drop minus local median drop >= 0.20 in BOTH post dates; red reflectance rise >= 0.02 in both.
A hit is an 8-connected patch with: area >= 600 m2; median slope >= 15 deg; relief >= 20 m; upper-end (top 20% elevation) slope >= 20 deg;
 elongation (major/minor axis) >= 2; long axis within 40 deg of the downslope direction.
Persistence: median NDVI on 2025-10-09 still >= 0.08 below pre. Reported separately, not used to hide failures.
Novel = no point or polygon from ANY inventory within 150 m (USGS, NCGS Helene, NCGS statewide, NCDOT, NCGS observations).
Controls:
 1 Known: run unchanged over Watauga County; recall against NCGS Helene polygons >= 600 m2, precision against all inventories.
 2 Empty: identical rules on a storm-free year (2023-09-28 -> 2023-10-13 and 2023-10-23; first-choice dates were blank over this area, so replaced), same ground.
   Pass only if storm-free hits <= 10% of the 2024 count.
 3 Second source for every survivor: different sensor or lidar/aerial imagery. 4 Look at each one by eye.

# Version 2 (frozen before viewing any v2 result)
v1 failed: the unmatched hits viewed on 2022-2025 aerial photos were hurricane tree-fall, not landslides.
Tuned ONLY on Watauga County (NCGS polygons vs v1 tree-fall). Ashe and Johnson are untouched test ground.
Core pixel: pre NDVI >= 0.60; red rise >= 0.08 and NDVI drop >= 0.30 in BOTH post dates. Body: connected pixels with red rise >= 0.05 and NDVI drop >= 0.25.
Hit: >= 3 core pixels; body >= 500 m2; body median slope >= 12 deg; top-20% slope >= 18 deg; relief >= 15 m;
 top of body >= 25 m above the lowest ground within 150 m (removes flood scour on valley floors).
Same novelty distance (150 m), same storm-free test (<= 10%), same aerial check by eye.

# Lidar check (fixed before viewing any lidar change values)
Source: NC OneMap nc_elevation_change_20172025 (state lidar 2016/17 vs 2025), independent of all imagery.
Pass = within 45 m of the site, one connected patch >= 50 m2 that LOST >= 0.5 m of ground, AND within 120 m a connected
 patch >= 50 m2 that GAINED >= 0.3 m whose centre is lower than the loss patch. Loss only = partial. Neither = fail.
Same rule for candidates, state-mapped slides, other hits (mostly tree-fall) and random hillsides. Known slides give the
 detection rate; other hits and random give the false-alarm rate. The lidar interval is 2017-2025, so storm timing comes from Sentinel-2.
