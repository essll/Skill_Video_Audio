# VoiceStudio bridge — agent notes

Use VoiceStudio when the user wants neural / cloned / designed voices beyond Windows SAPI or explainroo Kokoro.

## Hard rules

1. The **desktop app must already be running** (`http://localhost:3900/health`). Do not install or download models without explicit user approval.
2. **Never clone a voice** without a verified consent record. Ask the user first.
3. Prefer `voice.engine: "voicestudio"` in project JSON for `produce_video.py`, or the helper `scripts/voicestudio_client.py`.
4. Report AGPL-3.0 / AI disclosure notes when publishing.

## Workflow

```powershell
python scripts/voicestudio_client.py health --json
python scripts/produce_video.py examples/if_cpp_reel.json -o out/x.mp4 --overwrite --json
# with voice.engine = voicestudio in the JSON
```

If health fails: tell the user to open VoiceStudio; do not invent audio.

## Do not

- Do not vendor or fork VoiceStudio into this skill (AGPL surface).
- Do not expose the local API beyond loopback.
- Do not skip consent for cloning.
