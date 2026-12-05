#!/usr/bin/env python3
"""Unit tests for scripts/voicestudio_client.py (no live app required)."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
CLIENT = ROOT / "scripts" / "voicestudio_client.py"


def _load_client():
    spec = importlib.util.spec_from_file_location("voicestudio_client", CLIENT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestVoiceStudioClient(unittest.TestCase):
    def test_health_parses_json(self) -> None:
        mod = _load_client()
        payload = json.dumps({"status": "ok", "version": "0.5.0"}).encode("utf-8")
        with mock.patch.object(mod, "_request", return_value=(200, payload, "application/json")):
            info = mod.health()
        self.assertEqual(info["status"], "ok")
        self.assertEqual(info["version"], "0.5.0")

    def test_synthesize_speech_writes_bytes(self) -> None:
        mod = _load_client()
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "out.wav"
            fake = b"RIFF....WAVEfmt "
            with mock.patch.object(mod, "_request", return_value=(200, fake, "audio/wav")):
                path = mod.synthesize_speech("hola", out, voice="default", language="es")
            self.assertEqual(path.read_bytes(), fake)

    def test_synthesize_requires_text(self) -> None:
        mod = _load_client()
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                mod.synthesize_speech("  ", Path(td) / "x.wav")


if __name__ == "__main__":
    unittest.main()
