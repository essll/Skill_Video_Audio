# hyperframes bridge / Puente HyperFrames

Optional HTML→MP4 rendering engine for `skill-video-audio`, wrapping upstream **[HyperFrames](https://github.com/heygen-com/hyperframes)** (`npx hyperframes`).

Motor opcional HTML→MP4 para `skill-video-audio`, envolviendo **[HyperFrames](https://github.com/heygen-com/hyperframes)** (`npx hyperframes`).

## Why / Por qué

| Gap / Hueco | What HyperFrames adds / Qué aporta |
|---|---|
| Remotion requires React + bundler | Plain HTML compositions (agent-friendly) |
| Apache 2.0 vs Remotion License | No commercial headcount threshold |
| Seekable GSAP/CSS/Lottie | Richer motion without rewriting to React |

This skill does **not** vendor the HyperFrames monorepo. Runtime is `npx hyperframes`.

## Requirements / Requisitos

- Node.js **≥ 22.19**, `npx`, `ffmpeg`
- Chrome/Chromium (HyperFrames can manage its browser via `npx hyperframes browser`)

## Use via produce_video.py

```powershell
python scripts/produce_video.py examples/if_cpp_reel.json `
  -o out/if_cpp_hyperframes.mp4 `
  --engine hyperframes `
  --overwrite --json
```

`produce_video.py` converts skill JSON scenes into a HyperFrames `index.html`, renders video frames with HyperFrames, then keeps the existing SAPI/VoiceStudio audio + `-14 LUFS` mux path (same pattern as Remotion).

## Agent notes

See [`AGENTS.md`](AGENTS.md). For hand-authored HTML, follow upstream:

```text
npx hyperframes init my-video
npx hyperframes doctor
npx hyperframes render -c index.html -o out.mp4
```

## License

HyperFrames is Apache 2.0 (upstream).
