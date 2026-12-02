---
name: skill-video-audio-image-rendering
description: Composición determinista local de miniaturas, procesamiento de imágenes 2D con ImageMagick, inspección/optimización/horneado/renderizado 3D con Blender sin interfaz gráfica y Recibos de Verificación de Artefactos para documentos y medios complementarios. Consolida thumbnail-skill, imagemagick-skill, blender-skill y artifacts-skill. Úsese para miniaturas de video, imágenes sociales/OG/README, limpieza EXIF, kits de marca, conversión/optimización/renderizado 3D y verificación previa a entrega.
---

# Renderización de Imágenes, 3D y Artefactos (`image-rendering`)

Sub-skill unificado para manipulación determinista de imágenes 2D, miniaturas de video/redes, procesamiento 3D sin interfaz gráfica y verificación estructural/visual de artefactos. Consolida `thumbnail-skill`, `imagemagick-skill`, `blender-skill` y `artifacts-skill`.

## Activadores (Cuándo Usar y Cuándo No)

### Cuándo Usar
- Composición de miniaturas de video/redes (`youtube`, `youtube-shorts`, `tiktok`, `instagram-reels`, `instagram-feed`, `x`) con marcas de tiempo exactas, texto libre de rostros, lotes CSV, variantes verificadas a 320 px o capas PNG exactas píxel a píxel.
- Conversión, redimensionado, recorte, relleno (*pad*), rotación, compresión a presupuesto `--max-kb`, eliminación de GPS/EXIF, recorte de bordes, marcas de agua/logos, generación de favicons/iconos/kits de marca, montajes o comparación SSIM/PSNR de imágenes 2D.
- Inspección, conversión, reducción de polígonos (*decimation*), horneado de texturas (AO/normal/roughness/diffuse/combined), generación de LODs, validación de presupuestos (`three.js`, `unity`, `unreal`, `godot`, `ios-ar`, `android-ar`, `webxr`, `3d-print`, `sketchfab`) o renderizado de miniaturas/giros 360°/hojas 4 vistas/pases con alfa desde modelos 3D (`glb/gltf`, `fbx`, `obj`, `stl`, `usd/usdz`, `ply`, `abc`, `.blend`).
- Inspección, mutación segura, renderizado a PNG como evidencia, verificación estructural (`PASS/WARN/FAIL/UNKNOWN`) y emisión de recibos `artifact-receipt/v1` para PDF, PPTX, DOCX, XLSX, PNG/JPEG/WebP, HTML, SVG, CSV, Markdown, EPUB o entregables multimedia (incluyendo verificación contra fuentes, atribución de licencias y listas de ponentes).

### Cuándo NO Usar
- Edición de líneas de tiempo de video, corte de clips, incrustación de subtítulos o animación de video/GIF -> usa [`../video-editing/SKILL.es.md`](../video-editing/SKILL.es.md) o [`../video/SKILL.es.md`](../video/SKILL.es.md).
- Modelado 3D interactivo, desplegado UV desde cero o reparación automática de mallas no-manifold/auto-intersecadas -> usa Blender en modo interactivo.
- Generación de documentos (PDF/PPTX/DOCX/XLSX) desde prompts, OCR sobre escaneos o descifrado de PDFs protegidos con contraseña.

## Matriz de Decisión y Enrutamiento

| Necesidad / Tipo de Activo | Herramienta | Operaciones y Capacidades Clave |
|---|---|---|
| Miniaturas de video/redes con diseño exacto, texto libre de rostros, presets de plataforma, kits de marca (`kit@1`/`brand.json`), lotes CSV, variantes o exportación por capas PNG | **`thumbnail-skill`** | `thumbnail/validate`, `render`, `extract_frame`, `choose_frame` (ojos abiertos/nitidez), `place_text`, `render_batch`, `render_variants` (chequeo a 320 px), `render_layers`, `generate_background` local opcional (FLUX.2). |
| Edición general de imágenes 2D (HEIC/JPEG/PNG/WebP), activos OG/README, borrado EXIF/GPS, presupuesto de peso (`--max-kb`), favicons, kits de marca, alfa key/fill/defringe, comparación SSIM/PSNR | **`imagemagick-skill`** | `probe.py`, `convert.py`, `resize.py`, `thumb.py`, `crop.py`, `pad.py`, `rotate.py`, `optimize.py`, `strip.py`, `trim.py`, `overlay.py`, `adjust.py`, `montage.py`, `icons.py`, `alpha.py`, `brandkit.py`, `preset.py`, `batch.py`, `check.py`, `compare.py`, `look.py`. |
| Pipeline 3D sin interfaz gráfica (`glb/gltf`, `fbx`, `obj`, `stl`, `usd/usdz`, `ply`, `abc`, `.blend`) vía `blender -b --factory-startup` | **`blender-skill`** | `info.py`, `convert.py --verify`, `optimize.py` (`--decimate-ratio`, `--texture-max`, `--draco`/`--meshopt`/`--ktx2`, `--flip-normal-map-green`), `fit.py`, `lod.py`, `bake.py`, `anim.py`, `split.py`, `scene.py`, `render.py` (`--turntable`, `--sheet`, `--transparent`, `--passes`), `check.py --target`, `look.py` (`--wireframe`, `--textures`, `--uv` SVG, `--compare`). |
| Inspección previa a entrega, renderizado de evidencia PNG, comprobaciones de política estructural y recibos de verificación para documentos y medios | **`artifacts-skill`** | `inspect`, `plan`, `execute`, `render`, `verify --policy-preset`, `receipt` (`artifact-receipt/v1`). Políticas: `print-a4`, `print-letter`, `slides-16x9`, `spreadsheet-no-cached-errors`, `web-no-external`, `grounding_sources`, `licence_records`, `event_source`. |

## Flujo Paso a Paso

### 1. Sondeo y Verificación del Entorno
- **Imágenes 2D**: `imagemagick-skill` `probe.py <archivo> --json` (formato, dimensiones, espacio de color, alfa, GPS). Ejecuta `_contract.py doctor --json` una vez por sesión antes de usar HEIC/WebP o herramientas exclusivas de `magick` (`strip`, `trim`, `look`, `compare`, `overlay`, `icons`, `alpha`, `brandkit`).
- **Miniaturas**: `thumbnail doctor --json` para confirmar `font_id` disponibles, `ffmpeg-skill` (solo necesario para activos `video_frame`) y proveedores opcionales de fondo.
- **Activos 3D**: `blender-skill` `info.py <archivo> --json` (triángulos, materiales, UVs, aristas no-manifold, etiquetas de espacio de color, *draw calls*, grosor de pared). Nunca asumas que Blender está instalado.
- **Artefactos**: `artifacts-skill inspect <archivo> --json` (detecta el contenido real; nunca confíes solo en la extensión).

### 2. Planificación y Simulación (*Dry-Run*)
- Ejecuta `--dry-run --json` (`artifacts-skill plan`, `thumbnail/validate`, `blender-skill --dry-run`) antes de mutar o lanzar renders/horneados pesados.
- Confirma valores explícitos del usuario para dimensiones, relaciones de aspecto, colores de relleno, marcas de tiempo exactas de video, líneas de texto (con `\n` literal), `font_id` y presupuestos de destino.

### 3. Ejecución Determinista
- **Miniaturas**: Envía `{"tool": "thumbnail/<nombre>", "params": {...}}` a `thumbnail run - --json`. Usa `output.preset` (`youtube`, `tiktok`, etc.) para aplicar automáticamente los límites de la plataforma.
- **ImageMagick**: Llama únicamente a los scripts de `scripts/` con `-o <nueva_ruta> --json`. Ejecuta siempre `strip.py` para eliminar GPS/EXIF antes de publicar fotos.
- **Blender**: Usa la herramienta más acotada (`convert.py --verify` para cambios de formato; `fit.py --target <nombre>` para ajuste escalonado de presupuesto; `render.py --transparent --alpha-mode straight|premultiplied` para composición sobre video).
- **Artefactos**: Ejecuta `artifacts-skill receipt <archivo> --policy-preset <preset> --json` (o `execute -> render -> verify -> receipt`) para generar `reports/<run-id>/receipt.json` + PNGs de cada página.

### 4. Verificación y Control Visual (*Look*)
- **ImageMagick**: `check.py <salida> --input <fuente> --expect-width W --expect-height H --json`, luego `look.py` (o `look.py --pair antes despues` / `compare.py`).
- **Blender**: `check.py <salida> --target <nombre>` + `look.py --wireframe` / `--textures` / `--uv` / `--compare ANTES DESPUES` (PSNR/SSIM). En `bake.py`, verifica `min/max/mean` de píxeles en el JSON.
- **Artefactos**: Inspecciona los PNG renderizados y lee `checks[].status` por `id` (no conviertas `UNKNOWN` en `PASS`). Expón cualquier `FAIL` (texto de relleno, cifras/nombres sin sustento en fuentes, créditos de licencia faltantes, nombres/honoríficos mal escritos) sin editar el documento en silencio.

## Entradas, Salidas y Reglas Estrictas

- **Entradas**: Imágenes locales, videos (para extracción de fotogramas), modelos 3D, documentos complementarios (PDF/PPTX/DOCX/XLSX/HTML/SVG/CSV/MD/EPUB), kits de marca y solicitudes JSON tipadas.
- **Salidas**: Nuevos archivos PNG/JPEG/WebP/EXR/ProRes, activos 3D convertidos/optimizados, mapas UV en SVG y recibos `artifact-receipt/v1` con PNGs de evidencia. Las entradas nunca se modifican en su lugar.
- **Reglas Innegociables**:
  - **Sin atajos de CLI crudo**: Nunca ejecutes `magick`, `convert`, `mogrify` (estrictamente prohibido porque sobrescribe en el sitio), `sips` ni scripts `bpy` manuales fuera de los scripts del skill.
  - **Sin adivinar parámetros creativos**: Nunca inventes textos de miniatura, marcas de tiempo, dimensiones de redimensionado, colores de relleno ni valores de `adjust.py` ("un poco más brillante"). Pregunta al usuario.
  - **Seguridad de fuentes (`thumbnail-skill`)**: Referencia fuentes solo por `font_id` del registro, nunca rutas directas; un `font_id` no resuelto falla con `MISSING_INPUT` en lugar de sustituirse en silencio.
  - **Sin HTML/CSS/JS ni claves de shell**: `thumbnail-skill` rechaza `command`, `argv`, `shell`, `filter`, `executable`, `env` y cargas HTML/CSS/JS.
  - **Honestidad de alfa y mapas de normales (`blender-skill`)**: Rechaza `.mp4`/`.jpg` con `--transparent`; declara `alpha.mode` (`straight` para PNG/MOV, `premultiplied` para EXR) para `color-grading-skill`. Nunca autodetecta mapas de normales OpenGL vs. DirectX: solo invierte el canal verde si se pide explícitamente (`--flip-normal-map-green`).
  - **Políticas no vacías (`artifacts-skill`)**: Pasa siempre `--policy` o `--policy-preset` (una política vacía solo emite `WARN` ante "Lorem ipsum"/"TODO", mientras que los presets emiten `FAIL`).
  - **El control visual es responsabilidad del agente/humano**: Ninguna herramienta certifica estética por sí misma; inspecciona las imágenes resultantes o declara `píxeles no inspeccionados`.

## Dependencias y Notas para Windows/PowerShell

- **Herramientas base**: Python `>= 3.10` (`3.9+` para `imagemagick-skill`), ImageMagick 7 (`magick` en `PATH`), Blender `4.2+` (`blender` en `PATH` o `--blender` / `$env:BLENDER`), FFmpeg/ffprobe + `ffmpeg-skill` (para fotogramas de video y artefactos multimedia).
- **Extras opcionales**: `gltf-transform` y KTX-Software `ktx` (para `--draco`/`--meshopt`/`--ktx2` en Blender), LibreOffice (`soffice` en `PATH` para renderizado PPTX/DOCX/XLSX en `artifacts-skill`), Playwright + Chromium (`playwright install chromium` para renderizado de HTML/SVG/CSV/MD/EPUB).
- **Windows/PowerShell**:
  - Usa `magick` (IM7) en Windows — nunca `convert` (colisiona con la utilidad de disco integrada `convert.exe`).
  - Envía JSON a `thumbnail run - --json` mediante `Get-Content -Raw thumb.json | thumbnail run - --json`.
  - Pasa `--timeout` en renders/horneados pesados de Blender (`1800 s` por defecto) o lotes de ImageMagick (`300 s` por defecto).
  - Apunta a Blender en Windows si no está en `PATH`, p. ej. `--blender "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"`.

## Herramientas Adicionales y Complementarias de Imagen y UI

### `fresnel-main` — Compositor de Iconos Liquid Glass por Capas (Plataformas Apple)
- **Qué es**: Compositor de iconos Liquid Glass de código abierto y multiplataforma (web, escritorio Tauri, CLI y servidor MCP) que lee y escribe paquetes `.icon` reales de Apple con apariencias Default / Dark / Mono y variantes para iOS / macOS / watchOS.
- **Cuándo usar**: Al crear, editar, validar (10 comprobaciones HIG de Apple) o exportar iconos de aplicaciones Liquid Glass por capas desde SVG/PNG/JPEG en Windows, macOS o Linux.
- **Cuándo NO usar**: Miniaturas de video, procesamiento por lotes de fotos/EXIF o renderizado de mallas 3D (usa `thumbnail-skill`, `imagemagick-skill` o `blender-skill`).
- **Puntos de entrada clave**: `npx fresnel-icon --help` (`packages/cli/src/cli.ts`), `npx -y fresnel-mcp --root <dir>` (`packages/mcp/src/server.ts`), aplicación web (`apps/web`) y app de escritorio Tauri (`apps/desktop`).
- **Entradas / Salidas**: Capas SVG/PNG/JPEG de 1024×1024 o paquetes `.icon` -> `.icon`, `.icns`, `AppIcon.appiconset`, conjuntos PNG (y `Assets.car` en macOS con Xcode 26).
- **Advertencias**: Licencia MIT; CLI y MCP requieren Node.js 20+; la exportación a `Assets.car` requiere macOS con Xcode 26.

### `hig-design-skill-main` — Especificaciones Apple HIG y Mockups SVG/PNG
- **Qué es**: Agent Skill para diseñar pantallas de apps según las Human Interface Guidelines (HIG) de Apple para iPhone, iPhone Duo (plegable), iPad, Mac y Apple Watch, generando especificaciones de diseño junto con mockups SVG claro/oscuro y vistas previas PNG con dimensiones de App Store.
- **Cuándo usar**: Al producir especificaciones de pantalla alineadas a HIG, mockups SVG/PNG claro/oscuro, comparativas enmarcadas y validaciones automáticas de dimensiones, contraste y perfil sRGB antes de implementar la app.
- **Cuándo NO usar**: Implementación de código de la app, mockups con datos reales de personas/empresas o marcos oficiales de marketing de Apple (los marcos incluidos son genéricos para revisión interna).
- **Puntos de entrada clave**: `SKILL.md`, `references/hig-specs.md`, `templates/design-spec.md` y scripts en Python `scripts/frame.py`, `scripts/export_png.py`, `scripts/check_mocks.py` (`scripts/devices.py`).
- **Entradas / Salidas**: Especificación/idea de app -> `design/design-spec.md` + `design/mocks/*.svg` y `*.png` (sRGB sin transparencia) + reporte de validación automática.
- **Advertencias**: Licencia MIT; la exportación a PNG requiere `cairosvg`, `pillow` (`requirements.txt`), biblioteca Cairo del sistema y fuentes CJK (Hiragino en macOS, `fonts-noto-cjk` en Linux); las dimensiones en pt de iPhone Duo son aproximadas.

### `stepcap-main` — Grabador Local de Guías Paso a Paso y Agent Skills
- **Qué es**: Grabador local de tareas de escritorio y navegador (CLI + GUI en Python 3.11+) que captura clics/ventanas y genera tanto guías visuales para humanos (`guide.html`, `guide.md`, `checklist.html` con anotaciones numeradas, flechas y desenfoque) como Agent Skills (`SKILL.md` + capturas anotadas).
- **Cuándo usar**: Al documentar flujos repetibles de escritorio o navegador sin conexión en guías HTML/Markdown autocontenidas o en un `SKILL.md` con capturas de referencia.
- **Cuándo NO usar**: Grabación de videotutoriales en movimiento continuo o edición de líneas de tiempo (usa `video/` o `video-editing/`).
- **Puntos de entrada clave**: `stepcap doctor`, `stepcap record -o <dir>` (F9 detener, F8 pausar, F7 paso manual), `stepcap build <dir>`, `stepcap export <dir> --format both -o dist`, `stepcap skill <dir>`, `stepcap edit`, `stepcap app` (`src/stepcap/cli.py`, `skills/stepcap/SKILL.md`).
- **Entradas / Salidas**: Interacciones reales de escritorio/navegador -> `guide.html` autocontenido, `guide.md`, `checklist.html`, `images/` anotadas (WebP/PNG) y `SKILL.md` + `references/step-NN.png`.
- **Advertencias**: Licencia MIT; Python 3.11+ (o binarios PyInstaller de release, actualmente sin firma de código en Windows/macOS); requiere permisos de accesibilidad/captura de pantalla del SO (`stepcap doctor` los verifica); la edición opcional con notas de voz en Linux requiere `libportaudio2`.
