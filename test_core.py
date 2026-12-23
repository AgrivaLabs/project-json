import json
from pathlib import Path
import tempfile
import unittest

from forensic_triage.core import analyze, check_manifest, parse_events

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence" / "auth_events.jsonl"
MANIFEST = ROOT / "evidence" / "manifest.json"


def load_records():
    return [json.loads(line) for line in EVIDENCE.read_text(encoding="utf-8").splitlines()]


def parsed(records):
    return parse_events("\n".join(json.dumps(r) for r in records).encode())


class TriageTests(unittest.TestCase):
    def test_verified_sample(self):
        data, digest = check_manifest(EVIDENCE, MANIFEST)
        events = parse_events(data)
        alerts = analyze(events)
        self.assertEqual(len(events), 9)
        self.assertEqual(len(digest), 64)
        self.assertEqual([a["rule_id"] for a in alerts], ["FT-001", "FT-002"])
        self.assertEqual(alerts[0]["evidence_ids"], ["E001", "E002", "E003", "E004"])
        self.assertEqual(alerts[1]["evidence_ids"], ["E004", "E005"])

    def test_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            modified = Path(tmp) / EVIDENCE.name
            modified.write_bytes(EVIDENCE.read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                check_manifest(modified, MANIFEST)

    def test_order_independence(self):
        events = load_records()
        self.assertEqual(analyze(parsed(events)), analyze(parsed(events[::-1])))

    def test_duplicate_id_rejected(self):
        events = load_records()
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parsed(events + [events[0]])

    def test_naive_timestamp_rejected(self):
        events = load_records()
        events[0]["timestamp"] = "2026-01-15T10:00:00"
        with self.assertRaisesRegex(ValueError, "timezone"):
            parsed(events)

    def test_missing_field_rejected(self):
        events = load_records()
        del events[0]["user"]
        with self.assertRaisesRegex(ValueError, "required fields"):
            parsed(events)

    def test_outside_window(self):
        events = load_records()[:5]
        events[3]["timestamp"] = "2026-01-15T10:13:00Z"
        self.assertEqual(analyze(parsed(events)), [])

    def test_different_source_not_correlated(self):
        events = load_records()[:5]
        events[3]["source"] = "203.0.113.9"
        self.assertEqual(analyze(parsed(events)), [])

    def test_followup_outside_window(self):
        events = load_records()[:5]
        events[4]["timestamp"] = "2026-01-15T10:20:00Z"
        self.assertEqual([a["rule_id"] for a in analyze(parsed(events))], ["FT-001"])

    def test_benign_sequence_not_flagged(self):
        self.assertEqual(analyze(parsed(load_records()[5:])), [])

    def test_exact_window_included(self):
        events = load_records()[:4]
        events[3]["timestamp"] = "2026-01-15T10:10:00Z"
        self.assertEqual([a["rule_id"] for a in analyze(parsed(events))], ["FT-001"])

    def test_equal_timestamp_not_assumed_prior(self):
        events = load_records()[:4]
        events[2]["timestamp"] = events[3]["timestamp"]
        self.assertEqual(analyze(parsed(events)), [])


if __name__ == "__main__":
    unittest.main()
