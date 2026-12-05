#!/usr/bin/env python3
"""Portable installer for skill-video-audio.

Copies a clean, self-contained version of Skill_Video_Audio (excluding internal
project docs, graphify caches, and tests) into any Agent Skills directory
(default: ~/.agents/skills/skill-video-audio).
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

SOURCE_ROOT = Path(__file__).resolve().parent.parent

PORTABLE_ITEMS = [
    "SKILL.md",
    "SKILL.es.md",
    "README.md",
    "plantilla.md",
    "video",
    "audio",
    "video-editing",
    "image-rendering",
    "scripts",
    "examples",
    "remotion-engine",
    "explainroo-bridge",
    "hyperframes-bridge",
    "voicestudio-bridge",
]


def ignore_junk(_directory: str, names: list[str]) -> set[str]:
    return {
        n
        for n in names
        if n in {"__pycache__", ".pytest_cache", ".DS_Store", "node_modules", "out"}
        or n.endswith(".pyc")
    }


def install_skill(target_dir: Path, force: bool = False) -> dict[str, object]:
    target_dir = target_dir.expanduser().resolve()
    if target_dir.exists():
        if not force:
            raise FileExistsError(
                f"Target already exists: {target_dir}. Pass --force to replace it."
            )
        shutil.rmtree(target_dir)

    target_dir.mkdir(parents=True, exist_ok=True)
    copied: list[str] = []

    for item in PORTABLE_ITEMS:
        src = SOURCE_ROOT / item
        dst = target_dir / item
        if not src.exists():
            continue
        if src.is_dir():
            shutil.copytree(src, dst, ignore=ignore_junk)
        else:
            shutil.copy2(src, dst)
        copied.append(item)

    return {
        "ok": True,
        "source": str(SOURCE_ROOT),
        "target": str(target_dir),
        "copied_items": copied,
        "skill_md": str(target_dir / "SKILL.md"),
    }


def main(argv: list[str] | None = None) -> int:
    default_target = Path.home() / ".agents" / "skills" / "skill-video-audio"
    parser = argparse.ArgumentParser(
        description="Install skill-video-audio into Cursor or any Agent Skills directory."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=default_target,
        help=f"Target skill directory (default: {default_target})",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite target if it already exists.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")
    args = parser.parse_args(argv)

    try:
        result = install_skill(args.target, force=args.force)
    except Exception as exc:
        if args.as_json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False))
        else:
            print(f"Failed: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Installed skill-video-audio -> {result['target']}")
        print(f"Entrypoint: {result['skill_md']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
