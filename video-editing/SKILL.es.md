---
name: skill-video-audio-editing
description: Edición de video determinista local, etalonaje de color, validación/traducción/incrustación/muxing de subtítulos, sincronización de diapositivas de conferencias, intercambio NLE (Premiere Pro / DaVinci Resolve) y postproducción multipaso gobernada. Consolida ffmpeg-skill, video-editing-skill, color-grading-skill, subtitle-skill, slide-sync-skill, nle-bridge-skill y video-production-agent. Úsese al cortar, unir, reencuadrar, etalonar, subtitular, capitular o exportar líneas de tiempo y entregables de video.
---

# Edición de Video y Postproducción (`video-editing`)

Sub-skill unificado para postproducción determinista, corrección de color, subtitulado, sincronización de diapositivas e intercambio ida y vuelta con NLEs. Consolida `ffmpeg-skill`, `video-editing-skill`, `color-grading-skill`, `subtitle-skill`, `slide-sync-skill`, `nle-bridge-skill` y `video-production-agent`.

## Activadores (Cuándo Usar y Cuándo No)

### Cuándo Usar
- Cortes, recortes, uniones, eliminación de silencios/muletillas, insertos B-roll, cortes J/L, reencuadre (`16:9`, `9:16`, `1:1`, `4:5`), rampas de velocidad, estabilización, sincronización de audio o exportaciones por plataforma (YouTube, Reels, TikTok, Shorts, X, ProRes, DNxHR).
- Ejecución de grafos tipados y verificables de edición (`TRIM`, `CUT`, `CONCAT`, `SPEED`, `FIT`, `FILL`, `RESIZE`, `CROP`, `ROTATE`, `FREEZE`, `REVERSE`, `IMAGE_INSERT`, `CONDENSE`, `PUNCH_IN`, `OVERLAY` de imagen fija).
- Trabajo determinista de color: mapeo tonal HDR (PQ/HLG/Dolby Vision) a SDR BT.709, LUTs 3D `.cube`, re-etiquetado de color sin recodificar (`RETAG`), corrección primaria, legalización broadcast (BT.709 / EBU R103), igualación entre cámaras o transformaciones OpenColorIO/ACES.
- Validación de líneas de tiempo de subtítulos (solapamientos, CPS, ancho CJK, *kinsoku*, *ruby*, texto vertical), generación de SRT/WebVTT/TTML/EBU-TT-D, traducción automática conservando códigos de tiempo, incrustación (con colocación libre de rostros) o muxing de pistas blandas multi-idioma.
- Detección de cambios de diapositiva en charlas/conferencias, importación de presentaciones PDF/PPTX/KEY, emparejamiento de páginas, capítulos de YouTube/contenedor, inserción de demos, diseño PiP de ponente o sustitución de proyector borroso por diapositivas nítidas.
- Exportación/importación de líneas de tiempo y paquetes de conformado para Premiere Pro y DaVinci Resolve (OTIO, FCP7 XML, CMX 3600 EDL, SRT, marcadores de beat, *diff* del editor).
- Postproducción gobernada multipaso (cortes por palabra/transcripción/semántica, referencias de ritmo, autorevisión de cortes, renders por bloques de 30m+).

### Cuándo NO Usar
- Motion graphics personalizados en React/HTML/Canvas, subtítulos karaoke/énfasis sincronizados por palabra o cortos artísticos en código -> usa [`../video/SKILL.es.md`](../video/SKILL.es.md).
- Transcripción de voz, diarización, aislamiento/dereverb con IA, doblaje TTS o generación de BGM/SFX -> usa [`../audio/SKILL.es.md`](../audio/SKILL.es.md).
- Miniaturas fijas, edición general de imágenes 2D, activos 3D en Blender o recibos de verificación de documentos -> usa [`../image-rendering/SKILL.es.md`](../image-rendering/SKILL.es.md).

## Matriz de Decisión y Enrutamiento

| Tarea / Alcance | Herramienta | Detalles Clave |
|---|---|---|
| Edición rápida de un paso, plantilla de plataforma, multicam/sync, B-roll, reparación, hoja de contacto (`look.py`), verificación (`check.py`) | **`ffmpeg-skill`** | 41 scripts tipados en Python (`cut.py`, `join.py`, `silence.py`, `fit.py`, `caption.py`, `overlay.py`, `sync.py`, `broll.py`, `render.py`, `export.py`, `check.py`, `look.py`). Una edición simple = una llamada con `--json-brief`. |
| Grafo tipado de edición con trazabilidad exacta fuente->línea de tiempo, precisión *smart/frame/keyframe* y cortes *ripple* por transcripción | **`video-editing-skill`** | Lista blanca de operaciones (`TRIM`, `CUT`, `CONCAT` + *stingers* alfa, `SPEED`, `FIT`/`FILL`/`RESIZE`, `CROP`, `ROTATE`, `FREEZE`, `REVERSE`, `IMAGE_INSERT`, `CONDENSE`, `PUNCH_IN`, `OVERLAY` fijo). |
| Mapeo HDR->SDR, LUTs `.cube`, `RETAG` sin pérdida, `PRIMARY_CORRECTION`, `LEGALIZE`, `MATCH_CAMERA`, `OCIO_TRANSFORM` (ACES) | **`color-grading-skill`** | Solicitud tipada `color-grading/request@1` en JSON. Conserva el contenedor y soporta `--keep-alpha` (`straight` / `premultiplied` cuando el motor lo declara). |
| Validación de subtítulos, SRT/WebVTT/TTML/EBU-TT-D, traducción offline/LLM, incrustación evitando rostros, muxing multi-idioma | **`subtitle-skill`** | Aplica perfiles CJK (JA 13car/4cps, ZH 16car/9cps, KO 16car/12cps), *kinsoku*, *ruby*, colores por hablante `ja-broadcast` y reporte estricto de advertencias (`observation[]`). |
| Detección de diapositivas, importación PDF/PPTX/KEY, emparejamiento de páginas, capítulos YouTube, inserción de demos, diseño PiP, limpieza de proyector | **`slide-sync-skill`** | `detect --sheet`, `import`, `match` (`confidence >= 0.7`, ventaja `>= 0.1`), `chapters --min-chapter 10`, `insert`, `layout`, `clean` (`>= 0.8` de confianza). |
| Ida y vuelta con Premiere Pro o DaVinci Resolve (OTIO, FCP7 XML, CMX 3600 EDL, paquete conformado, marcadores de beat, *diff*) | **`nle-bridge-skill`** | `export`, `conform --zip`, `diff`, `import`. Lista cada elemento no exportado (efectos, velocidad, títulos) en `warnings`; `--strict` falla si se perdería algo. |
| Edición gobernada de extremo a extremo con brief de IA, aprobación humana CONFIRM, cortes por palabra/semántica, autorevisión y bloques 30m+ | **`video-production-agent`** | `plan -> revise -> approve -> render -> check`, además de `transcript-edit`, `pacing`, `selects`, `view`, `review`, `follow`, `rename`. |

## Flujo Paso a Paso

### 1. Sondeo (Omitir Solo en Ediciones Triviales de un Paso con `ffmpeg-skill`)
- Para entregas, ediciones multipaso o cambios de imagen, ejecuta primero `probe.py` (o `video-agent --json plan`).
- Comprueba **VFR** (móviles/capturas de pantalla), metraje **HDR / Dolby Vision / Log**, **canales alfa** y **códigos de tiempo iniciales**.

### 2. Planificación y Orden Canónico de Cadena
- Ejecuta `--dry-run --json` (`plan - --json` en `video-editing` / `color-grading`) antes de trabajos multipaso o que sobrescriban.
- Encadena las operaciones siempre en este orden exacto:
  ```text
  color -> corte -> unión -> silencios -> reencuadre (fit) -> subtítulos/overlays -> sync -> audio -> sonoridad -> exportación
  ```
- **Crítico**: Nunca incrustes subtítulos *antes* de recortar/reencuadrar (p. ej. 16:9 -> 9:16), o quedarán fuera de cuadro.

### 3. Ejecución Determinista
- **Prioriza sin pérdida**: Usa `keyframe` / `--copy` cuando baste con cortar, remuxear, rotar (`90/180/270`) o silenciar sin recodificar; usa `precision: smart` (recodifica solo GOPs parciales) o `frame` cuando importe la precisión al fotograma.
- **Color**: Especifica explícitamente `tonemap` (`mobius` para HLG, `hable` para PQ), `lut_path`, `target` de retag o valores primarios. Nunca adivines un estilo creativo.
- **Subtítulos**: Valida primero con `subtitle-skill`. Usa `mode: "burn"` para SRT incrustado (nunca VTT para incrustar) o `mode: "mux"` para pistas activables (prefiere `.mkv`/`.webm` sobre `.mp4` `mov_text` si las etiquetas BCP-47 de 2 letras deben conservarse).
- **Diapositivas**: Ejecuta `slide-sync detect --sheet` -> inspecciona la hoja -> ajusta `--min-dwell` / `--threshold` -> `import` + `match` -> `chapters --min-chapter 10` (YouTube exige >= 3 capítulos, el primero en 0:00, cada uno >= 10 s).
- **Puente NLE**: Exporta OTIO + FCP7 XML + EDL + SRT (`nle-bridge export`) y reporta todas las `warnings`.

### 4. Verificación y Control Visual (*Look*)
- Ejecuta `check.py OUTPUT --platform <nombre> --expect-identity <S:M>` (y `--compare master.mp4` para medir pérdida o cambios).
- **Control Visual**: Ejecuta `look.py OUTPUT --tiles 3x2` (o `slide-sync detect --sheet`) e inspecciona el PNG siempre que cambie la imagen (recorte, subtítulos, color, overlays, transiciones). Reporta `Look: <ruta>` y lo observado, o `píxeles no inspeccionados` si no hay visión.
- Confirma código de salida `0`, `verified: true` y métricas medidas exactas.

## Entradas, Salidas y Reglas Estrictas

- **Entradas**: Archivos locales de video/audio, documentos de subtítulos (`SubtitleDocument`, `.srt`, `.vtt`), LUTs `.cube`, presentaciones (`.pdf`, `.pptx`, `.key`, `.odp`), líneas de tiempo NLE (`.otio`, `.xml`, `.edl`) y solicitudes JSON tipadas.
- **Salidas**: Nuevos archivos multimedia (nunca sobrescribir entradas), subtítulos *sidecar*, archivos de capítulos, paquetes zip conformados y respuestas JSON con trazabilidad.
- **Reglas Innegociables**:
  - **Sin respaldo de `ffmpeg`/`ffprobe` crudo**: Nunca construyas comandos manuales de FFmpeg ni envíes claves `command`/`argv`/`filter` a skills tipados.
  - **Nunca reescribas textos de subtítulos**: Incrusta o traduce exactamente lo entregado; nunca acortes ni parafrasees para que quepa (ajusta tamaño o reporta `observation[]`).
  - **Respeta zonas seguras de plataforma**: La interfaz de TikTok/Reels/Shorts cubre la parte inferior y derecha; `16:9 -> 9:16 --fit crop` descarta el 70% del ancho (indica la concesión u ofrece `--fit blur`/`pad`).
  - **Preservación de alfa**: Recodificar elimina el canal alfa salvo que se pase `--keep-alpha`; `color-grading` rechaza operaciones que pierdan alfa salvo `drop_alpha: true`.
  - **Emparejamiento y *diffs* honestos**: En `slide-sync`, reporta `page: null` como "no emparejado" (nunca adivines por vecindad) y nunca inventes títulos. En `nle-bridge`, indica explícitamente los efectos/velocidades/títulos no exportados y aclara que la verificación se hizo con adaptadores OTIO, no abriendo Premiere/Resolve en vivo.
  - **Aprobación humana para cortes de contenido**: Cortes por palabra (`edit.word_cut`), borrado semántico (`edit.semantic_delete`), *ripple* por transcripción, difuminado de rostros y publicación siempre requieren confirmación explícita del usuario.
  - **Contenido protegido**: En borrados semánticos, números, dosis, nombres de fármacos y nombres propios están protegidos salvo que el usuario los indique expresamente.

## Dependencias y Notas para Windows/PowerShell

- **Herramientas base**: Python `>= 3.10` (`3.9+` en algunos subpaquetes), FFmpeg/ffprobe `>= 6.1`, `ffmpeg-skill` accesible vía `--ffmpeg-skill` o `$env:FFMPEG_SKILL_DIR`.
- **Extras opcionales**: `pypdfium2` + LibreOffice (`soffice` en `PATH` para PPTX/KEY en `slide-sync`), `opentimelineio` (`nle-bridge[otio]`), `PyOpenColorIO` (`color-grading` ACES), Argos Translate / CTranslate2 / Ollama / DeepL (`subtitle-skill`).
- **Windows/PowerShell**:
  - Envía solicitudes JSON por stdin con `Get-Content -Raw req.json | video-editing run - --json` (igual para `color-grading`).
  - Entrecomilla rutas con espacios y usa barras diagonales (`/`) dentro de documentos JSON e IR de proyecto.
  - Usa codificación UTF-8 al guardar `.srt`, `.txt` o `.json` en PowerShell (`Set-Content -Encoding utf8`) para evitar corrupción en subtítulos con tildes o CJK.

## Herramientas Adicionales y Experimentales de Edición

### `onchip-main` — Grafo de Filtros de Video Residente en GPU (Experimental / Prototipo)
- **Qué es**: **Prototipo experimental de investigación** en Rust + `wgpu` (shaders de cómputo WGSL) que mantiene los fotogramas decodificados en memoria accesible por GPU desde decodificación -> filtros (`yuv2rgb`, `scale`, `overlay`, `rgb2yuv`) -> codificación por hardware del SO sin ida y vuelta a RAM.
- **Cuándo usar**: Para pruebas de rendimiento o prototipado de grafos de filtros en GPU sin copias a RAM (Windows Media Foundation + D3D12 en H.264, o secuencias PNG multiplataforma) y comparación de rendimiento/PSNR frente a FFmpeg CPU.
- **Cuándo NO usar**: Edición en producción, procesamiento de audio, gestión de color (BT.2020/HDR), codificación por hardware en macOS (M2 sin iniciar), Linux Vulkan Video (hoja de ruta) ni como reemplazo de FFmpeg.
- **Puntos de entrada clave**: Compilar con `cargo build --workspace` (`crates/onchip-cli/src/main.rs`); comandos CLI `onchip probe [--json]`, `onchip run <job.json>`, `onchip bench <job.json> --against ffmpeg`, `onchip verify <out.mp4> --ref <ref.mp4>`.
- **Entradas / Salidas**: Grafos JSON declarativos + secuencias PNG (cualquier SO) o MP4 H.264 (Windows M1) -> secuencia PNG / MP4 H.264 filtrado + JSON de PSNR/benchmark.
- **Advertencias**: **Experimental** (M0 completado, M1 Windows corre de extremo a extremo con prueba PIX pendiente, M2 macOS / M3 color / M4 benchmarks sin iniciar); licencia MIT OR Apache-2.0; requiere cadena de compilación Rust y adaptador GPU real para pruebas `--ignored`.

### `ffmpeg-skill_IA-main` — Variante / Alternativa a `ffmpeg-skill-main`
- **Qué es**: Variante mantenida de `ffmpeg-skill-main` con 41 herramientas locales de FFmpeg, contrato de ejecución autogenerado (SPEC), servidor MCP (12 herramientas base por defecto; `FFMPEG_SKILL_MCP_FULL=1` para las 41) y página local de revisión HTML (`npx ffmpeg-skill review project.json --result run.json`).
- **Cuándo usar**: Como alternativa directa a `ffmpeg-skill-main` cuando prefieras instalación vía `npx ffmpeg-skill`, llamadas MCP o la página HTML local de revisión para inspeccionar zonas seguras verticales/de plataforma.
- **Cuándo NO usar**: No dupliques ni mezcles `ffmpeg-skill-main` y `ffmpeg-skill_IA-main` en el mismo pipeline; selecciona una sola vía `--ffmpeg-skill` o `$env:FFMPEG_SKILL_DIR`.
- **Puntos de entrada clave**: `npx ffmpeg-skill`, `npx ffmpeg-skill review`, `bin/install.js`, `SKILL.md` (licencia MIT; requiere `ffmpeg` 6.1+ y `python` / `python3` locales).
