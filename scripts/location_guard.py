"""
Location leak checks for findings marked `location: withheld`.

Messages name the file, the line and the kind of leak. They never repeat the matched
text, because CI logs are public.

The guard catches accidents. It cannot recognise a place from its name, a photo or a
drawing, so withheld findings are also held for a maintainer before merging.
"""
from __future__ import annotations

import pathlib
import re

# Kinds of find that are looted, poached or damaged once their location is public.
SENSITIVE_RE = re.compile(
    r"\b(?:archa?eolog\w*|artifacts?|artefacts?|antiquit(?:y|ies)|burials?|graves?|cemeter(?:y|ies)|"
    r"tombs?|necropol\w*|tumul(?:us|i)|barrows?|kurgans?|geoglyphs?|petroglyphs?|pictographs?|"
    r"rock[\s_-]?art|megalith\w*|temples?|ruins?|hill[\s_-]?forts?|earthworks?|"
    r"(?:ancient|buried|lost|prehistoric|medieval|roman|maya|inca)[\s_-](?:\w+[\s_-])?"
    r"(?:sites?|settlements?|cit(?:y|ies)|villages?|roads?|structures?)|"
    r"(?:sacred|heritage)[\s_-]sites?|human[\s_-]remains|"
    r"(?:ship)?wrecks?|shipwrecks?|"
    r"fossils?|(?:pal|palae|pale)ontolog\w*|dinosaurs?|bone[\s_-]?beds?|"
    r"caves?|caverns?|speleo\w*|"
    r"meteorites?|"
    r"(?:rare|endangered|threatened|protected)[\s_-](?:species|plants?|animals?|orchids?)|"
    r"nest(?:s|ing)?[\s_-]sites?)\b",
    re.IGNORECASE,
)

_LAT = r"[+-]?(?:[0-8]?\d|90)\.\d{3,}"
_LON = r"[+-]?(?:1[0-7]\d|0?\d?\d|180)\.\d{3,}"
_KEY = r"(?:lat|lats|latitude|lat_deg|lon|lons|lng|longitude|lon_deg|easting|northing|bbox)"

TEXT_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(rf"(?<![\w.]){_LAT}(?:\s*[,;|/]\s*|[ \t]+|\s*\n\s*-\s+){_LON}(?!\w|\.\d)"),
     "two decimal numbers that could be a latitude and longitude (round plot values to 2 decimals)"),
    (re.compile(rf"(?<![\w.]){_LON}(?:\s*[,;|/]\s*|[ \t]+|\s*\n\s*-\s+){_LAT}(?!\w|\.\d)"),
     "two decimal numbers that could be a longitude and latitude (round plot values to 2 decimals)"),
    (re.compile(rf"(?<![A-Za-z]){_KEY}[\"'`]?\s*(?:[:=]|\bis\b|\bof\b)?\s*[\[(\"']?\s*[+-]?\d", re.IGNORECASE),
     "a latitude, longitude, easting, northing or bounding box value"),
    (re.compile(r"\d{1,3}\s*(?:°|º|deg)\s*\d{1,2}(?:\.\d+)?\s*(?:'|′|’|min)", re.IGNORECASE),
     "a degrees and minutes coordinate"),
    (re.compile(r"\d(?:\.\d+)?\s*°?\s*[NS]\b[\s,;/]+\d+(?:\.\d+)?\s*°?\s*[EW]\b"), "a N/S and E/W coordinate"),
    (re.compile(r"\b[NS]\s?\d+(?:\.\d+)?\s*°?[\s,;/]+[EW]\s?\d+(?:\.\d+)?"), "a N/S and E/W coordinate"),
    (re.compile(r"\b\d{1,2}\s?[C-HJ-NP-X]\s+\d{6}(?:\.\d+)?\s*m?E?[\s,]+\d{6,7}\b"), "a UTM coordinate"),
    (re.compile(r"\b\d{1,2}[C-HJ-NP-X]\s?[A-HJ-NP-Z]{2}\s?\d{2,5}\s?\d{2,5}\b"), "an MGRS grid reference"),
    (re.compile(r"\bPOINT\s*Z?\s*\(|\bPOLYGON\s*Z?\s*\(\(|\"coordinates\"\s*:", re.IGNORECASE),
     "map geometry (WKT or GeoJSON)"),
    (re.compile(r"(?<![A-Z0-9])[2-9CFGHJMPQRVWX]{4,8}\+[2-9CFGHJMPQRVWX]{2,3}(?![A-Z0-9])"), "a Plus Code"),
    (re.compile(r"///[^\W\d_]+\.[^\W\d_]+\.[^\W\d_]+|what3words\.com|w3w\.co", re.IGNORECASE),
     "a what3words address"),
    (re.compile(
        r"google\.[a-z.]+/maps|maps\.google|maps\.app\.goo\.gl|goo\.gl/maps|earth\.google|bing\.com/maps|"
        r"maps\.apple|geohack|openstreetmap\.org/(?:#|\?|node|way|relation|search|export)|"
        r"apps\.sentinel-hub|browser\.dataspace", re.IGNORECASE), "a map link"),
    (re.compile(r"(?<![A-Z0-9])T\d{2}[C-HJ-NP-X][A-Z]{2}(?![A-Z0-9])"), "a Sentinel-2 tile ID"),
    (re.compile(r"\bL[COTEM]0?\d_L\w{3}_\d{6}_"), "a Landsat scene ID"),
    (re.compile(r"\bS1[A-D]_[A-Z0-9]{2}_|\bS2[A-D]_MSI"), "a Sentinel product ID"),
    (re.compile(r"\bpath\W{0,3}\d{1,3}\W+(?:and\s+)?row\W{0,3}\d{1,3}\b", re.IGNORECASE), "a Landsat path and row"),
]

GEO_COLUMNS = {"lat", "latitude", "lat_deg", "lon", "long", "lng", "longitude", "lon_deg", "easting",
               "northing", "utm_e", "utm_n", "mgrs", "geometry", "wkt", "geohash", "pluscode"}
GEO_FILE_EXTS = {".kml", ".gpx", ".geojson", ".topojson", ".gml", ".osm", ".prj", ".tfw", ".jgw", ".pgw", ".wld"}
SAFE_IMAGE_EXTS = {".webp", ".jpg", ".jpeg", ".png"}
IMAGE_METADATA_MARKS = (b"Exif\x00", b"EXIF", b"eXIf", b"ns.adobe.com/xap")


def scan_text(text: str) -> list[tuple[int, str]]:
    """Return (line number, kind of leak) for anything that looks like a precise location."""
    hits = {(text.count("\n", 0, m.start()) + 1, label)
            for rx, label in TEXT_PATTERNS for m in rx.finditer(text)}
    return sorted(hits)


def scan_file(path: pathlib.Path, shown_as: str) -> list[str]:
    """Return messages for one file. The matched text is never included."""
    ext = path.suffix.lower()
    if scan_text(path.name):
        # The name itself is the leak, so do not print it.
        return [f"a `{ext or 'extensionless'}` file has a precise location in its name"]
    if ext in GEO_FILE_EXTS:
        return [f"`{shown_as}`: `{ext}` files carry coordinates and cannot be attached to a finding without a public location"]
    if ext == ".svg":
        return [f"`{shown_as}`: use WebP, PNG or JPEG for findings without a public location (SVG can carry hidden map data)"]
    raw = path.read_bytes()
    if ext in SAFE_IMAGE_EXTS:
        if any(mark in raw for mark in IMAGE_METADATA_MARKS):
            return [f"`{shown_as}`: image still has EXIF or XMP metadata, which can include GPS (strip it and re-save)"]
        return []
    text = raw.decode("utf-8", errors="replace")
    errs = [f"`{shown_as}` line {line}: looks like {label}" for line, label in scan_text(text)]
    if ext in {".csv", ".tsv", ".psv"} and text.strip():
        header = {re.sub(r"\W+", "_", c.strip().lower()).strip("_") for c in re.split(r"[,\t|;]", text.splitlines()[0])}
        if header & GEO_COLUMNS:
            errs.append(f"`{shown_as}`: the table has a coordinate column")
    return errs
