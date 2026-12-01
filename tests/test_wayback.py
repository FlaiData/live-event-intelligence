import io
import json
import unittest
from datetime import date

from scripts.wayback import locate, public_page


class CaptureTest(unittest.TestCase):
    def lookup(self, data):
        def fetch(url, timeout):
            self.assertTrue(url.startswith("https://archive.org/wayback/available?"))
            self.assertIn("timestamp=20250101", url)
            return io.BytesIO(json.dumps(data).encode())
        return locate("https://example.org/calendar", date(2025, 1, 1), fetch)

    def test_missing_and_unavailable(self):
        self.assertEqual(self.lookup({"archived_snapshots": {}})["status"], "no capture returned")
        self.assertEqual(self.lookup({"archived_snapshots": {"closest": {"available": False}}})
                         ["status"], "capture unavailable")

    def test_malformed(self):
        with self.assertRaises(ValueError):
            self.lookup({"error": "temporarily unavailable"})

    def test_future_capture_is_visible(self):
        data = {"available": True, "timestamp": "20250103000000", "status": "200",
                "url": "http://web.archive.org/web/20250103000000/https://example.org/calendar"}
        result = self.lookup({"archived_snapshots": {"closest": data}})
        self.assertEqual(result["days_from_target"], 2)
        self.assertTrue(result["replay_url"].startswith("https://web.archive.org/"))
        data["url"] = "https://example.org/fake-capture"
        with self.assertRaises(ValueError):
            self.lookup({"archived_snapshots": {"closest": data}})

    def test_rejects_local_or_signed_url(self):
        for page in ["https://localhost/x", "https://127.0.0.1/", "file:///calendar",
                     "https://example.org/e?token=secret", "https://user:pass@example.org"]:
            with self.subTest(page=page), self.assertRaises(ValueError):
                public_page(page)
