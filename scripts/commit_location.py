#!/usr/bin/env python3
"""
Make or check a `location_commitment`, which lets a finder prove later that they knew an exact
location without publishing it. Runs offline and writes nothing to disk.

    python3 scripts/commit_location.py            # make one
    python3 scripts/commit_location.py --verify   # check one

The secret matters. Without it, anyone could hash every point on Earth and find the match.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import secrets
import sys


def commitment(lat: float, lon: float, secret: str) -> str:
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValueError("latitude must be -90 to 90 and longitude -180 to 180")
    return hashlib.sha256(f"{lat:.6f},{lon:.6f},{secret.strip()}".encode()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description="Make or check a location commitment.")
    ap.add_argument("--verify", action="store_true", help="Check a location and secret against a commitment")
    args = ap.parse_args()
    # Prompts keep the location out of shell history.
    try:
        lat = float(input("Latitude (decimal degrees): "))
        lon = float(input("Longitude (decimal degrees): "))
        if args.verify:
            made = commitment(lat, lon, input("Secret: "))
            ok = hmac.compare_digest(made, input("Commitment: ").strip().lower())
            print("MATCH" if ok else "NO MATCH")
            return 0 if ok else 1
        secret = secrets.token_hex(32)
        made = commitment(lat, lon, secret)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(f"\nPublish this:\n  location_commitment: {made}")
    print(f"\nKeep this private, with the location as entered (6 decimals):\n  {secret}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
