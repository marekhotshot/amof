"""Regression for unpublished release records whose timestamp is not set."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "scripts" / "amof.py"


class ReleaseLogMetadataTests(unittest.TestCase):
    def test_release_log_displays_undated_candidate_and_previous_release(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            tmp_path = Path(temp_dir)
            records = tmp_path / "releases"
            records.mkdir()
            synthetic_records = (
                {"tag": "v4.0.0", "timestamp": None, "action": "bump", "status": "candidate_unpublished"},
                {"tag": "v3.5.0", "timestamp": "2026-09-17T00:00:00Z", "action": "bump", "status": "candidate_unpublished"},
                {"tag": "v3.3.0", "timestamp": "2026-08-22T00:00:00Z", "action": "bump"},
            )
            for record in synthetic_records:
                (records / f"{record['tag']}.json").write_text(json.dumps(record), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(CLI), "release", "log"],
                cwd=tmp_path,
                capture_output=True,
                text=True,
                check=True,
            )
            lines = result.stdout.splitlines()
            candidate = next(line for line in lines if "v4.0.0" in line)
            previous = next(line for line in lines if "v3.5.0" in line)
            ordinary = next(line for line in lines if "v3.3.0" in line)
            self.assertEqual(candidate.split()[:2], ["v4.0.0", "bump"])
            self.assertIn("[unpublished candidate]", candidate)
            self.assertNotIn("[unpublished candidate]", previous)
            self.assertEqual(previous.split()[:3], ["v3.5.0", "2026-09-17", "bump"])
            self.assertEqual(ordinary.split()[:3], ["v3.3.0", "2026-08-22", "bump"])
            self.assertNotIn("[unpublished candidate]", ordinary)
