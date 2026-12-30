import subprocess
import sys
import unittest
from pathlib import Path

import review


HERE = Path(__file__).resolve().parent


class ExposureTest(unittest.TestCase):
    def test_recorded_output(self):
        for flags, output in [([], "expected.txt"), (["--missing-shipment"], "alternate.txt")]:
            actual = subprocess.check_output([sys.executable, HERE / "review.py", *flags], text=True)
            self.assertEqual(actual, (HERE / output).read_text(encoding="utf-8"))

    def test_only_pending_batches_count(self):
        report = review.report(review.load())
        self.assertIn("100,000 manufactured", report)
        self.assertIn("62,000 manufactured under review | known shipped: 50,000", report)

    def test_missing_is_distinct_from_zero(self):
        data = review.load()
        partial = review.report(data, True)
        self.assertIn("known shipped: 42,000 | batches missing shipment data: 1", partial)
        self.assertIn("known shipped: unknown", partial)
        self.assertEqual(data["batches"][2]["shipped"], 8000)
        data["batches"][2]["shipped"] = 0
        complete = review.report(data)
        self.assertIn("known shipped: 0", complete)
        self.assertNotIn("missing shipment", complete)

    def test_duplicate_batch_counted_once(self):
        data = review.load()
        before = review.report(data)
        data["batches"].append(data["batches"][0].copy())
        self.assertEqual(before, review.report(data))
        data["batches"][-1]["shipped"] = 1
        with self.assertRaises(ValueError):
            review.report(data)

    def test_inconsistent_shipment_rejected(self):
        data = review.load()
        data["batches"][0]["shipped"] = 50001
        with self.assertRaises(ValueError):
            review.report(data)


if __name__ == "__main__":
    unittest.main()
