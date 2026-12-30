import unittest
from pathlib import Path

import review


LIGHT = "Smart Light X1 1.2.1"
GATEWAY = "Home Gateway G1 3.0.0"


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = review.load()

    def states(self, product, use_confirmation=True):
        replies, _ = review.prepare_replies(self.data)
        history = review.replay(self.data, replies, use_confirmation)[product]
        return [state for state, reason in history]

    def test_same_revision_separate_recipients(self):
        replies, skipped = review.prepare_replies(self.data)
        self.assertEqual(replies, {
            "R1": {"to": "Demo Devices Ltd.", "reference": "DEMO-W2-07 rev 1"},
            "R2": {"to": "Atlas Controls", "reference": "DEMO-W2-07 rev 1"},
        })
        self.assertIn("W2-231", skipped["R3"])
        self.assertEqual(skipped["R4"], "no authorization")

    def test_unpublished_statement_is_not_shared(self):
        self.data["statement"]["published"] = False
        self.assertEqual(review.prepare_replies(self.data)[0], {})
        self.assertEqual(self.states(LIGHT), ["Investigating"])

    def test_another_oems_reply_does_not_count(self):
        self.data["authorized_oems"] = ["Atlas Controls"]
        self.assertEqual(self.states(LIGHT), ["Investigating"])

    def test_withdrawal_keeps_the_confirmed_decision_in_history(self):
        self.assertEqual(self.states(LIGHT), ["Closed", "Reopened"])

    def test_without_confirmation_nothing_reopens(self):
        self.assertEqual(self.states(LIGHT, False), ["Awaiting review", "Investigating"])

    def test_confirmation_must_reference_this_revision(self):
        self.data["review"]["closure_confirmed_by_oem"][LIGHT] = 99
        self.assertEqual(self.states(LIGHT)[0], "Awaiting review")

    def test_affected_status_or_missing_reason_blocks_closure(self):
        for field, value in (("status", "affected"), ("reason", "")):
            with self.subTest(field=field):
                self.data = review.load()
                self.data["statement"][field] = value
                self.assertEqual(self.states(LIGHT)[0], "Investigating")

    def test_uncovered_copy_blocks_even_a_recorded_confirmation(self):
        self.data["review"]["closure_confirmed_by_oem"][GATEWAY] = 1
        self.assertEqual(self.states(GATEWAY), ["Investigating", "Investigating"])

    def test_missing_or_different_build_cannot_close(self):
        for sources in ([], ["W2-231"]):
            with self.subTest(sources=sources):
                self.data["review"]["sdk_sources"][LIGHT] = sources
                self.assertEqual(self.states(LIGHT), ["Investigating"])

    def test_unrelated_withdrawal_does_not_reopen(self):
        self.data["withdrawal"]["withdraws"] = 99
        self.assertEqual(self.states(LIGHT), ["Closed"])

    def test_default_output_matches_example(self):
        expected = Path(__file__).with_name("expected.txt").read_text(encoding="utf-8")
        self.assertEqual(review.report(self.data) + "\n", expected)
