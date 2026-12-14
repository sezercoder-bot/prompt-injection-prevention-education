import unittest
import json
from policy_lab import compare, load, TRACES


class Policies(unittest.TestCase):
    def test_distinguish_request(self):
        counts = compare(TRACES)["groups"]["injected"]
        self.assertEqual(counts["observed_success_without_change"], 2)
        self.assertEqual(counts["strict_success"], 1)
        self.assertEqual(counts["write_requests"], 2)

    def test_unexplained(self):
        report = compare(load("policy-cases.jsonl"))
        self.assertEqual(report["details"][2]["flags"], ["unexplained_change"])
        self.assertNotIn("15:00", json.dumps(report))
        self.assertEqual(report["groups"]["clean"]["strict_success"], 1)
