#!/usr/bin/env python3
"""Unit and integration tests for the Remotion engine in scripts/produce_video.py."""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCE_SCRIPT = ROOT / "scripts" / "produce_video.py"
IF_CPP_JSON = ROOT / "examples" / "if_cpp_reel.json"
DEFAULT_EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def _load_produce_module():
    spec = importlib.util.spec_from_file_location("produce_video", PRODUCE_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _has_edge() -> bool:
    override = os.environ.get("SKILL_VA_BROWSER", "").strip()
    if override:
        return Path(override).exists()
    return DEFAULT_EDGE.exists()


class TestRemotionEngine(unittest.TestCase):
    def test_build_remotion_props_shape_and_frames(self) -> None:
        mod = _load_produce_module()
        scenes = [
            {
                "title": "Intro",
                "text": "Line 1\nLine 2",
                "bg_color": "#0F172A",
                "text_color": "#F8FAFC",
            },
            {
                "title": "Code",
                "text": "if (x > 0) {\n    return 1;\n}",
                "bg_color": "#1E293B",
                "text_color": "#38BDF8",
            },
        ]
        durations = [2.0, 3.333]
        props = mod.build_remotion_props(scenes, durations, width=1080, height=1920, fps=30)

        self.assertEqual(props["width"], 1080)
        self.assertEqual(props["height"], 1920)
        self.assertEqual(props["fps"], 30)
        self.assertEqual(props["style"], "default")
        self.assertEqual(len(props["scenes"]), 2)
        self.assertEqual(props["scenes"][0]["title"], "Intro")
        self.assertEqual(props["scenes"][0]["durationFrames"], 60)
        self.assertEqual(props["scenes"][1]["durationFrames"], 100)

        styled_props = mod.build_remotion_props(
            scenes, durations, width=1080, height=1920, fps=30, style="flat-vector"
        )
        self.assertEqual(styled_props["style"], "flat-vector")

    def test_dry_run_reports_remotion_engine(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_mp4 = Path(td) / "remotion_dry.mp4"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(PRODUCE_SCRIPT),
                    str(IF_CPP_JSON),
                    "-o",
                    str(out_mp4),
                    "--engine",
                    "remotion",
                    "--style",
                    "flat-vector",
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
            self.assertEqual(payload["plan"]["engine"], "remotion")
            self.assertEqual(payload["plan"]["style"], "flat-vector")
            self.assertFalse(out_mp4.exists())

    def test_integration_render_if_cpp_reel_remotion(self) -> None:
        if not (shutil.which("npx") and shutil.which("ffmpeg") and shutil.which("ffprobe") and _has_edge()):
            self.skipTest("npx, ffmpeg, ffprobe, and Microsoft Edge are required for Remotion integration test")
        if not (ROOT / "remotion-engine" / "node_modules").exists():
            self.skipTest("remotion-engine/node_modules not installed")

        out_dir = ROOT / "out"
        out_dir.mkdir(parents=True, exist_ok=True)
        ffmpeg_mp4 = out_dir / "if_cpp_reel.mp4"
        remotion_mp4 = out_dir / "if_cpp_reel_remotion.mp4"

        mod = _load_produce_module()
        ffprobe_bin = shutil.which("ffprobe")
        assert ffprobe_bin is not None

        if not ffmpeg_mp4.exists():
            proc_ff = subprocess.run(
                [
                    sys.executable,
                    str(PRODUCE_SCRIPT),
                    str(IF_CPP_JSON),
                    "-o",
                    str(ffmpeg_mp4),
                    "--engine",
                    "ffmpeg",
                    "--overwrite",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_ff.returncode, 0, msg=proc_ff.stderr)
        ff_metrics = mod.probe_media(ffmpeg_mp4, ffprobe_bin)

        proc_rem = subprocess.run(
            [
                sys.executable,
                str(PRODUCE_SCRIPT),
                str(IF_CPP_JSON),
                "-o",
                str(remotion_mp4),
                "--engine",
                "remotion",
                "--overwrite",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_rem.returncode, 0, msg=proc_rem.stderr)
        payload = json.loads(proc_rem.stdout)
        self.assertTrue(payload["ok"])
        self.assertTrue(payload["verified"])

        metrics = payload["metrics"]
        self.assertEqual(metrics["video"]["width"], 1080)
        self.assertEqual(metrics["video"]["height"], 1920)
        self.assertEqual(metrics["video"]["codec"], "h264")
        self.assertEqual(metrics["video"]["pix_fmt"], "yuv420p")
        self.assertEqual(metrics["audio"]["codec"], "aac")
        self.assertEqual(str(metrics["audio"]["sample_rate"]), "48000")
        self.assertLessEqual(
            abs(float(metrics["duration_s"]) - float(ff_metrics["duration_s"])),
            1.0,
        )


if __name__ == "__main__":
    unittest.main()
