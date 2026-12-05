# Skill Video & Audio (`Skill_Video_Audio`)

> **EN:** Unified, restructured, local-first skill suite for deterministic **Video Creation**, **Audio Production**, **Video Editing**, and **Image / 3D / Artifact Rendering**.  
> **ES:** Suite unificada, reestructurada y local-first de skills para **Creación de Video**, **Producción de Audio**, **Edición de Video** y **Renderización de Imágenes / 3D / Artefactos** de forma determinista.

---

## Directory Tree / Estructura de Directorios

```text
Skill_Video_Audio/
├── README.md                  # Bilingual overview, source mapping & quick start
├── SKILL.md                   # Master orchestrator skill (English)
├── SKILL.es.md                # Skill orquestador maestro (Español)
├── plantilla.md               # Interactive video-planning prompt guide (Español)
├── video/
│   ├── SKILL.md               # Video creation & motion graphics (English)
│   └── SKILL.es.md            # Creación de video y motion graphics (Español)
├── audio/
│   ├── SKILL.md               # Audio analysis, speech, TTS, BGM/SFX & mastering (English)
│   └── SKILL.es.md            # Análisis de audio, voz, TTS, BGM/SFX y masterización (Español)
├── video-editing/
│   ├── SKILL.md               # Editing, grading, subtitles, slide-sync & NLE bridge (English)
│   └── SKILL.es.md            # Edición, color, subtítulos, diapositivas y puente NLE (Español)
├── image-rendering/
│   ├── SKILL.md               # Thumbnails, ImageMagick 2D, Blender 3D & artifacts QA (English)
│   └── SKILL.es.md            # Miniaturas, ImageMagick 2D, Blender 3D y QA de artefactos (Español)
├── examples/
│   ├── sample_video.json      # Minimal web-ready video + audio project example
│   ├── if_cpp_reel.json       # 6-scene Spanish C++ `if` reel (9:16, Helena SAPI, pitch_factor 0.94)
│   ├── assignment_operators_reel.json         # Assignment operators reel (Remotion/flat-vector)
│   └── assignment_operators_explainroo.json   # Same topic wired for `--engine explainroo`
├── remotion-engine/           # Remotion video frame renderer (Edge) for `--engine remotion`
│   ├── package.json           # Pinned Remotion + React + TypeScript dependencies
│   ├── remotion.config.ts     # Microsoft Edge browser config (`SKILL_VA_BROWSER` override)
│   ├── README.md              # Bilingual usage notes for the Remotion target
│   └── src/                   # `index.ts`, `Root.tsx`, `Reel.tsx`
├── explainroo-bridge/         # Adapter for `--engine explainroo` (npx explainroo, Kokoro TTS)
│   ├── README.md              # Setup, JSON extras, and agent notes
│   └── AGENTS.md              # When to use explainroo vs Remotion/FFmpeg
├── hyperframes-bridge/        # Adapter for `--engine hyperframes` (HTML→MP4 via npx)
│   ├── README.md
│   └── AGENTS.md
├── voicestudio-bridge/        # Local VoiceStudio TTS/API bridge (app on :3900)
│   ├── README.md
│   └── AGENTS.md
├── scripts/
│   ├── produce_video.py       # Self-contained MP4 + audio (-14 LUFS) + SRT + QA producer
│   ├── voicestudio_client.py  # VoiceStudio health + speak helper
│   ├── install_skill.py       # Portable installer for Cursor / any Agent Skills host
│   ├── doctor.py              # Unified preflight for runtimes & optional sibling skills
│   ├── check_parity.py        # Bilingual parity validator (5 SKILL.md <-> SKILL.es.md pairs)
│   └── verify_all.py          # Unified verification entrypoint (BUILD_CMD)
└── tests/
    ├── test_doctor.py         # Unit tests for doctor.py
    ├── test_check_parity.py   # Unit tests for check_parity.py
    ├── test_verify_all.py     # Unit tests for verify_all.py
    ├── test_produce_video.py  # Unit & real E2E render tests for produce_video.py
    ├── test_remotion_engine.py # Unit & integration tests for Remotion engine
    ├── test_explainroo_bridge.py # Unit tests for explainroo JSON → project adapter
    ├── test_hyperframes_bridge.py # Unit tests for HyperFrames HTML adapter
    └── test_voicestudio_client.py # Unit tests for VoiceStudio HTTP client
```

---

## Source Mapping / Mapeo de Fuentes

This skill consolidates and improves **31 unique source folders** grouped strictly into four capability domains (all other workspace repositories remain excluded: e.g., `rustevo-main`, `design-check-skill-main`, `qc-skill-main`, `ingest-skill-main`, `detection-skill-main`, `kajisho5_AI_Video-main`, and non-media agent/utility repos):

Este skill consolida y mejora **31 carpetas fuente únicas** agrupadas estrictamente en cuatro dominios de capacidad (todos los demás repositorios del espacio de trabajo permanecen excluidos: p. ej., `rustevo-main`, `design-check-skill-main`, `qc-skill-main`, `ingest-skill-main`, `detection-skill-main`, `kajisho5_AI_Video-main` y repositorios de agentes/utilidades ajenos a multimedia):

| Sub-Skill | Source Folders Consolidated / Carpetas Fuente Consolidadas | Core Improvement / Mejora Principal |
|---|---|---|
| **`video/`** | `hyperframes-skill-main`, `lemo-opuscar_IA-main`, `MoneyPrinterTurbo-main`, `remotion-ffmpeg-skill-main`, `remotion-motion-graphics-skill_IA-main`, `video-production-agent-main` | Unifies deterministic HTML rendering, measurement-driven Remotion overlays, visual-critic-gated broadcast motion graphics, artistic code films, and AI short-form automation behind one clear decision matrix. |
| **`audio/`** | `audio-production-skill-main`, `voice-enhance-skill-main`, `dubbing-skill-main`, `sound-design-skill-main`, `transcription-skill-main`, `diarization-skill-main`, `media-analysis-skill-main`, `model_600-main`, `sw-audio-main`, `voicebooth-main`, `ffmpeg-skill_IA-main` | Establishes a single end-to-end audio pipeline (Measure -> Transcribe/Diarize -> Clean -> Dub/Score -> Mix/Master) with unified ethics/consent gates, plus companion OBS auto-mix plugins, C++17 CLAP/VST3/AU plugins, vocal cover DAW, and `ffmpeg-skill_IA` audio variant. |
| **`video-editing/`** | `ffmpeg-skill-main`, `ffmpeg-skill_IA-main`, `video-editing-skill-main`, `color-grading-skill-main`, `subtitle-skill-main`, `slide-sync-skill-main`, `nle-bridge-skill-main`, `video-production-agent-main`, `onchip-main` | Enforces the canonical post-production chain (`colour -> cut -> join -> silence -> fit -> caption/overlay -> sync -> audio -> loudness -> export`), CJK subtitle rules, slide matching, NLE round-trips, `ffmpeg-skill_IA` alternative, and experimental Rust/wgpu GPU filter graph (`onchip`). |
| **`image-rendering/`** | `thumbnail-skill-main`, `imagemagick-skill-main`, `blender-skill-main`, `artifacts-skill-main`, `fresnel-main`, `hig-design-skill-main`, `stepcap-main` | Separates 2D social thumbnails, general ImageMagick processing, headless Blender 3D pipelines, document/media verification receipts, Liquid Glass Apple icon composition (`fresnel`), Apple HIG specs/mockups (`hig-design-skill`), and local step-by-step HTML guide recording (`stepcap`). |

---

## Quick Start / Inicio Rápido

### English
1. **Load the master orchestrator**: Start from `SKILL.md` so the agent routes your request to the right sub-skill(s) and enforces `probe -> plan/dry-run -> execute -> verify -> look`.
2. **Or target a domain directly**:
   - Need title cards, motion graphics, animated captions, or short films? Read `video/SKILL.md`.
   - Need transcription, speaker turns, voice cleanup, dubbing, BGM/SFX, or loudness mastering? Read `audio/SKILL.md`.
   - Need cuts, reframing, color grading, subtitles, lecture chapters, or Premiere/Resolve XML/OTIO? Read `video-editing/SKILL.md`.
   - Need YouTube thumbnails, ImageMagick batch/EXIF/brandkit edits, headless Blender 3D renders, or PDF/deck/media verification receipts? Read `image-rendering/SKILL.md`.
3. **Windows / PowerShell tip**: Use `python` (not `python3` if aliased to MS Store), pass JSON via files or `@' ... '@` here-strings, use `/` inside JSON paths, and always write UTF-8 files (`-Encoding utf8`).

### Español
1. **Carga el orquestador maestro**: Comienza por `SKILL.es.md` para que el agente enrute tu solicitud al sub-skill adecuado y aplique `sondear -> planificar/simular -> ejecutar -> verificar -> mirar`.
2. **O apunta directamente a un dominio**:
   - ¿Necesitas placas, motion graphics, subtítulos animados o cortos generados en código? Lee `video/SKILL.es.md`.
   - ¿Necesitas transcripción, diarización, limpieza de voz, doblaje, BGM/SFX o masterización de sonoridad? Lee `audio/SKILL.es.md`.
   - ¿Necesitas cortes, reencuadre, etalonaje, subtítulos, capítulos de conferencias o intercambio con Premiere/Resolve? Lee `video-editing/SKILL.es.md`.
   - ¿Necesitas miniaturas de YouTube, edición 2D con ImageMagick, renders 3D en Blender o recibos de verificación de artefactos? Lee `image-rendering/SKILL.es.md`.
3. **Consejo para Windows / PowerShell**: Usa `python` (no `python3` si apunta a Microsoft Store), pasa JSON por archivo o *here-strings* `@' ... '@`, usa `/` dentro de rutas JSON y guarda archivos siempre en UTF-8 (`-Encoding utf8`).

---

## Sub-Skills: Enable & Usage Commands / Sub-Skills: Comandos de Habilitación y Uso

### Core / Global (`SKILL.md` / `SKILL.es.md`)
- **EN:** Installs `skill-video-audio` globally for Cursor or other Agent Skills hosts, checks runtime/sibling readiness, runs bilingual parity and unit tests (20 tests), and renders standalone web-ready videos (`produce_video.py`). `produce_video.py` places scene titles centered at `y=h*0.24` and top-anchors body text at `y=h*0.38` so multi-line code blocks do not overlap the title; it also supports optional `voice.pitch_factor` (default `1.0`, resampling approximation via `asetrate` + `atempo` on local Windows SAPI voices such as Microsoft Helena es-ES and Microsoft Zira en-US). See `plantilla.md` for the interactive user planning prompt guide.
- **ES:** Instala `skill-video-audio` de forma global para Cursor u otros agentes compatibles, verifica el entorno y los skills hermanos, ejecuta pruebas de paridad/unitarias (20 pruebas) y produce videos autocontenidos listos para web (`produce_video.py`). `produce_video.py` centra el título de cada escena en `y=h*0.24` y ancla el texto del cuerpo arriba en `y=h*0.38` para que bloques multilínea de código no se superpongan con el título; además admite `voice.pitch_factor` opcional (por defecto `1.0`, aproximación por remuestreo con `asetrate` + `atempo` sobre voces locales de Windows SAPI como Microsoft Helena es-ES y Microsoft Zira en-US). Consulta `plantilla.md` para la guía interactiva de planificación de videos.
- **Requirements / Requisitos:** `python`, `ffmpeg`, `ffprobe`, `node`, `git` on `PATH` (all installed locally).

```powershell
# Install/enable globally in C:\Users\esteb\.agents\skills\skill-video-audio (use --target <dir> for other agents)
python scripts/install_skill.py --force

# Verify the installed global copy (bilingual parity across all 5 SKILL pairs)
python C:\Users\esteb\.agents\skills\skill-video-audio\scripts\check_parity.py

# Environment preflight per domain (runtimes + 31 sibling folders) and unified BUILD_CMD
python scripts/doctor.py --json
python scripts/verify_all.py

# Self-contained video + audio (-14 LUFS) + SRT + 2x2 contact sheet (dry-run or render)
python scripts/produce_video.py examples/sample_video.json -o out/demo.mp4 --dry-run --json
python scripts/produce_video.py examples/sample_video.json -o out/demo.mp4 --overwrite
python scripts/produce_video.py examples/if_cpp_reel.json -o out/if_cpp_reel.mp4 --overwrite

# Run automated unit test suite (20 tests)
python -m unittest discover -s tests -v
```

#### Remotion engine (Edge) / Motor Remotion (Edge)
- **EN:** `produce_video.py` also supports `--engine remotion` (or `"engine": "remotion"` in the project JSON) to render video frames with Remotion + Microsoft Edge (requires **Node.js** and **Microsoft Edge**) while keeping the same SAPI TTS, `-14 LUFS` loudness normalization, SRT, and MP4 mux pipeline.
- **ES:** `produce_video.py` también admite `--engine remotion` (o `"engine": "remotion"` en el JSON del proyecto) para renderizar cuadros de video con Remotion + Microsoft Edge (requiere **Node.js** y **Microsoft Edge**) manteniendo intacto el pipeline de TTS SAPI, normalización `-14 LUFS`, SRT y mux MP4.

#### explainroo engine (Kokoro) / Motor explainroo (Kokoro)
- **EN:** `--engine explainroo` converts the skill JSON into an explainroo project (`script.md` + `scenes.js` + `video.json`) and runs `npx --yes explainroo voice/render`. Adds local Kokoro TTS (Spanish), Whisper word timing, auto music/SFX, and canvas scenes. See `explainroo-bridge/README.md`. Ask before downloading models (`npx --yes explainroo doctor --fetch --language es`). Spanish also needs **espeak-ng**.
- **ES:** `--engine explainroo` convierte el JSON del skill en un proyecto explainroo (`script.md` + `scenes.js` + `video.json`) y ejecuta `npx --yes explainroo voice/render`. Aporta TTS Kokoro local (español), timing Whisper por palabra, música/SFX y escenas canvas. Ver `explainroo-bridge/README.md`. Pide permiso antes de descargar modelos (`npx --yes explainroo doctor --fetch --language es`). El español también necesita **espeak-ng**.
```powershell
# Dry-run (no download, no render)
python scripts/produce_video.py examples/assignment_operators_explainroo.json -o out/assignment_explainroo.mp4 --engine explainroo --dry-run --json

# After user approves model download:
# npx --yes explainroo doctor --fetch --language es
# python scripts/produce_video.py examples/assignment_operators_explainroo.json -o out/assignment_explainroo.mp4 --engine explainroo --overwrite
```

#### HyperFrames engine (HTML) / Motor HyperFrames (HTML)
- **EN:** `--engine hyperframes` builds an `index.html` composition and runs `npx hyperframes render` for video frames, then muxes with the skill's TTS/`-14 LUFS` pipeline (same pattern as Remotion). Requires Node.js ≥ 22.19. See `hyperframes-bridge/README.md`.
- **ES:** `--engine hyperframes` genera una composición `index.html` y ejecuta `npx hyperframes render` para los cuadros, luego hace mux con el TTS/`-14 LUFS` del skill (mismo patrón que Remotion). Requiere Node.js ≥ 22.19. Ver `hyperframes-bridge/README.md`.
```powershell
python scripts/produce_video.py examples/if_cpp_hyperframes.json -o out/if_cpp_hyperframes.mp4 --engine hyperframes --dry-run --json
```

#### VoiceStudio TTS / TTS VoiceStudio
- **EN:** Set `"voice": { "engine": "voicestudio", "voice_name": "default", "language": "es" }`. Requires the VoiceStudio desktop app open on `:3900` (AGPL-3.0). Helper: `python scripts/voicestudio_client.py health --json`. Cloning needs consent.
- **ES:** Define `"voice": { "engine": "voicestudio", "voice_name": "default", "language": "es" }`. Requiere la app VoiceStudio abierta en `:3900` (AGPL-3.0). Ayuda: `python scripts/voicestudio_client.py health --json`. La clonación exige consentimiento.
```powershell
python scripts/voicestudio_client.py health --json
python scripts/produce_video.py examples/sample_voicestudio.json -o out/sample_vs.mp4 --dry-run --json
```


#### Visual styles
- Use `--style {default,flat-vector,variety-captions}` with `--engine remotion`, or set `"style"` in the project JSON (the CLI `--style` flag overrides the JSON key; default is `"default"`).
- All styles adhere to the zero-neon / no-glassmorphism rule.

```powershell
# Install Remotion engine dependencies once (requires Node.js and Microsoft Edge)
cd remotion-engine; npm install

# Render the C++ reel using Remotion + Microsoft Edge (default, flat-vector, or variety-captions)
python scripts/produce_video.py examples/if_cpp_reel.json -o out/if_cpp_reel_remotion.mp4 --engine remotion --style flat-vector --overwrite

# Optional: override browser executable path in PowerShell
$env:SKILL_VA_BROWSER = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
```

### `video/` (`video/SKILL.md` / `video/SKILL.es.md`)
- **EN:** Programmatic video creation and motion graphics: HTML slates/stingers (HyperFrames), footage-synced Remotion + FFmpeg overlays, visual-critic-gated Remotion motion graphics, code films (Lemo-Opuscar), AI short-form automation (MoneyPrinterTurbo), and governed production (`video-agent`).
- **ES:** Creación programática de video y motion graphics: placas/stingers HTML (HyperFrames), overlays Remotion + FFmpeg sincronizados a metraje, motion graphics con crítico visual, cortos en código (Lemo-Opuscar), automatización IA (MoneyPrinterTurbo) y producción gobernada (`video-agent`).
- **Requirements / Requisitos:** `python`, `ffmpeg`, `ffprobe`, `node` on `PATH` (installed locally); sibling tool folders present under `d:\Freelancer\Skills` (some CLIs like `video-agent` require their sibling package installed).

```powershell
# Self-contained video render using the built-in producer (no sibling install needed)
python scripts/produce_video.py examples/sample_video.json -o out/video.mp4 --overwrite --json

# Remotion + FFmpeg: analyze footage, preview still, and render (from sibling remotion-ffmpeg-skill-main)
python ..\remotion-ffmpeg-skill-main\scripts\analyze.py SOURCE --json
python ..\remotion-ffmpeg-skill-main\scripts\still.py --project ./motion --comp NAME --timeline TL --at 1.5
python ..\remotion-ffmpeg-skill-main\scripts\render.py --project ./motion --comp NAME --timeline TL -o OUT.mp4 --json

# Governed production plan/render (requires video-agent installed from video-production-agent-main)
video-agent --json plan
video-agent --json render <project>
```

### `audio/` (`audio/SKILL.md` / `audio/SKILL.es.md`)
- **EN:** Local-first audio pipeline: media probing/loudness/silence analysis, local ASR transcription, anonymous speaker diarization, speech cleanup (`bleed-reduce`, `dereverb`, `isolate`), TTS narration/dubbing, BGM/SFX library & generation, and EBU R128 mixing/mastering.
- **ES:** Pipeline de audio local-first: sondeo y análisis de sonoridad/silencio, transcripción ASR local, diarización anónima, limpieza de voz (`bleed-reduce`, `dereverb`, `isolate`), narración/doblaje TTS, biblioteca/generación BGM/SFX y mezcla/masterización EBU R128.
- **Requirements / Requisitos:** `python`, `ffmpeg`, `ffprobe`, `npx` on `PATH` (installed locally); sibling audio CLIs (`media-analysis`, `transcription`, `audio-production`, etc.) require their respective sibling packages installed.

```powershell
# Probe audio/media metrics (requires media-analysis installed from media-analysis-skill-main)
media-analysis probe <input> --json

# Dry-run local ASR transcription (requires transcription installed from transcription-skill-main)
transcription transcribe --dry-run

# Plan or run a typed audio mix/master request via stdin (requires audio-production installed from audio-production-skill-main)
Get-Content -Raw request.json | audio-production run - --json

# Companion ffmpeg-skill_IA audio/video setup via npx (node/npx installed locally)
npx ffmpeg-skill
```

### `video-editing/` (`video-editing/SKILL.md` / `video-editing/SKILL.es.md`)
- **EN:** Deterministic post-production following `colour -> cut -> join -> silence -> fit -> caption/overlay -> sync -> audio -> loudness -> export`: FFmpeg edits, typed edit graphs, HDR->SDR & LUT/ACES color grading, CJK-safe subtitles, slide-sync chaptering, Premiere/Resolve NLE interchange, and experimental Rust/wgpu `onchip`.
- **ES:** Postproducción determinista en orden `colour -> cut -> join -> silence -> fit -> caption/overlay -> sync -> audio -> loudness -> export`: edición FFmpeg, grafos tipados, color HDR->SDR y LUT/ACES, subtítulos con reglas CJK, sincronización de diapositivas, puente NLE Premiere/Resolve y `onchip` experimental en Rust/wgpu.
- **Requirements / Requisitos:** `python`, `ffmpeg`, `ffprobe`, `npx` on `PATH` (installed locally); `ffmpeg-skill` reachable via `$env:FFMPEG_SKILL_DIR`; sibling CLIs (`video-editing`, `color-grading`, `slide-sync`, `nle-bridge`) require their sibling packages installed.

```powershell
# Point sibling tools to the local ffmpeg-skill-main folder
$env:FFMPEG_SKILL_DIR = "d:\Freelancer\Skills\ffmpeg-skill-main"

# Single-step FFmpeg probe, compliance check, and visual QA contact sheet (from ffmpeg-skill-main)
python ..\ffmpeg-skill-main\scripts\probe.py <input> --json
python ..\ffmpeg-skill-main\scripts\check.py OUTPUT --platform youtube
python ..\ffmpeg-skill-main\scripts\look.py OUTPUT --tiles 3x2

# Typed edit graph or color grading via stdin (requires video-editing / color-grading installed)
Get-Content -Raw req.json | video-editing run - --json

# Slide detection sheet and NLE export (requires slide-sync / nle-bridge installed)
slide-sync detect --sheet
nle-bridge export

# Companion ffmpeg-skill_IA interactive review page (npx installed locally)
npx ffmpeg-skill review project.json --result run.json
```

### `image-rendering/` (`image-rendering/SKILL.md` / `image-rendering/SKILL.es.md`)
- **EN:** Deterministic video/social thumbnails, ImageMagick 2D batch/EXIF/brandkit processing, headless Blender 3D inspection/optimization/baking/rendering, Artifact Verification Receipts (`artifact-receipt/v1`), Liquid Glass icons (`fresnel`), Apple HIG specs/mockups, and local step-by-step HTML guide recording (`stepcap`).
- **ES:** Miniaturas deterministas para video/redes, procesamiento 2D con ImageMagick (lotes, EXIF, brandkit), pipeline 3D headless en Blender, Recibos de Verificación de Artefactos (`artifact-receipt/v1`), iconos Liquid Glass (`fresnel`), mockups Apple HIG y grabación local de guías HTML (`stepcap`).
- **Requirements / Requisitos:** `python`, `ffmpeg`, `ffprobe`, `npx` on `PATH` (installed locally); `magick` (ImageMagick 7 — **requires `magick` installed**, not currently on `PATH`) and `blender` 4.2+ (**requires `blender` installed**, not currently on `PATH`); sibling CLIs (`thumbnail`, `artifacts-skill`, `stepcap`) require their packages installed.

```powershell
# Thumbnails: doctor check and JSON run via stdin (requires thumbnail installed from thumbnail-skill-main)
thumbnail doctor --json
Get-Content -Raw thumb.json | thumbnail run - --json

# ImageMagick 2D: probe and doctor check (requires magick installed; scripts in imagemagick-skill-main)
python ..\imagemagick-skill-main\scripts\_contract.py doctor --json
python ..\imagemagick-skill-main\scripts\probe.py <file> --json

# Headless Blender 3D: inspect model (requires blender installed; scripts in blender-skill-main)
python ..\blender-skill-main\scripts\info.py <file> --json

# Artifact verification receipt (requires artifacts-skill installed from artifacts-skill-main)
artifacts-skill inspect <file> --json
artifacts-skill receipt <file> --policy-preset <preset> --json

# Companion Liquid Glass icon CLI/MCP (npx installed locally) and stepcap recorder (requires stepcap installed)
npx fresnel-icon --help
stepcap doctor
```

---

## Verification & Preflight / Verificación y Preflight

```powershell
# Unified verification (BUILD_CMD: parity + doctor)
python scripts/verify_all.py

# Environment preflight only (supports --json and --strict)
python scripts/doctor.py
python scripts/doctor.py --json

# Bilingual parity check across all 5 EN/ES pairs (supports --json)
python scripts/check_parity.py

# Automated unit test suite (Python 3 stdlib unittest)
python -m unittest discover -s tests -v
```
