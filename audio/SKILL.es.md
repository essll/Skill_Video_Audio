---
name: skill-video-audio-audio
description: Medición determinista de audio local, transcripción de voz, diarización de hablantes, limpieza de voz con IA/DSP, narración y doblaje TTS, biblioteca y generación de BGM/SFX, y mezcla/masterización multipista. Consolida media-analysis, transcription, diarization, voice-enhance, dubbing, sound-design y audio-production. Úsese para cualquier tarea de análisis de audio, voz, diseño sonoro, música de fondo, transcripción o masterización.
---

# Producción de Audio y Voz (`audio`)

Sub-skill unificado para medir, transcribir, limpiar, sintetizar, musicalizar, mezclar y masterizar audio localmente con trazabilidad y reglas estrictas de consentimiento. Consolida `media-analysis-skill`, `transcription-skill`, `diarization-skill`, `voice-enhance-skill`, `dubbing-skill`, `sound-design-skill` y `audio-production-skill`.

## Activadores (Cuándo Usar y Cuándo No)

### Cuándo Usar
- Medición de hechos técnicos: duración, códecs, canales, sonoridad (LUFS/true peak), rangos de silencio, piso de ruido, integridad, regiones de voz (VAD), aplausos/risas, señales de momentos destacados o grabaciones aún en curso.
- Transcripción local de voz a JSON estructurado con marcas de tiempo / SRT / VTT, alineación de un guion conocido, búsqueda de frases (`find`) o transcripción por micrófono en paneles.
- Identificación anónima de turnos de hablante (`SPEAKER_00`, `SPEAKER_01`, ...), conteo de hablantes, detección de solapamientos o propuestas de nombres mediante huellas vocales con consentimiento / OCR de tercios inferiores.
- Limpieza de voz grabada: reducción de sangrado entre micrófonos (`bleed-reduce`), eliminación de reverberación (`dereverb`) o aislamiento de voz con IA (`isolate`).
- Síntesis de narración (`narrate`), doblaje de líneas ya traducidas (`dub`) o audiodescripción encajada en pausas (`describe`).
- Gestión de bibliotecas licenciadas de BGM/SFX, creación de bucles sin costuras y *stingers* sincronizados al corte, hojas de eventos SFX o generación local de BGM/SFX con IA.
- Ejecución de grafos tipados de audio: ganancia, recorte, eliminación de silencios/muletillas, mezcla multipista, *ducking*, *automix* de paneles, pistas por idioma, *stems* y masterización EBU R128 / ATSC A/85.

### Cuándo NO Usar
- Cortes de video, reencuadre, etalonaje, estilo/incrustación de subtítulos, capítulos de diapositivas o exportación XML/OTIO para NLE -> usa [`../video-editing/SKILL.es.md`](../video-editing/SKILL.es.md).
- Traducción de subtítulos o guiones -> usa `subtitle-skill` en [`../video-editing/SKILL.es.md`](../video-editing/SKILL.es.md) (ninguna herramienta de audio traduce).
- Renderizado de motion graphics, audiogramas o miniaturas -> usa [`../video/SKILL.es.md`](../video/SKILL.es.md) o [`../image-rendering/SKILL.es.md`](../image-rendering/SKILL.es.md).

## Matriz de Decisión y Enrutamiento

| Etapa / Tarea | Herramienta | Operaciones Clave y Notas |
|---|---|---|
| **1. Medir** (solo hechos, nunca edita) | `media-analysis` | `probe`, `analyze --kind media_probe\|audio_format\|silence\|loudness\|noise_floor\|integrity\|speech_regions\|audio_events\|highlight_signals`, `follow` (MKV/TS/fMP4 en vivo), `highlights`. |
| **2. Transcribir** (ASR local) | `transcription` | `transcribe` (`faster_whisper` por defecto; opcionales `haas_ja`, `speechcpp`, `whisperx`, `qwen3_asr`, `stable_ts` para alineación de guion), `--word-timestamps`, `--word-segmentation dictionary` (JA), `--chunk-seconds 600` (reanudable), `--per-channel` (multimicrófono), `find`, `select`, `export`, `check`. |
| **3. Diarizar** (turnos anónimos) | `diarization` | `diarize` (pyannote.audio 4.x local, `--num-speakers` o `--min/max-speakers`, `--chunk-seconds 1800`), `assign` (fusiona `speaker_id` en la transcripción), `enroll` (huella vocal con consentimiento), `name` (solo propuestas de lista). |
| **4. Limpiar Voz** (restauración pesada) | `voice-enhance` | `bleed-reduce` (ESTABLE, diafonía entre micrófonos), `dereverb` (EXPERIMENTAL, `nara_wpe`), `isolate` (EXPERIMENTAL, DeepFilterNet3 48 kHz mono o `dpdfnet` opcional), `remux` (video copiado intacto). Reanudable por bloques de 600 s. |
| **5. Narrar / Doblar / Describir** (TTS local) | `dubbing` | `narrate`, `dub` (líneas ya traducidas, `--duck`, `--on-unfit keep`), `describe` (`--detect-gaps` o `--gaps`), `fit --rate`, `terms`, `watermark`. Motores: Chatterbox (predeterminado, marca Perth), VOICEVOX, Style-Bert-VITS2, Kokoro, Qwen3-TTS, Pocket TTS. |
| **6. Música y SFX** (solo WAV, sin mezcla) | `sound-design` | **Biblioteca primero**: `library-import`, `library-index`, `library-pick`. **Procesamiento**: `loop-bed`, `stinger --peak-at`, `seam-check`, `sfx-cues`. **Generativo (opcional)**: `generate-bgm` (ACE-Step 1.5), `generate-sfx` (EzAudio, requiere confirmación del usuario). |
| **7. Mezclar y Masterizar** (grafo tipado) | `audio-production` | `NORMALIZE`, `LOUDNESS_SET` (múltiples perfiles EBU R128 / ATSC A/85), `MIX` (2–8 pistas + ducking/paneo), `MIX_TRACKS` (MKV/MP4 con etiquetas de idioma), `AUTOMIX` (ganancia compartida), `SILENCE_REMOVE`, `FILLER_REMOVE`, `stems`, presets `--voice`, conversión de formato. |

## Flujo Paso a Paso

### 1. Sondeo y Verificación del Entorno
- Ejecuta primero `media-analysis probe <entrada> --json` y los análisis necesarios (`loudness`, `silence`, `noise_floor`, `integrity`).
- En una máquina nueva o tras un error `ENGINE_UNAVAILABLE` / `MODEL_NOT_FOUND`, ejecuta `<herramienta> doctor --json` para ver motores y modelos locales instalados. Nunca descargues pesos automáticamente.

### 2. Planificación y Simulación (*Dry-Run*)
- Ejecuta `--dry-run --json` (`transcription transcribe --dry-run`, `media-analysis analyze --dry-run`, `audio-production plan - --json`) antes de procesos largos para revisar duración, caché y operaciones.
- En restauración multipaso, respeta el orden de señal: **alinear pistas primero** (`ffmpeg-skill sync`) -> **`bleed-reduce`** (necesita todos los micrófonos) -> **`dereverb` o `isolate`** por pista -> **mezcla/ducking/masterización con `audio-production`**.
- Para BGM/SFX, consulta primero la biblioteca licenciada del usuario (`sound-design library-index` / `library-pick`) antes de proponer generación con IA.

### 3. Ejecución con Parámetros Explícitos
- **Transcripción**: Pasa `--language <código>` cuando se conozca (obligatorio en modo por bloques y modelos de un solo idioma como `distil-large-v3.5`). Usa `--offline` en entornos aislados.
- **Limpieza de Voz**: Confirma frecuencia de 48 kHz antes de `voice-enhance isolate` (otras frecuencias fallan con `FFMPEG_SKILL_UNAVAILABLE` en lugar de remuestrear en silencio).
- **Doblaje**: Entrega líneas ya traducidas junto con `--translation-note`. Usa `--pronunciation terms.json` para términos especializados (nunca inventes lecturas).
- **Mezcla y Masterización**: Proporciona valores explícitos tipados en `audio-production/request@1`: `target_lufs`, `true_peak_db`, `tolerance_lufs`, `window_ms`, `max_gain_rate_db_per_s` y rangos de silencio/muletillas decididos por el llamador.

### 4. Verificación y Reporte Honesto
- Verifica `ok: true` / código de salida `0`, duración medida, delta A/V (`0.000 s`), LUFS y *true peak* medidos, y trazabilidad de caché/bloques.
- Valida costuras de bucles con `sound-design seam-check` (ratio de clic, diferencia de nivel y bandas) y marcas de agua de Chatterbox con `dubbing watermark`.
- Reporta todas las `warnings`, segmentos `unassigned`, líneas `kept_original`, `obligations.credit` y `disclosure.publish.append`.

## Entradas, Salidas y Reglas Estrictas

- **Entradas**: Medios locales (`mp4`, `mov`, `mkv`, `wav`, `flac`, `m4a`, `mp3`, `mka`), solicitudes JSON estructuradas (`audio-production/request@1`, `media-analysis`) y líneas ya traducidas (`.srt`, `.vtt`, `.json`).
- **Salidas**: JSON estructurados de observaciones/transcripciones/turnos, archivos `.wav` sin comprimir (pistas/camas/stingers), entregables masterizados y registros de trazabilidad. Las entradas nunca se modifican; sobrescribir una salida exige `--overwrite`.
- **Reglas Innegociables**:
  - **Consentimiento de Clonación de Voz (`CONSENT_REQUIRED`)**: Cualquier voz de referencia real (o modelo Style-Bert-VITS2 distinto a JVNV) exige un registro verificado `dubbing/consent@1` con hashes SHA-256 de la evidencia y del audio de referencia. Nunca fabriques, edites ni omitas el consentimiento.
  - **Compuerta de Datos de EzAudio (`CONFIRMATION_REQUIRED`)**: Muestra al usuario el aviso sobre datos de entrenamiento de YouTube y pasa `--acknowledge-ezaudio-training-data` *solo* tras su aceptación explícita.
  - **Honestidad de Licencias**: Rechaza licencias ausentes o de relleno (`LICENCE_REQUIRED`). Di siempre **"declarada como <licencia>"**, nunca **"liberada/cleared"**. Advierte sobre `--content-id registered`, uso no comercial o sin derivados, y traslada cada `credit` / `attribution` a la publicación.
  - **Marca de Agua y Aviso de IA**: Nunca elimines la marca de agua Perth de Chatterbox ni omitas `disclosure.line` / `disclosure.labels`.
  - **Hablantes Anónimos**: `SPEAKER_00` es un clúster de voz anónimo, nunca el nombre de una persona. `diarization name` solo emite propuestas: exige confirmación humana antes de poner nombres en transcripciones o subtítulos.
  - **Sin Valores Predeterminados de Producción**: `audio-production` no adivina parámetros (`target_lufs`, `true_peak_db`, `AUTOMIX`) y rechaza campos `command`/`argv`/`filter`.
  - **Nunca Reescribas la Transcripción**: Reporta lo reconocido textualmente (`raw_text` se conserva incluso con `--corrections`). Recuerda que `confidence` es `exp(avg_logprob)` por ventana, no una probabilidad calibrada.

## Dependencias y Notas para Windows/PowerShell

- **Herramientas base**: Python `>= 3.9` (`3.10+` para WhisperX / Qwen3-ASR; `3.11–3.12` para ACE-Step), FFmpeg/ffprobe + `ffmpeg-skill` en `PATH` o mediante `--ffmpeg-skill` / `$env:FFMPEG_SKILL_DIR`.
- **Motores locales opcionales**: `faster-whisper`, `pyannote.audio 4.x` (directorio local), binario `deep-filter` + `DeepFilterNet3_onnx.tar.gz`, `nara_wpe`, `numpy` (`crosstalk`), Chatterbox / VOICEVOX (`127.0.0.1:50021`) / Kokoro, ACE-Step 1.5 (2B `< 4 GB` VRAM; 4B XL requiere `>= 20 GB` VRAM), EzAudio-XL.
- **Windows/PowerShell**:
  - Envía solicitudes JSON a `audio-production run - --json` o `media-analysis run - --json` desde archivos UTF-8: `Get-Content -Raw request.json | audio-production run - --json`.
  - Configura variables de entorno de modelos/binarios en PowerShell con `$env:VOICE_ENHANCE_DFN_MODEL = "C:\ruta\DeepFilterNet3_onnx.tar.gz"`, `$env:SOUND_DESIGN_ACESTEP_CHECKPOINTS = "..."`, etc.
  - Usa `--chunk-seconds` / `--block-seconds` en grabaciones largas para que las ejecuciones interrumpidas en Windows se reanuden desde caché.
