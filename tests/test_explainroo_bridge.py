#!/usr/bin/env python3
"""Unit tests for the explainroo bridge in scripts/produce_video.py."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCE_SCRIPT = ROOT / "scripts" / "produce_video.py"
EXAMPLE_JSON = ROOT / "examples" / "assignment_operators_explainroo.json"


def _load_produce_module():
    spec = importlib.util.spec_from_file_location("produce_video", PRODUCE_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestExplainrooBridge(unittest.TestCase):
    def test_build_explainroo_project_files_shape(self) -> None:
        mod = _load_produce_module()
        project = {
            "title": "Demo",
            "language": "es",
            "voice": {"voice_name": "ef_dora"},
            "explainroo": {"theme": "studio", "watermark": False, "target_seconds": 30},
        }
        scenes = [
            {
                "title": "Intro",
                "text": "",
                "narration": "Hola mundo.",
                "duration": 5.0,
            },
            {
                "title": "Código",
                "text": "int x = 1;",
                "narration": "Asignamos uno.",
                "duration": 8.0,
            },
        ]
        files = mod.build_explainroo_project_files(project, scenes, "9:16")
        self.assertIn("script.md", files)
        self.assertIn("scenes.js", files)
        self.assertIn("video.json", files)
        self.assertIn("# Demo", files["script.md"])
        self.assertIn("Hola mundo.", files["script.md"])
        self.assertIn("export default", files["scenes.js"])
        self.assertIn("s.code(", files["scenes.js"])
        video = json.loads(files["video.json"])
        self.assertEqual(video["language"], "es")
        self.assertEqual(video["size"], "9:16")
        self.assertEqual(video["voice"], "ef_dora")
        self.assertFalse(video["watermark"])
        self.assertEqual(video["targetSeconds"], 30)

    def test_write_explainroo_project_creates_files(self) -> None:
        mod = _load_produce_module()
        project = json.loads(EXAMPLE_JSON.read_text(encoding="utf-8"))
        scenes = project["scenes"]
        with tempfile.TemporaryDirectory() as td:
            out = mod.write_explainroo_project(project, scenes, "9:16", Path(td) / "proj")
            self.assertTrue((out / "script.md").exists())
            self.assertTrue((out / "scenes.js").exists())
            self.assertTrue((out / "video.json").exists())
            script = (out / "script.md").read_text(encoding="utf-8")
            self.assertIn("operadores de asignación", script.lower())

    def test_dry_run_reports_explainroo_engine(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_mp4 = Path(td) / "er_dry.mp4"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(PRODUCE_SCRIPT),
                    str(EXAMPLE_JSON),
                    "-o",
                    str(out_mp4),
                    "--engine",
                    "explainroo",
                    "--dry-run",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["plan"]["mode"], "dry_run")
            self.assertEqual(payload["plan"]["engine"], "explainroo")
            self.assertEqual(payload["plan"]["voice_engine"], "kokoro")
            self.assertFalse(out_mp4.exists())


if __name__ == "__main__":
    unittest.main()
