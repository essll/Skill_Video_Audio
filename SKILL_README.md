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
│   └── sample_video.json      # Minimal web-ready video + audio project example
├── scripts/
│   ├── produce_video.py       # Self-contained MP4 + audio (-14 LUFS) + SRT + QA producer
│   ├── install_skill.py       # Portable installer for Cursor / any Agent Skills host
│   ├── doctor.py              # Unified preflight for runtimes & optional sibling skills
│   ├── check_parity.py        # Bilingual parity validator (5 SKILL.md <-> SKILL.es.md pairs)
│   └── verify_all.py          # Unified verification entrypoint (BUILD_CMD)
└── tests/
    ├── test_doctor.py         # Unit tests for doctor.py
    ├── test_check_parity.py   # Unit tests for check_parity.py
    ├── test_verify_all.py     # Unit tests for verify_all.py
    └── test_produce_video.py  # Unit & real E2E render tests for produce_video.py
```

---

## Source Mapping / Mapeo de Fuentes

This skill consolidates and improves **23 source repositories** grouped strictly into four capability domains (all other workspace repositories are excluded):

Este skill consolida y mejora **23 repositorios fuente** agrupados estrictamente en cuatro dominios de capacidad (todos los demás repositorios del espacio de trabajo quedan excluidos):

| Sub-Skill | Source Folders Consolidated / Carpetas Fuente Consolidadas | Core Improvement / Mejora Principal |
|---|---|---|
| **`video/`** | `hyperframes-skill-main`, `lemo-opuscar_IA-main`, `MoneyPrinterTurbo-main`, `remotion-ffmpeg-skill-main`, `remotion-motion-graphics-skill_IA-main`, `video-production-agent-main` | Unifies deterministic HTML rendering, measurement-driven Remotion overlays, visual-critic-gated broadcast motion graphics, artistic code films, and AI short-form automation behind one clear decision matrix. |
| **`audio/`** | `audio-production-skill-main`, `voice-enhance-skill-main`, `dubbing-skill-main`, `sound-design-skill-main`, `transcription-skill-main`, `diarization-skill-main`, `media-analysis-skill-main` | Establishes a single end-to-end audio pipeline (Measure -> Transcribe/Diarize -> Clean -> Dub/Score -> Mix/Master) with unified ethics, consent, licence, and provenance gates. |
| **`video-editing/`** | `ffmpeg-skill-main`, `video-editing-skill-main`, `color-grading-skill-main`, `subtitle-skill-main`, `slide-sync-skill-main`, `nle-bridge-skill-main`, `video-production-agent-main` | Enforces the canonical post-production chain (`colour -> cut -> join -> silence -> fit -> caption/overlay -> sync -> audio -> loudness -> export`), CJK subtitle rules, slide matching, and NLE round-trips. |
| **`image-rendering/`** | `thumbnail-skill-main`, `imagemagick-skill-main`, `blender-skill-main`, `artifacts-skill-main` | Separates 2D social thumbnails, general ImageMagick processing, headless Blender 3D pipelines, and document/media verification receipts with strict non-destructive visual QA. |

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
