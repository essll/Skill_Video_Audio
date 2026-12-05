# VoiceStudio bridge / Puente VoiceStudio

Optional local neural TTS / transcription client for `skill-video-audio`, talking to the **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** desktop app API (`http://localhost:3900`).

Cliente opcional de TTS/transcripción local para `skill-video-audio`, hablando con la API de la app **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** (`http://localhost:3900`).

## Why / Por qué

| Gap / Hueco | What VoiceStudio adds / Qué aporta |
|---|---|
| Windows SAPI only (Helena/Zira) | Local OmniVoice TTS, voice design, cloning |
| Male / Mexican Spanish narration | Profile-based voices when configured in the app |
| Dubbing + transcription | OpenAI-compatible `/v1/audio/speech` and transcriptions |

## Requirements / Requisitos

1. Install and open the VoiceStudio desktop app ([voicestudio.sh](https://voicestudio.sh/)).
2. Confirm health: `curl http://localhost:3900/health`
3. Models download **only inside the app** after user approval — this bridge never downloads weights.

## License & consent / Licencia y consentimiento

- VoiceStudio app is **AGPL-3.0**. This bridge is a thin HTTP client; keep AGPL obligations if you redistribute modified VoiceStudio itself.
- **Voice cloning** requires a verified consent record (`dubbing/consent@1` in the audio skill). Never clone a real person without permission.
- Disclose synthetic speech when publishing.

## Use with produce_video.py

```json
{
  "voice": {
    "engine": "voicestudio",
    "voice_name": "default",
    "language": "es"
  }
}
```

```powershell
# App must be running on :3900
python scripts/produce_video.py examples/if_cpp_reel.json -o out/if_cpp_vs.mp4 --overwrite --json
```

Env overrides:

- `VOICESTUDIO_BASE_URL` (default `http://localhost:3900/v1`)
- `VOICESTUDIO_API_KEY` (default `local`)

## Standalone helper

```powershell
python scripts/voicestudio_client.py health --json
python scripts/voicestudio_client.py speak "Hola mundo" -o out/hola.wav --voice default --language es --json
```

## Agent notes

See [`AGENTS.md`](AGENTS.md). MCP (optional): `http://localhost:3900/mcp/` while the app is open.
