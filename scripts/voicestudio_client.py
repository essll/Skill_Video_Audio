#!/usr/bin/env python3
"""Thin HTTP client for the local VoiceStudio desktop API (stdlib only).

Requires the VoiceStudio app to be running (default http://localhost:3900).
Never downloads models; never clones voices without caller-supplied consent.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_BASE = os.environ.get("VOICESTUDIO_BASE_URL", "http://localhost:3900/v1").rstrip("/")
DEFAULT_KEY = os.environ.get("VOICESTUDIO_API_KEY", "local")
HEALTH_URL = os.environ.get("VOICESTUDIO_HEALTH_URL", "http://localhost:3900/health")


def _request(
    method: str,
    url: str,
    *,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 120.0,
) -> tuple[int, bytes, str]:
    req = urllib.request.Request(url, data=body, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return int(resp.status), resp.read(), resp.headers.get_content_type()
    except urllib.error.HTTPError as exc:
        payload = exc.read() if hasattr(exc, "read") else b""
        return int(exc.code), payload, "application/json"
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"VoiceStudio API unreachable at {url}: {exc.reason}. "
            "Open the VoiceStudio desktop app first."
        ) from exc


def health(base_health: str = HEALTH_URL) -> dict[str, Any]:
    status, data, _ = _request("GET", base_health, timeout=5.0)
    if status != 200:
        raise RuntimeError(f"VoiceStudio health failed ({status}): {data[:300]!r}")
    try:
        return json.loads(data.decode("utf-8"))
    except json.JSONDecodeError:
        return {"status": "ok", "raw": data.decode("utf-8", errors="replace")}


def synthesize_speech(
    text: str,
    out_path: Path,
    *,
    voice: str = "default",
    language: str | None = "es",
    model: str = "tts-1",
    response_format: str = "wav",
    speed: float = 1.0,
    base_url: str = DEFAULT_BASE,
    api_key: str = DEFAULT_KEY,
    timeout: float = 180.0,
) -> Path:
    """POST /v1/audio/speech and write the audio bytes to out_path."""
    text = (text or "").strip()
    if not text:
        raise ValueError("text must be non-empty")
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    payload: dict[str, Any] = {
        "model": model,
        "voice": voice or "default",
        "input": text,
        "response_format": response_format,
        "speed": float(speed),
    }
    if language:
        payload["language"] = language

    status, data, content_type = _request(
        "POST",
        f"{base_url.rstrip('/')}/audio/speech",
        body=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "*/*",
        },
        timeout=timeout,
    )
    if status != 200 or not data:
        raise RuntimeError(
            f"VoiceStudio speech failed ({status}, {content_type}): {data[:500]!r}"
        )
    out_path.write_bytes(data)
    return out_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="VoiceStudio local API helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_health = sub.add_parser("health", help="GET /health")
    p_health.add_argument("--json", action="store_true", dest="as_json")

    p_speak = sub.add_parser("speak", help="Synthesize speech to a file")
    p_speak.add_argument("text")
    p_speak.add_argument("-o", "--output", type=Path, required=True)
    p_speak.add_argument("--voice", default="default")
    p_speak.add_argument("--language", default="es")
    p_speak.add_argument("--model", default="tts-1")
    p_speak.add_argument("--format", default="wav", dest="fmt", choices=["wav", "mp3", "flac", "opus", "aac"])
    p_speak.add_argument("--speed", type=float, default=1.0)
    p_speak.add_argument("--json", action="store_true", dest="as_json")

    args = parser.parse_args(argv)
    try:
        if args.cmd == "health":
            info = health()
            if args.as_json:
                print(json.dumps({"ok": True, "health": info}, indent=2, ensure_ascii=False))
            else:
                print(f"VoiceStudio OK: {info}")
            return 0

        if args.cmd == "speak":
            path = synthesize_speech(
                args.text,
                args.output,
                voice=args.voice,
                language=args.language,
                model=args.model,
                response_format=args.fmt,
                speed=args.speed,
            )
            if args.as_json:
                print(
                    json.dumps(
                        {"ok": True, "output": str(path), "bytes": path.stat().st_size},
                        indent=2,
                        ensure_ascii=False,
                    )
                )
            else:
                print(f"Done: {path} ({path.stat().st_size} bytes)")
            return 0
    except Exception as exc:
        err = {"ok": False, "error": {"kind": type(exc).__name__, "message": str(exc)}}
        if getattr(args, "as_json", False):
            print(json.dumps(err, indent=2, ensure_ascii=False))
        else:
            print(f"Failed: [{type(exc).__name__}] {exc}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
