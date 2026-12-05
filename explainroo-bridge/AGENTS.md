# explainroo bridge — agent notes

When the user asks for an explainer with **neural voice**, **word-synced captions**, **auto music**, or `--engine explainroo`, use this bridge.

## Preferred path (skill JSON)

1. Write or reuse a project JSON under `examples/` (same schema as Remotion/FFmpeg).
2. Dry-run:
   `python scripts/produce_video.py <project.json> -o out/<name>.mp4 --engine explainroo --dry-run --json`
3. If models are missing, ask the user before:
   `npx --yes explainroo doctor --fetch --language es`
4. Execute with `--overwrite` only when the user allows replacing the output.
5. Verify with `ffprobe` / contact sheet; report measured duration, resolution, loudness.

## Native explainroo path (hand-authored scenes)

When the user wants custom drawings (icons, arrows, markers), follow upstream:

```text
npx --yes explainroo docs
```

Then `init` → write `script.md` / `scenes.js` → `voice` → `check` → `still`/`sheet` → `render` → `verify`.

Hard limits (from upstream AGENTS.md):

- Spanish needs **espeak-ng** for Kokoro.
- Never print API keys; never publish without user confirmation.
- Prefer free Kokoro unless the user asks for a paid voice.

## Do not

- Do not clone the full explainroo monorepo into this skill unless the user wants to develop explainroo itself.
- Do not replace Remotion for every job — keep `--engine remotion` / `ffmpeg` for deterministic slate reels without Kokoro.
- Do not download models (`--fetch`) without explicit user approval.
