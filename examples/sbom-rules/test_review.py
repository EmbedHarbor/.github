from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import unittest

import review


HERE = Path(__file__).resolve().parent


class RulesTest(unittest.TestCase):
    def test_recorded_output(self):
        for flags, output in [([], "expected.txt"), (["--existing"], "alternate.txt")]:
            actual = subprocess.check_output([sys.executable, HERE / "review.py", *flags], text=True)
            self.assertEqual(actual, (HERE / output).read_text(encoding="utf-8"))

    def test_only_creator_and_document_version_change(self):
        original = review.load()
        expected = deepcopy(original)
        expected["metadata"]["manufacturer"] = {"name": "Northbay Wireless"}
        expected["version"] = 2
        adjusted, _ = review.preview(original, "TEST")
        self.assertEqual(adjusted, expected)
        self.assertEqual(original, review.load())
        self.assertEqual(review.preview(adjusted, "TEST")[0], expected)

    def test_keep_existing(self):
        result, _ = review.preview(review.load(existing=True), "TEST")
        self.assertEqual(result, review.load(existing=True))

    def test_skip_other_environment(self):
        result, _ = review.preview(review.load(), "PROD")
        self.assertEqual(result, review.load())

    def test_skip_other_product_or_format(self):
        other = review.load()
        other["metadata"]["component"]["name"] = "HG-200"
        older = review.load()
        older["specVersion"] = "1.5"
        for source in [other, older]:
            result, _ = review.preview(deepcopy(source), "TEST")
            self.assertEqual(result, source)


if __name__ == "__main__":
    unittest.main()
