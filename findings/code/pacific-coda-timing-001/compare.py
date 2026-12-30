"""Compare two specific releases. Run with Python 3.10+ and the two local files."""
import csv
import hashlib
import sys
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def verify(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Unexpected source version for {path.name}")


def put(table, key, value):
    if not key[1] or key in table:
        raise ValueError("Empty coda number or duplicate key")
    table[key] = value


def pacific_rows(path, stats):
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            stats["Pacific rows"] += 1
            day = row["date"]
            if len(day) != 10:
                stats["incomplete dates"] += 1
                continue
            if day[:4] != row["year"]:
                stats["year conflicts"] += 1
                continue
            n = int(Decimal(row["nclicks"]))
            gaps = [row.get(f"ICI{i}", "") for i in range(1, n)]
            put(rows, (date.fromisoformat(day), row["coda_number"]), (n, gaps))
    return rows


def s7_rows(path, stats):
    rows = {}
    with ZipFile(path) as z:
        strings = ["".join(e.itertext()) for e in ET.fromstring(z.read("xl/sharedStrings.xml"))]

        def value(cell):
            v = cell.findtext("{*}v", "")
            return strings[int(v)] if cell.get("t") == "s" else v

        with z.open("xl/worksheets/sheet1.xml") as sheet:
            for _, row in ET.iterparse(sheet):
                if not row.tag.endswith("}row") or row.get("r") == "1":
                    continue
                cells = {c.get("r").rstrip("0123456789"): c for c in row if c.get("r")}
                stamp = value(cells["B"])
                if cells["B"].get("t") == "s":
                    month, day, year = map(int, stamp.split()[0].split("/"))
                    observed = date(year, month, day)
                else:
                    observed = date(1899, 12, 30) + timedelta(days=int(Decimal(stamp)))
                n = int(Decimal(value(cells["E"])))
                gaps = [value(cells[k]) if k in cells else "" for k in "GHIJKLMNOPQ"]
                put(rows, (observed, value(cells["A"])), (n, gaps[:n-1]))
                stats["S7 rows"] += 1
                row.clear()
    return rows


def compare(p, s, stats):
    links = p.keys() & s.keys()
    stats["linked"] = len(links)
    stats["linked dates"] = len({k[0] for k in links})
    factors = Counter()
    for key in links:
        n, x = p[key]
        m, y = s[key]
        if n != m:
            stats["unequal click counts (overlaps exclusions)"] += 1
        if max(n, m) > 12:
            stats["exceed S7 width"] += 1
            continue
        try:
            a, b = list(map(Decimal, x)), list(map(Decimal, y))
        except InvalidOperation:
            stats["missing or nonnumeric"] += 1
            continue
        if any(not v.is_finite() or v <= 0 for v in a + b):
            stats["nonpositive or nonfinite"] += 1
            continue
        if n != m or n < 3 or len(a) != n-1 or len(b) != n-1:
            stats["other count exclusions"] += 1
            continue
        errors = {f: max(abs(v - f*u) for u, v in zip(a, b)) for f in (1, 2)}
        for tol in (Decimal("0.000002"), Decimal("0.000000001")):
            matches = [f for f in errors if errors[f] <= tol]
            if len(matches) != 1:
                raise ValueError("An interval vector has zero or multiple matching scales")
        factor = matches[0]
        factors[factor] += 1
        stats[f"gaps at factor {factor}"] += n-1
        stats["total gaps"] += n-1
    total = sum(factors.values())
    stats["usable"] = total
    stats["excluded"] = len(links) - total
    stats["doubled percent"] = round(100 * factors[2] / total, 2)
    return factors


def main(pacific, s7):
    verify(pacific, "3179a124b2fb68403b38d3d6c08efa4d6a995a965d28333409aff4a15d8cf7b5")
    verify(s7, "c60e9712dd09a44ac912d4591f672cabc3ffea0241392fcb053ae20cfc16114e")
    stats = Counter()
    factors = compare(pacific_rows(pacific, stats), s7_rows(s7, stats), stats)
    for label, value in sorted(stats.items()):
        print(label, value, file=sys.stderr)
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["factor", "records"])
    for factor in (1, 2):
        out.writerow([factor, factors[factor]])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 compare.py pacific_coda_data.csv 41598_2019_48909_MOESM3_ESM.xlsx")
    main(*map(Path, sys.argv[1:]))
