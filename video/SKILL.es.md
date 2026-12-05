---
name: skill-video-audio-video
description: Creación programática de video, motion graphics, renderizado de placas/stingers, cortos dirigidos en código y generación automática de videos cortos con IA. Enruta con precisión entre HyperFrames, Remotion + FFmpeg, Remotion Motion Graphics (con compuerta de crítico visual), Lemo-Opuscar, MoneyPrinterTurbo y Video Production Agent. Úsese al generar videos desde HTML/React/Canvas/WebGL/guiones, subtítulos animados sincronizados por palabra, visuales al ritmo del beat, capas transparentes para NLE o videos cortos automatizados.
---

# Creación de Video y Motion Graphics (`video`)

Sub-skill unificado para generar video y motion graphics mediante código. Consolida `hyperframes-skill`, `remotion-ffmpeg-skill`, `remotion-motion-graphics-skill`, `lemo-opuscar`, `MoneyPrinterTurbo` y `video-production-agent`.

## Activadores (Cuándo Usar y Cuándo No)

### Cuándo Usar
- Placas de título, tercios inferiores (*lower thirds*), pizarras de sesión, gráficos con segmentos `IN/LOOP/OUT` sin costuras, *stingers* con alfa o renderizado por lotes desde CSV.
- Motion graphics impulsados por mediciones reales de metraje/audio (subtítulos karaoke o con énfasis, *jump cuts* con *punch-in*, pulsos/montajes al beat, visualizadores de audio, escenas Three.js, PiP).
- Demos de interfaz de producto de nivel broadcast, insertos de terminal CLI o tarjetas editoriales con cámara cinematográfica continua.
- Cortometrajes artísticos dirigidos y dibujados completamente en código (Canvas/WebGL + banda sonora original + TTS).
- Generación rápida automatizada de videos cortos desde un tema o palabras clave (guion + clips de stock + locución + subtítulos + música).
- Videos promocionales desde lienzo en blanco o extracción de *shorts* verticales bajo un plan de producción con aprobaciones.

### Cuándo NO Usar
- Cortes simples, recortes, reencuadre, normalización de sonoridad o subtítulos estáticos sin animación compleja -> usa [`../video-editing/SKILL.es.md`](../video-editing/SKILL.es.md).
- Limpieza solo de audio, transcripción, diarización, doblaje o generación de BGM/SFX -> usa [`../audio/SKILL.es.md`](../audio/SKILL.es.md).
- Miniaturas fijas, edición 2D de imágenes o renderizado 3D sin interfaz gráfica -> usa [`../image-rendering/SKILL.es.md`](../image-rendering/SKILL.es.md).

## Matriz de Decisión y Enrutamiento

| Necesidad / Caso de Uso | Motor / Herramienta | Por Qué Elegirlo |
|---|---|---|
| Placas HTML deterministas, tercios inferiores, *stingers* con alfa, bucles `in/loop/out`, lotes CSV | **HyperFrames** (`hyperframes-skill`) | Local, rápido, salida idéntica bit a bit en la misma máquina, esquema estricto `scene_version: 1`, ProRes 4444 / WebM VP9 / secuencias PNG RGBA + *sidecars* Velisa. |
| Motion graphics sincronizados a metraje real y audio medido (karaoke/énfasis por palabra, pulsos al beat, *punch-in*, PiP, visualizadores, `--layers` para After Effects) | **Remotion + FFmpeg** (`remotion-ffmpeg-skill`) | `ffmpeg-skill` mide -> Remotion dibuja -> `ffmpeg-skill` verifica y entrega. Soporta `--sparse`, `--conform` (VFR/HDR -> CFR SDR) y `--overlay --keep-graphics`. |
| Motion graphics broadcast a medida (UI real de producto, insertos auténticos de terminal, resaltados editoriales, cámara continua) | **Remotion Motion Graphics** (`remotion-motion-graphics-skill`) | Flujo fail-closed `promptible-gate.mjs`: ingesta obligatoria, caché de activos oficiales, política cero neón y crítico visual independiente (`>= 8/10` por categoría, promedio `>= 8.5`). |
| Cortometraje artístico estilizado en código (99 estilos: acuarela, plano azul, pixel RPG, anime cel 80s, Swiss motion, etc.) | **Lemo-Opuscar** (`lemo-opuscar`) | Dirige, dibuja (Canvas/WebGL), musicaliza y narra un corto completo de 30–60 s siguiendo un `STYLE.md` propio o de biblioteca. Sin metraje de stock. |
| Video corto automatizado con IA a partir de tema/palabras clave (guion -> stock -> TTS -> subtítulos -> BGM -> MP4) | **MoneyPrinterTurbo** | Pipeline completo de extremo a extremo con WebUI, API, CLI y generación por lotes con múltiples proveedores LLM/TTS/stock. |
| Producción multipaso gobernada, video sin metraje desde brief o extracción de clips verticales con aprobación humana | **Video Production Agent** (`video-agent`) | Aplica `plan -> ai_brief -> revise -> approve -> render -> check` con trazabilidad, render por bloques (30m+) y compuertas CONFIRM estrictas. |

## Flujo Paso a Paso

### 1. Sondeo e Ingesta
- **Metraje existente**: Mide primero antes de escribir código o renderizar:
  - Remotion + FFmpeg: `analyze.py SOURCE [--captions F.srt] [--words W.json] [--beats] -o SOURCE.timeline.json --json`.
  - Si la fuente es VFR o HDR/BT.2020, vuelve a ejecutar con `--conform` para renderizar sobre una copia CFR SDR BT.709 (original intacto; avisa al usuario del mapeo tonal HDR->SDR).
- **Sin metraje / creación desde cero**: Confirma de antemano las opciones faltantes:
  - Formato/relación de aspecto (`16:9`, `9:16`, `4:3`, `1:1`), duración, fps, superficie de fondo (p. ej. claro cálido / oscuro limpio / cuadrícula — nunca asumas fondo oscuro en silencio), kit de marca (`--kit` / `--brand`) y archivo de fuente CJK (`--font` / `--font-file`).
  - Para Remotion Motion Graphics: ejecuta el preflight de investigación (`promptible-gate.mjs research` -> `init` -> `inspect`) hasta obtener `BUILD AUTHORIZED`.

### 2. Planificación y Simulación (*Dry-Run*)
- Valida solicitudes de escena, archivos JSON de opciones y filas CSV antes de renderizar (`--dry-run --json`, `scene REQUEST.json -o DIR --json` o `video-agent --json plan`).
- Define el **formato antes de renderizar**: dibuja siempre en la relación de aspecto final (`--aspect 9:16`, `fit: blur|contain|cover`). Nunca renderices en 16:9 para recortar después: se cortarán subtítulos y títulos.
- En metraje largo con gráficos esporádicos, activa `--sparse` (solo dibuja tramos activos y los recompone con `overlay.py --place`).

### 3. Vista Previa Económica Antes del Render Completo
- **HyperFrames**: `preview SCENE_DIR -o preview.mp4 --json` (borrador a 10 fps; `--max-duration S`).
- **Remotion + FFmpeg**: `still.py --project ./motion --comp NAME --timeline TL --at 1.5 --at 6` o `render.py --fast` (media resolución).
- **Lemo-Opuscar**: Inspecciona un fotograma de estilo o guion gráfico antes de comprometer un render completo de 30–60 minutos.

### 4. Ejecución del Render
- **HyperFrames**: `render SCENE_DIR -o final.mp4 --codec h264|vp9|prores|png --json` (añade `--segments` para dividir IN/LOOP/OUT).
- **Remotion + FFmpeg**: `render.py --project ./motion --comp NAME --timeline TL -o OUT.mp4 --json` (o `pipeline.py ... --platform youtube|reels|tiktok|shorts|x`, `--layers` para capas transparentes ProRes 4444 separadas).
- **Video Production Agent**: `video-agent --json render <project>` únicamente tras aprobación explícita (`approve`).

### 5. Verificación y Control Visual (*Look*)
- Confirma `status: completed` y `verified: true` (conteo exacto de fotogramas, fps, resolución, duración y pistas de audio).
- **La inspección visual es obligatoria**: revisa la hoja de contacto (`Look: PATH`) o los PNG de muestra para detectar texto recortado, glifos CJK rotos (tofu), rostros cubiertos o estilos prohibidos.
- En Remotion Motion Graphics: ejecuta `promptible-gate.mjs candidate`, envía la evidencia a un crítico visual independiente (nunca auto-califiques) y supera `promptible-gate.mjs qa` (`DELIVERY AUTHORIZED`).
- Si hay plataforma de destino, ejecuta `deliver.py` / `check.py --platform <nombre>` y reporta cada fila PASS/WARN/FAIL.

## Entradas, Salidas y Reglas Estrictas

- **Entradas**: Solo archivos locales para HyperFrames y Remotion + FFmpeg (URLs remotas rechazadas). Las transcripciones en Remotion deben cumplir `transcription-skill/transcript/0.1` con diferencia `<= 0.5 s` respecto a la fuente.
- **Salidas**: `.mp4` (H.264), `.webm` (VP9 + alfa), `.mov` (ProRes 4444 + alfa recto), secuencias PNG RGBA (`frame_000001.png`) y *sidecars* (`.stinger.json`, `.title.json`, `.layers.json`). Nunca sobrescribas entradas; exige `--overwrite` para sobrescribir salidas.
- **Reglas Innegociables**:
  - **Nunca inventes textos ni tiempos**: Los subtítulos, nombres de tercios inferiores, capítulos y palabras de énfasis los provee el usuario o la transcripción medida. Nunca parafrasees subtítulos para que quepan (reduce el tamaño de fuente).
  - **Sin texto redundante de locución** (Motion Graphics): Muestra datos reales, UI, código o contadores, no frases ya cubiertas por subtítulos.
  - **Política cero neón** (Motion Graphics): Sin brillos neón, *bloom*, orbes degradados, *glassmorphism* ni paneles SaaS inventados. Usa solo SVGs transparentes oficiales o aportados por el usuario.
  - **Fuentes CJK**: Proporciona o verifica siempre una fuente CJK (`--font` / `--font-file` / Noto Sans CJK); cuadros *tofu* en la hoja de contacto equivalen a trabajo fallido.
  - **Tasas NTSC exactas**: Trata `23.976`, `29.97` y `59.94` como fracciones exactas `N/1001` (`30000/1001`), nunca `2997/100`.
  - **Aviso de licencia Remotion**: Menciona una vez la licencia comercial de Remotion si el usuario es una empresa con fines de lucro de más de 3 empleados.
  - **Sin atajos de CLI crudo**: Nunca invoques Chrome, `ffmpeg` o `hyperframes` directamente saltándote las validaciones y verificaciones.

## Estilos Visuales

Al renderizar mediante `scripts/produce_video.py` con `--engine remotion` (requiere **Node.js** y **Microsoft Edge** en `remotion-engine/`), elige un estilo con `--style {default,flat-vector,variety-captions}` o define `"style"` en el JSON del proyecto (la bandera CLI `--style` sobrescribe la clave del JSON; por defecto `"default"`). Todos los estilos integrados cumplen la política cero neón / sin *glassmorphism*. Para explainers con TTS neural Kokoro y canvas sincronizado por palabra, usa `--engine explainroo` y el adaptador [`explainroo-bridge/`](../explainroo-bridge/README.md) (requiere `npx`; pide permiso antes de `explainroo doctor --fetch`). Para MP4 determinista en HTML (sin React), usa `--engine hyperframes` y [`hyperframes-bridge/`](../hyperframes-bridge/README.md) (`npx hyperframes`; Node ≥ 22.19).

## Dependencias y Notas para Windows/PowerShell

- **Herramientas base**: Node.js `>= 22` (HyperFrames) / `>= 20` (Remotion, Lemo-Opuscar), Python `>= 3.10` (`3.11+` para Lemo-Opuscar y MoneyPrinterTurbo), FFmpeg/ffprobe `>= 6.1` (`7+` para Lemo-Opuscar), Chromium sin interfaz.
- **WebGL por software**: Usa `--gl swangle` en escenas Three.js de Remotion sin GPU (`--gl angle` con GPU).
- **Windows/PowerShell**:
  - Usa `python` en vez de `python3` si el alias de Microsoft Store interfiere.
  - Los timeouts e interrupciones en HyperFrames cierran todo el árbol de procesos con `taskkill /T`.
  - Guarda CSV/JSON en UTF-8 (`-Encoding utf8`) o usa `--encoding shift_jis` para CSV de Excel japonés en HyperFrames `batch`.
  - Pasa configuraciones JSON por archivo (`--options look.json`) en lugar de cadenas JSON en línea.
