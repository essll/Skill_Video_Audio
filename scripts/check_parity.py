#!/usr/bin/env python3
"""Bilingual parity validator for Skill_Video_Audio (SKILL.md <-> SKILL.es.md).

Validates all 6 EN/ES pairs (root, video/, audio/, video-editing/, image-rendering/, guion-video/):
- Both files exist and are valid UTF-8.
- YAML frontmatter exists in both and `name` matches.
- Heading count and heading levels (#, ##, ###, ...) match between EN and ES.
- Relative markdown links resolve to existing files.

Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent

PAIRS: list[tuple[str, str, str]] = [
    ("root", "SKILL.md", "SKILL.es.md"),
    ("video", "video/SKILL.md", "video/SKILL.es.md"),
    ("audio", "audio/SKILL.md", "audio/SKILL.es.md"),
    ("video-editing", "video-editing/SKILL.md", "video-editing/SKILL.es.md"),
    ("image-rendering", "image-rendering/SKILL.md", "image-rendering/SKILL.es.md"),
    ("guion-video", "guion-video/SKILL.md", "guion-video/SKILL.es.md"),
]

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def read_utf8(path: Path) -> tuple[str | None, str | None]:
    if not path.is_file():
        return None, f"Missing file: {path}"
    try:
        return path.read_text(encoding="utf-8"), None
    except UnicodeDecodeError as exc:
        return None, f"Invalid UTF-8 in {path}: {exc}"


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :])
    return meta, body


def extract_headings(body: str) -> list[tuple[int, str]]:
    headings: list[tuple[int, str]] = []
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            headings.append((len(m.group(1)), m.group(2)))
    return headings


def check_relative_links(path: Path, body: str) -> list[str]:
    broken: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in LINK_RE.finditer(line):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                broken.append(f"{path.relative_to(REPO_ROOT).as_posix()} -> {raw_target}")
    return broken


def validate_pair(label: str, en_rel: str, es_rel: str) -> dict[str, Any]:
    en_path = REPO_ROOT / en_rel
    es_path = REPO_ROOT / es_rel
    errors: list[str] = []

    en_text, en_err = read_utf8(en_path)
    es_text, es_err = read_utf8(es_path)
    if en_err:
        errors.append(en_err)
    if es_err:
        errors.append(es_err)

    en_name: str | None = None
    es_name: str | None = None
    en_levels: list[int] = []
    es_levels: list[int] = []
    broken_links: list[str] = []

    if en_text is not None and es_text is not None:
        en_meta, en_body = parse_frontmatter(en_text)
        es_meta, es_body = parse_frontmatter(es_text)

        if en_meta is None:
            errors.append(f"Missing YAML frontmatter in {en_rel}")
        if es_meta is None:
            errors.append(f"Missing YAML frontmatter in {es_rel}")

        if en_meta is not None and es_meta is not None:
            en_name = en_meta.get("name")
            es_name = es_meta.get("name")
            if not en_name:
                errors.append(f"Missing frontmatter `name` in {en_rel}")
            if not es_name:
                errors.append(f"Missing frontmatter `name` in {es_rel}")
            if en_name and es_name and en_name != es_name:
                errors.append(
                    f"Frontmatter `name` mismatch: {en_rel}='{en_name}' vs {es_rel}='{es_name}'"
                )

        en_headings = extract_headings(en_body)
        es_headings = extract_headings(es_body)
        en_levels = [lvl for lvl, _ in en_headings]
        es_levels = [lvl for lvl, _ in es_headings]

        if len(en_levels) != len(es_levels):
            errors.append(
                f"Heading count mismatch: {en_rel} has {len(en_levels)}, {es_rel} has {len(es_levels)}"
            )
        elif en_levels != es_levels:
            for idx, (l_en, l_es) in enumerate(zip(en_levels, es_levels), start=1):
                if l_en != l_es:
                    errors.append(
                        f"Heading #{idx} level mismatch: {en_rel} has H{l_en} ('{en_headings[idx-1][1]}'), "
                        f"{es_rel} has H{l_es} ('{es_headings[idx-1][1]}')"
                    )
                    break

        broken_links.extend(check_relative_links(en_path, en_body))
        broken_links.extend(check_relative_links(es_path, es_body))
        for link in broken_links:
            errors.append(f"Broken relative link: {link}")

    return {
        "pair": label,
        "en": en_rel,
        "es": es_rel,
        "ok": len(errors) == 0,
        "name_en": en_name,
        "name_es": es_name,
        "headings_en": len(en_levels),
        "headings_es": len(es_levels),
        "broken_links": broken_links,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate bilingual parity between SKILL.md and SKILL.es.md files."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON report.",
    )
    args = parser.parse_args(argv)

    results = [validate_pair(label, en_rel, es_rel) for label, en_rel, es_rel in PAIRS]
    total_errors = sum(len(r["errors"]) for r in results)
    all_ok = total_errors == 0

    report = {
        "ok": all_ok,
        "pairs_checked": len(results),
        "pairs_passed": sum(1 for r in results if r["ok"]),
        "total_errors": total_errors,
        "results": results,
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print("Skill_Video_Audio Bilingual Parity Check")
        print("=" * 60)
        for r in results:
            tag = "PASS" if r["ok"] else "FAIL"
            print(
                f"  [{tag}] {r['pair']:<16} name={r['name_en']} "
                f"headings={r['headings_en']}/{r['headings_es']}"
            )
            for err in r["errors"]:
                print(f"         - {err}")
        print()
        print(
            f"Summary: {report['pairs_passed']}/{report['pairs_checked']} pairs passed, "
            f"{total_errors} error(s)."
        )

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
