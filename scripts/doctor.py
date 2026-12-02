#!/usr/bin/env python3
"""Unified environment preflight (doctor) for Skill_Video_Audio.

Checks core runtime tools, environment overrides, and sibling source skill
folders in the parent workspace directory. Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = REPO_ROOT.parent

RUNTIME_TOOLS: list[dict[str, Any]] = [
    {"name": "python", "cmd": ["python", "--version"], "required": True},
    {"name": "ffmpeg", "cmd": ["ffmpeg", "-version"], "required": True},
    {"name": "ffprobe", "cmd": ["ffprobe", "-version"], "required": True},
    {"name": "node", "cmd": ["node", "--version"], "required": True},
    {"name": "npx", "cmd": ["npx", "--version"], "required": False},
    {"name": "magick", "cmd": ["magick", "--version"], "required": False},
    {"name": "blender", "cmd": ["blender", "--version"], "required": False},
    {"name": "git", "cmd": ["git", "--version"], "required": True},
    {"name": "graphify", "cmd": ["graphify", "--version"], "required": False},
]

SIBLING_SKILLS: list[dict[str, Any]] = [
    # video/
    {"folder": "hyperframes-skill-main", "domain": "video", "required": False},
    {"folder": "lemo-opuscar_IA-main", "domain": "video", "required": False},
    {"folder": "MoneyPrinterTurbo-main", "domain": "video", "required": False},
    {"folder": "remotion-ffmpeg-skill-main", "domain": "video", "required": False},
    {"folder": "remotion-motion-graphics-skill_IA-main", "domain": "video", "required": False},
    {"folder": "video-production-agent-main", "domain": "video", "required": False},
    # audio/
    {"folder": "audio-production-skill-main", "domain": "audio", "required": False},
    {"folder": "voice-enhance-skill-main", "domain": "audio", "required": False},
    {"folder": "dubbing-skill-main", "domain": "audio", "required": False},
    {"folder": "sound-design-skill-main", "domain": "audio", "required": False},
    {"folder": "transcription-skill-main", "domain": "audio", "required": False},
    {"folder": "diarization-skill-main", "domain": "audio", "required": False},
    {"folder": "media-analysis-skill-main", "domain": "audio", "required": False},
    {"folder": "model_600-main", "domain": "audio", "required": False},
    {"folder": "sw-audio-main", "domain": "audio", "required": False},
    {"folder": "voicebooth-main", "domain": "audio", "required": False},
    # video-editing/ (ffmpeg-skill_IA-main also covers audio side; counted once)
    {"folder": "ffmpeg-skill-main", "domain": "video-editing", "required": False},
    {"folder": "ffmpeg-skill_IA-main", "domain": "video-editing", "required": False},
    {"folder": "video-editing-skill-main", "domain": "video-editing", "required": False},
    {"folder": "color-grading-skill-main", "domain": "video-editing", "required": False},
    {"folder": "subtitle-skill-main", "domain": "video-editing", "required": False},
    {"folder": "slide-sync-skill-main", "domain": "video-editing", "required": False},
    {"folder": "nle-bridge-skill-main", "domain": "video-editing", "required": False},
    {"folder": "onchip-main", "domain": "video-editing", "required": False},
    # image-rendering/
    {"folder": "thumbnail-skill-main", "domain": "image-rendering", "required": False},
    {"folder": "imagemagick-skill-main", "domain": "image-rendering", "required": False},
    {"folder": "blender-skill-main", "domain": "image-rendering", "required": False},
    {"folder": "artifacts-skill-main", "domain": "image-rendering", "required": False},
    {"folder": "fresnel-main", "domain": "image-rendering", "required": False},
    {"folder": "hig-design-skill-main", "domain": "image-rendering", "required": False},
    {"folder": "stepcap-main", "domain": "image-rendering", "required": False},
]


def _first_line(text: str) -> str:
    for line in text.splitlines():
        cleaned = line.strip()
        if cleaned:
            return cleaned
    return ""


def check_tool(spec: dict[str, Any]) -> dict[str, Any]:
    name = spec["name"]
    required = bool(spec["required"])
    exe = shutil.which(name)
    if not exe:
        return {
            "name": name,
            "required": required,
            "status": "missing" if required else "optional",
            "available": False,
            "path": None,
            "version": None,
        }

    version: str | None = None
    try:
        proc = subprocess.run(
            [exe, *spec["cmd"][1:]],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
            check=False,
        )
        raw = proc.stdout or proc.stderr or ""
        version = _first_line(raw) or None
    except Exception:
        version = None

    return {
        "name": name,
        "required": required,
        "status": "ok",
        "available": True,
        "path": exe,
        "version": version,
    }


def check_siblings(workspace_root: Path) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for spec in SIBLING_SKILLS:
        folder_path = workspace_root / spec["folder"]
        exists = folder_path.is_dir()
        required = bool(spec["required"])
        status = "ok" if exists else ("missing" if required else "optional")
        results.append(
            {
                "folder": spec["folder"],
                "domain": spec["domain"],
                "required": required,
                "status": status,
                "present": exists,
                "path": str(folder_path) if exists else None,
            }
        )
    return results


def build_report(strict: bool) -> tuple[dict[str, Any], int]:
    tools = [check_tool(spec) for spec in RUNTIME_TOOLS]
    siblings = check_siblings(WORKSPACE_ROOT)

    env_vars = {
        "FFMPEG_SKILL_DIR": os.environ.get("FFMPEG_SKILL_DIR"),
        "BLENDER": os.environ.get("BLENDER"),
        "VOICE_ENHANCE_DFN_MODEL": os.environ.get("VOICE_ENHANCE_DFN_MODEL"),
        "SOUND_DESIGN_ACESTEP_CHECKPOINTS": os.environ.get("SOUND_DESIGN_ACESTEP_CHECKPOINTS"),
    }

    missing_required_tools = [t["name"] for t in tools if t["required"] and not t["available"]]
    present_tools = sum(1 for t in tools if t["available"])
    present_siblings = sum(1 for s in siblings if s["present"])

    core_ok = (REPO_ROOT / "SKILL.md").is_file() and (REPO_ROOT / "SKILL.es.md").is_file()
    strict_ok = core_ok and len(missing_required_tools) == 0

    exit_code = 0
    if not core_ok:
        exit_code = 1
    elif strict and not strict_ok:
        exit_code = 1

    report = {
        "ok": strict_ok if strict else core_ok,
        "strict": strict,
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
        },
        "repo_root": str(REPO_ROOT),
        "workspace_root": str(WORKSPACE_ROOT),
        "summary": {
            "tools_available": present_tools,
            "tools_total": len(tools),
            "missing_required_tools": missing_required_tools,
            "sibling_skills_present": present_siblings,
            "sibling_skills_total": len(siblings),
        },
        "env": env_vars,
        "tools": tools,
        "sibling_skills": siblings,
    }
    return report, exit_code


def print_human(report: dict[str, Any]) -> None:
    print("Skill_Video_Audio Doctor")
    print("=" * 60)
    plat = report["platform"]
    print(f"Platform : {plat['system']} {plat['release']} (Python {plat['python']})")
    print(f"Repo     : {report['repo_root']}")
    print(f"Workspace: {report['workspace_root']}")
    print()

    print("Runtime Tools:")
    for t in report["tools"]:
        tag = t["status"].upper().ljust(8)
        req = "required" if t["required"] else "optional"
        ver = f" — {t['version']}" if t["version"] else ""
        print(f"  [{tag}] {t['name']:<10} ({req}){ver}")
    print()

    s = report["summary"]
    print(
        f"Sibling Source Skills: {s['sibling_skills_present']}/{s['sibling_skills_total']} present"
    )
    for item in report["sibling_skills"]:
        tag = item["status"].upper().ljust(8)
        print(f"  [{tag}] {item['folder']:<42} ({item['domain']})")
    print()

    if s["missing_required_tools"]:
        print(
            "Warning: missing required tools: "
            + ", ".join(s["missing_required_tools"])
        )
    status_label = "PASS" if report["ok"] else "FAIL"
    mode = "strict" if report["strict"] else "standard"
    print(f"Result ({mode}): {status_label}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Unified preflight doctor for Skill_Video_Audio."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON report.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if any required runtime tool is missing.",
    )
    args = parser.parse_args(argv)

    report, exit_code = build_report(strict=args.strict)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human(report)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
