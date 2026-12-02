#!/usr/bin/env python3
"""Unit and E2E tests for scripts/produce_video.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCE_SCRIPT = ROOT / "scripts" / "produce_video.py"
SAMPLE_JSON = ROOT / "examples" / "sample_video.json"


class TestProduceVideo(unittest.TestCase):
    def test_dry_run_json(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out_mp4 = Path(td) / "demo.mp4"
            proc = subprocess.run(
                [sys.executable, str(PRODUCE_SCRIPT), str(SAMPLE_JSON), "-o", str(out_mp4), "--dry-run", "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            payload = json.loads(proc.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["plan"]["mode"], "dry_run")
            self.assertEqual(payload["plan"]["resolution"], "1080x1920")
            self.assertFalse(out_mp4.exists())

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg/ffprobe required")
    def test_real_render_and_overwrite_guard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            proj_path = td_path / "mini.json"
            out_mp4 = td_path / "mini_out.mp4"
            proj_path.write_text(
                json.dumps(
                    {
                        "title": "Mini Test",
                        "aspect_ratio": "16:9",
                        "fps": 24,
                        "target_lufs": -14.0,
                        "voice": {"engine": "sapi" if sys.platform == "win32" else "none", "rate": 2},
                        "burn_subtitles": False,
                        "scenes": [
                            {
                                "title": "Scene One",
                                "text": "Automated E2E verification",
                                "narration": "Test one.",
                                "duration": 1.2,
                                "bg_color": "#0F172A",
                                "text_color": "#FFFFFF",
                            },
                            {
                                "title": "Scene Two",
                                "text": "Ready for web",
                                "narration": "Test two.",
                                "duration": 1.2,
                                "bg_color": "#1E293B",
                                "text_color": "#38BDF8",
                            },
                        ],
                    }
                ),
                encoding="utf-8",
            )

            # 1. Real render
            proc = subprocess.run(
                [sys.executable, str(PRODUCE_SCRIPT), str(proj_path), "-o", str(out_mp4), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            res = json.loads(proc.stdout)
            self.assertTrue(res["ok"])
            self.assertTrue(res["verified"])
            self.assertTrue(out_mp4.exists())
            self.assertTrue(Path(res["output_srt"]).exists())
            self.assertTrue(Path(res["contact_sheet"]).exists())
            self.assertEqual(res["metrics"]["video"]["codec"], "h264")
            self.assertEqual(res["metrics"]["audio"]["codec"], "aac")
            self.assertGreater(res["metrics"]["duration_s"], 2.0)

            # 2. Non-destructive guard: must fail without --overwrite
            proc_dup = subprocess.run(
                [sys.executable, str(PRODUCE_SCRIPT), str(proj_path), "-o", str(out_mp4), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc_dup.returncode, 0)
            err = json.loads(proc_dup.stdout)
            self.assertFalse(err["ok"])
            self.assertEqual(err["error"]["kind"], "FileExistsError")

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg required")
    def test_shift_pitch_wav_preserves_duration(self) -> None:
        scripts_dir = str(ROOT / "scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        import produce_video

        ffmpeg_bin = shutil.which("ffmpeg")
        assert ffmpeg_bin is not None
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            src_wav = td_path / "in.wav"
            dst_wav = td_path / "out.wav"
            in_dur = produce_video.write_silence_wav(src_wav, 1.0, sample_rate=22050)
            out_dur = produce_video.shift_pitch_wav(src_wav, dst_wav, 0.94, ffmpeg_bin)
            self.assertTrue(dst_wav.exists())
            self.assertAlmostEqual(out_dur, in_dur, delta=in_dur * 0.05)

    def test_shift_pitch_wav_invalid_factor(self) -> None:
        scripts_dir = str(ROOT / "scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        import produce_video

        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            src_wav = td_path / "in.wav"
            dst_wav = td_path / "out.wav"
            produce_video.write_silence_wav(src_wav, 0.5, sample_rate=22050)
            with self.assertRaises(ValueError):
                produce_video.shift_pitch_wav(src_wav, dst_wav, 0.0, "ffmpeg")
            with self.assertRaises(ValueError):
                produce_video.shift_pitch_wav(src_wav, dst_wav, -0.5, "ffmpeg")
            with self.assertRaises(ValueError):
                produce_video.shift_pitch_wav(src_wav, dst_wav, 3.0, "ffmpeg")


if __name__ == "__main__":
    unittest.main()
