#!/usr/bin/env python3
"""Verify rendered video deliverables (Windows-friendly).

Inspired by iart-ai/motion-skills explainer-video scripts:
  - probe-mp4.sh  → assert resolution / codec / fps / duration
  - contact-sheet.sh → tile scene frames for one-glance QA

Examples:
  python produccion/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080
  python produccion/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # Video_URL_Txt/
# Defaults prefer the newest Produccion_out/<slug>/ if present; else archive paths.
def _default_slug_dir() -> Path | None:
    base = ROOT / "Produccion_out"
    if not base.is_dir():
        return None
    dirs = [p for p in base.iterdir() if p.is_dir()]
    return max(dirs, key=lambda p: p.stat().st_mtime) if dirs else None


_SLUG = _default_slug_dir()
DEFAULT_MP4 = (
    next((_SLUG / "out").glob("*.mp4"), ROOT / "Sintaxis_Basica_CPP_Desde_Cero.mp4")
    if _SLUG
    else ROOT / "Sintaxis_Basica_CPP_Desde_Cero.mp4"
)
DEFAULT_FRAMES = (_SLUG / "frames") if _SLUG else (ROOT / "Produccion_out")
DEFAULT_META = (
    (_SLUG / "metadata.json")
    if _SLUG and (_SLUG / "metadata.json").is_file()
    else ROOT / "metadata.json"
)


def run(cmd: list[str]) -> str:
    return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).strip()


def probe_mp4(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(path)
    w = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width",
            "-of",
            "csv=p=0",
            str(path),
        ]
    )
    h = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=height",
            "-of",
            "csv=p=0",
            str(path),
        ]
    )
    codec = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=codec_name",
            "-of",
            "csv=p=0",
            str(path),
        ]
    )
    rate = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=r_frame_rate",
            "-of",
            "csv=p=0",
            str(path),
        ]
    )
    dur = float(
        run(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "csv=p=0",
                str(path),
            ]
        )
    )
    num, den = rate.split("/")
    fps = float(num) / float(den) if float(den) else float(num)
    return {
        "path": str(path),
        "width": int(w),
        "height": int(h),
        "codec": codec,
        "fps": round(fps, 4),
        "duration": round(dur, 2),
    }


def assert_probe(
    info: dict,
    expect_res: str | None,
    expect_dur: float | None,
    dur_tol: float,
) -> list[str]:
    errors: list[str] = []
    print(
        f"  {Path(info['path']).name}: {info['width']}x{info['height']} "
        f"{info['codec']} {info['fps']} fps {info['duration']}s"
    )
    if expect_res:
        got = f"{info['width']}x{info['height']}"
        if got != expect_res:
            errors.append(f"resolution {got} != {expect_res}")
    if expect_dur is not None:
        if abs(info["duration"] - expect_dur) > dur_tol:
            errors.append(
                f"duration {info['duration']}s != {expect_dur}s (±{dur_tol})"
            )
    if info["codec"] != "h264":
        print(f"  warning: codec {info['codec']} (not h264)")
    return errors


def contact_sheet(frames: list[Path], out: Path, cols: int = 5) -> None:
    if not frames:
        raise SystemExit("no frames for contact sheet")
    out.parent.mkdir(parents=True, exist_ok=True)
    if len(frames) == 1:
        out.write_bytes(frames[0].read_bytes())
        print(f"  contact sheet (1) -> {out}")
        return
    # tile with ffmpeg xstack
    n = len(frames)
    cols = min(cols, n)
    rows = (n + cols - 1) // cols
    inputs: list[str] = []
    for f in frames:
        inputs.extend(["-i", str(f)])
    layout_parts = []
    for i in range(n):
        r, c = divmod(i, cols)
        layout_parts.append(f"{c * 384}_{r * 216}")
    # scale each to 384x216 then xstack
    filters = []
    for i in range(n):
        filters.append(f"[{i}:v]scale=384:216:force_original_aspect_ratio=decrease,"
                        f"pad=384:216:(ow-iw)/2:(oh-ih)/2[v{i}]")
    stack_in = "".join(f"[v{i}]" for i in range(n))
    filters.append(
        f"{stack_in}xstack=inputs={n}:layout={('|'.join(layout_parts))}[out]"
    )
    cmd = [
        "ffmpeg",
        "-y",
        *inputs,
        "-filter_complex",
        ";".join(filters),
        "-map",
        "[out]",
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"  contact sheet ({n} frames, {cols}x{rows}) -> {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify video deliverables")
    parser.add_argument("--mp4", type=Path, default=DEFAULT_MP4)
    parser.add_argument("--expect", default="1920x1080", help="WxH expected")
    parser.add_argument(
        "--dur",
        type=float,
        default=None,
        help="Expected duration seconds (default: metadata.json if present)",
    )
    parser.add_argument("--tol", type=float, default=0.5, help="Duration tolerance")
    parser.add_argument(
        "--sheet",
        type=Path,
        default=None,
        help="Write contact sheet PNG from produccion/frames",
    )
    parser.add_argument(
        "--frames-dir",
        type=Path,
        default=DEFAULT_FRAMES,
    )
    args = parser.parse_args()

    expect_dur = args.dur
    if expect_dur is None and DEFAULT_META.is_file():
        meta = json.loads(DEFAULT_META.read_text(encoding="utf-8"))
        expect_dur = float(meta.get("duration_seconds", 0)) or None

    errors: list[str] = []
    print("== probe ==")
    try:
        info = probe_mp4(args.mp4 if args.mp4.is_absolute() else ROOT / args.mp4)
        errors.extend(assert_probe(info, args.expect, expect_dur, args.tol))
    except FileNotFoundError as e:
        errors.append(f"missing mp4: {e}")
    except subprocess.CalledProcessError as e:
        errors.append(f"ffprobe failed: {e}")

    if args.sheet is not None:
        print("== contact sheet ==")
        frames = sorted(args.frames_dir.glob("*.png"))
        try:
            contact_sheet(frames, args.sheet if args.sheet.is_absolute() else ROOT / args.sheet)
        except Exception as e:
            errors.append(f"contact sheet failed: {e}")

    if errors:
        print("== FAIL ==")
        for err in errors:
            print(f"  x {err}")
        return 1
    print("== OK ==")
    return 0


if __name__ == "__main__":
    sys.exit(main())
