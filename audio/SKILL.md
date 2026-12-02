---
name: skill-video-audio-audio
description: Local-first deterministic audio measurement, speech transcription, speaker diarization, AI/DSP voice enhancement, TTS narration and dubbing, BGM/SFX sourcing and generation, and multi-track mixing/loudness mastering. Consolidates media-analysis, transcription, diarization, voice-enhance, dubbing, sound-design, and audio-production skills. Use for any speech, voice, sound design, music bed, transcription, or audio mastering task.
---

# Audio Production & Speech (`audio`)

Unified sub-skill for measuring, transcribing, cleaning, synthesizing, scoring, mixing, and mastering audio locally with strict provenance and consent rules. Consolidates `media-analysis-skill`, `transcription-skill`, `diarization-skill`, `voice-enhance-skill`, `dubbing-skill`, `sound-design-skill`, and `audio-production-skill`.

## Triggers

### When to Use
- Measuring media facts: duration, codecs, channel layout, loudness (LUFS/true peak), silence ranges, noise floor, integrity, VAD speech regions, applause/laughter events, highlight signals, or live-growing recordings.
- Transcribing speech locally to structured timestamped JSON / SRT / VTT, aligning a known script, searching phrases (`find`), or transcribing multi-mic panels.
- Identifying anonymous speaker turns (`SPEAKER_00`, `SPEAKER_01`, ...), counting speakers, detecting overlap, or proposing roster names from consented voiceprints / lower-third OCR.
- Cleaning recorded speech: multi-mic cross-talk reduction (`bleed-reduce`), room dereverberation (`dereverb`), or AI voice isolation (`isolate`).
- Synthesizing narration (`narrate`), dubbing pre-translated lines (`dub`), or generating gap-fitted audio description (`describe`).
- Managing licensed BGM/SFX libraries, creating seamless loop beds and cut-timed stingers, generating SFX cue sheets, or generating local AI BGM/SFX.
- Executing typed audio production graphs: gain, trim, silence/filler removal, multi-track mixing, ducking, automixing panels, language tracks, stems, and EBU R128 / ATSC A/85 loudness mastering.

### When NOT to Use
- Video cuts, reframing, color grading, subtitle styling/burn-in, slide chapters, or NLE XML/OTIO export -> use [`../video-editing/SKILL.md`](../video-editing/SKILL.md).
- Translating subtitle/script text -> use `subtitle-skill` in [`../video-editing/SKILL.md`](../video-editing/SKILL.md) (none of the audio tools translate).
- Rendering visual motion graphics, audiograms, or thumbnails -> use [`../video/SKILL.md`](../video/SKILL.md) or [`../image-rendering/SKILL.md`](../image-rendering/SKILL.md).

## Decision Matrix & Tool Routing

| Stage / Task | Tool | Key Operations & Notes |
|---|---|---|
| **1. Measure** (facts only, never edits) | `media-analysis` | `probe`, `analyze --kind media_probe\|audio_format\|silence\|loudness\|noise_floor\|integrity\|speech_regions\|audio_events\|highlight_signals`, `follow` (live MKV/TS/fMP4), `highlights`. |
| **2. Transcribe** (local ASR) | `transcription` | `transcribe` (`faster_whisper` default; optional `haas_ja`, `speechcpp`, `whisperx`, `qwen3_asr`, `stable_ts` for script alignment), `--word-timestamps`, `--word-segmentation dictionary` (JA), `--chunk-seconds 600` (resumable), `--per-channel` (multi-mic), `find`, `select`, `export`, `check`. |
| **3. Diarize** (anonymous turns) | `diarization` | `diarize` (pyannote.audio 4.x local pipeline, `--num-speakers` or `--min/max-speakers`, `--chunk-seconds 1800`), `assign` (merges `speaker_id` into transcript), `enroll` (consented voiceprint), `name` (roster proposals only). |
| **4. Clean Speech** (heavy restoration) | `voice-enhance` | `bleed-reduce` (STABLE, multi-mic cross-talk), `dereverb` (EXPERIMENTAL, `nara_wpe`), `isolate` (EXPERIMENTAL, DeepFilterNet3 48 kHz mono or opt-in `dpdfnet`), `remux` (video copied untouched). Resumable in 600 s blocks. |
| **5. Narrate / Dub / Describe** (local TTS) | `dubbing` | `narrate`, `dub` (pre-translated cues, `--duck`, `--on-unfit keep`), `describe` (`--detect-gaps` or `--gaps`), `fit --rate`, `terms`, `watermark`. Engines: Chatterbox (default, Perth watermark), VOICEVOX, Style-Bert-VITS2, Kokoro, Qwen3-TTS, Pocket TTS. |
| **6. Music & SFX** (WAVs only, no mixing) | `sound-design` | **Library-first**: `library-import`, `library-index`, `library-pick`. **Processing**: `loop-bed`, `stinger --peak-at`, `seam-check`, `sfx-cues`. **Generative (opt-in)**: `generate-bgm` (ACE-Step 1.5), `generate-sfx` (EzAudio, requires user acknowledgement). |
| **7. Mix & Master** (typed graph) | `audio-production` | `NORMALIZE`, `LOUDNESS_SET` (multi-target EBU R128 / ATSC A/85), `MIX` (2–8 tracks + ducking/panning), `MIX_TRACKS` (language-tagged MKV/MP4), `AUTOMIX` (gain-sharing panel mics), `SILENCE_REMOVE`, `FILLER_REMOVE`, `stems`, `voice` presets, format conversion. |

## Step-by-Step Workflow

### 1. Probe & Environment Check
- Run `media-analysis probe <input> --json` and targeted kinds (`loudness`, `silence`, `noise_floor`, `integrity`) first.
- On a new machine or after an `ENGINE_UNAVAILABLE` / `MODEL_NOT_FOUND` error, run `<tool> doctor --json` to check installed local engines and models. Never download weights automatically.

### 2. Plan & Dry-Run
- Run `--dry-run --json` (`transcription transcribe --dry-run`, `media-analysis analyze --dry-run`, `audio-production plan - --json`) before long ASR/processing jobs to inspect duration, cache status, and operations.
- For multi-step restoration, enforce the signal order: **align tracks first** (`ffmpeg-skill sync`) -> **`bleed-reduce`** (needs all mics) -> **`dereverb` or `isolate`** per track -> **`audio-production` mix/duck/master**.
- For BGM/SFX, always check the user's licensed library (`sound-design library-index` / `library-pick`) before offering AI generation.

### 3. Execute with Explicit Parameters
- **Transcription**: Pass `--language <code>` when known (required for chunked runs and single-language models like `distil-large-v3.5`). Use `--offline` in air-gapped environments.
- **Voice Enhancement**: Confirm 48 kHz sample rate before `voice-enhance isolate` (non-48 kHz fails with `FFMPEG_SKILL_UNAVAILABLE` rather than silently resampling).
- **Dubbing**: Supply already-translated cues and `--translation-note`. Use `--pronunciation terms.json` for domain terms (never invent readings).
- **Mixing & Mastering**: Provide explicit typed values in `audio-production/request@1`: `target_lufs`, `true_peak_db`, `tolerance_lufs`, `window_ms`, `max_gain_rate_db_per_s`, and caller-supplied silence/filler ranges.

### 4. Verify & Report Honestly
- Verify `ok: true` / exit code `0`, probed duration, A/V delta (`0.000 s`), measured LUFS & true peak, and cache/chunk provenance.
- Check loop seams with `sound-design seam-check` (click ratio, level diff, band diff) and Chatterbox watermarks with `dubbing watermark`.
- Report all `warnings`, `unassigned` speaker counts, `kept_original` dubbed lines, `obligations.credit`, and `disclosure.publish.append`.

## Inputs, Outputs & Strict Guardrails

- **Inputs**: Local media (`mp4`, `mov`, `mkv`, `wav`, `flac`, `m4a`, `mp3`, `mka`), structured JSON requests (`audio-production/request@1`, `media-analysis`), and pre-translated cues (`.srt`, `.vtt`, `.json`).
- **Outputs**: Structured JSON observations/transcripts/turns, uncompressed `.wav` stems/beds/stingers, mastered audio/container deliverables, and provenance records. Inputs are never modified; outputs require `--overwrite` to replace existing files.
- **Hard Guardrails**:
  - **Voice Cloning Consent (`CONSENT_REQUIRED`)**: Any real person's reference voice (or non-JVNV Style-Bert-VITS2 model) requires a verified `dubbing/consent@1` record with SHA-256 hashes of the consent evidence and reference audio. Never fabricate, edit, or bypass a consent record.
  - **EzAudio Training-Data Gate (`CONFIRMATION_REQUIRED`)**: Show the user the YouTube training-data notice and pass `--acknowledge-ezaudio-training-data` *only* after explicit agreement.
  - **Licence Honesty**: Refuse missing/placeholder licences (`LICENCE_REQUIRED`). Always say **"declared as <licence>"**, never **"cleared"**. Warn on `--content-id registered`, non-commercial, or no-derivatives terms, and carry every `credit` / `attribution` to publication.
  - **Watermark & AI Disclosure**: Never strip the Chatterbox Perth watermark or drop `disclosure.line` / `disclosure.labels`.
  - **Anonymous Speakers**: `SPEAKER_00` is an anonymous voice cluster, never a person's name. `diarization name` outputs proposals only—require human confirmation before naming anyone in transcripts or subtitles.
  - **No Guessing Production Values**: `audio-production` has zero creative defaults (`target_lufs`, `true_peak_db`, `AUTOMIX` parameters) and rejects raw `command`/`argv`/`filter` strings.
  - **Never Rewrite ASR Output**: Report transcripts as recognized (`raw_text` preserved even with `--corrections`). Note that `confidence` is window-level `exp(avg_logprob)`, not a calibrated probability.

## Dependencies & Windows/PowerShell Notes

- **Core tools**: Python `>= 3.9` (`3.10+` for WhisperX / Qwen3-ASR; `3.11–3.12` for ACE-Step), FFmpeg/ffprobe + `ffmpeg-skill` on `PATH` or via `--ffmpeg-skill` / `$env:FFMPEG_SKILL_DIR`.
- **Optional local engines**: `faster-whisper`, `pyannote.audio 4.x` (local pipeline dir), `deep-filter` binary + `DeepFilterNet3_onnx.tar.gz`, `nara_wpe`, `numpy` (`crosstalk`), Chatterbox / VOICEVOX (`127.0.0.1:50021`) / Kokoro, ACE-Step 1.5 (2B `< 4 GB` VRAM; 4B XL requires `>= 20 GB` VRAM), EzAudio-XL.
- **Windows/PowerShell**:
  - Pipe JSON requests to `audio-production run - --json` or `media-analysis run - --json` using UTF-8 files: `Get-Content -Raw request.json | audio-production run - --json`.
  - Set model/binary environment variables in PowerShell with `$env:VOICE_ENHANCE_DFN_MODEL = "C:\path\to\DeepFilterNet3_onnx.tar.gz"`, `$env:SOUND_DESIGN_ACESTEP_CHECKPOINTS = "..."`, etc.
  - Use `--chunk-seconds` / `--block-seconds` on long recordings so interrupted Windows runs resume cleanly from cache.
