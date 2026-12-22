import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("updater", Path(__file__).resolve().parents[1] / "update-cocopi.py")
u = importlib.util.module_from_spec(spec); spec.loader.exec_module(u)


class LegacyFixChecks(unittest.TestCase):
    def test_legacy_runs_once_without_check_probes(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            script = home / "scripts/cocopi-fixes/install-coco-utils.sh"
            script.parent.mkdir(parents=True)
            script.write_text('#!/bin/bash\necho "${1:-install}" >> "$HOME/calls"\n')
            release = {"sequence": 2026122201, "name": "fixture", "payloads": {}, "fixes": [{
                "id": "fix-20261218-01", "script": str(script.relative_to(home)),
                "description": "legacy fixture", "sha256": hashlib.sha256(script.read_bytes()).hexdigest()}]}
            with patch.dict(os.environ, HOME=str(home)):
                u.apply_fixes(home, release)
                u.apply_fixes(home, release)
            self.assertEqual((home / "calls").read_text().splitlines(), ["install"])
            self.assertEqual((home / "update/cocopi-fixes.txt").read_text().splitlines(), ["fix-20261218-01"])

    def test_normal_fix_keeps_check_and_postcheck(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp); script = home / "scripts/cocopi-fixes/new.sh"
            script.parent.mkdir(parents=True)
            script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then test -f "$HOME/done"; else touch "$HOME/done"; fi\n')
            release = {"sequence": 2026122201, "name": "fixture", "payloads": {}, "fixes": [{
                "id": "fix-20261222-01", "script": str(script.relative_to(home)),
                "description": "normal fixture", "sha256": hashlib.sha256(script.read_bytes()).hexdigest()}]}
            with patch.dict(os.environ, HOME=str(home)):
                u.apply_fixes(home, release); u.apply_fixes(home, release)
            self.assertTrue((home / "done").exists())
            events = [json.loads(s) for s in (home / "update/cocopi-updates.jsonl").read_text().splitlines()]
            self.assertEqual(len(events), 1)


if __name__ == "__main__": unittest.main()
