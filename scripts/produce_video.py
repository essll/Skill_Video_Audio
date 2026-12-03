#!/usr/bin/env python3
"""Self-contained video + audio producer for Skill_Video_Audio.

Generates web-ready MP4 videos (H.264 yuv420p + AAC 48kHz, normalized to -14 LUFS,
with +faststart, synchronized SRT subtitles, ffprobe verification, and contact sheet)
using only Python 3 stdlib, FFmpeg/FFprobe, and native Windows SAPI TTS (when available).
"""

from __future__ import annotations

import argparse
import json
import os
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


VALID_ENGINES = ("ffmpeg", "remotion")
VALID_STYLES = ("default", "flat-vector", "variety-captions")
DEFAULT_REMOTION_DIR = Path(__file__).resolve().parent.parent / "remotion-engine"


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
    voice_engine = str(voice_cfg.get("engine", "sapi" if sys.platform == "win32" else "none"))
    voice_rate = int(voice_cfg.get("rate", 0))
    voice_name = str(voice_cfg.get("voice_name", ""))
    # Optional pitch shift factor (default 1.0 = no shift; <1.0 lowers pitch, >1.0 raises it)
    pitch_factor = float(voice_cfg.get("pitch_factor", 1.0))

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

            if voice_engine == "sapi" and narration:
                try:
                    tts_dur = synthesize_sapi_wav(
                        narration, raw_wav, rate=voice_rate, voice_name=voice_name, tmp_dir=tmp_dir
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
        if use_subtitles or selected_engine == "remotion":
            # Re-encode: burn subtitles and/or force limited-range yuv420p
            # (Remotion emits yuvj420p, which some players and platforms reject).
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
        help="Video rendering engine: ffmpeg (default) or remotion. Overrides project JSON.",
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
