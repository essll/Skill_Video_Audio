# explainroo bridge / Puente explainroo

Optional rendering engine for `skill-video-audio`, wrapping the upstream open-source tool **[explainroo](https://github.com/vincentsch/explainroo)** (`npx --yes explainroo`).

Motor de render opcional para `skill-video-audio`, que envuelve la herramienta open-source **[explainroo](https://github.com/vincentsch/explainroo)** (`npx --yes explainroo`).

## Why / Por qué

| Gap in this skill / Hueco del skill | What explainroo adds / Qué aporta |
|---|---|
| Windows SAPI only (Helena / Zira) | Local Kokoro TTS (Spanish + male/female voices) |
| No word-level caption sync | Whisper word timing + karaoke cues |
| No built-in BGM | Generated background music + SFX |
| Flat Remotion text cards | Canvas scenes (`s.title`, `s.code`, icons, camera) |

This skill does **not** vendor the explainroo git tree. Runtime is always via `npx`.

Este skill **no** incluye el árbol git de explainroo. El runtime siempre es `npx`.

## Requirements / Requisitos

- Node.js **20.11+**, `npx`, `ffmpeg`
- Chrome or Chromium (or Playwright `chromium-headless-shell`)
- ~400–860 MB disk for Kokoro / speech models (downloaded only after user approval)
- Spanish (`language: es`) also needs **espeak-ng** on Windows ([releases](https://github.com/espeak-ng/espeak-ng/releases)); set `EXPLAINROO_ESPEAK` if needed

## One-time setup (ask the user first) / Setup único (pide OK)

```powershell
# English doctor + download models (~400–860 MB)
npx --yes explainroo doctor --fetch

# Spanish extras (speech-check model + espeak guidance)
npx --yes explainroo doctor --fetch --language es
```

Never run `--fetch` without explicit user approval.

### Windows portable espeak-ng (already configured on this machine)

Models live under `%USERPROFILE%\.cache\explainroo\`. A portable eSpeak NG 1.52 was extracted to:

- `%LOCALAPPDATA%\explainroo-espeak\espeak_ng.exe`
- `%LOCALAPPDATA%\explainroo-espeak\espeak-ng-data\`

Settings file: `%APPDATA%\explainroo\.env` with `EXPLAINROO_ESPEAK` and `ESPEAK_DATA_PATH`.  
`produce_video.py` also injects those paths when it spawns explainroo. Verify with:

```powershell
npx --yes explainroo doctor --language es --json
```

## Use via produce_video.py

```powershell
python scripts/produce_video.py examples/assignment_operators_reel.json `
  -o out/assignment_explainroo.mp4 `
  --engine explainroo `
  --overwrite --json
```

`produce_video.py` converts the skill JSON into an explainroo project (`script.md`, `scenes.js`, `video.json`), then runs `voice` + `render` and copies the MP4 to `-o`.

Project JSON extras for this engine:

```json
{
  "engine": "explainroo",
  "language": "es",
  "voice": {
    "engine": "kokoro",
    "voice_name": "ef_dora"
  },
  "explainroo": {
    "theme": "studio",
    "watermark": false,
    "captions": "auto",
    "target_seconds": 60
  }
}
```

List Kokoro voices: `npx --yes explainroo voices --language es`.

## Agent workflow (native explainroo)

For richer hand-authored scenes (markers, icons, camera), agents can also follow upstream:

```text
Make a short explainer about [topic].
Use explainroo: run npx --yes explainroo docs and follow what it prints.
Prefer size 9:16 for Shorts/Reels. Language es. watermark false.
```

See also [`AGENTS.md`](AGENTS.md) in this folder.

## License note / Licencia

explainroo is MIT (upstream). Keep its watermark policy and credits when you leave `"watermark": true`. This bridge defaults watermark to `false` for skill-produced deliverables; disclose AI narration when publishing.
