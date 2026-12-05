#!/usr/bin/env python3
"""Unit tests for the HyperFrames bridge in scripts/produce_video.py."""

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
IF_CPP_JSON = ROOT / "examples" / "if_cpp_reel.json"


def _load_produce_module():
    spec = importlib.util.spec_from_file_location("produce_video", PRODUCE_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestHyperframesBridge(unittest.TestCase):
    def test_build_hyperframes_html_shape(self) -> None:
        mod = _load_produce_module()
        scenes = [
            {"title": "Intro", "text": "", "bg_color": "#0F172A", "text_color": "#FFF"},
            {"title": "Code", "text": "int x = 1;", "bg_color": "#111", "text_color": "#0FF"},
        ]
        html = mod.build_hyperframes_html(scenes, [2.0, 3.5], 1080, 1920, 30, title="Demo")
        self.assertIn('data-composition-id="reel"', html)
        self.assertIn('data-width="1080"', html)
        self.assertIn('data-height="1920"', html)
        self.assertIn('data-duration="5.500"', html)
        self.assertIn("Intro", html)
        self.assertIn("int x = 1;", html)
        self.assertIn('data-start="2.000"', html)

    def test_write_hyperframes_project(self) -> None:
        mod = _load_produce_module()
        with tempfile.TemporaryDirectory() as td:
            index = mod.write_hyperframes_project(
                [{"title": "A", "text": "hi"}],
                [1.5],
                1080,
                1920,
                30,
                Path(td) / "proj",
            )
            self.assertTrue(index.exists())
            self.assertEqual(index.name, "index.html")

    def test_dry_run_reports_hyperframes_engine(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_mp4 = Path(td) / "hf_dry.mp4"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(PRODUCE_SCRIPT),
                    str(IF_CPP_JSON),
                    "-o",
                    str(out_mp4),
                    "--engine",
                    "hyperframes",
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
            self.assertEqual(payload["plan"]["engine"], "hyperframes")
            self.assertFalse(out_mp4.exists())


if __name__ == "__main__":
    unittest.main()
