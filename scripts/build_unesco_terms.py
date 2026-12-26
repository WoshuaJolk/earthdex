#!/usr/bin/env python3
"""
Rebuild scripts/unesco_terms.json, the English part of the UNESCO Thesaurus.

  curl -o thesaurus.ttl https://vocabularies.unesco.org/exports/thesaurus/latest/unesco-thesaurus.ttl
  python3 scripts/build_unesco_terms.py thesaurus.ttl

Then copy the new file to lib/unescoTerms.json in earthdex-web. The thesaurus is (c) UNESCO, CC BY-SA 3.0 IGO.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

OUT = pathlib.Path(__file__).resolve().with_name("unesco_terms.json")
LITERAL = r'"((?:[^"\\]|\\.)*)"@en\b'


def field(block: str, name: str) -> str:
    """The raw values of one property. Values never contain `;` followed by a line break."""
    m = re.search(rf"\bskos:{name}\s+(.*?)(?:;\n|\Z)", block, re.S)
    return m.group(1) if m else ""


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    terms: dict[str, list] = {}
    for block in re.split(r"\s\.\n\n+", text):
        head = re.match(r"\s*:concept(\d+)\s+rdf:type\s+skos:Concept\b", block)
        if not head:
            continue
        name = re.search(LITERAL, field(block, "prefLabel"))
        if not name:
            continue
        broader = sorted(int(n) for n in re.findall(r":concept(\d+)", field(block, "broader")))
        alt = re.findall(LITERAL, field(block, "altLabel"))
        terms[head.group(1)] = [name.group(1), broader, *([alt] if alt else [])]
    known = {int(k) for k in terms}
    lost = [k for k, row in terms.items() if not known.issuperset(row[1])]
    if len(terms) < 4000 or lost:
        print(f"Refusing to write: {len(terms)} terms, {len(lost)} with an unknown broader term", file=sys.stderr)
        return 1
    dated = re.search(r'dct:modified\s+"(\d{4}-\d{2}-\d{2})"\^\^xsd:date;', text)
    lines = ",\n".join(f"{json.dumps(k)}:{json.dumps(terms[k], ensure_ascii=False, separators=(',', ':'))}"
                       for k in sorted(terms, key=int))
    meta = {
        "title": "UNESCO Thesaurus, English terms",
        "source": "https://vocabularies.unesco.org/thesaurus",
        "license": "CC BY-SA 3.0 IGO, https://creativecommons.org/licenses/by-sa/3.0/igo/",
        "changes": "English labels and broader terms only, converted to JSON",
        "modified": dated.group(1) if dated else None,
    }
    OUT.write_text(json.dumps(meta, indent=1)[:-2] + ',\n "terms": {\n' + lines + "\n}}\n", encoding="utf-8")
    json.loads(OUT.read_text(encoding="utf-8"))
    print(f"{len(terms)} terms")
    return 0


if __name__ == "__main__":
    sys.exit(main())
