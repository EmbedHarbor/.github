import json
import shutil
import subprocess
import unittest
from unittest.mock import patch

import review


class PairReview(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(review.FIXTURE.read_text(encoding="utf-8"))
        self.manifest = self.example["manifest"]
        samples = self.example["samples"]
        self.firmware = samples["firmware"].encode()
        self.sbom = samples["sbom"].encode()
        self.alternate = samples["alternateSbom"].encode()

    def test_same_length_inventory_swap(self):
        self.assertEqual(len(self.sbom), len(self.alternate))
        self.assertEqual(review.compare(self.manifest, self.firmware, self.sbom), (True, True))
        self.assertEqual(review.compare(self.manifest, self.firmware, self.alternate), (True, False))

    def test_firmware_check_independent(self):
        self.assertEqual(review.compare(self.manifest, self.firmware + b"!", self.sbom),
                         (False, True))

    def test_wrong_scope(self):
        for field in ("product", "release", "environment"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                review.compare({**self.manifest, field: "unexpected"}, self.firmware, self.sbom)

    def test_wrong_revision_or_length(self):
        for field in ("revision", "bytes"):
            with self.subTest(field=field):
                record = self.manifest["files"]["sbom"]
                record[field] += 1
                self.assertEqual(review.compare(self.manifest, self.firmware, self.sbom),
                                 (True, False))
                record[field] -= 1

    def test_missing_file_entry(self):
        del self.manifest["files"]["sbom"]
        with self.assertRaises(ValueError):
            review.compare(self.manifest, self.firmware, self.sbom)

    @patch("review.shutil.which", return_value=None)
    def test_without_openssl(self, _):
        text = review.review(self.example, swap=True)
        self.assertIn("Manifest signature SKIPPED", text)
        self.assertIn("File pair REJECTED", text)
        self.assertNotIn("VERIFIED", text)

    @unittest.skipUnless(shutil.which("openssl"), "OpenSSL required for signature checks")
    def test_changed_manifest_fails_verification(self):
        with self.assertRaises(subprocess.CalledProcessError):
            review.check_signature(b"manifest 1", b"manifest 2")

    @unittest.skipUnless(shutil.which("openssl"), "OpenSSL required for signed examples")
    def test_transcripts(self):
        for swap, name in [(False, "expected.txt"), (True, "alternate.txt")]:
            with self.subTest(name=name):
                output = review.review(self.example, swap)
                self.assertEqual(output + "\n", review.FIXTURE.with_name(name).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
