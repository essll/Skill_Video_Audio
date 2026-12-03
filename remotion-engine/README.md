# Remotion Engine (`remotion-engine/`)

## English

This folder is the Remotion render target used by `scripts/produce_video.py --engine remotion`.

- **Requirements**: Node.js and `npm` (`npm install` inside this folder).
- **Browser**: Uses Microsoft Edge by default (`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`). You can override the browser executable path with the `SKILL_VA_BROWSER` environment variable.
- **Scope**: Renders **video frames only** (composition `Reel`). Narration TTS, pitch shifting, audio concatenation, `-14 LUFS` loudness normalization, subtitles, and final MP4 muxing are handled by `scripts/produce_video.py`.

## Español

Esta carpeta es el destino de renderizado de Remotion usado por `scripts/produce_video.py --engine remotion`.

- **Requisitos**: Node.js y `npm` (`npm install` dentro de esta carpeta).
- **Navegador**: Usa Microsoft Edge por defecto (`C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`). Puedes sobrescribir la ruta del ejecutable con la variable de entorno `SKILL_VA_BROWSER`.
- **Alcance**: Renderiza **solo cuadros de video** (composición `Reel`). La narración TTS, el ajuste de tono, la concatenación de audio, la normalización a `-14 LUFS`, los subtítulos y el mux final a MP4 son gestionados por `scripts/produce_video.py`.
