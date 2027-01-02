"""Check the local automation exercise and its comparison contract."""

import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

import automation_lab as lab

EXPECTED = [
    499,
    499,
    0,
    0,
    "ValueError",
    "TypeError",
    "TypeError",
    "TypeError",
    "TypeError",
    0,
]


class AutomationLab(unittest.TestCase):
    def test_shipment_batch(self):
        expected = {
            "a": {"draft_fee_cents": 499, "policy": "S1"},
            "b": {"draft_fee_cents": 0, "policy": "S1"},
            "c": {"hold": "Conflicting payloads"},
            "d": {"hold": "TypeError"},
            "e": {"hold": "Unknown policy"},
        }
        self.assertEqual(lab.review_batch(lab.EVENTS), expected)
        self.assertEqual(lab.review_batch(reversed(lab.EVENTS)), expected)

    def test_no_implicit_conversions_or_conflict_recovery(self):
        for cents, duplicate in ((1, True), (5000, 5000.0)):
            first = ("x", "S1", cents)
            records = [first, ("x", "S1", duplicate), first]
            self.assertEqual(
                lab.review_batch(records)["x"], {"hold": "Conflicting payloads"}
            )
        with self.assertRaises(ValueError):
            lab.review_batch([(" ", "S1", 100)])

    def test_type_sensitive_comparison(self):
        self.assertEqual(lab.compare_port(EXPECTED), [])
        for wrong in (False, 0.0, 499, "0"):
            changed = EXPECTED.copy()
            changed[2] = wrong
            self.assertEqual([diff["index"] for diff in lab.compare_port(changed)], [2])
        for malformed in (EXPECTED[:-1], EXPECTED + [0], {}):
            with self.assertRaises(ValueError):
                lab.compare_port(malformed)

    def test_cli_status_for_a_saved_result(self):
        with TemporaryDirectory() as temp, redirect_stdout(io.StringIO()):
            path = Path(temp) / "result.json"
            for first, code in ((499, 0), (0, 1)):
                path.write_text(json.dumps([first, *EXPECTED[1:]]), encoding="utf8")
                self.assertEqual(lab.main(["--compare", str(path)]), code)
