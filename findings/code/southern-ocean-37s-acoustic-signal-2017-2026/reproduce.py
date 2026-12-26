"""Reproduce summary statistics for the Southern Ocean 37-second acoustic signal."""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0088
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def main() -> None:
    dist_km = haversine_km(-62.3601, 81.7053, -34.8929, 114.1539)
    print(f"Great-circle separation (Southern Kerguelen Plateau to Cape Leeuwin): {dist_km:.1f} km")

    with (HERE / "site_detections_by_year.csv").open(newline="", encoding="utf-8") as f:
        yr_rows = list(csv.DictReader(f))
    k_total = sum(int(r["kerguelen_detected_dates"]) for r in yr_rows if r["kerguelen_detected_dates"])
    c_total = sum(int(r["cape_leeuwin_detected_dates"]) for r in yr_rows if r["cape_leeuwin_detected_dates"])
    c_22_26 = sum(
        int(r["cape_leeuwin_detected_dates"])
        for r in yr_rows
        if r["cape_leeuwin_detected_dates"] and int(r["year"]) >= 2022
    )
    print(f"Detected dates with uninterrupted runs: Kerguelen={k_total}, Cape Leeuwin={c_total} ({c_22_26} in 2022-2026)")

    with (HERE / "kerguelen_daily_evidence.csv").open(newline="", encoding="utf-8") as f:
        k_rows = list(csv.DictReader(f))
    for yr in ("2017", "2021"):
        sub = [r for r in k_rows if r["year"] == yr]
        sweeps = sum(int(r["sweeps"]) for r in sub)
        vals = [float(r["extra_power_db_minus_9s"]) for r in sub]
        pos = sum(1 for v in vals if v > 0)
        mean_db = sum(vals) / len(vals)
        print(f"Kerguelen {yr}: {sweeps} sweeps across {len(sub)} dates | {pos}/{len(sub)} positive | mean {mean_db:+.2f} dB")


if __name__ == "__main__":
    main()
