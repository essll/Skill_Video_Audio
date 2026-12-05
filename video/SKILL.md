---
name: skill-video-audio-video
description: Programmatic video creation, motion graphics, title/stinger rendering, code-directed films, and AI short-form video generation. Routes cleanly across HyperFrames, Remotion + FFmpeg, Remotion Motion Graphics (visual-critic gated), Lemo-Opuscar, MoneyPrinterTurbo, and Video Production Agent. Use when generating videos from HTML/React/Canvas/WebGL/scripts, building animated word-timed captions, beat-synced visuals, transparent NLE graphic layers, or automated short-form videos.
---

# Video Creation & Motion Graphics (`video`)

Unified sub-skill for generating videos and motion graphics programmatically. Consolidates `hyperframes-skill`, `remotion-ffmpeg-skill`, `remotion-motion-graphics-skill`, `lemo-opuscar`, `MoneyPrinterTurbo`, and `video-production-agent`.

## Triggers

### When to Use
- Title cards, lower thirds, session slates, seamless IN/LOOP/OUT graphics, alpha stingers, or CSV batch renders.
- Motion graphics driven by measured footage/audio (karaoke or emphasis captions, punch-in jump cuts, beat-synced pulses/montages, audio visualizers, Three.js particle scenes, PiP).
- Broadcast-grade product UI demos, terminal inserts, or editorial article-highlight clips with cinematic camera rigs.
- Artistic short films directed and drawn entirely in code (Canvas/WebGL + original score + TTS).
- Rapid automated short-form videos from a topic or keywords (script + stock footage + voiceover + subtitles + BGM).
- Blank-canvas promotional videos or vertical shorts extraction managed under an approval-gated production plan.

### When NOT to Use
- Plain cuts, trims, reframing, loudness normalization, or static subtitle burn-in with no custom motion -> use [`../video-editing/SKILL.md`](../video-editing/SKILL.md).
- Audio-only cleanup, transcription, diarization, dubbing, or BGM/SFX generation -> use [`../audio/SKILL.md`](../audio/SKILL.md).
- Still thumbnails, 2D image editing, or headless 3D asset rendering -> use [`../image-rendering/SKILL.md`](../image-rendering/SKILL.md).

## Decision Matrix & Tool Routing

| Need / Use Case | Engine / Tool | Why Choose It |
|---|---|---|
| Deterministic HTML slates, lower thirds, alpha stingers, seamless `in/loop/out` segments, CSV batch graphics | **HyperFrames** (`hyperframes-skill`) | Local, fast, byte-identical on same machine, strict `scene_version: 1` schema, ProRes 4444 / WebM VP9 / RGBA PNG sequences + Velisa sidecars. |
| Motion graphics synced to real footage & measured audio (word-timed karaoke/emphasis captions, beat pulses, jump-cut punch-ins, PiP, visualizers, `--layers` for After Effects) | **Remotion + FFmpeg** (`remotion-ffmpeg-skill`) | `ffmpeg-skill` measures -> Remotion draws -> `ffmpeg-skill` verifies & delivers. Supports `--sparse` rendering, `--conform` (VFR/HDR -> CFR SDR), and `--overlay --keep-graphics`. |
| Bespoke broadcast motion graphics (product UI, authentic CLI terminal inserts, editorial highlights, continuous camera world) | **Remotion Motion Graphics** (`remotion-motion-graphics-skill`) | Fail-closed `promptible-gate.mjs` workflow: mandatory intake, official asset research cache, zero-neon policy, and independent visual critic (`>= 8/10` per category, avg `>= 8.5`). |
| Stylized artistic short film in code (99 styles: watercolor, blueprint, pixel RPG, 80s cel anime, Swiss motion, etc.) | **Lemo-Opuscar** (`lemo-opuscar`) | Directs, draws (Canvas/WebGL), scores, and narrates an entire 30–60s film in a chosen or custom `STYLE.md`. No stock footage. |
| Rapid AI short-form video from topic/keywords (script -> stock clips -> TTS -> subtitles -> BGM -> MP4) | **MoneyPrinterTurbo** | End-to-end automated pipeline with WebUI, API, CLI, and batch generation across LLM/TTS/stock providers. |
| Governed multi-step production, blank-canvas motion brief, or vertical shorts extraction with human approval | **Video Production Agent** (`video-agent`) | Enforces `plan -> ai_brief -> revise -> approve -> render -> check` with provenance, chunked 30m+ renders, and strict CONFIRM gates. |

## Step-by-Step Workflow

### 1. Probe & Intake
- **Existing footage**: Measure first before writing code or rendering:
  - Remotion + FFmpeg: `analyze.py SOURCE [--captions F.srt] [--words W.json] [--beats] -o SOURCE.timeline.json --json`.
  - If source is VFR or HDR/BT.2020, re-run with `--conform` so Remotion renders on a fixed CFR SDR BT.709 copy (original untouched; notify user of HDR->SDR tone mapping).
- **No footage / creative build**: Confirm missing parameters up front:
  - Format/aspect (`16:9`, `9:16`, `4:3`, `1:1`), duration, fps, background surface (e.g., warm light / clean dark / grid — never silently default to dark), brand kit (`--kit` / `--brand`), and CJK font file (`--font` / `--font-file`).
  - For Remotion Motion Graphics: run research preflight (`promptible-gate.mjs research` -> `init` -> `inspect`) until `BUILD AUTHORIZED`.

### 2. Plan & Dry-Run
- Validate scene requests, options JSON, and batch CSV rows before rendering (`--dry-run --json`, `scene REQUEST.json -o DIR --json`, or `video-agent --json plan`).
- Check **shape before render**: always render in the final delivery aspect (`--aspect 9:16`, `fit: blur|contain|cover`). Never render 16:9 and crop later—captions and titles will clip.
- For long footage with sparse captions/titles, enable `--sparse` (draws only active spans and composites them back via `overlay.py --place`).

### 3. Preview Cheaply Before Full Render
- **HyperFrames**: `preview SCENE_DIR -o preview.mp4 --json` (10 fps draft; `--max-duration S`).
- **Remotion + FFmpeg**: `still.py --project ./motion --comp NAME --timeline TL --at 1.5 --at 6` or `render.py --fast` (half-size).
- **Lemo-Opuscar**: Inspect one style frame / storyboard before committing to a 30–60 minute full film render.

### 4. Execute Render
- **HyperFrames**: `render SCENE_DIR -o final.mp4 --codec h264|vp9|prores|png --json` (add `--segments` for IN/LOOP/OUT splits).
- **Remotion + FFmpeg**: `render.py --project ./motion --comp NAME --timeline TL -o OUT.mp4 --json` (or `pipeline.py ... --platform youtube|reels|tiktok|shorts|x`, `--layers` for separate transparent ProRes 4444 layers).
- **Video Production Agent**: `video-agent --json render <project>` after explicit user approval (`approve`).

### 5. Verify & Visual QA (Look)
- Confirm `status: completed` and `verified: true` (exact frame count, fps, resolution, duration, and audio streams match the timeline/scene spec).
- **Visual inspection is mandatory**: inspect the contact sheet (`Look: PATH`) or preview PNGs for clipped text, tofu/missing CJK glyphs, face occlusion, and banned visual treatments.
- For Remotion Motion Graphics: run `promptible-gate.mjs candidate`, submit to a separate clean visual critic (never self-grade), and pass `promptible-gate.mjs qa` (`DELIVERY AUTHORIZED`).
- If delivering to a platform, run `deliver.py` / `check.py --platform <name>` and report all PASS/WARN/FAIL rows.

## Inputs, Outputs & Strict Guardrails

- **Inputs**: Local media/assets only for HyperFrames and Remotion + FFmpeg (remote URLs are refused). Transcripts for Remotion must match schema `transcription-skill/transcript/0.1` within `0.5 s` of source duration.
- **Outputs**: `.mp4` (H.264), `.webm` (VP9 + alpha), `.mov` (ProRes 4444 + straight alpha), RGBA PNG sequences (`frame_000001.png`), plus sidecars (`.stinger.json`, `.title.json`, `.layers.json`). Never overwrite inputs; require `--overwrite` for existing outputs.
- **Hard Guardrails**:
  - **Never invent copy or timings**: Cue text, lower-third names, chapter titles, and emphasis words belong to the user or measured transcripts. Never paraphrase captions to make them fit (adjust font size instead).
  - **No redundant voiceover text** (Motion Graphics): Display real data, UI, code, or counters—not narration already covered by captions.
  - **Zero-neon policy** (Motion Graphics): No neon glows, bloom, gradient orbs, glassmorphism, or fabricated SaaS dashboards. Use supplied or official transparent SVG logos only.
  - **CJK fonts**: Always supply or verify a CJK font (`--font` / `--font-file` / Noto Sans CJK); tofu in a contact sheet is a failed render.
  - **Exact NTSC frame rates**: Treat `23.976`, `29.97`, `59.94` as exact `N/1001` fractions (`30000/1001`), never `2997/100`.
  - **Remotion licence notice**: Mention Remotion's company licence once if the user is a for-profit organization with >3 employees.
  - **No raw CLI bypass**: Never call headless Chrome, raw `ffmpeg`, or `hyperframes` directly to bypass validation and verification checks.

## Visual Styles

When rendering via `scripts/produce_video.py` with `--engine remotion` (requires **Node.js** and **Microsoft Edge** in `remotion-engine/`), select a preset with `--style {default,flat-vector,variety-captions}` or set `"style"` in the project JSON (the CLI `--style` flag overrides the JSON key; default is `"default"`). All built-in styles enforce the zero-neon / no-glassmorphism policy. For Kokoro neural TTS + word-timed canvas explainers, use `--engine explainroo` and the [`explainroo-bridge/`](../explainroo-bridge/README.md) adapter (requires `npx`; ask before `explainroo doctor --fetch`). For HTML-native deterministic MP4 (no React), use `--engine hyperframes` and [`hyperframes-bridge/`](../hyperframes-bridge/README.md) (`npx hyperframes`; Node ≥ 22.19).

## Dependencies & Windows/PowerShell Notes

- **Core tools**: Node.js `>= 22` (HyperFrames) / `>= 20` (Remotion, Lemo-Opuscar), Python `>= 3.10` (`3.11+` for Lemo-Opuscar & MoneyPrinterTurbo), FFmpeg/ffprobe `>= 6.1` (`7+` for Lemo-Opuscar), headless Chromium.
- **Software WebGL**: Use `--gl swangle` in Remotion Three.js scenes when no GPU is present (`--gl angle` with GPU).
- **Windows/PowerShell**:
  - Use `python` instead of `python3` if MS Store alias interferes.
  - Timeouts/interrupts in HyperFrames terminate the full render tree via `taskkill /T`.
  - Write CSV/JSON inputs with `-Encoding utf8` (or pass `--encoding shift_jis` for Japanese Windows Excel CSVs in HyperFrames `batch`).
  - Pass JSON configs via files (`--options look.json`) rather than inline PowerShell strings.
