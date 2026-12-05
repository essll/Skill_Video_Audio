#!/usr/bin/env python3
"""Self-contained video + audio producer for Skill_Video_Audio.

Generates web-ready MP4 videos (H.264 yuv420p + AAC 48kHz, normalized to -14 LUFS,
with +faststart, synchronized SRT subtitles, ffprobe verification, and contact sheet)
using only Python 3 stdlib, FFmpeg/FFprobe, and native Windows SAPI TTS (when available).
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path
from typing import Any

ASPECT_PRESETS: dict[str, tuple[int, int]] = {
    "9:16": (1080, 1920),
    "16:9": (1920, 1080),
    "1:1": (1080, 1080),
}


def find_default_font() -> str | None:
    """Locate a reliable sans-serif TTF font on the current OS."""
    candidates = [
        Path("C:/Windows/Fonts/segoeui.ttf"),
        Path("C:/Windows/Fonts/arial.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/System/Library/Fonts/Helvetica.ttc"),
    ]
    for path in candidates:
        if path.exists():
            return str(path)
    return None


def escape_ffmpeg_filter_path(path: Path) -> str:
    """Escape a filesystem path for FFmpeg filter arguments (Windows-safe)."""
    posix = path.resolve().as_posix()
    # Escape drive-letter colon (e.g. C:/ -> C\:/) and single quotes
    posix = posix.replace(":", "\\:").replace("'", "\\'")
    return posix


def format_srt_timestamp(seconds: float) -> str:
    """Format seconds as HH:MM:SS,mmm for SRT files."""
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def write_silence_wav(path: Path, duration_s: float, sample_rate: int = 48000) -> float:
    """Generate a stereo 16-bit PCM silent WAV file using stdlib wave."""
    duration_s = max(0.2, float(duration_s))
    n_frames = int(round(duration_s * sample_rate))
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        # Write in chunks to keep memory low
        chunk = b"\x00\x00\x00\x00" * 4096
        remaining = n_frames
        while remaining > 0:
            take = min(remaining, 4096)
            wf.writeframes(chunk[: take * 4])
            remaining -= take
    return n_frames / sample_rate


def get_wav_duration(path: Path) -> float:
    """Read exact duration of a WAV file in seconds."""
    with wave.open(str(path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate) if rate else 0.0


def get_wav_rate(path: Path) -> int:
    """Read the sample rate of a WAV file."""
    with wave.open(str(path), "rb") as wf:
        return int(wf.getframerate())


def shift_pitch_wav(src: Path, dst: Path, factor: float, ffmpeg_bin: str) -> float:
    """Lower or raise pitch by `factor` while keeping the original duration.

    Uses asetrate (changes pitch and speed together) followed by atempo to restore
    the original timing. factor < 1.0 lowers the pitch; factor > 1.0 raises it.
    Note: this is a simple resampling shift; it also moves formants, so the result
    is only an approximation of a different voice.
    """
    if factor <= 0:
        raise ValueError("pitch_factor must be greater than 0")
    rate = get_wav_rate(src)
    tempo = 1.0 / factor
    if not (0.5 <= tempo <= 2.0):
        raise ValueError(f"pitch_factor {factor} requires atempo {tempo:.3f}, outside 0.5-2.0")
    run_cmd(
        [
            ffmpeg_bin,
            "-y",
            "-i",
            str(src),
            "-af",
            f"asetrate={rate}*{factor:.5f},aresample={rate},atempo={tempo:.5f}",
            "-ac",
            "1",
            str(dst),
        ],
        timeout=120,
    )
    return get_wav_duration(dst)


def synthesize_sapi_wav(
    text: str,
    out_wav: Path,
    rate: int = 0,
    voice_name: str = "",
    tmp_dir: Path | None = None,
) -> float:
    """Synthesize speech to WAV using Windows System.Speech via PowerShell."""
    if sys.platform != "win32":
        raise RuntimeError("SAPI TTS is only available on Windows")

    work = tmp_dir or out_wav.parent
    text_file = work / f"{out_wav.stem}_tts.txt"
    text_file.write_text(text, encoding="utf-8")

    ps_script = work / f"{out_wav.stem}_tts.ps1"
    safe_rate = max(-10, min(10, int(rate)))
    ps_code = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.Rate = {safe_rate}
$targetVoice = {json.dumps(voice_name)}
if ($targetVoice -ne "") {{
    foreach ($v in $synth.GetInstalledVoices()) {{
        if ($v.VoiceInfo.Name -like "*$targetVoice*") {{
            $synth.SelectVoice($v.VoiceInfo.Name)
            break
        }}
    }}
}}
$synth.SetOutputToWaveFile({json.dumps(str(out_wav.resolve()))})
$text = Get-Content -Raw -Encoding UTF8 -Path {json.dumps(str(text_file.resolve()))}
$synth.Speak($text)
$synth.Dispose()
"""
    ps_script.write_text(ps_code, encoding="utf-8")
    proc = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps_script)],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if proc.returncode != 0 or not out_wav.exists() or out_wav.stat().st_size == 0:
        raise RuntimeError(f"SAPI TTS failed (exit {proc.returncode}): {proc.stderr.strip()}")
    return get_wav_duration(out_wav)


def run_cmd(cmd: list[str], timeout: int = 300) -> subprocess.CompletedProcess[str]:
    """Run an external command without shell=True and raise on failure."""
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed (exit {proc.returncode}): {' '.join(cmd[:6])}...\n{proc.stderr[-800:]}"
        )
    return proc


def probe_media(path: Path, ffprobe_bin: str) -> dict[str, Any]:
    """Probe a media file with ffprobe and return key metrics."""
    proc = run_cmd(
        [
            ffprobe_bin,
            "-v",
            "quiet",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(path),
        ],
        timeout=30,
    )
    data = json.loads(proc.stdout)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    return {
        "duration_s": round(float(fmt.get("duration", 0.0)), 3),
        "size_bytes": int(fmt.get("size", 0)),
        "video": (
            {
                "codec": v_stream.get("codec_name"),
                "width": v_stream.get("width"),
                "height": v_stream.get("height"),
                "pix_fmt": v_stream.get("pix_fmt"),
                "r_frame_rate": v_stream.get("r_frame_rate"),
            }
            if v_stream
            else None
        ),
        "audio": (
            {
                "codec": a_stream.get("codec_name"),
                "sample_rate": a_stream.get("sample_rate"),
                "channels": a_stream.get("channels"),
            }
            if a_stream
            else None
        ),
    }


def validate_project(project: dict[str, Any]) -> tuple[int, int, int, float, list[dict[str, Any]]]:
    """Validate project JSON and return (width, height, fps, target_lufs, scenes)."""
    aspect = str(project.get("aspect_ratio", "9:16"))
    if aspect not in ASPECT_PRESETS:
        raise ValueError(f"Unsupported aspect_ratio '{aspect}'. Choose from: {list(ASPECT_PRESETS)}")
    width, height = ASPECT_PRESETS[aspect]
    fps = int(project.get("fps", 30))
    if fps < 12 or fps > 60:
        raise ValueError(f"fps must be between 12 and 60, got {fps}")
    target_lufs = float(project.get("target_lufs", -14.0))
    scenes = project.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("Project JSON must contain a non-empty 'scenes' list")
    return width, height, fps, target_lufs, scenes


def render_scene_clip(
    scene: dict[str, Any],
    index: int,
    duration_s: float,
    width: int,
    height: int,
    fps: int,
    font_path: str | None,
    tmp_dir: Path,
    ffmpeg_bin: str,
) -> Path:
    """Render a single visual scene clip (video only) via FFmpeg."""
    out_clip = tmp_dir / f"scene_{index:03d}.mp4"
    bg_color = str(scene.get("bg_color", "#111827")).lstrip("#")
    text_color = str(scene.get("text_color", "#FFFFFF")).lstrip("#")
    title = str(scene.get("title", "")).strip()
    body = str(scene.get("text", "")).strip()
    image_path = str(scene.get("image", "")).strip()

    filters: list[str] = []
    if image_path and Path(image_path).exists():
        input_args = ["-loop", "1", "-t", f"{duration_s:.3f}", "-i", str(Path(image_path).resolve())]
        filters.append(
            f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1"
        )
    else:
        input_args = [
            "-f",
            "lavfi",
            "-i",
            f"color=c=0x{bg_color}:s={width}x{height}:r={fps}:d={duration_s:.3f}",
        ]

    font_opt = f"fontfile='{escape_ffmpeg_filter_path(Path(font_path))}':" if font_path else ""

    if title:
        title_file = tmp_dir / f"scene_{index:03d}_title.txt"
        title_file.write_text(title, encoding="utf-8")
        title_size = max(36, int(width * 0.055))
        filters.append(
            f"drawtext={font_opt}textfile='{escape_ffmpeg_filter_path(title_file)}':"
            f"fontcolor=0x{text_color}:fontsize={title_size}:"
            f"x=(w-text_w)/2:y=(h*0.24)-text_h/2"
        )

    if body:
        body_file = tmp_dir / f"scene_{index:03d}_body.txt"
        body_file.write_text(body, encoding="utf-8")
        body_size = max(28, int(width * 0.036))
        filters.append(
            f"drawtext={font_opt}textfile='{escape_ffmpeg_filter_path(body_file)}':"
            f"fontcolor=0x{text_color}:fontsize={body_size}:"
            f"x=(w-text_w)/2:y=h*0.38"
        )

    cmd = [
        ffmpeg_bin,
        "-y",
        *input_args,
        "-vf",
        ",".join(filters) if filters else "null",
        "-r",
        str(fps),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-preset",
        "veryfast",
        "-an",
        str(out_clip),
    ]
    run_cmd(cmd, timeout=180)
    return out_clip


VALID_ENGINES = ("ffmpeg", "remotion", "explainroo", "hyperframes")
VALID_STYLES = ("default", "flat-vector", "variety-captions")
DEFAULT_REMOTION_DIR = Path(__file__).resolve().parent.parent / "remotion-engine"
DEFAULT_EXPLAINROO_BRIDGE = Path(__file__).resolve().parent.parent / "explainroo-bridge"
DEFAULT_HYPERFRAMES_BRIDGE = Path(__file__).resolve().parent.parent / "hyperframes-bridge"
ASPECT_TO_EXPLAINROO_SIZE = {
    "9:16": "9:16",
    "16:9": "16:9",
    "1:1": "1:1",
}


def build_remotion_props(
    scenes: list[dict[str, Any]],
    durations: list[float],
    width: int,
    height: int,
    fps: int,
    style: str = "default",
) -> dict[str, Any]:
    """Build Remotion Reel props JSON from scenes and their audio-synced durations."""
    if len(scenes) != len(durations):
        raise ValueError("scenes and durations must have the same length")
    remotion_scenes: list[dict[str, Any]] = []
    for scene, dur in zip(scenes, durations):
        remotion_scenes.append(
            {
                "title": str(scene.get("title", "")).strip(),
                "text": str(scene.get("text", "")).strip(),
                "bg_color": str(scene.get("bg_color", "#111827")),
                "text_color": str(scene.get("text_color", "#FFFFFF")),
                "durationFrames": max(1, int(round(dur * fps))),
            }
        )
    return {
        "width": int(width),
        "height": int(height),
        "fps": int(fps),
        "style": str(style or "default"),
        "scenes": remotion_scenes,
    }


def render_remotion_video(
    props_path: Path,
    out_path: Path,
    cwd: Path | None = None,
    timeout: int = 900,
) -> Path:
    """Render video-only MP4 frames via Remotion CLI (no shell=True)."""
    engine_dir = (cwd or DEFAULT_REMOTION_DIR).resolve()
    if not engine_dir.exists():
        raise FileNotFoundError(f"Remotion engine directory not found: {engine_dir}")
    npx_bin = shutil.which("npx")
    if not npx_bin:
        raise RuntimeError("Missing required tool: npx must be on PATH for engine=remotion")

    cmd = [
        npx_bin,
        "remotion",
        "render",
        "Reel",
        str(out_path.resolve()),
        f"--props={props_path.resolve()}",
        "--overwrite",
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(engine_dir),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    if proc.returncode != 0 or not out_path.exists():
        tail = (proc.stderr or proc.stdout or "")[-1000:]
        raise RuntimeError(f"Remotion render failed (exit {proc.returncode}):\n{tail}")
    return out_path


def _js_string(value: str) -> str:
    """Escape a Python string as a single-quoted JS string literal."""
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n").replace("\r", "") + "'"


def _scene_fn_name(idx: int, title: str) -> str:
    """Build a stable JS-safe scene function name."""
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", title.strip().lower()).strip("_")
    if not slug or not slug[0].isalpha():
        slug = f"scene_{idx:03d}"
    return f"s{idx:03d}_{slug[:40]}"


def build_explainroo_project_files(
    project: dict[str, Any],
    scenes: list[dict[str, Any]],
    aspect_ratio: str,
) -> dict[str, str]:
    """Convert skill project JSON into explainroo script.md, scenes.js, video.json."""
    title = str(project.get("title", "Video")).strip() or "Video"
    er_cfg = project.get("explainroo", {}) if isinstance(project.get("explainroo"), dict) else {}
    voice_cfg = project.get("voice", {}) if isinstance(project.get("voice"), dict) else {}

    language = str(project.get("language") or er_cfg.get("language") or "es").strip().lower()
    voice_name = str(voice_cfg.get("voice_name") or er_cfg.get("voice") or "").strip()
    theme = str(er_cfg.get("theme", "studio")).strip() or "studio"
    size = ASPECT_TO_EXPLAINROO_SIZE.get(aspect_ratio, "9:16")
    watermark = bool(er_cfg.get("watermark", False))
    captions = er_cfg.get("captions", "auto")
    target_seconds = er_cfg.get("target_seconds")
    if target_seconds is None:
        # Sum scene duration hints when present
        total = 0.0
        for sc in scenes:
            total += float(sc.get("duration", 0) or 0)
        target_seconds = int(round(total)) if total > 0 else None

    script_lines = [f"# {title}", ""]
    scene_fns: list[str] = []
    for idx, scene in enumerate(scenes, start=1):
        scene_title = str(scene.get("title", f"Scene {idx}")).strip() or f"Scene {idx}"
        narration = str(scene.get("narration", "")).strip()
        body = str(scene.get("text", "")).strip()
        fn = _scene_fn_name(idx, scene_title)
        hold = float(scene.get("duration", 0) or 0)
        heading = f"## {fn}"
        if hold > 0:
            heading += f" {{min={hold:.1f}}}"
        script_lines.append(heading)
        script_lines.append("")
        script_lines.append(narration or scene_title)
        script_lines.append("")

        lines = [
            f"  {fn}(s) {{",
            f"    s.title({_js_string(scene_title)}, {{ at: 0 }});",
        ]
        if body:
            # Prefer monospace code window when the body looks like code
            if re.search(r"[{};=<>]|//|#include", body):
                lines.append(
                    f"    s.code({_js_string(body)}, {{ lang: 'cpp', at: 0.2, enter: 'type' }});"
                )
            else:
                lines.append(
                    f"    s.text({_js_string(body)}, {{ y: s.cy + 120, size: 42, at: 0.2 }});"
                )
        lines.append("  },")
        scene_fns.append("\n".join(lines))

    scenes_js = "export default {\n" + "\n".join(scene_fns) + "\n};\n"
    video_json: dict[str, Any] = {
        "title": title,
        "language": language,
        "theme": theme,
        "size": size,
        "watermark": watermark,
        "captions": captions,
    }
    if voice_name:
        video_json["voice"] = voice_name
    if target_seconds:
        video_json["targetSeconds"] = int(target_seconds)

    return {
        "script.md": "\n".join(script_lines).rstrip() + "\n",
        "scenes.js": scenes_js,
        "video.json": json.dumps(video_json, indent=2, ensure_ascii=False) + "\n",
    }


def write_explainroo_project(
    project: dict[str, Any],
    scenes: list[dict[str, Any]],
    aspect_ratio: str,
    project_dir: Path,
) -> Path:
    """Write explainroo project files into project_dir and return that path."""
    project_dir.mkdir(parents=True, exist_ok=True)
    files = build_explainroo_project_files(project, scenes, aspect_ratio)
    for name, content in files.items():
        (project_dir / name).write_text(content, encoding="utf-8")
    return project_dir


def _explainroo_env() -> dict[str, str]:
    """Build env for explainroo, ensuring Windows portable espeak-ng is visible."""
    env = dict(os.environ)
    portable_root = Path(os.environ.get("LOCALAPPDATA", "")) / "explainroo-espeak"
    portable_exe = portable_root / "espeak_ng.exe"
    portable_data = portable_root / "espeak-ng-data"
    if portable_exe.exists() and not env.get("EXPLAINROO_ESPEAK"):
        env["EXPLAINROO_ESPEAK"] = str(portable_exe)
    if portable_data.exists() and not env.get("ESPEAK_DATA_PATH"):
        env["ESPEAK_DATA_PATH"] = str(portable_data)
    return env


def run_explainroo(
    args: list[str],
    timeout: int = 1800,
) -> subprocess.CompletedProcess[str]:
    """Run `npx --yes explainroo ...` without shell=True."""
    npx_bin = shutil.which("npx")
    if not npx_bin:
        raise RuntimeError("Missing required tool: npx must be on PATH for engine=explainroo")
    cmd = [npx_bin, "--yes", "explainroo", *args]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
        env=_explainroo_env(),
    )
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout or "")[-1500:]
        raise RuntimeError(
            f"explainroo {' '.join(args)} failed (exit {proc.returncode}):\n{tail}"
        )
    return proc


def render_explainroo_video(
    project: dict[str, Any],
    scenes: list[dict[str, Any]],
    aspect_ratio: str,
    out_path: Path,
    work_dir: Path,
    timeout: int = 1800,
) -> Path:
    """Convert skill JSON -> explainroo project, voice + render, copy MP4 to out_path."""
    project_dir = write_explainroo_project(project, scenes, aspect_ratio, work_dir / "explainroo_project")
    run_explainroo(["voice", str(project_dir)], timeout=timeout)
    run_explainroo(["render", str(project_dir)], timeout=timeout)

    # Prefer size-specific outputs (e.g. video-9-16.mp4) then generic video.mp4
    out_dir = project_dir / "out"
    candidates = [
        out_dir / "video-9-16.mp4",
        out_dir / "video-16-9.mp4",
        out_dir / "video-1-1.mp4",
        out_dir / "video.mp4",
    ]
    # Also pick any video*.mp4 if naming differs
    if out_dir.exists():
        candidates.extend(sorted(out_dir.glob("video*.mp4")))
    src = next((p for p in candidates if p.exists()), None)
    if src is None:
        raise RuntimeError(f"explainroo render produced no MP4 under {out_dir}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out_path)

    # Best-effort: copy SRT next to output if explainroo wrote one
    for srt_candidate in out_dir.glob("*.srt"):
        shutil.copy2(srt_candidate, out_path.with_suffix(".srt"))
        break
    return out_path


def synthesize_voicestudio_wav(
    text: str,
    out_wav: Path,
    *,
    voice_name: str = "default",
    language: str = "es",
    speed: float = 1.0,
) -> float:
    """Synthesize narration via the local VoiceStudio app API; return duration seconds."""
    import importlib.util

    helper = Path(__file__).resolve().parent / "voicestudio_client.py"
    spec = importlib.util.spec_from_file_location("voicestudio_client", helper)
    if spec is None or spec.loader is None:
        raise RuntimeError("voicestudio_client.py not found next to produce_video.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.synthesize_speech(
        text,
        out_wav,
        voice=voice_name or "default",
        language=language or "es",
        response_format="wav",
        speed=speed,
    )
    return get_wav_duration(out_wav)


def build_hyperframes_html(
    scenes: list[dict[str, Any]],
    durations: list[float],
    width: int,
    height: int,
    fps: int,
    title: str = "Reel",
) -> str:
    """Build a minimal HyperFrames index.html from skill scenes + audio durations."""
    if len(scenes) != len(durations):
        raise ValueError("scenes and durations must have the same length")
    total = sum(max(0.2, float(d)) for d in durations)
    parts: list[str] = [
        "<!doctype html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8" />',
        f"<title>{html_lib.escape(title)}</title>",
        "<style>",
        "html,body{margin:0;background:#0F172A;color:#F8FAFC;"
        "font-family:Segoe UI,Helvetica,Arial,sans-serif;}",
        "#stage{position:relative;overflow:hidden;}",
        ".scene{position:absolute;inset:0;display:flex;flex-direction:column;"
        "align-items:center;justify-content:center;padding:8% 6%;box-sizing:border-box;}",
        ".scene-title{font-size:48px;font-weight:700;text-align:center;margin:0 0 24px;"
        "line-height:1.2;}",
        ".scene-body{font-size:32px;text-align:left;white-space:pre-wrap;"
        "font-family:Consolas,Menlo,monospace;line-height:1.35;max-width:90%;"
        "background:#0B1220;border:1px solid #334155;border-radius:16px;padding:24px;}",
        "</style>",
        "</head>",
        "<body>",
        f'<div id="stage" data-composition-id="reel" data-start="0" '
        f'data-width="{int(width)}" data-height="{int(height)}" '
        f'data-duration="{total:.3f}" data-fps="{int(fps)}">',
    ]
    cursor = 0.0
    for idx, (scene, dur) in enumerate(zip(scenes, durations), start=1):
        dur = max(0.2, float(dur))
        bg = html_lib.escape(str(scene.get("bg_color", "#0F172A")))
        fg = html_lib.escape(str(scene.get("text_color", "#F8FAFC")))
        stitle = html_lib.escape(str(scene.get("title", "")).strip())
        body = html_lib.escape(str(scene.get("text", "")).strip())
        parts.append(
            f'<div class="scene clip" data-start="{cursor:.3f}" '
            f'data-duration="{dur:.3f}" data-track-index="0" '
            f'style="background:{bg};color:{fg};">'
        )
        if stitle:
            parts.append(f'<h1 class="scene-title">{stitle}</h1>')
        if body:
            parts.append(f'<pre class="scene-body">{body}</pre>')
        parts.append("</div>")
        cursor += dur
    parts.append("</div>")
    parts.append("</body></html>")
    return "\n".join(parts) + "\n"


def write_hyperframes_project(
    scenes: list[dict[str, Any]],
    durations: list[float],
    width: int,
    height: int,
    fps: int,
    project_dir: Path,
    title: str = "Reel",
) -> Path:
    project_dir.mkdir(parents=True, exist_ok=True)
    html = build_hyperframes_html(scenes, durations, width, height, fps, title=title)
    index = project_dir / "index.html"
    index.write_text(html, encoding="utf-8")
    return index


def render_hyperframes_video(
    scenes: list[dict[str, Any]],
    durations: list[float],
    width: int,
    height: int,
    fps: int,
    out_path: Path,
    work_dir: Path,
    title: str = "Reel",
    timeout: int = 900,
) -> Path:
    """Render video-only MP4 via `npx hyperframes render` (no shell=True)."""
    npx_bin = shutil.which("npx")
    if not npx_bin:
        raise RuntimeError("Missing required tool: npx must be on PATH for engine=hyperframes")
    project_dir = work_dir / "hyperframes_project"
    index = write_hyperframes_project(
        scenes, durations, width, height, fps, project_dir, title=title
    )
    out_path = out_path.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        npx_bin,
        "--yes",
        "hyperframes",
        "render",
        "-c",
        str(index.resolve()),
        "-o",
        str(out_path),
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(project_dir),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )
    if proc.returncode != 0 or not out_path.exists():
        tail = (proc.stderr or proc.stdout or "")[-1500:]
        raise RuntimeError(f"HyperFrames render failed (exit {proc.returncode}):\n{tail}")
    return out_path


def produce_video(
    project_path: Path,
    output_path: Path,
    overwrite: bool = False,
    dry_run: bool = False,
    contact_sheet: bool = True,
    engine: str | None = None,
    style: str | None = None,
) -> dict[str, Any]:
    """Execute the end-to-end deterministic video + audio pipeline."""
    if not project_path.exists():
        raise FileNotFoundError(f"Project file not found: {project_path}")

    project = json.loads(project_path.read_text(encoding="utf-8"))
    width, height, fps, target_lufs, scenes = validate_project(project)
    aspect_ratio = str(project.get("aspect_ratio", "9:16"))

    selected_engine = str(engine or project.get("engine", "ffmpeg")).strip().lower()
    if selected_engine not in VALID_ENGINES:
        raise ValueError(
            f"Unsupported engine '{selected_engine}'. Choose from: {list(VALID_ENGINES)}"
        )

    selected_style = str(style or project.get("style", "default")).strip().lower()
    if selected_style not in VALID_STYLES:
        raise ValueError(
            f"Unsupported style '{selected_style}'. Choose from: {list(VALID_STYLES)}"
        )

    ffmpeg_bin = shutil.which("ffmpeg")
    ffprobe_bin = shutil.which("ffprobe")
    if not ffmpeg_bin or not ffprobe_bin:
        raise RuntimeError("Missing required tools: ffmpeg and ffprobe must be on PATH")

    output_path = output_path.resolve()
    if output_path.exists() and not overwrite and not dry_run:
        raise FileExistsError(
            f"Output already exists: {output_path}. Pass --overwrite to replace it."
        )

    srt_path = output_path.with_suffix(".srt")
    contact_path = output_path.with_name(f"{output_path.stem}_contact.png")

    voice_cfg = project.get("voice", {}) if isinstance(project.get("voice"), dict) else {}
    if selected_engine == "explainroo":
        voice_engine = str(voice_cfg.get("engine", "kokoro"))
    else:
        voice_engine = str(voice_cfg.get("engine", "sapi" if sys.platform == "win32" else "none"))
    voice_rate = int(voice_cfg.get("rate", 0))
    voice_name = str(voice_cfg.get("voice_name", ""))
    voice_language = str(voice_cfg.get("language", project.get("language", "es"))).strip() or "es"
    # Optional pitch shift factor (default 1.0 = no shift; <1.0 lowers pitch, >1.0 raises it)
    pitch_factor = float(voice_cfg.get("pitch_factor", 1.0))
    # Map SAPI rate (-10..10) roughly onto VoiceStudio speed (0.25..4)
    voicestudio_speed = float(voice_cfg.get("speed", 1.0 + (voice_rate * 0.05)))

    music_cfg = project.get("music", {}) if isinstance(project.get("music"), dict) else {}
    music_path_str = str(music_cfg.get("path", "")).strip()
    music_volume = float(music_cfg.get("volume", 0.15))
    burn_subtitles = bool(project.get("burn_subtitles", False))

    plan = {
        "mode": "dry_run" if dry_run else "execute",
        "engine": selected_engine,
        "style": selected_style,
        "project": str(project_path.resolve()),
        "output_mp4": str(output_path),
        "output_srt": str(srt_path),
        "contact_sheet": str(contact_path) if contact_sheet else None,
        "resolution": f"{width}x{height}",
        "fps": fps,
        "target_lufs": target_lufs,
        "voice_engine": voice_engine,
        "burn_subtitles": burn_subtitles,
        "scene_count": len(scenes),
    }
    if dry_run:
        return {"ok": True, "verified": False, "plan": plan}

    output_path.parent.mkdir(parents=True, exist_ok=True)

    # explainroo owns voice, music, captions, and mux — hand off the whole render.
    if selected_engine == "explainroo":
        with tempfile.TemporaryDirectory(prefix="skill_va_er_") as td:
            render_explainroo_video(
                project=project,
                scenes=scenes,
                aspect_ratio=aspect_ratio,
                out_path=output_path,
                work_dir=Path(td),
                timeout=1800,
            )
        metrics = probe_media(output_path, ffprobe_bin)
        verified = bool(
            output_path.exists()
            and metrics["video"] is not None
            and metrics["audio"] is not None
            and metrics["duration_s"] > 0
        )
        generated_contact: str | None = None
        if contact_sheet and verified:
            try:
                interval = max(0.5, metrics["duration_s"] / 4.0)
                run_cmd(
                    [
                        ffmpeg_bin,
                        "-y",
                        "-i",
                        str(output_path),
                        "-vf",
                        f"fps=1/{interval:.3f},scale=320:-1,tile=2x2",
                        "-frames:v",
                        "1",
                        str(contact_path),
                    ],
                    timeout=120,
                )
                if contact_path.exists():
                    generated_contact = str(contact_path)
            except Exception as exc:  # noqa: BLE001 — contact sheet is best-effort
                generated_contact = None
                _ = exc
        return {
            "ok": True,
            "verified": verified,
            "plan": plan,
            "output_mp4": str(output_path),
            "output_srt": str(srt_path) if srt_path.exists() else None,
            "contact_sheet": generated_contact,
            "metrics": metrics,
            "warnings": [
                "explainroo engine: Kokoro TTS + canvas renderer; models must be installed via "
                "`npx --yes explainroo doctor --fetch` (ask user before downloading)."
            ],
        }

    font_path = find_default_font()

    with tempfile.TemporaryDirectory(prefix="skill_va_") as td:
        tmp_dir = Path(td)
        scene_clips: list[Path] = []
        scene_wavs: list[Path] = []
        scene_durations: list[float] = []
        srt_entries: list[str] = []
        cursor_s = 0.0
        warnings: list[str] = []

        for idx, scene in enumerate(scenes, start=1):
            min_dur = float(scene.get("duration", 2.5))
            narration = str(scene.get("narration", "")).strip()
            caption = narration or str(scene.get("text", "")).strip() or str(scene.get("title", "")).strip()

            raw_wav = tmp_dir / f"scene_{idx:03d}_raw.wav"
            norm_wav = tmp_dir / f"scene_{idx:03d}.wav"

            if voice_engine in {"sapi", "voicestudio"} and narration:
                try:
                    if voice_engine == "voicestudio":
                        tts_dur = synthesize_voicestudio_wav(
                            narration,
                            raw_wav,
                            voice_name=voice_name or "default",
                            language=voice_language,
                            speed=max(0.25, min(4.0, voicestudio_speed)),
                        )
                    else:
                        tts_dur = synthesize_sapi_wav(
                            narration,
                            raw_wav,
                            rate=voice_rate,
                            voice_name=voice_name,
                            tmp_dir=tmp_dir,
                        )
                    if pitch_factor != 1.0:
                        shifted_wav = tmp_dir / f"scene_{idx:03d}_shifted.wav"
                        tts_dur = shift_pitch_wav(raw_wav, shifted_wav, pitch_factor, ffmpeg_bin)
                        raw_wav = shifted_wav
                    dur = max(min_dur, tts_dur + 0.3)
                    # Standardize to 48kHz stereo and pad to exact scene duration
                    run_cmd(
                        [
                            ffmpeg_bin,
                            "-y",
                            "-i",
                            str(raw_wav),
                            "-af",
                            f"apad=whole_dur={dur:.3f}",
                            "-t",
                            f"{dur:.3f}",
                            "-ar",
                            "48000",
                            "-ac",
                            "2",
                            str(norm_wav),
                        ],
                        timeout=60,
                    )
                except RuntimeError as exc:
                    warnings.append(f"Scene {idx} TTS fallback to silence: {exc}")
                    dur = write_silence_wav(norm_wav, min_dur)
            else:
                dur = write_silence_wav(norm_wav, min_dur)

            if selected_engine == "ffmpeg":
                clip = render_scene_clip(
                    scene=scene,
                    index=idx,
                    duration_s=dur,
                    width=width,
                    height=height,
                    fps=fps,
                    font_path=font_path,
                    tmp_dir=tmp_dir,
                    ffmpeg_bin=ffmpeg_bin,
                )
                scene_clips.append(clip)
            scene_durations.append(dur)
            scene_wavs.append(norm_wav)

            if caption:
                srt_entries.append(
                    f"{idx}\n"
                    f"{format_srt_timestamp(cursor_s)} --> {format_srt_timestamp(cursor_s + dur)}\n"
                    f"{caption}\n"
                )
            cursor_s += dur

        # Write sidecar SRT
        srt_path.write_text("\n".join(srt_entries), encoding="utf-8")

        if selected_engine == "remotion":
            props_data = build_remotion_props(
                scenes, scene_durations, width, height, fps, style=selected_style
            )
            props_path = tmp_dir / "remotion_props.json"
            props_path.write_text(
                json.dumps(props_data, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            concat_v = tmp_dir / "video_only.mp4"
            render_remotion_video(
                props_path=props_path,
                out_path=concat_v,
                cwd=DEFAULT_REMOTION_DIR,
                timeout=900,
            )
        elif selected_engine == "hyperframes":
            concat_v = tmp_dir / "video_only.mp4"
            render_hyperframes_video(
                scenes=scenes,
                durations=scene_durations,
                width=width,
                height=height,
                fps=fps,
                out_path=concat_v,
                work_dir=tmp_dir,
                title=str(project.get("title", "Reel")),
                timeout=900,
            )
        else:
            # Concat video clips
            v_list = tmp_dir / "video_list.txt"
            v_list.write_text(
                "\n".join(f"file '{p.resolve().as_posix()}'" for p in scene_clips),
                encoding="utf-8",
            )
            concat_v = tmp_dir / "concat_video.mp4"
            run_cmd(
                [
                    ffmpeg_bin,
                    "-y",
                    "-f",
                    "concat",
                    "-safe",
                    "0",
                    "-i",
                    str(v_list),
                    "-c",
                    "copy",
                    str(concat_v),
                ],
                timeout=180,
            )

        # Concat audio clips
        a_list = tmp_dir / "audio_list.txt"
        a_list.write_text(
            "\n".join(f"file '{p.resolve().as_posix()}'" for p in scene_wavs),
            encoding="utf-8",
        )
        concat_a = tmp_dir / "concat_audio.wav"
        run_cmd(
            [
                ffmpeg_bin,
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(a_list),
                "-c",
                "copy",
                str(concat_a),
            ],
            timeout=120,
        )

        # Mix optional BGM + loudness normalize to target LUFS
        master_a = tmp_dir / "master_audio.wav"
        if music_path_str and Path(music_path_str).exists():
            run_cmd(
                [
                    ffmpeg_bin,
                    "-y",
                    "-i",
                    str(concat_a),
                    "-stream_loop",
                    "-1",
                    "-i",
                    str(Path(music_path_str).resolve()),
                    "-filter_complex",
                    (
                        f"[1:a]volume={music_volume:.3f}[bgm];"
                        f"[0:a][bgm]amix=inputs=2:duration=first:dropout_transition=2,"
                        f"loudnorm=I={target_lufs:.1f}:TP=-1.5:LRA=11[outa]"
                    ),
                    "-map",
                    "[outa]",
                    "-ar",
                    "48000",
                    "-ac",
                    "2",
                    str(master_a),
                ],
                timeout=180,
            )
        else:
            run_cmd(
                [
                    ffmpeg_bin,
                    "-y",
                    "-i",
                    str(concat_a),
                    "-af",
                    f"loudnorm=I={target_lufs:.1f}:TP=-1.5:LRA=11",
                    "-ar",
                    "48000",
                    "-ac",
                    "2",
                    str(master_a),
                ],
                timeout=120,
            )

        # Final web-ready mux (optional burned subtitles)
        mux_cmd = [ffmpeg_bin, "-y", "-i", str(concat_v), "-i", str(master_a)]
        use_subtitles = burn_subtitles and srt_path.exists() and srt_path.stat().st_size > 0
        if use_subtitles or selected_engine in {"remotion", "hyperframes"}:
            # Re-encode: burn subtitles and/or force limited-range yuv420p
            # (Remotion/HyperFrames may emit yuvj420p, which some platforms reject).
            vf_filters = []
            if use_subtitles:
                vf_filters.append(f"subtitles='{escape_ffmpeg_filter_path(srt_path)}'")
            vf_filters.append("format=yuv420p")
            mux_cmd += [
                "-vf",
                ",".join(vf_filters),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-color_range",
                "tv",
                "-preset",
                "medium",
                "-crf",
                "20",
            ]
        else:
            mux_cmd += ["-c:v", "copy"]

        mux_cmd += [
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            "48000",
            "-movflags",
            "+faststart",
            "-shortest",
            str(output_path),
        ]
        run_cmd(mux_cmd, timeout=300)

    # Probe output for deterministic verification
    metrics = probe_media(output_path, ffprobe_bin)
    verified = bool(
        output_path.exists()
        and metrics["video"] is not None
        and metrics["audio"] is not None
        and metrics["duration_s"] > 0
    )

    # Optional 2x2 contact sheet for visual QA
    generated_contact: str | None = None
    if contact_sheet and verified:
        interval = max(0.5, metrics["duration_s"] / 4.0)
        run_cmd(
            [
                ffmpeg_bin,
                "-y",
                "-i",
                str(output_path),
                "-vf",
                f"fps=1/{interval:.3f},scale=360:-1,tile=2x2",
                "-frames:v",
                "1",
                str(contact_path),
            ],
            timeout=60,
        )
        if contact_path.exists():
            generated_contact = str(contact_path)

    return {
        "ok": verified,
        "verified": verified,
        "plan": plan,
        "output_mp4": str(output_path),
        "output_srt": str(srt_path),
        "contact_sheet": generated_contact,
        "metrics": metrics,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Produce a web-ready MP4 video with audio, subtitles, and ffprobe QA."
    )
    parser.add_argument("project", type=Path, help="Path to the project JSON file.")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output MP4 path.")
    parser.add_argument("--overwrite", action="store_true", help="Allow overwriting existing output.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print plan without rendering.")
    parser.add_argument("--no-contact-sheet", action="store_true", help="Skip generating PNG contact sheet.")
    parser.add_argument(
        "--engine",
        choices=VALID_ENGINES,
        default=None,
        help="Video rendering engine: ffmpeg (default), remotion, explainroo, or hyperframes. Overrides project JSON.",
    )
    parser.add_argument(
        "--style",
        choices=VALID_STYLES,
        default=None,
        help="Visual style preset: default, flat-vector, or variety-captions. Overrides project JSON.",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit structured JSON output.")
    args = parser.parse_args(argv)

    try:
        result = produce_video(
            project_path=args.project,
            output_path=args.output,
            overwrite=args.overwrite,
            dry_run=args.dry_run,
            contact_sheet=not args.no_contact_sheet,
            engine=args.engine,
            style=args.style,
        )
    except Exception as exc:
        err = {"ok": False, "error": {"kind": type(exc).__name__, "message": str(exc)}}
        if args.as_json:
            print(json.dumps(err, indent=2, ensure_ascii=False))
        else:
            print(f"Failed: [{type(exc).__name__}] {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif args.dry_run:
        p = result["plan"]
        print(
            f"Dry-Run OK: {p['output_mp4']} ({p['resolution']} @ {p['fps']}fps, "
            f"{p['scene_count']} scenes, voice={p['voice_engine']}, target={p['target_lufs']} LUFS)"
        )
    else:
        m = result["metrics"]
        v = m["video"]
        a = m["audio"]
        print(
            f"Done: {result['output_mp4']} — {m['duration_s']}s, "
            f"{v['width']}x{v['height']} {v['codec']}, {a['codec']} {a['sample_rate']}Hz, "
            f"{m['size_bytes']} bytes"
        )
        print(f"Check: verified={result['verified']} | SRT={result['output_srt']}")
        print(f"Look: {result['contact_sheet'] or 'skipped'}")
        if result["warnings"]:
            print(f"Notes: {'; '.join(result['warnings'])}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
