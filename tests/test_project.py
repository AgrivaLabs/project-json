import base64
import json
import re
import tempfile
import unittest
from pathlib import Path

from command_center import LAB, render
from tools.log_threat_analyzer import JsonThreatAnalyzer


class ProjectTests(unittest.TestCase):
    def test_keyword(self):
        self.assertIn("[ALERT]", JsonThreatAnalyzer().analyze_log("FAILED LOGIN"))

    def test_empty(self):
        self.assertIn("[ERROR]", JsonThreatAnalyzer().analyze_log(""))

    def test_neutral(self):
        self.assertIn("[OK]", JsonThreatAnalyzer().analyze_log("session ended"))

    def test_exports(self):
        page = render(LAB / "evidence")
        encoded = re.findall(r'base64,([^"]+)', page)
        report, markdown = [base64.b64decode(item).decode() for item in encoded]
        reference = LAB / "examples/reproduced/report.json"
        self.assertEqual(json.loads(report), json.loads(reference.read_bytes()))
        self.assertIn("FT-002", markdown)
        self.assertEqual(page.count('class="linked"'), 5)

    def test_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            manifest = LAB / "evidence/manifest.json"
            (path / manifest.name).write_bytes(manifest.read_bytes())
            (path / "auth_events.jsonl").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                render(path)
