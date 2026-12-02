---
name: skill-video-audio-editing
description: Local-first deterministic video editing, color grading, subtitle validation/translation/burn-in/muxing, lecture slide synchronization, NLE interchange (Premiere Pro / DaVinci Resolve), and governed multi-step post-production. Consolidates ffmpeg-skill, video-editing-skill, color-grading-skill, subtitle-skill, slide-sync-skill, nle-bridge-skill, and video-production-agent. Use whenever cutting, joining, reframing, grading, subtitling, chaptering, or exporting video timelines and deliverables.
---

# Video Editing & Post-Production (`video-editing`)

Unified sub-skill for deterministic post-production, color correction, subtitling, conference slide syncing, and NLE round-trips. Consolidates `ffmpeg-skill`, `video-editing-skill`, `color-grading-skill`, `subtitle-skill`, `slide-sync-skill`, `nle-bridge-skill`, and `video-production-agent`.

## Triggers

### When to Use
- Cutting, trimming, joining, silence/filler removal, B-roll cutaways, J/L cuts, reframing (`16:9`, `9:16`, `1:1`, `4:5`), speed ramps, stabilization, audio sync, or platform exports (YouTube, Reels, TikTok, Shorts, X, ProRes, DNxHR).
- Executing typed, verifiable video edit graphs (`TRIM`, `CUT`, `CONCAT`, `SPEED`, `FIT`, `FILL`, `RESIZE`, `CROP`, `ROTATE`, `FREEZE`, `REVERSE`, `IMAGE_INSERT`, `CONDENSE`, `PUNCH_IN`, still `OVERLAY`).
- Deterministic color work: HDR (PQ/HLG/Dolby Vision) to SDR BT.709 tone mapping, `.cube` 3D LUTs, lossless color-tag retagging, primary color correction, broadcast legalization (BT.709 / EBU R103), camera matching, or OpenColorIO/ACES transforms.
- Validating subtitle timelines (overlaps, CPS, CJK East Asian Width, kinsoku, ruby, vertical text), generating SRT/WebVTT/TTML/EBU-TT-D, machine-translating cues while keeping timecodes, burning captions (including face-aware placement), or muxing multi-language soft subtitles.
- Detecting slide changes in talks/lectures, importing PDF/PPTX/KEY decks, matching slides to deck pages, generating YouTube/container chapters, splicing demo videos, laying out speaker PiP, or overlaying sharp deck pages over soft projector footage.
- Exporting/importing timelines and conform packages for Premiere Pro & DaVinci Resolve (OTIO, FCP7 XML, CMX 3600 EDL, SRT sidecars, beat markers, editor diffs).
- Governed multi-step post-production (word/transcript/semantic edits, pacing references, cut self-review, chunked 30m+ renders).

### When NOT to Use
- Custom React/HTML/Canvas motion graphics, word-timed karaoke/emphasis overlays, or artistic code films -> use [`../video/SKILL.md`](../video/SKILL.md).
- Speech transcription, speaker diarization, AI voice isolation/dereverb, TTS dubbing, or BGM/SFX generation -> use [`../audio/SKILL.md`](../audio/SKILL.md).
- Still thumbnails, general 2D image editing, headless 3D assets, or document verification receipts -> use [`../image-rendering/SKILL.md`](../image-rendering/SKILL.md).

## Decision Matrix & Tool Routing

| Task / Scope | Tool | Key Details |
|---|---|---|
| Fast single-step edit, platform preset, multicam/sync, B-roll, repair, contact sheet (`look.py`), compliance check (`check.py`) | **`ffmpeg-skill`** | 41 typed Python scripts (`cut.py`, `join.py`, `silence.py`, `fit.py`, `caption.py`, `overlay.py`, `sync.py`, `broll.py`, `render.py`, `export.py`, `check.py`, `look.py`). One ordinary edit = one call with `--json-brief`. |
| Typed edit operation graph with exact source-to-timeline provenance, smart/frame/keyframe cut precision, ripple transcript cuts | **`video-editing-skill`** | Allowlisted ops (`TRIM`, `CUT`, `CONCAT` + alpha stingers, `SPEED`, `FIT`/`FILL`/`RESIZE`, `CROP`, `ROTATE`, `FREEZE`, `REVERSE`, `IMAGE_INSERT`, `CONDENSE`, `PUNCH_IN`, still `OVERLAY`). |
| HDR->SDR tone mapping, `.cube` LUTs, lossless `RETAG`, `PRIMARY_CORRECTION`, `LEGALIZE`, `MATCH_CAMERA`, `OCIO_TRANSFORM` (ACES) | **`color-grading-skill`** | Typed `color-grading/request@1` JSON. Preserves container and supports `--keep-alpha` (`straight` / `premultiplied` where supported). |
| Subtitle validation, SRT/WebVTT/TTML/EBU-TT-D generation, offline/LLM translation, face-aware burn-in, multi-language soft mux | **`subtitle-skill`** | Enforces CJK locale profiles (JA 13ch/4cps, ZH 16ch/9cps, KO 16ch/12cps), kinsoku, ruby, `ja-broadcast` color-coded speakers, and strict warning reporting (`observation[]`). |
| Talk/conference slide detection, PDF/PPTX/KEY deck import, page matching, YouTube chapters, demo insertion, PiP layout, projector clean | **`slide-sync-skill`** | `detect --sheet`, `import`, `match` (`confidence >= 0.7`, lead `>= 0.1`), `chapters --min-chapter 10`, `insert`, `layout`, `clean` (`>= 0.8` confidence). |
| Round-trip with Premiere Pro or DaVinci Resolve (OTIO, FCP7 XML, CMX 3600 EDL, conform package, beat markers, editor diff) | **`nle-bridge-skill`** | `export`, `conform --zip`, `diff`, `import`. Reports every unexported item (effects, speed, titles) in `warnings`; `--strict` fails if anything would be dropped. |
| Governed end-to-end edit with AI brief, human CONFIRM approval, word/semantic cuts, self-review cut nudging, chunked 30m+ renders | **`video-production-agent`** | `plan -> revise -> approve -> render -> check`, plus `transcript-edit`, `pacing`, `selects`, `view`, `review`, `follow`, `rename`. |

## Step-by-Step Workflow

### 1. Probe (Skip Only for Trivial Single-Step `ffmpeg-skill` Ops)
- For deliveries, multi-step edits, or picture-changing ops, run `probe.py` (or `video-agent --json plan`) first.
- Check for **VFR** (phone/screen recordings), **HDR / Dolby Vision / Log** footage, **alpha channels**, and **start timecodes**.

### 2. Plan & Enforce Canonical Chain Order
- Run `--dry-run --json` (`plan - --json` for `video-editing` / `color-grading`) before executing multi-step or overwriting jobs.
- Always chain operations in this exact order:
  ```text
  colour -> cut -> join -> silence -> fit/reframe -> caption/overlay -> sync -> audio -> loudness -> export
  ```
- **Critical**: Never burn captions *before* cropping/reframing (e.g., 16:9 -> 9:16), or captions will land off-frame.

### 3. Execute Deterministically
- **Prefer lossless**: Use `keyframe` / `--copy` when cutting, remuxing, rotating (`90/180/270`), or stripping audio without re-encoding; use `precision: smart` (partial-GOP re-encode) or `frame` when frame accuracy is required.
- **Color**: Specify explicit `tonemap` (`mobius` for HLG, `hable` for PQ), `lut_path`, `target` retag, or primary values. Never guess creative looks.
- **Subtitles**: Validate with `subtitle-skill` first. Use `mode: "burn"` for hardcoded SRT (never VTT for burn) or `mode: "mux"` for soft tracks (prefer `.mkv`/`.webm` over `.mp4` `mov_text` when exact 2-letter BCP-47 tags must survive).
- **Slides**: Run `slide-sync detect --sheet` -> inspect sheet -> tune `--min-dwell` / `--threshold` -> `import` + `match` -> `chapters --min-chapter 10` (YouTube requires >= 3 chapters, first at 0:00, each >= 10 s).
- **NLE Round-Trip**: Export OTIO + FCP7 XML + EDL + SRT sidecar (`nle-bridge export`), and surface every `warnings` entry.

### 4. Verify & Visual QA (Look)
- Run `check.py OUTPUT --platform <name> --expect-identity <S:M>` (and `--compare master.mp4` for quality/change checks).
- **Visual QA**: Run `look.py OUTPUT --tiles 3x2` (or `slide-sync detect --sheet`) and inspect the PNG whenever the picture changed (crop, captions, color, overlays, transitions). Report `Look: <path>` and what it shows, or `pixels not inspected` if no vision is available.
- Confirm exit code `0`, `verified: true`, and exact probed metrics.

## Inputs, Outputs & Strict Guardrails

- **Inputs**: Local video/audio files, subtitle documents (`SubtitleDocument`, `.srt`, `.vtt`), `.cube` LUTs, slide decks (`.pdf`, `.pptx`, `.key`, `.odp`), NLE timelines (`.otio`, `.xml`, `.edl`), and typed JSON requests.
- **Outputs**: New media files (never overwriting inputs), sidecar subtitles, chapter files, conform zips, and JSON provenance responses.
- **Hard Guardrails**:
  - **No raw `ffmpeg`/`ffprobe` fallback**: Never hand-craft raw FFmpeg commands or pass `command`/`argv`/`filter` keys to typed skills.
  - **Never rewrite caption text**: Burn/translate cues as given; never shorten or paraphrase text to make it fit (adjust size or report `observation[]` warnings).
  - **Respect platform safe zones**: TikTok/Reels/Shorts UI covers the bottom and right edges; `16:9 -> 9:16 --fit crop` drops 70% of width (state the trade-off or offer `--fit blur`/`pad`).
  - **Alpha preservation**: Re-encodes drop alpha unless `--keep-alpha` is set; `color-grading` refuses alpha-dropping operations unless `drop_alpha: true`.
  - **Honest matching & diffs**: In `slide-sync`, report `page: null` as "not matched" (never guess from neighbors) and never invent slide titles. In `nle-bridge`, explicitly list unexported effects/speed/titles and note that files are verified with OTIO adapters, not live Premiere/Resolve.
  - **Human approval for content cuts**: Word cuts (`edit.word_cut`), semantic deletes (`edit.semantic_delete`), transcript ripples, face redaction, and publishing always require explicit user confirmation.
  - **Protected content**: In semantic deletes, numbers, doses, drug names, and people's names are protected unless explicitly named by the user.

## Dependencies & Windows/PowerShell Notes

- **Core tools**: Python `>= 3.10` (`3.9+` for some sub-packages), FFmpeg/ffprobe `>= 6.1`, `ffmpeg-skill` reachable via `--ffmpeg-skill` or `$env:FFMPEG_SKILL_DIR`.
- **Optional extras**: `pypdfium2` + LibreOffice (`soffice` on `PATH` for PPTX/KEY in `slide-sync`), `opentimelineio` (`nle-bridge[otio]`), `PyOpenColorIO` (`color-grading` ACES), Argos Translate / CTranslate2 / Ollama / DeepL (`subtitle-skill`).
- **Windows/PowerShell**:
  - Pipe stdin JSON requests cleanly with `Get-Content -Raw req.json | video-editing run - --json` (same for `color-grading`).
  - Quote file paths with spaces and use forward slashes (`/`) inside JSON documents and project IR files.
  - Set UTF-8 encoding when writing `.srt`, `.txt`, or `.json` files in PowerShell (`Set-Content -Encoding utf8`) so CJK and accented subtitles render without corruption.

## Additional & Experimental Video-Editing Tools

### `onchip-main` — GPU-Resident Video Filter Graph (Experimental / Research Prototype)
- **What it is**: **Experimental research prototype** in Rust + `wgpu` (WGSL compute shaders) that keeps decoded video frames in GPU-accessible memory across decode -> filter (`yuv2rgb`, `scale`, `overlay`, `rgb2yuv`) -> OS hardware encode without RAM round-trips.
- **When to use**: Benchmarking or prototyping zero-copy GPU filter graphs (Windows Media Foundation + D3D12 for H.264, or cross-platform PNG sequences) and comparing throughput/PSNR against FFmpeg CPU paths.
- **When NOT to use**: Production editing, audio processing, color management (BT.2020/HDR), macOS hardware encode (M2 not started), Linux Vulkan Video (roadmap), or as an FFmpeg replacement.
- **Key entry points**: Build with `cargo build --workspace` (`crates/onchip-cli/src/main.rs`); CLI commands `onchip probe [--json]`, `onchip run <job.json>`, `onchip bench <job.json> --against ffmpeg`, `onchip verify <out.mp4> --ref <ref.mp4>`.
- **Inputs / Outputs**: Declarative JSON job graphs + PNG sequences (any OS) or H.264 MP4 (Windows M1) -> filtered PNG sequence / H.264 MP4 + PSNR/benchmark JSON.
- **Caveats**: **Experimental** (M0 done, M1 Windows runs end-to-end on hardware with PIX proof pending, M2 macOS / M3 color / M4 benchmarks not started); MIT OR Apache-2.0; requires Rust toolchain and a real GPU adapter for `--ignored` GPU tests.

### `ffmpeg-skill_IA-main` — Variant / Alternative to `ffmpeg-skill-main`
- **What it is**: Maintained variant of `ffmpeg-skill-main` providing 41 local FFmpeg tools, a self-producing execution contract (SPEC), an MCP server (12 core tools by default; `FFMPEG_SKILL_MCP_FULL=1` for all 41), and a local HTML review page (`npx ffmpeg-skill review project.json --result run.json`).
- **When to use**: As a drop-in alternative to `ffmpeg-skill-main` when you want `npx ffmpeg-skill` setup, MCP tool calls, or the interactive local HTML review page for vertical/platform safe-area inspection.
- **When NOT to use**: Do not duplicate or mix `ffmpeg-skill-main` and `ffmpeg-skill_IA-main` in the same pipeline; select one via `--ffmpeg-skill` or `$env:FFMPEG_SKILL_DIR`.
- **Key entry points**: `npx ffmpeg-skill`, `npx ffmpeg-skill review`, `bin/install.js`, `SKILL.md` (MIT license; requires local `ffmpeg` 6.1+ and `python` / `python3`).
