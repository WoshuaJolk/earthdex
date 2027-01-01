#!/usr/bin/env python3
"""Turn a CSV into a comparison chart: named rows on one scale, such as "found" next to "expected by chance".

    python3 scripts/compare.py findings/<id>.md results.csv --rows test --value "found=This study" --value "chance=Chance" --label "Matches out of 54"

It writes `viewer: comparison` and `viewer_data.comparison` into the entry, copies the CSV next to it, and records
which columns were used, so the checker can rebuild the chart and compare. Run it again to replace the chart.
Write each column as `column` or `column=Label for readers`.

    --rows name            the column with the name of each row (up to 20 rows, 60 characters each)
    --value a --value b    what you found first, then up to 2 things to compare it with
    --range low high       the columns with the two ends of a range, for the first --value
    --line 50=Chance       one line across every row, such as the level expected by chance
    --mark 1 2             the rows your claim rests on, counted from 1. The others turn gray
    --unit %               printed after each value. Use `year` for dates (BCE is negative)
    --log                  log scale
    --caption "..."        anything a reader could get wrong, up to 300 characters
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from chart import list_file, number, read_csv, split

MAX_ROWS = 20
MAX_NAME = 60


def tidy(value: float | None) -> float | int | None:
    return int(value) if value is not None and value == int(value) and abs(value) < 1e15 else value


def build(rows: list[dict[str, str]], a: argparse.Namespace) -> dict:
    name_col, _ = split(a.rows)
    values = [split(v) for v in a.value]
    ends = list(a.range or [])
    missing = [c for c in [name_col, *(c for c, _ in values), *ends] if c not in rows[0]]
    if missing:
        raise SystemExit(f"No column named {', '.join(missing)}. The file has: {', '.join(rows[0])}")
    if len(values) > 3:
        raise SystemExit("Use up to 3 --value columns: what you found, and up to 2 things to compare it with.")
    if len(rows) > MAX_ROWS:
        raise SystemExit(f"{len(rows)} rows are too many to read. Use {MAX_ROWS} or fewer, and attach the rest.")
    names = [(r[name_col] or "").strip() for r in rows]
    if not all(names) or any(len(n) > MAX_NAME for n in names):
        raise SystemExit(f"Every row needs a name of up to {MAX_NAME} characters in {name_col}.")

    def column(col: str) -> list[float | int | None]:
        return [tidy(number(r[col])) for r in rows]

    series: list[dict] = []
    for i, (col, label) in enumerate(values):
        got = column(col)
        if all(v is None for v in got):
            raise SystemExit(f"{col} has no numbers. Leave units, signs and words out of the cells.")
        series.append({"label": label, "values": got})
        if i == 0 and ends:
            low, high = column(ends[0]), column(ends[1])
            if any((x is None) != (y is None) or (x is not None and x > y) for x, y in zip(low, high)):
                raise SystemExit("Each range needs both ends, with the lower one first.")
            series[0] |= {"low": low, "high": high}
    if a.log and any(v is not None and v <= 0 for s in series for k in ("values", "low", "high") for v in s.get(k, [])):
        raise SystemExit("A log scale needs every number to be above 0.")
    return {"rows": names, "series": series}


def recipe(a: argparse.Namespace, file: str) -> dict:
    """The file and columns behind a chart, enough to build it again."""
    out = {"file": file, "rows": split(a.rows)[0], "value": [split(v)[0] for v in a.value], "range": list(a.range or []), "log": a.log}
    return {k: v for k, v in out.items() if v}


def numbers(data: dict) -> dict:
    """The part of a chart that must match its file."""
    return {"rows": data.get("rows"), "series": [{k: s.get(k) for k in ("values", "low", "high")} for s in data.get("series") or []]}


def rebuild(made_from: dict, path: Path) -> dict:
    """The rows and numbers again from the attached file. Used by check_finding.py."""
    a = argparse.Namespace(rows=made_from["rows"], value=made_from["value"], range=made_from.get("range"), log=made_from.get("log"))
    return numbers(build(read_csv(path), a))


def as_yaml(data: dict) -> str:
    def dump(value: object) -> str:
        return json.dumps(value, ensure_ascii=False)

    out = ["  comparison:"]
    for key, value in data.items():
        if key == "rows":
            out += ["    rows:", *(f"      - {dump(r)}" for r in value)]
        elif key == "series":
            out.append("    series:")
            for s in value:
                lines = [f"{k}: {dump(v)}" for k, v in s.items()]
                out += [f"      - {lines[0]}", *(f"        {line}" for line in lines[1:])]
        else:
            out.append(f"    {key}: {dump(value)}")
    return "\n".join(out) + "\n"


def write_into(text: str, block: str, file: str) -> tuple[str, bool]:
    """Put the chart into the front matter and leave every other line as it was."""
    m = re.match(r"---\n(.*?\n)---\n", text, re.S)
    if not m:
        raise SystemExit("The entry needs front matter between two --- lines.")
    head = m[1]
    if re.search(r"^viewer:.*$", head, re.M):
        head = re.sub(r"^viewer:.*$", "viewer: comparison", head, count=1, flags=re.M)
    else:
        head += "viewer: comparison\n"
    vd = re.search(r"^viewer_data:[^\n]*\n(?:(?:[ \t]+[^\n]*)?\n)*", head, re.M)
    if vd:
        first, rest = vd[0].split("\n", 1)
        if first.split("#")[0].strip() not in ("viewer_data:", "viewer_data: {}", "viewer_data: null"):
            raise SystemExit("Write viewer_data over several lines first, then run this again.")
        rest = re.sub(r"^  comparison:[^\n]*\n(?:(?:   +[^\n]*)?\n)*", "", rest, count=1, flags=re.M)
        head = head[:vd.start()] + "viewer_data:\n" + block + rest + head[vd.end():]
    else:
        head += "viewer_data:\n" + block
    head, listed = list_file(head, file)
    return "---\n" + head + "---\n" + text[m.end():], listed


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("entry", type=Path)
    p.add_argument("csv", type=Path)
    p.add_argument("--rows", required=True)
    p.add_argument("--value", action="append", required=True)
    p.add_argument("--label", required=True, help="what the numbers are, such as 'Matches out of 54'")
    p.add_argument("--range", nargs=2)
    p.add_argument("--line")
    p.add_argument("--mark", type=int, nargs="+")
    p.add_argument("--unit")
    p.add_argument("--log", action="store_true")
    p.add_argument("--caption")
    a = p.parse_args(argv)
    text = a.entry.read_text(encoding="utf-8")
    if re.search(r"^location:\s*[\"']?withheld", text, re.M):
        raise SystemExit("This find is withheld, and a comparison chart attaches its numbers. Use scripts/protect.py chart instead.")
    made = build(read_csv(a.csv), a)
    if a.mark and not all(1 <= n <= len(made["rows"]) for n in a.mark):
        raise SystemExit("--mark lists row numbers, counted from 1.")
    at, _, line_label = (a.line or "").partition("=")
    if a.line and number(at) is None:
        raise SystemExit("--line needs a number, such as --line 50=Chance")
    file = f"findings/code/{a.entry.stem}/{a.csv.name}"
    home = a.entry.resolve().parent / "code" / a.entry.stem / a.csv.name
    if home != a.csv.resolve():
        if home.exists() and home.read_bytes() != a.csv.read_bytes():
            raise SystemExit(f"{file} already exists and is different. Rename your CSV, or replace that file first.")
        home.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(a.csv, home)
    extras = {
        "unit": a.unit,
        "line": {"at": tidy(number(at)), "label": line_label.strip()} if a.line else None,
        "mark": a.mark,
        "log": a.log or None,
        "caption": a.caption,
    }
    data = {"made_from": recipe(a, file), "x_label": a.label, **{k: v for k, v in extras.items() if v}, **made}
    text, listed = write_into(text, as_yaml(data), file)
    a.entry.write_text(text, encoding="utf-8")
    for i, name in enumerate(made["rows"]):
        print(f"{name}: " + ", ".join(f"{s['label']} {s['values'][i]}" for s in made["series"]))
    if not listed:
        print(f"Note: Add {file} to `reproduce.files` yourself.")
    print(f"Chart written to {a.entry}. Check that the numbers above look right, then run scripts/check_finding.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
