import json
import unittest
from pathlib import Path

from review import review

HERE = Path(__file__).parent


class SharingTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((HERE / "fixture.json").read_text(encoding="utf-8"))

    def test_grant_and_revocation_preserve_the_same_local_reference(self):
        for revoke, filename in [(False, "expected.txt"), (True, "alternate.txt")]:
            text = review(self.data, revoke)
            self.assertEqual(text + "\n", (HERE / filename).read_text(encoding="utf-8"))
            self.assertEqual("2.4.0" in text, not revoke)
            self.assertNotIn("2.5.0", text)
            self.assertIn("Original SBOM | access unavailable", text)
            self.assertIn("Smart Light X1 1.2.1 | W2 2.3.0 PROD", text)

    def test_publishing_a_new_release_does_not_upgrade_the_light(self):
        self.data["versions"][2]["status"] = "released"
        text = review(self.data)
        self.assertIn("PROD | 2.5.0", text)
        self.assertIn("Smart Light X1 1.2.1 | W2 2.3.0 PROD", text)
        self.assertNotIn("2.5.0", review(self.data, revoke=True))

    def test_new_product_needs_its_own_grant(self):
        self.data["versions"][1]["product"] = "W3"
        self.assertNotIn("2.4.0", review(self.data))

    def test_another_organization_sees_neither_source_nor_local_history(self):
        self.data["viewer"] = "Other OEM"
        text = review(self.data)
        self.assertNotIn("Northbay", text)
        self.assertNotIn("Smart Light", text)
        self.assertNotIn("W2", text)

    def test_inactive_grant_hides_source(self):
        self.data["grant"]["active"] = False
        self.assertEqual(review(self.data), review(self.data, revoke=True))
