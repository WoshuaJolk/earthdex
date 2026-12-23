import base64
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from scripts import auto_merge_pr as merge


class LocationHoldTests(unittest.TestCase):
    def public(self, text, code=200):
        data = {"content": base64.b64encode(text.encode()).decode()}
        with patch.object(merge, "gh_json", return_value=(code, data)):
            return merge.location_is_public("o/r", "demo", "sha", "token")

    def test_only_a_clear_public_value_counts(self):
        self.assertTrue(self.public("---\nid: demo\nlocation: public  # note\n---\n"))
        self.assertTrue(self.public('---\nlocation: "public"\n---\n'))
        for text in ("---\nlocation: withheld\n---\n", "---\nid: demo\n---\nlocation: public\n", "", "location: public",
                     "---\nlocation: public\nlocation: withheld\n---\n"):
            self.assertFalse(self.public(text), text)
        self.assertFalse(self.public("---\nlocation: public\n---\n", code=404))

    def test_withheld_pr_is_never_merged(self):
        pr = {"number": 1, "state": "open", "user": {"login": "demo"}, "author_association": "OWNER"}
        for name in ("findings/demo.md", "findings/assets/demo/a.webp", "findings/followups/demo/check.md"):
            with (
                patch.object(merge, "list_pr_files", return_value=[{"filename": name, "status": "added"}]),
                patch.object(merge, "location_is_public", return_value=False),
                patch.object(merge, "post_pr_comment"), patch.object(merge, "gh_json") as api,
                redirect_stdout(io.StringIO()),
            ):
                self.assertFalse(merge.process_pr("o/r", pr, "sha", "token", "")[0])
            api.assert_not_called()

    def test_public_pr_merges(self):
        pr = {"number": 1, "state": "open", "user": {"login": "demo"}, "author_association": "OWNER"}
        with (
            patch.object(merge, "list_pr_files", return_value=[{"filename": "findings/demo.md", "status": "added"}]),
            patch.object(merge, "location_is_public", return_value=True),
            patch.object(merge, "post_pr_comment"),
            patch.object(merge, "gh_json", return_value=(200, {"merged": True, "sha": "a" * 40})),
            redirect_stdout(io.StringIO()),
        ):
            self.assertTrue(merge.process_pr("o/r", pr, "sha", "token", "")[0])
