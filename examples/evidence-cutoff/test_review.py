import json
import unittest
from pathlib import Path

from review import review

HERE = Path(__file__).parent


class CutoffTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((HERE / "fixture.json").read_text(encoding="utf-8"))

    def test_same_snapshot_different_assessments(self):
        for later, filename in [(False, "expected.txt"), (True, "alternate.txt")]:
            text = review(self.data, later)
            self.assertEqual(text + "\n", (HERE / filename).read_text(encoding="utf-8"))
            self.assertIn("Frozen SBOM revision 3", text)
            self.assertIn("Initial assessment", text)
            self.assertEqual("Follow-up assessment" in text, later)

    def test_cutoff_includes_same_instant_with_another_offset(self):
        self.data["cutoffs"]["shipment"] = "2026-06-18T12:00:00+02:00"
        self.assertIn("Follow-up assessment", review(self.data))

    def test_mismatch_or_restriction_still_excludes(self):
        for field, value in [("release", "HG-100/1.4.3"), ("sbom_revision", 4), ("readable", False)]:
            with self.subTest(field=field):
                item = self.data["assessments"][1]
                self.data["assessments"][1] = {**item, field: value}
                self.assertNotIn("Follow-up assessment", review(self.data, later=True))
                self.data["assessments"][1] = item

    def test_unavailable_snapshot_or_ambiguous_time(self):
        for value in ("2026-06-09T18:00:00+00:00", "2026-06-12T18:00:00"):
            self.data["cutoffs"]["shipment"] = value
            with self.assertRaises(ValueError):
                review(self.data)
