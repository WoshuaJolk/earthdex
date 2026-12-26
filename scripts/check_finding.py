#!/usr/bin/env python3
"""
earthdex finding checker: file hygiene, location safety, viewer fields, duplicates and known-feature lookups.

Hard-fail checks (exit 1):
  1. Hygiene: rejects bulk binaries (>500 KB, GeoTIFF, LAS, NetCDF, etc.), leaked credentials and local paths.
  2. Parse and structure: valid YAML frontmatter with `id`, `claim`, `kind`, `topic`, `unesco`,
     `categories` and `location`.
  3. Location safety: `location: public` needs coordinates. `location: withheld` must have none anywhere,
     and is required for kinds of find that get looted, poached or damaged. `location: none` is only for
     language and history finds that are not about a place, and is scanned in the same way.

Advisory checks (CLEAR / MATCH_FOUND / UNAVAILABLE / SKIPPED, and a remote outage never fails CI):
  4. Duplicates: shared identifiers, or public coordinates within 1 km of an existing entry.
  5. Known features near public coordinates: Wikidata, Wikipedia, OpenStreetMap, Smithsonian volcanoes, OpenAlex.
     Nothing about a withheld finding is sent to any outside service.
"""
from __future__ import annotations

import argparse
import concurrent.futures
from dataclasses import dataclass
import datetime as dt
from functools import cache
import hashlib
import json
import math
import os
import pathlib
import re
import ssl
import sys
import urllib.parse
import urllib.request
from typing import Any

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (`pip install pyyaml`).", file=sys.stderr)
    sys.exit(2)

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

import location_guard as guard

REPO_ROOT = pathlib.Path(os.environ.get("EARTHDEX_REPO_ROOT") or pathlib.Path(__file__).resolve().parent.parent).resolve()
FINDINGS_DIR = REPO_ROOT / "findings"


def load_list(name: str) -> dict[str, Any]:
    return json.loads(pathlib.Path(__file__).resolve().with_name(name).read_text(encoding="utf-8"))


CATEGORIES: dict[str, str] = load_list("categories.json")
TOPICS: dict[str, dict[str, str]] = load_list("topics.json")
UNESCO_TERMS: dict[str, list[Any]] = load_list("unesco_terms.json")["terms"]
UNESCO_NAMES: set[str] = {row[0] for row in UNESCO_TERMS.values()}
UNESCO_HINTS: dict[str, str] = {
    **{alt.casefold(): row[0] for row in UNESCO_TERMS.values() for alt in (row[2] if len(row) > 2 else [])},
    **{name.casefold(): name for name in UNESCO_NAMES},
}

FORBIDDEN_EXTS = {
    ".tif", ".tiff", ".jp2", ".img", ".ecw", ".sid", ".vrt", ".las", ".laz", ".e57", ".ply",
    ".nc", ".grib", ".grb2", ".segy", ".sgy", ".shp", ".shx", ".dbf", ".gpkg", ".kmz",
    ".npz", ".npy", ".h5", ".hdf5",
    ".tar", ".gz", ".zip", ".parquet", ".pkl", ".bin",
    ".so", ".dylib", ".dll", ".exe", ".o", ".a", ".pyc",
}
ALLOWED_IMAGE_EXTS = {".webp", ".jpg", ".jpeg", ".png", ".svg"}
MAX_FILE_BYTES = 500 * 1024  # 500 KB for text/markdown/small tables
MAX_IMAGE_BYTES = 150 * 1024  # 150 KB per compressed cutout/figure (512x512 WebP q=82 is ~30-70 KB)

SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key"),
    (re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]{24,}={0,2}"), "Bearer token"),
]

LOCAL_PATH_PATTERNS = [
    re.compile(r"(?<!\w)/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"(?<!\w)/home/[A-Za-z0-9._-]+/"),
    re.compile(r"(?<!\w)[A-Z]:\\Users\\[A-Za-z0-9._-]+\\"),
]

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VALID_FOLLOWUP_KINDS = {
    "follow-up",
    "correction",
    # Legacy kinds accepted for backwards compatibility (rendered as follow-up / correction)
    "recovery",
    "precovery",
    "refinement",
    "audit",
    "refutation",
    "note",
}
FOLLOWUP_MD_RE = re.compile(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$")
UA = {"User-Agent": "finding-checker/1.0"}
FINDING_FILE_RE = re.compile(r"^findings/(?:(?:assets|code|followups)/)?([^/_][^/]*?)(?:\.md$|/)")
COMMITMENT_RE = re.compile(r"^[0-9a-f]{64}$")
VALID_LOCATIONS = {"public", "withheld", "none"}
PLACELESS_TOPICS = {"linguistics", "history"}
LOCATION_ROWS = {
    "public": ("PUBLIC", "exact location is published"),
    "withheld": ("WITHHELD", "only a broad region is published"),
    "none": ("NOT APPLICABLE", "the find is not about a place"),
}
VOUCHED_STATUSES = {"expert-reviewed", "ground-confirmed", "source-confirmed"}
VALID_STATUSES = {"candidate", "multi-source", *VOUCHED_STATUSES, "withdrawn"}
NEARBY_M = 1000.0

# Real data only. Viewers never draw filler.
VIEWER_REQUIRED_FIELDS: dict[str, list[str]] = {
    "satellite-cutout": [],
    "before-after": [],
    "earth-map": ["earth_map"],
    "data-plot": ["plot"],
    "graph": ["plot"],
    "figure": [],
}


def finite_number(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return False
    try:
        return math.isfinite(float(value))
    except (ValueError, OverflowError):
        return False


def check_plot_series(series: list[Any], rel: str, prefix: str) -> list[str]:
    """Require a label and finite numeric rows for each plot series."""
    errs: list[str] = []
    for idx, s in enumerate(series):
        if not isinstance(s, dict):
            errs.append(f"`{rel}`: `{prefix}.series[{idx}]` must be a mapping with `label` and `points`")
            continue
        points = s.get("points")
        if not isinstance(points, list) or not points or any(
            not isinstance(row, list) or len(row) not in (2, 3) or not all(map(finite_number, row))
            for row in points
        ):
            errs.append(f"`{rel}`: `{prefix}.series[{idx}].points` requires finite [x, y] or [x, y, yerr] rows")
        lbl = s.get("label")
        if not isinstance(lbl, str) or not lbl.strip():
            hint = " (found `name` instead — rename `name` to `label`)" if "name" in s else ""
            errs.append(
                f"`{rel}`: `{prefix}.series[{idx}]` requires a non-empty string `label`{hint} "
                f"(missing `label` crashes compact/mobile plot rendering)"
            )
    return errs


def parse_frontmatter(path: pathlib.Path) -> tuple[dict[str, Any] | None, str, str | None]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    if not txt.startswith("---"):
        return None, txt, "missing YAML frontmatter opening `---`"
    parts = txt.split("---", 2)
    if len(parts) < 3:
        return None, txt, "unclosed YAML frontmatter"
    try:
        meta = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        # The full YAML error quotes the file, which could print a location in public logs.
        mark = getattr(exc, "problem_mark", None)
        where = f" near line {mark.line + 1}" if mark else ""
        return None, txt, f"invalid YAML frontmatter{where}"
    if not isinstance(meta, dict):
        return None, txt, "YAML frontmatter must be a mapping"
    return meta, parts[2], None


def extract_identifiers(meta: dict[str, Any]) -> set[str]:
    """Open-ended identifier extractor: accepts any list, dict, or string under `identifiers`."""
    out: set[str] = set()
    _add_id_tokens(out, meta.get("identifiers"))
    return out


def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    p1, l1, p2, l2 = map(math.radians, (lat1, lon1, lat2, lon2))
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin((l2 - l1) / 2) ** 2
    return 2 * 6371008.8 * math.asin(math.sqrt(min(1.0, a)))


def extract_coords(meta: dict[str, Any]) -> tuple[float | None, float | None]:
    c = meta.get("coords")
    if not isinstance(c, dict) or not finite_number(c.get("lat_deg")) or not finite_number(c.get("lon_deg")):
        return None, None
    lat, lon = float(c["lat_deg"]), float(c["lon_deg"])
    return (lat, lon) if -90 <= lat <= 90 and -180 <= lon <= 180 else (None, None)


def _add_id_tokens(out: set[str], raw: Any, key_hint: str = "") -> None:
    if isinstance(raw, list):
        for item in raw:
            _add_id_tokens(out, item, key_hint)
        return
    if isinstance(raw, dict):
        for k, v in raw.items():
            _add_id_tokens(out, v, str(k))
        return
    s = re.sub(r"\s+", " ", str(raw if raw is not None else "")).strip().upper()
    if not s or s in {"NULL", "NONE", "TBD", "N/A", "UNKNOWN"}:
        return
    hint = re.sub(r"[^A-Z0-9]+", " ", key_hint.upper()).strip()
    if hint and hint not in {"OTHER", "ALIASES", "IDS"} and not s.startswith(hint):
        s = f"{hint} {s}"
    out.add(s)


def location_value(meta: dict[str, Any] | None) -> str:
    return str((meta or {}).get("location") or "").strip().lower()


def is_withheld(meta: dict[str, Any] | None) -> bool:
    """Anything not clearly marked public is treated as withheld, including `none`."""
    return location_value(meta) != "public"


def check_not_sensitive(meta: dict[str, Any], location: str) -> list[str]:
    """Kinds of find that get looted, poached or damaged must be withheld."""
    kind = str(meta.get("kind") or "").replace("_", " ")
    if guard.SENSITIVE_RE.search(kind):
        return [f"`kind: {meta.get('kind')}` requires `location: withheld`. Remove every coordinate before pushing"]
    described = " ".join(str(meta.get(k) or "") for k in ("name", "short_description", "claim")).replace("_", " ")
    hit = guard.SENSITIVE_RE.search(described)
    if hit and not str(meta.get("location_reason") or "").strip():
        why = "publishing this exact location is safe" if location == "public" else "there is no place to protect"
        return [
            f"the description mentions `{hit.group(0)}`. Use `location: withheld`, or add `location_reason` saying why {why}"
        ]
    return []


def check_location(meta: dict[str, Any]) -> list[str]:
    """Check the `location:` rules for one finding, apart from the file scan."""
    errs: list[str] = []
    location = location_value(meta)
    if location not in VALID_LOCATIONS:
        return ["`location` must be `public`, `withheld` or `none` (use `withheld` when unsure)"]
    coords = meta.get("coords")
    if coords is not None and not isinstance(coords, dict):
        return ["`coords` must be a mapping"]
    coords = coords or {}
    region = str(meta.get("region") or "").strip()

    if location == "withheld":
        if any(v is not None for v in coords.values()):
            errs.append("`coords` must be empty when `location: withheld`")
        if not region:
            errs.append("`region` is required when `location: withheld` (a country or a broad region, no place names)")
        if not re.search(r"\d{4}-\d{2}-\d{2}", str(meta.get("reported_to") or "")):
            errs.append(
                "`reported_to` must name the heritage authority or expert who has the exact location, "
                "with the date as YYYY-MM-DD"
            )
        if str(meta.get("viewer") or "") == "earth-map":
            errs.append("`viewer: earth-map` cannot be used when `location: withheld`")
        commitment = meta.get("location_commitment")
        if commitment is not None and not COMMITMENT_RE.match(str(commitment)):
            errs.append("`location_commitment` must be the 64-character hash from `scripts/commit_location.py`")
        return errs

    errs += check_not_sensitive(meta, location)
    vdata = meta.get("viewer_data") if isinstance(meta.get("viewer_data"), dict) else {}
    if location == "none":
        if meta.get("topic") not in PLACELESS_TOPICS:
            errs.append(f"`location: none` is only for these topics: {', '.join(sorted(PLACELESS_TOPICS))}")
        if any(v is not None for v in coords.values()):
            errs.append("`coords` must be empty when `location: none`")
        if vdata.get("earth_map") or str(meta.get("viewer") or "") == "earth-map":
            errs.append("a map cannot be used when `location: none`")
        return errs
    for key, limit in (("lat_deg", 90), ("lon_deg", 180)):
        value = coords.get(key)
        if value is not None and (not finite_number(value) or abs(float(value)) > limit):
            errs.append(f"coords.{key} must be between -{limit} and {limit}")
    if (coords.get("lat_deg") is None) != (coords.get("lon_deg") is None):
        errs.append("coords needs both `lat_deg` and `lon_deg`")
    unc = coords.get("uncertainty_m")
    if unc is not None and (not finite_number(unc) or float(unc) < 0):
        errs.append("coords.uncertainty_m must be a number of metres, 0 or more")
    if coords.get("lat_deg") is None and not vdata.get("earth_map") and not meta.get("batch_count"):
        errs.append("`location: public` needs `coords`, `viewer_data.earth_map`, or a `batch_count` with a catalog")
    return errs


def check_topic(meta: dict[str, Any]) -> list[str]:
    topic = meta.get("topic")
    if isinstance(topic, str) and topic in TOPICS:
        return []
    return [f"`topic` must be one of: {', '.join(TOPICS)}"]


def check_unesco(meta: dict[str, Any]) -> list[str]:
    terms = meta.get("unesco")
    if not isinstance(terms, list) or not 1 <= len(terms) <= 5:
        return ["`unesco` must list 1 to 5 UNESCO Thesaurus terms from `scripts/unesco_terms.json`"]
    errs: list[str] = []
    for n, term in enumerate(terms, 1):
        if isinstance(term, str) and term in UNESCO_NAMES:
            continue
        hint = UNESCO_HINTS.get(str(term).strip().casefold())
        # The term itself is not repeated, in case it names a place that must stay private.
        errs.append(f"`unesco` item {n} is not a thesaurus term. " + (f"Use `{hint}`" if hint else
                    "Search https://vocabularies.unesco.org/thesaurus for the closest one"))
    if len(set(map(str, terms))) != len(terms):
        errs.append("`unesco` lists the same term twice")
    return errs


def check_categories(meta: dict[str, Any]) -> list[str]:
    cats = meta.get("categories")
    if not isinstance(cats, list) or not 1 <= len(cats) <= 3:
        return ["`categories` must list 1 to 3 values from `scripts/categories.json`, with the main one first"]
    bad = [str(c) for c in cats if not isinstance(c, str) or c not in CATEGORIES]
    return [f"unknown category `{', '.join(bad)}` (valid: {', '.join(CATEGORIES)})"] if bad else []


def check_status(meta: dict[str, Any]) -> list[str]:
    status = str(meta.get("status") or "candidate").strip().lower()
    if status not in VALID_STATUSES:
        return [f"`status` must be one of: {', '.join(sorted(VALID_STATUSES))}"]
    if status in VOUCHED_STATUSES and not str(meta.get("vouched_by") or "").strip():
        return [f"`status: {status}` needs `vouched_by` (name, role and date)"]
    return []


def check_observed_dates(meta: dict[str, Any]) -> list[str]:
    dates = meta.get("observed_dates")
    if dates is None:
        return []
    if not isinstance(dates, list):
        return ["`observed_dates` must be a list of YYYY-MM-DD dates"]
    for d in dates:
        try:
            dt.date.fromisoformat(str(d))
        except ValueError:
            return [f"`observed_dates` has an invalid date `{d}` (use YYYY-MM-DD)"]
    return []


def finding_slug(rel_posix: str) -> str | None:
    """The finding that a file under findings/ belongs to. Follow-up files belong to the parent."""
    m = FINDING_FILE_RE.match(rel_posix)
    return m.group(1) if m else None


def files_of_finding(slug: str) -> list[pathlib.Path]:
    """Every file published with a finding, including its follow-ups."""
    out = [FINDINGS_DIR / f"{slug}.md"]
    for sub in ("assets", "code", "followups"):
        out += sorted(p for p in (FINDINGS_DIR / sub / slug).rglob("*") if p.is_file())
    return [p for p in out if p.is_file()]


def check_location_leaks(paths: list[pathlib.Path], parse) -> list[str]:
    """Scan everything belonging to each withheld finding that these paths touch."""
    to_scan: dict[pathlib.Path, None] = {}
    for p in paths:
        path = p.resolve()
        if not path.is_file() or not path.is_relative_to(FINDINGS_DIR.resolve()):
            continue
        slug = finding_slug("findings/" + path.relative_to(FINDINGS_DIR.resolve()).as_posix())
        if slug is None:
            continue
        page = FINDINGS_DIR / f"{slug}.md"
        meta = parse(page.resolve())[0] if page.is_file() else None
        if is_withheld(meta):
            to_scan.update(dict.fromkeys([path, *(f.resolve() for f in files_of_finding(slug))]))
    errs: list[str] = []
    for path in to_scan:
        errs += guard.scan_file(path, path.relative_to(REPO_ROOT.resolve()).as_posix())
    return errs


def http_get_text(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _format_hits(hits: list[tuple[float, str]], source: str, radius_m: float) -> tuple[str, str]:
    if not hits:
        return "CLEAR", f"0 {source} within {radius_m / 1000:g} km"
    hits.sort()
    more = f" (+{len(hits) - 4} more)" if len(hits) > 4 else ""
    return "MATCH_FOUND", "; ".join(f"{name} @ {d:.0f} m" for d, name in hits[:4]) + more


def _clean(s: Any) -> str:
    """Make outside text safe for one Markdown table cell."""
    return re.sub(r"[|`<>\[\]\s]+", " ", str(s)).strip()[:80]


def check_wikidata(lat: float, lon: float, radius_m: float = 2000.0) -> tuple[str, str]:
    query = (
        "SELECT ?item ?itemLabel ?loc WHERE { SERVICE wikibase:around { ?item wdt:P625 ?loc . "
        f'bd:serviceParam wikibase:center "Point({lon:.6f} {lat:.6f})"^^geo:wktLiteral ; '
        f'wikibase:radius "{radius_m / 1000:g}" . }} '
        'SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul". } } LIMIT 100'
    )
    url = "https://query.wikidata.org/sparql?" + urllib.parse.urlencode({"format": "json", "query": query})
    hits = []
    for row in json.loads(http_get_text(url, 25))["results"]["bindings"]:
        m = re.match(r"Point\((\S+) (\S+)\)", row["loc"]["value"], re.IGNORECASE)
        if m:
            label = row.get("itemLabel", {}).get("value") or row["item"]["value"].rsplit("/", 1)[-1]
            hits.append((distance_m(lat, lon, float(m.group(2)), float(m.group(1))), _clean(label)))
    return _format_hits(hits, "Wikidata items", radius_m)


def check_wikipedia(lat: float, lon: float, radius_m: float = 2000.0) -> tuple[str, str]:
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "list": "geosearch", "gscoord": f"{lat:.6f}|{lon:.6f}",
        "gsradius": int(radius_m), "gslimit": 50, "format": "json",
    })
    rows = json.loads(http_get_text(url))["query"]["geosearch"]
    return _format_hits([(float(r["dist"]), _clean(r["title"])) for r in rows], "Wikipedia articles", radius_m)


def check_openstreetmap(lat: float, lon: float, radius_m: float = 1000.0) -> tuple[str, str]:
    around = f"(around:{radius_m:.0f},{lat:.6f},{lon:.6f})"
    query = (
        f'[out:json][timeout:20];(nwr{around}["natural"]["name"];nwr{around}["geological"];'
        f'nwr{around}["landuse"~"quarry|landfill"];nwr{around}["man_made"]["name"];);out center tags 50;'
    )
    url = "https://overpass-api.de/api/interpreter?" + urllib.parse.urlencode({"data": query})
    data = json.loads(http_get_text(url, 25))
    if data.get("remark"):
        return "UNAVAILABLE", f"OpenStreetMap search did not finish: {_clean(data['remark'])}"
    hits = []
    for el in data["elements"]:
        tags, pos = el.get("tags") or {}, el.get("center") or el
        what = tags.get("natural") or tags.get("geological") or tags.get("landuse") or tags.get("man_made") or "feature"
        if "lat" in pos:
            hits.append((distance_m(lat, lon, pos["lat"], pos["lon"]), _clean(f"{tags.get('name') or 'unnamed'} ({what})")))
    return _format_hits(hits, "mapped natural features, quarries or landfills", radius_m)


def check_volcanoes(lat: float, lon: float, radius_m: float = 20000.0) -> tuple[str, str]:
    dlat = radius_m / 111320.0
    dlon = min(180.0, dlat / max(0.01, math.cos(math.radians(lat))))
    cql = (f"Latitude BETWEEN {lat - dlat:.4f} AND {lat + dlat:.4f} "
           f"AND Longitude BETWEEN {lon - dlon:.4f} AND {lon + dlon:.4f}")
    url = "https://webservices.volcano.si.edu/geoserver/GVP-VOTW/ows?" + urllib.parse.urlencode({
        "service": "WFS", "version": "2.0.0", "request": "GetFeature", "outputFormat": "application/json",
        "typeName": "GVP-VOTW:Smithsonian_VOTW_Holocene_Volcanoes", "CQL_FILTER": cql,
    })
    hits = []
    for feat in json.loads(http_get_text(url, 25))["features"]:
        pr = feat["properties"]
        d = distance_m(lat, lon, float(pr["Latitude"]), float(pr["Longitude"]))
        if d <= radius_m:
            hits.append((d, _clean(pr["Volcano_Name"])))
    return _format_hits(hits, "Holocene volcanoes", radius_m)


def check_literature_openalex(names: list[str]) -> tuple[str, str]:
    if not names:
        return "SKIPPED", "no `identifiers` to search"
    hits = []
    for term in names[:2]:
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"search": f'"{term}"', "per-page": "2", "select": "title,publication_year"}
        )
        data = json.loads(http_get_text(url))
        count = int(data["meta"]["count"])
        if count:
            titles = "; ".join(f"{_clean(w.get('title'))} ({w.get('publication_year')})" for w in data["results"])
            hits.append(f"{count} for {_clean(term)}: {titles}")
    return ("MATCH_FOUND", " / ".join(hits)) if hits else ("CLEAR", "0 indexed works for the listed identifiers")


def run_external_checks(lat: float, lon: float, meta: dict[str, Any]) -> list[tuple[str, str, str]]:
    names = sorted(extract_identifiers(meta))
    tasks = [
        ("Wikidata", lambda: check_wikidata(lat, lon)),
        ("Wikipedia", lambda: check_wikipedia(lat, lon)),
        ("OpenStreetMap", lambda: check_openstreetmap(lat, lon)),
        ("Smithsonian volcanoes", lambda: check_volcanoes(lat, lon)),
        ("Literature (OpenAlex)", lambda: check_literature_openalex(names)),
    ]
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(tasks)) as pool:
        futs = [(label, pool.submit(fn)) for label, fn in tasks]
        for label, fut in futs:
            try:
                rows.append((label, *fut.result()))
            except Exception as exc:
                rows.append((label, "UNAVAILABLE", f"lookup failed: {_clean(exc)}"))
    return rows


def check_hygiene(paths: list[pathlib.Path]) -> list[str]:
    errs: list[str] = []
    for p in paths:
        if not p.exists():
            continue
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errs.append(f"`{p}`: forbidden bulk/binary file type `{p.suffix}`")
            continue
        size = p.stat().st_size
        ext = p.suffix.lower()
        if ext in ALLOWED_IMAGE_EXTS:
            if size > MAX_IMAGE_BYTES:
                errs.append(
                    f"`{p}`: image size {size/1024:.0f} KB exceeds 150 KB cutout limit "
                    f"(compress to 512x512 WebP q=82 or JPEG q=85 for public git scale)"
                )
            continue
        if size > MAX_FILE_BYTES:
            errs.append(f"`{p}`: file size {size/1024:.0f} KB exceeds 500 KB limit (commit pointers/checksums, not raw data)")
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for rx, label in SECRET_PATTERNS:
            if rx.search(txt):
                errs.append(f"`{p}`: possible leaked {label}")
        for rx in LOCAL_PATH_PATTERNS:
            m = rx.search(txt)
            if m:
                errs.append(f"`{p}`: contains local machine path `{m.group(0)}...`")
    return errs


@dataclass
class Finding:
    path: pathlib.Path
    rel: pathlib.Path
    meta: dict[str, Any]
    identifiers: set[str]
    coords: tuple[float | None, float | None]


def load_all_findings(parse) -> list[Finding]:
    entries = []
    for p in sorted(FINDINGS_DIR.glob("*.md")):
        if p.name.startswith("_"):
            continue
        path = p.resolve()
        meta, _, err = parse(path)
        if meta and not err:
            entries.append(Finding(path, p.relative_to(REPO_ROOT), meta,
                                   extract_identifiers(meta), extract_coords(meta)))
    return entries


def check_internal_dupes(meta: dict[str, Any], others: list[Finding]) -> list[str]:
    flags: list[str] = []
    ids = extract_identifiers(meta)
    lat, lon = extract_coords(meta)
    for other in others:
        kind = f"`{other.meta.get('kind')}`" + (", `withdrawn`" if other.meta.get("withdrawn") is True else "")
        shared = sorted(ids & other.identifiers)
        if shared:
            flags.append(f"shared identifier(s) `{', '.join(shared[:3])}` with `{other.rel}` ({kind})")
        o_lat, o_lon = other.coords
        # Withheld entries never take part, so results cannot hint at where they are.
        if None in (lat, lon, o_lat, o_lon) or is_withheld(meta) or is_withheld(other.meta):
            continue
        d = distance_m(lat, lon, o_lat, o_lon)
        if d <= NEARBY_M:
            flags.append(f"{d:.0f} m from `{other.rel}` ({kind})")
    return flags


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate earthdex findings and flag duplicates.")
    ap.add_argument("files", nargs="*", help="Changed finding/data files to check (defaults to all findings/*.md)")
    ap.add_argument("--offline", action="store_true", help="Skip outside lookups")
    ap.add_argument("--summary", help="Optional path to write a Markdown summary table (e.g. $GITHUB_STEP_SUMMARY)")
    args = ap.parse_args()

    if args.files:
        paths = [pathlib.Path(f) for f in args.files]
    else:
        paths = [p for p in sorted(FINDINGS_DIR.glob("*.md")) if not p.name.startswith("_")]
        fup_dir = FINDINGS_DIR / "followups"
        if fup_dir.is_dir():
            for fp in sorted(fup_dir.glob("*/*.md")):
                if not fp.name.startswith("_") and not fp.parent.name.startswith("_"):
                    paths.append(fp)

    if not paths:
        print("No finding files to check.")
        return 0

    # Scope cached YAML to this invocation. Follow-up-only checks need no index.
    parse = cache(parse_frontmatter)
    catalog = None
    hard_errors = check_hygiene(paths)
    hard_errors += check_location_leaks(paths, parse)
    md_lines = ["## earthdex check summary", ""]

    for p in paths:
        if not p.exists():
            continue
        rel = p.relative_to(REPO_ROOT) if p.is_relative_to(REPO_ROOT) else p
        sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16]

        rel_posix = rel.as_posix() if isinstance(rel, pathlib.Path) else str(rel).replace("\\", "/")
        fup_match = FOLLOWUP_MD_RE.match(rel_posix)
        if fup_match:
            error_count = len(hard_errors)
            dir_parent, file_slug = fup_match.group(1), fup_match.group(2)
            meta, body_txt, err = parse_frontmatter(p)
            if err or meta is None:
                hard_errors.append(f"`{rel}`: {err}")
                continue
            parent_id = str(meta.get("parent") or "").strip()
            fid = str(meta.get("id") or "").strip()
            title = str(meta.get("title") or "").strip()
            fkind = str(meta.get("kind") or "").strip().lower()
            author = str(meta.get("author") or "").strip()
            fdate = str(meta.get("date") or "").strip()
            summary = str(meta.get("summary") or "").strip()

            if not parent_id or parent_id != dir_parent:
                hard_errors.append(
                    f"`{rel}`: `parent` (`{parent_id or 'missing'}`) must match directory `{dir_parent}`"
                )
            elif not (FINDINGS_DIR / f"{parent_id}.md").is_file():
                hard_errors.append(
                    f"`{rel}`: parent finding `findings/{parent_id}.md` does not exist"
                )
            if not fid or fid in {"short-descriptive-slug", "example"} or not re.match(r"^[a-z0-9][a-z0-9._-]{1,79}$", fid):
                hard_errors.append(
                    f"`{rel}`: invalid `id` (`{fid or 'missing'}`; use lowercase letters, digits, `-`, `_`, `.`)"
                )
            elif fid != file_slug:
                hard_errors.append(
                    f"`{rel}`: `id: {fid}` must match filename `{file_slug}.md`"
                )
            if not title or len(title) < 8 or len(title) > 140 or "Concise headline" in title:
                hard_errors.append(
                    f"`{rel}`: `title` must be a concise headline (8-140 chars)"
                )
            if fkind not in VALID_FOLLOWUP_KINDS:
                hard_errors.append(
                    f"`{rel}`: `kind` (`{fkind or 'missing'}`) must be `follow-up` or `correction`"
                )
            if not author or "Your Name" in author or "@your-github-handle" in author:
                hard_errors.append(f"`{rel}`: missing or placeholder `author`")
            if not ISO_DATE_RE.match(fdate):
                hard_errors.append(f"`{rel}`: `date` (`{fdate or 'missing'}`) must be `YYYY-MM-DD`")
            else:
                try:
                    parsed_fd = dt.date.fromisoformat(fdate)
                    if parsed_fd > dt.date.today() + dt.timedelta(days=1):
                        hard_errors.append(f"`{rel}`: `date` (`{fdate}`) is in the future")
                except ValueError:
                    hard_errors.append(f"`{rel}`: invalid `date` (`{fdate}`)")
            if not summary or len(summary) < 24 or len(summary) > 280 or "One or two sentences summarizing" in summary:
                hard_errors.append(
                    f"`{rel}`: `summary` must be 24-280 chars summarizing concrete evidence/results"
                )

            ev_rows = meta.get("evidence") if isinstance(meta.get("evidence"), list) else []
            ev_chars = sum(
                len(str(r.get("value") or ""))
                for r in ev_rows
                if isinstance(r, dict)
            )
            substantive_len = len(summary) + ev_chars + len(body_txt.strip())
            if substantive_len < 60:
                hard_errors.append(
                    f"`{rel}`: follow-up has insufficient substantive content ({substantive_len} chars; minimum 60)"
                )

            # Validate optional attached cutout/figure assets under `images:` (same rules as main findings)
            fup_vdata = meta.get("viewer_data") if isinstance(meta.get("viewer_data"), dict) else {}
            fup_images = meta.get("images") if isinstance(meta.get("images"), dict) else {}
            fup_img_refs: list[tuple[str, str]] = []
            for img_field in ("cutout", "figure"):
                ref = str(fup_images.get(img_field) or fup_vdata.get(f"{img_field}_image") or "").strip()
                if ref:
                    fup_img_refs.append((f"images.{img_field}", ref))
            fup_raw_seq = fup_images.get("cutouts") or fup_vdata.get("cutout_images") or []
            if isinstance(fup_raw_seq, list):
                for idx, item in enumerate(fup_raw_seq):
                    if isinstance(item, str) and item.strip():
                        fup_img_refs.append((f"images.cutouts[{idx}]", item.strip()))
                    elif isinstance(item, dict):
                        ref = str(item.get("src") or item.get("url") or item.get("path") or "").strip()
                        if ref:
                            fup_img_refs.append((f"images.cutouts[{idx}]", ref))

            visual_errors = len(hard_errors)
            for img_label, img_ref in fup_img_refs:
                if not img_ref.startswith(("http://", "https://")):
                    img_path = (REPO_ROOT / img_ref.lstrip("./")).resolve()
                    if not img_path.is_relative_to(REPO_ROOT):
                        hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) escapes repository root")
                    elif not img_path.exists():
                        hard_errors.append(f"`{rel}`: referenced `{img_label}` file `{img_ref}` not found in repo")
                    elif img_path.suffix.lower() not in ALLOWED_IMAGE_EXTS:
                        hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) must be WebP, JPEG, PNG, or SVG")
                    elif img_path.stat().st_size > MAX_IMAGE_BYTES:
                        hard_errors.append(
                            f"`{rel}`: `{img_label}` (`{img_ref}`, {img_path.stat().st_size/1024:.0f} KB) exceeds 150 KB — "
                            f"compress to 512x512 WebP q=82 or JPEG q=85"
                        )

            fup_plot = meta.get("plot") or fup_vdata.get("plot")
            fup_visual_bits: list[str] = []
            if fup_plot is not None:
                series = fup_plot.get("series") if isinstance(fup_plot, dict) else None
                if not isinstance(series, list) or not series or not any(
                    isinstance(s, dict) and isinstance(s.get("points"), list) and len(s["points"]) > 0
                    for s in series
                ):
                    hard_errors.append(
                        f"`{rel}`: `plot` requires real numeric points under `plot.series[*].points`"
                    )
                else:
                    hard_errors.extend(check_plot_series(series, rel, "plot"))
                    n_pts = sum(len(s.get("points", [])) for s in series if isinstance(s, dict) and isinstance(s.get("points"), list))
                    fup_visual_bits.append(f"plot ({len(series)} series, {n_pts} pts)")
            if fup_img_refs:
                fup_visual_bits.append(f"{len(fup_img_refs)} image(s)")

            visuals_ok = len(hard_errors) == visual_errors

            # Validate optional attached reproduction files under findings/followups/<parent>/code/<slug>/
            fup_repro = meta.get("reproduce") if isinstance(meta.get("reproduce"), dict) else {}
            fup_repro_files = fup_repro.get("files") if isinstance(fup_repro.get("files"), list) else []
            fup_local_paths: list[pathlib.Path] = []
            for idx, item in enumerate(fup_repro_files):
                ref = ""
                if isinstance(item, str):
                    ref = item.strip()
                elif isinstance(item, dict):
                    ref = str(item.get("path") or item.get("file") or item.get("url") or "").strip()
                if not ref or ref.startswith(("http://", "https://")):
                    continue
                code_path = (REPO_ROOT / ref.lstrip("./")).resolve()
                if not code_path.is_relative_to(REPO_ROOT):
                    hard_errors.append(f"`{rel}`: `reproduce.files[{idx}]` (`{ref}`) escapes repository root")
                    continue
                if not code_path.exists() or not code_path.is_file():
                    hard_errors.append(f"`{rel}`: referenced `reproduce.files[{idx}]` (`{ref}`) not found in repo")
                    continue
                fup_local_paths.append(code_path)
            fup_repro_detail = ""
            if fup_local_paths:
                fup_hyg = check_hygiene(fup_local_paths)
                hard_errors.extend(fup_hyg)
                tot_kb = sum(cp.stat().st_size for cp in fup_local_paths) / 1024.0
                fup_repro_detail = f"{len(fup_local_paths)} file(s) attached ({tot_kb:.0f} KB total)"

            md_lines.append(
                f"### Follow-up `{rel}` (`parent: {parent_id}`, `kind: {fkind}`, `sha256:{sha}…`)"
            )
            md_lines.append("")
            md_lines.append("| Check | Result | Detail |")
            md_lines.append("| --- | --- | --- |")
            if parent_id == dir_parent and (FINDINGS_DIR / f"{parent_id}.md").is_file():
                md_lines.append(f"| Parent finding | **CLEAR** | `findings/{parent_id}.md` verified |")
            status = "FAIL" if len(hard_errors) > error_count else "CLEAR"
            md_lines.append(f"| Follow-up schema | **{status}** | `{fkind}` by `{author}` ({len(ev_rows)} evidence row(s)) |")
            if fup_visual_bits:
                visual_status = "CLEAR" if visuals_ok else "FAIL"
                md_lines.append(f"| Visuals | **{visual_status}** | {', '.join(fup_visual_bits)} |")
            if fup_repro_detail:
                md_lines.append(f"| Code & calculations | **CLEAR** | {fup_repro_detail} |")
            md_lines.append("")
            continue

        is_finding_md = (
            p.suffix.lower() == ".md"
            and not p.name.startswith("_")
            and p.resolve().parent == FINDINGS_DIR.resolve()
        )
        if not is_finding_md:
            md_lines.append(f"- **Data / code receipt** `{rel}` — `sha256:{sha}…`")
            continue

        target = p.resolve()
        meta, body, err = parse(target)
        if err or meta is None:
            hard_errors.append(f"`{rel}`: {err}")
            continue

        # Minimal universal identity fields (no status/wording policing, no restricted domain list)
        for req_key in ("id", "claim", "kind"):
            val = str(meta.get(req_key) or "").strip()
            if not val or val in {"unknown", "example-finding-001"}:
                hard_errors.append(f"`{rel}`: missing or placeholder `{req_key}`")

        if str(meta.get("id") or "").strip() != p.stem:
            hard_errors.append(f"`{rel}`: `id` must match the filename")

        disc = str(meta.get("discoverer") or "").strip()
        if not disc or "Your Name" in disc:
            hard_errors.append(f"`{rel}`: missing or placeholder `discoverer` (shown at the top of the page)")

        sdesc = str(meta.get("short_description") or "").strip()
        if not sdesc or "Plain-English one-liner" in sdesc:
            hard_errors.append(f"`{rel}`: missing `short_description` (plain-English one-liner shown under the title on the homescreen)")
        elif len(sdesc) > 120:
            hard_errors.append(f"`{rel}`: `short_description` is {len(sdesc)} chars (keep <= 120 chars)")

        location_problems = check_location(meta)
        for problem in (*location_problems, *check_topic(meta), *check_unesco(meta), *check_categories(meta), *check_status(meta), *check_observed_dates(meta)):
            hard_errors.append(f"`{rel}`: {problem}")
        withheld = is_withheld(meta)

        viewer = str(meta.get("viewer") or "").strip()
        viewer_check: tuple[str, str, str] | None = None
        vdata = meta.get("viewer_data") if isinstance(meta.get("viewer_data"), dict) else {}
        images = meta.get("images") if isinstance(meta.get("images"), dict) else {}

        # Validate any committed local cutout/figure assets referenced by the finding
        img_refs: list[tuple[str, str]] = []
        for img_field in ("cutout", "figure", "before", "after"):
            ref = str(images.get(img_field) or vdata.get(f"{img_field}_image") or "").strip()
            if ref:
                img_refs.append((f"images.{img_field}", ref))
        raw_seq = images.get("cutouts") or vdata.get("cutout_images") or []
        if isinstance(raw_seq, list):
            for idx, item in enumerate(raw_seq):
                if isinstance(item, str) and item.strip():
                    img_refs.append((f"images.cutouts[{idx}]", item.strip()))
                elif isinstance(item, dict):
                    ref = str(item.get("src") or item.get("url") or item.get("path") or "").strip()
                    if ref:
                        img_refs.append((f"images.cutouts[{idx}]", ref))

        for img_label, img_ref in img_refs:
            if not img_ref.startswith(("http://", "https://")):
                img_path = (REPO_ROOT / img_ref.lstrip("./")).resolve()
                if not img_path.exists():
                    hard_errors.append(f"`{rel}`: referenced `{img_label}` file `{img_ref}` not found in repo")
                elif img_path.suffix.lower() not in ALLOWED_IMAGE_EXTS:
                    hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) must be WebP, JPEG, PNG, or SVG")
                elif img_path.stat().st_size > MAX_IMAGE_BYTES:
                    hard_errors.append(
                        f"`{rel}`: `{img_label}` (`{img_ref}`, {img_path.stat().st_size/1024:.0f} KB) exceeds 150 KB — "
                        f"compress to 512x512 WebP q=82 or JPEG q=85"
                    )

        # Validate any attached code / calculation / derived-table files under `reproduce.files`
        repro = meta.get("reproduce") if isinstance(meta.get("reproduce"), dict) else {}
        repro_check: tuple[str, str, str] | None = None
        raw_repro_files = repro.get("files") if isinstance(repro.get("files"), list) else []
        local_repro_paths: list[pathlib.Path] = []
        for idx, item in enumerate(raw_repro_files):
            ref = ""
            if isinstance(item, str):
                ref = item.strip()
            elif isinstance(item, dict):
                ref = str(item.get("path") or item.get("file") or item.get("url") or "").strip()
            if not ref or ref.startswith(("http://", "https://")):
                continue
            code_path = (REPO_ROOT / ref.lstrip("./")).resolve()
            if not code_path.is_relative_to(REPO_ROOT):
                hard_errors.append(f"`{rel}`: `reproduce.files[{idx}]` (`{ref}`) escapes repository root")
                continue
            if not code_path.exists() or not code_path.is_file():
                hard_errors.append(f"`{rel}`: referenced `reproduce.files[{idx}]` (`{ref}`) not found in repo")
                continue
            local_repro_paths.append(code_path)
        if local_repro_paths:
            repro_hygiene = check_hygiene(local_repro_paths)
            hard_errors.extend(repro_hygiene)
            total_kb = sum(cp.stat().st_size for cp in local_repro_paths) / 1024.0
            repro_check = (
                "Code & calculations",
                "FAIL" if repro_hygiene else "CLEAR",
                f"{len(local_repro_paths)} file(s) attached ({total_kb:.0f} KB total)",
            )
        elif repro.get("repo") or repro.get("external_repo"):
            repo_url = str(repro.get("repo") or repro.get("external_repo")).strip()
            repro_check = ("Code & calculations", "CLEAR", f"external repo linked (`{repo_url}`)")
        elif repro.get("command") or repro.get("data_inputs"):
            repro_check = ("Code & calculations", "CLEAR", "reproduction steps/inputs documented")
        else:
            repro_check = (
                "Code & calculations",
                "ADVISORY",
                "no `reproduce:` block — consider attaching scripts under `findings/code/<id>/` or linking `reproduce.repo`",
            )

        if viewer:
            if viewer not in VIEWER_REQUIRED_FIELDS:
                hard_errors.append(
                    f"`{rel}`: unknown `viewer: {viewer}` (valid: {', '.join(sorted(VIEWER_REQUIRED_FIELDS))}, or omit)"
                )
            else:
                missing = [k for k in VIEWER_REQUIRED_FIELDS[viewer] if vdata.get(k) is None and meta.get(k) is None]
                if viewer == "figure" and not (images.get("figure") or vdata.get("figure_image")):
                    missing.append("images.figure")
                if viewer == "before-after":
                    missing += [f"images.{k}" for k in ("before", "after") if not images.get(k)]
                if viewer == "satellite-cutout" and not images.get("cutout") and not images.get("cutouts") and (
                    withheld or extract_coords(meta)[0] is None
                ):
                    missing.append("images.cutout" if withheld else "images.cutout or coords")
                if missing:
                    hard_errors.append(
                        f"`{rel}`: `viewer: {viewer}` requires field(s): {', '.join(missing)}"
                    )
                elif viewer in ("data-plot", "graph"):
                    plot_obj = vdata.get("plot") or meta.get("plot")
                    series = plot_obj.get("series") if isinstance(plot_obj, dict) else None
                    if not isinstance(series, list) or not series or not any(
                        isinstance(s, dict) and isinstance(s.get("points"), list) and len(s["points"]) > 0
                        for s in series
                    ):
                        hard_errors.append(
                            f"`{rel}`: `viewer: {viewer}` requires real numeric points under `viewer_data.plot.series[*].points`"
                        )
                    else:
                        series_errors = check_plot_series(series, rel, "viewer_data.plot")
                        if series_errors:
                            hard_errors.extend(series_errors)
                            viewer_check = ("Viewer schema", "FAIL", "invalid plot series")
                        else:
                            n_pts = sum(len(s.get("points", [])) for s in series if isinstance(s, dict) and isinstance(s.get("points"), list))
                            viewer_check = ("Viewer schema", "CLEAR", f"`viewer: {viewer}` ({len(series)} series, {n_pts} real points)")
                else:
                    viewer_check = ("Viewer schema", "CLEAR", f"`viewer: {viewer}` validated")

        bc = meta.get("batch_count")
        if bc is not None:
            if not isinstance(bc, int) or isinstance(bc, bool) or bc < 2:
                hard_errors.append(f"`{rel}`: `batch_count` must be an integer >= 2 (omit for single-object findings)")

        kc = meta.get("known_check") if isinstance(meta.get("known_check"), dict) else {}
        kc_date = str(kc.get("date") or "").strip()
        if kc_date and kc_date != "YYYY-MM-DD":
            if not ISO_DATE_RE.match(kc_date):
                hard_errors.append(f"`{rel}`: `known_check.date` (`{kc_date}`) must be `YYYY-MM-DD`")
            else:
                try:
                    parsed_d = dt.date.fromisoformat(kc_date)
                    if parsed_d > dt.date.today() + dt.timedelta(days=1):
                        hard_errors.append(f"`{rel}`: `known_check.date` (`{kc_date}`) is in the future")
                except ValueError:
                    hard_errors.append(f"`{rel}`: invalid `known_check.date` (`{kc_date}`)")

        lat, lon = extract_coords(meta)
        if catalog is None:
            catalog = load_all_findings(parse)
        others = [entry for entry in catalog if entry.path != target]
        tid = str(meta.get("id") or "").strip().lower()
        for other in others:
            oid = str(other.meta.get("id") or "").strip().lower()
            if tid and oid and tid == oid:
                orel = other.rel
                hard_errors.append(f"`{rel}`: duplicate `id: {meta.get('id')}` already exists in `{orel}`")
        dupes = check_internal_dupes(meta, others)

        rows: list[tuple[str, str, str]] = [
            ("Location", *LOCATION_ROWS.get(location_value(meta), LOCATION_ROWS["withheld"])),
            ("Duplicates in earthdex", "MATCH_FOUND" if dupes else "CLEAR", "; ".join(dupes) if dupes else f"0 matches across {len(others)} existing finding(s)"),
        ]
        if viewer_check is not None:
            rows.append(viewer_check)
        if repro_check is not None:
            rows.append(repro_check)
        # Advisory readability check (strictly non-blocking)
        body_words = len(body.split())
        readability_notes: list[str] = []
        if body_words > 900:
            readability_notes.append(
                f"body is {body_words} words (target ~250-500 words; move exhaustive tables/logs to findings/code/<id>/)"
            )
        if re.search(r"\bsha[-_ ]?256\b", body, re.IGNORECASE):
            readability_notes.append(
                "mentions SHA256 in body prose (file hashes are verified automatically; omit from narrative)"
            )
        if readability_notes:
            rows.append(("Readability (advisory)", "ADVISORY", "; ".join(readability_notes)))
        else:
            rows.append(("Readability (advisory)", "OK", f"{body_words} words"))

        if args.offline:
            rows.append(("Outside lookups", "SKIPPED", "offline mode"))
        elif withheld:
            rows.append(("Outside lookups", "SKIPPED", "no public location, so nothing was sent to outside services"))
        elif location_problems:
            rows.append(("Outside lookups", "SKIPPED", "fix the location problems first"))
        elif lat is None or lon is None:
            rows.append(("Outside lookups", "SKIPPED", "no point `coords`"))
        else:
            rows.extend(run_external_checks(lat, lon, meta))
        credits = " ".join(str(v) for v in (*(meta.get("data") or {}).values(), images.get("cutout_label"),
                                            images.get("figure_caption"))) if isinstance(meta.get("data"), dict) else ""
        if re.search(r"\b(?:google|maxar|vantor|digitalglobe|bing|esri|planet labs|planetscope)\b", credits, re.IGNORECASE):
            rows.append(("Image license", "WARN", "commercial imagery usually cannot be republished under CC BY 4.0"))

        md_lines.append(f"### `{rel}` (`id: {meta.get('id')}`, `kind: {meta.get('kind')}`, `sha256:{sha}…`)")
        md_lines.append("")
        md_lines.append("| Check | Result | Detail |")
        md_lines.append("| --- | --- | --- |")
        for cname, status, detail in rows:
            md_lines.append(f"| {cname} | **{status}** | {detail} |")
        md_lines.append("")
        if not args.offline and not withheld and not location_problems and lat is not None:
            md_lines.append(
                "> The outside lookups are advisory and only cover the sources in this table. "
                "Record your own checks in `known_check`."
            )
            md_lines.append("")

    if hard_errors:
        md_lines.append("### Hard failures (must fix before merge)")
        for e in hard_errors:
            md_lines.append(f"- {e}")
        md_lines.append("")

    report = "\n".join(md_lines)
    print(report)
    if args.summary:
        with open(args.summary, "a", encoding="utf-8") as f:
            f.write(report + "\n")
    return 1 if hard_errors else 0


if __name__ == "__main__":
    sys.exit(main())
