# HyperFrames bridge — agent notes

Use `--engine hyperframes` when the user wants HTML-authored motion (no React), Apache 2.0 licensing, or agent-editable compositions.

## Preferred path (skill JSON)

1. Write/reuse project JSON under `examples/`.
2. Dry-run: `python scripts/produce_video.py <project.json> -o out/x.mp4 --engine hyperframes --dry-run --json`
3. If HyperFrames/Chrome missing: `npx hyperframes doctor` then `npx hyperframes browser` if needed.
4. Execute with `--overwrite` only when allowed.
5. Verify with ffprobe + contact sheet.

## Native HyperFrames path

When the user wants custom GSAP/Lottie HTML:

```text
npx hyperframes docs
npx hyperframes init videos/<slug>
# edit index.html
npx hyperframes lint .
npx hyperframes render -c index.html -o out/video.mp4
```

## Do not

- Do not replace Remotion for every job — keep `--engine remotion` when the React styles (`flat-vector`, etc.) are required.
- Do not clone the full heygen-com/hyperframes monorepo into this skill unless developing HyperFrames itself.
