import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import yaml

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import check_finding as checker  # noqa: E402
import commit_location  # noqa: E402
import location_guard as guard  # noqa: E402

# Made-up values that point at nothing in particular.
LAT, LON = 12.34567, 98.76543


class CheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.findings = self.root / "findings"
        self.findings.mkdir()
        self.enterContext(patch.multiple(checker, REPO_ROOT=self.root, FINDINGS_DIR=self.findings))

    def write(self, slug, body="", **fields):
        path = self.findings / f"{slug}.md"
        meta = dict(id=slug, kind="impact-crater", discoverer="@demo", claim="Test", short_description="Test",
                    categories=["lidar"], topic="geology", unesco=["Geology"], location="public", coords=dict(lat_deg=LAT, lon_deg=LON))
        meta.update(fields)
        path.write_text("---\n" + yaml.safe_dump(meta) + "---\n" + body)
        return path

    def withheld(self, slug="hidden", body="", **fields):
        base = dict(kind="archaeological-site", location="withheld", coords=None, region="Southeast Asia",
                    reported_to="National heritage office, 2026-12-01")
        base.update(fields)
        return self.write(slug, body, **base)

    def attach(self, name, data, slug="hidden", folder="code"):
        path = self.findings / folder / slug / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())
        return path

    def check(self, *paths, online=False):
        output = io.StringIO()
        argv = ["check", *([] if online else ["--offline"]), *map(str, paths)]
        with patch.object(sys, "argv", argv), redirect_stdout(output):
            result = checker.main()
        return result, output.getvalue()

    def assertPasses(self, *paths):
        result, out = self.check(*paths)
        self.assertEqual(result, 0, out)

    def assertFails(self, text, *paths):
        result, out = self.check(*paths)
        self.assertEqual(result, 1, out)
        self.assertIn(text, out)
        return out

    def test_valid_entries_pass(self):
        self.write("crater")
        self.withheld()
        self.assertPasses()

    def test_public_needs_valid_coordinates(self):
        for coords in (None, dict(lat_deg=LAT), dict(lat_deg=91, lon_deg=0), dict(lat_deg=0, lon_deg=181)):
            self.write("crater", coords=coords)
            self.assertEqual(self.check()[0], 1, coords)

    def test_location_must_be_declared(self):
        self.write("crater", location=None)
        self.assertFails("`location` must be")

    def test_sensitive_finds_cannot_be_public(self):
        for kind in ("archaeological-site", "fossil_site", "shipwreck", "cave-system", "rare-species"):
            self.write("find", kind=kind)
            self.assertFails("requires `location: withheld`")
        self.write("find", claim="A Roman villa and burials beside the crater")
        self.assertFails("location_reason")
        self.write("find", claim="A Roman villa and burials beside the crater", location_reason="Published in 1950")
        self.assertPasses()

    def test_withheld_rules(self):
        for fields, text in [
            (dict(coords=dict(lat_deg=LAT, lon_deg=LON)), "`coords` must be empty"),
            (dict(region=None), "`region` is required"),
            (dict(reported_to="not yet"), "`reported_to` must name"),
            (dict(viewer="earth-map", viewer_data=dict(earth_map={})), "earth-map"),
            (dict(viewer="satellite-cutout"), "images.cutout"),
            (dict(location_commitment="abc"), "location_commitment"),
        ]:
            self.withheld(**fields)
            self.assertFails(text)

    def test_leaks_in_every_file_and_never_echoed(self):
        leak = f"{LAT}, {LON}"
        for make in (
            lambda: self.withheld(body=f"\nIt is at {leak}.\n"),
            lambda: self.withheld(region=leak),
            lambda: self.attach("run.py", f"site = ({leak})\n"),
            lambda: self.attach("notes.txt", leak, folder="followups"),
            lambda: self.attach(f"{LAT}_{LON} {leak}.txt", "x"),
        ):
            self.withheld()
            extra = make()
            out = self.assertFails("Hard failures", self.findings / "hidden.md")
            self.assertNotIn(str(LAT), out)
            self.assertNotIn(str(LON), out)
            if extra.suffix != ".md":
                extra.unlink()
        self.withheld()
        self.assertPasses()

    def test_yaml_error_does_not_echo_the_file(self):
        path = self.withheld()
        path.write_text(f"---\nid: hidden\nnote: [{LAT} {LON}: : {{\n---\n")
        self.assertNotIn(str(LAT), self.assertFails("invalid YAML"))

    def test_attachment_without_a_page_counts_as_withheld(self):
        self.assertFails("looks like", self.attach("run.py", f"lat = {LAT}\n", slug="unknown"))

    def test_attachments_of_withheld_findings(self):
        self.withheld()
        for name, data, ok in [
            ("map.kml", "<kml/>", False), ("plan.svg", "<svg/>", False), ("t.csv", "id,Latitude\n1,\n", False),
            ("t.csv", "distance_m,height_m\n1.25,2.50\n", True), ("a.webp", b"RIFF....WEBPVP8 data", True),
            ("a.webp", b"RIFF....WEBPVP8X....EXIFdata", False), ("a.jpg", b"\xff\xd8\xff\xe1..Exif\x00\x00", False),
        ]:
            path = self.attach(name, data)
            self.assertEqual(self.check(path)[0], 0 if ok else 1, name)
            path.unlink()

    def test_public_findings_may_attach_coordinates(self):
        self.write("crater")
        self.assertPasses(self.attach("points.csv", f"lat,lon\n{LAT},{LON}\n", slug="crater"))

    def test_no_lookups_for_withheld_or_misfiled_findings(self):
        self.withheld()
        self.write("wrong", kind="tomb")
        with patch.object(checker, "http_get_text") as get:
            self.check(online=True)
        get.assert_not_called()

    def test_lookup_failure_is_not_a_clear_result(self):
        path = self.write("crater", identifiers=["Demo"])
        with patch.object(checker, "http_get_text", side_effect=TimeoutError("slow")):
            result, out = self.check(path, online=True)
        self.assertEqual(result, 0)
        self.assertEqual(out.count("UNAVAILABLE"), 5)

    def test_duplicates(self):
        self.write("one", identifiers=["Demo 1"])
        self.write("two", identifiers=["demo 1"], coords=dict(lat_deg=LAT + 0.001, lon_deg=LON))
        result, out = self.check()
        self.assertEqual(result, 0)
        self.assertEqual(out.count("shared identifier"), 2)
        self.assertEqual(out.count("111 m from"), 2)

    def test_id_matches_filename(self):
        self.write("one", id="two")
        self.assertFails("must match the filename")

    def test_categories_and_status(self):
        for fields in (dict(categories=[]), dict(categories=["psychic"]), dict(categories="lidar"),
                       dict(status="certain"), dict(status="expert-reviewed"), dict(observed_dates=["June"])):
            self.write("crater", **fields)
            self.assertEqual(self.check()[0], 1, fields)
        self.write("crater", categories=["lidar", "radar"], status="expert-reviewed", vouched_by="A. Demo, geologist",
                   observed_dates=["2025-06-01"])
        self.assertPasses()

    def test_topic_and_unesco_terms(self):
        for fields, text in [
            (dict(topic=None), "`topic` must be"), (dict(topic="satellite"), "`topic` must be"),
            (dict(topic=["geology"]), "`topic` must be"),
            (dict(unesco=None), "`unesco` must list"), (dict(unesco=[]), "`unesco` must list"),
            (dict(unesco=["Geology"] * 6), "`unesco` must list"), (dict(unesco=["Geology", "Geology"]), "twice"),
            (dict(unesco=["landslides"]), "Use `Landslides`"), (dict(unesco=["Paleography"]), "Use `Palaeography`"),
            (dict(unesco=["Impact craters"]), "closest one"),
        ]:
            self.write("crater", **fields)
            self.assertFails(text)

    def test_thesaurus_is_complete(self):
        self.assertGreater(len(checker.UNESCO_TERMS), 4000)
        for row in checker.UNESCO_TERMS.values():
            self.assertTrue(all(str(b) in checker.UNESCO_TERMS for b in row[1]), row)

    def test_location_none(self):
        base = dict(kind="word-origin", topic="linguistics", unesco=["Etymology"], location="none", coords=None)
        self.write("word", **base)
        self.assertPasses()
        for fields, text in [
            (dict(topic="geology"), "only for these topics"),
            (dict(coords=dict(lat_deg=LAT, lon_deg=LON)), "`coords` must be empty"),
            (dict(viewer="earth-map", viewer_data=dict(earth_map=dict(points=[]))), "a map cannot be used"),
            (dict(kind="tomb"), "requires `location: withheld`"),
            (dict(claim="The text comes from a tomb"), "location_reason"),
            (dict(short_description=f"Found at {LAT}, {LON}"), "looks like"),
        ]:
            self.write("word", **{**base, **fields})
            self.assertFails(text)
        self.write("word", **{**base, "claim": "The text comes from a tomb", "location_reason": "On display since 1890"})
        with patch.object(checker, "http_get_text") as get:
            self.assertEqual(self.check(online=True)[0], 0)
        get.assert_not_called()

    def test_plot_rows(self):
        for points, expected in [([[1, 2], [2, 3, 0.4]], 0), (["nonsense"], 1), ([[1, float("nan")]], 1)]:
            self.write("crater", viewer="graph", plot={"series": [{"label": "Demo", "points": points}]})
            self.assertEqual(self.check()[0], expected)


class GuardTests(unittest.TestCase):
    def test_location_formats(self):
        for text in (
            "12.34567, 98.76543", "12.34567, 98.76543.", "(12.34567,98.76543)", "98.76543 12.34567", "- 12.34567\n- 98.76543", "lat: 12.3", '"longitude": 98.7',
            "latitude of 12", "12°20'44\"N", "12.3 N, 98.8 E", "N12.3 E98.8", "47P 654321 1234567", "47PQK 12345 67890",
            "POINT(98 12)", "7P52QQW8+7X", "///one.two.three", "https://www.google.com/maps/@12,98,15z",
            "https://maps.app.goo.gl/abc", "tile T47PQK", "LC08_L2SP_130050_20250101", "path 130 row 50",
            "bbox=98,12,99,13",
        ):
            self.assertTrue(guard.scan_text(text), text)

    def test_ordinary_text(self):
        for text in (
            "The bank is 40.25 m long and 0.5 m high, sampled on 2025-06-01.", "RMSE 0.045, p = 0.003",
            "- [0.0, 100.0]\n- [1.25, 101.5]", "a 12 km wide platform", "slope of 12.5 degrees", "lidar at 1 m, version 2.1.0",
            "https://www.openstreetmap.org/copyright", "lat_deg: null", "0.5 nT and 3 ms",
        ):
            self.assertEqual(guard.scan_text(text), [], text)

    def test_templates_are_clean(self):
        for path in (SCRIPTS.parent / "findings").rglob("_template.md"):
            self.assertEqual(guard.scan_text(path.read_text()), [], path)


class CommitmentTests(unittest.TestCase):
    def test_commitment(self):
        made = commitment = commit_location.commitment(LAT, LON, "secret")
        self.assertRegex(made, checker.COMMITMENT_RE)
        self.assertEqual(commitment, commit_location.commitment(LAT + 1e-9, LON, " secret\n"))
        self.assertNotEqual(made, commit_location.commitment(LAT, LON, "other"))
        with self.assertRaises(ValueError):
            commit_location.commitment(91, 0, "secret")
