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

    def test_superseded_xroar_ai_fix_accepts_newer_package(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            fixes_dir = home / "scripts/cocopi-fixes"
            fixes_dir.mkdir(parents=True)
            old_script = fixes_dir / "update-xroar-ai.sh"
            mid_script = fixes_dir / "update-xroar-ai-cocosdc.sh"
            prev_script = fixes_dir / "update-xroar-ai-sdcx83.sh"
            prev2_script = fixes_dir / "update-xroar-ai-cocoio-close.sh"
            new_script = fixes_dir / "update-xroar-ai-sdc2-parity.sh"
            old_script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then exit 1; fi\nexit 0\n')
            mid_script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then exit 1; fi\nexit 0\n')
            prev_script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then exit 1; fi\nexit 0\n')
            prev2_script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then exit 1; fi\nexit 0\n')
            new_script.write_text('#!/bin/bash\nif [[ ${1:-} == --check ]]; then exit 0; fi\nexit 0\n')
            release = {
                "sequence": 2027010101,
                "name": "fixture",
                "payloads": {},
                "fixes": [
                    {
                        "id": "fix-20261227-01",
                        "script": str(old_script.relative_to(home)),
                        "description": "old xroar-ai fixture",
                        "sha256": hashlib.sha256(old_script.read_bytes()).hexdigest(),
                    },
                    {
                        "id": "fix-20261227-03",
                        "script": str(mid_script.relative_to(home)),
                        "description": "cocosdc xroar-ai fixture",
                        "sha256": hashlib.sha256(mid_script.read_bytes()).hexdigest(),
                    },
                    {
                        "id": "fix-20261227-05",
                        "script": str(prev_script.relative_to(home)),
                        "description": "sdcx83 xroar-ai fixture",
                        "sha256": hashlib.sha256(prev_script.read_bytes()).hexdigest(),
                    },
                    {
                        "id": "fix-20261230-01",
                        "script": str(prev2_script.relative_to(home)),
                        "description": "cocoio-close xroar-ai fixture",
                        "sha256": hashlib.sha256(prev2_script.read_bytes()).hexdigest(),
                    },
                    {
                        "id": "fix-20270101-01",
                        "script": str(new_script.relative_to(home)),
                        "description": "new xroar-ai fixture",
                        "sha256": hashlib.sha256(new_script.read_bytes()).hexdigest(),
                    },
                ],
            }
            (home / "update").mkdir(parents=True)
            (home / "update/cocopi-fixes.txt").write_text("fix-20261227-01\nfix-20261227-03\nfix-20261227-05\nfix-20261230-01\n")
            with patch.dict(os.environ, HOME=str(home)):
                u.apply_fixes(home, release)
            self.assertEqual(
                (home / "update/cocopi-fixes.txt").read_text().splitlines(),
                ["fix-20261227-01", "fix-20261227-03", "fix-20261227-05", "fix-20261230-01", "fix-20270101-01"],
            )


if __name__ == "__main__": unittest.main()
