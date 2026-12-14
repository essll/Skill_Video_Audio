# Motion, direction, and verification (inspired by motion-skills)

Adapted from [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) (`explainer-video`, `motion-art-direction`, `animation-principles`). Does not replace the HTML→PNG→ffmpeg pipeline: it reinforces it with rhythm rules and a QA loop.

## 1. Direction before animating

Before requesting motion (GSAP, Remotion, or other), lock **one** personality and reuse it across all scenes.

| Personality | Typical duration | Easing | Use in this project |
|-------------|------------------|--------|---------------------|
| **Corporate** (default educational) | 200–400 ms | `cubic-bezier(0.2, 0, 0, 1)` | Courses, syntax, VS Light |
| Premium | 350–600 ms | `cubic-bezier(0.4, 0, 0.2, 1)` | Brand / calm |
| Playful | 150–300 ms | ease-out-back | Only if user requests |
| Energetic | 100–250 ms | ease-out-expo | Shorts hype |

**One “in” curve and one “out”.** A third easing needs justification.

| Property | Choose one | Educational default |
|----------|------------|---------------------|
| Easing family | One signature | Decelerate / ease-out on landing |
| Time unit | Atomic | 0.4 s (micro 0.2, large 0.8) |
| Transitions | Short family | Cut + crossfade; no wipes/spins |
| Stagger | List rhythm | 40–80 ms between items; cap ~700 ms |
| Intensity | Travel / scale | Travel ≤ 24 px, scale 0.96→1.0 |
| Hold | Visual silence | ≥ 0.3 s quiet after each beat |

### Motion hierarchy

| Level | What it is | How it moves |
|-------|------------|--------------|
| Hero | What the scene teaches (code line, diagram) | Slower, clearer movement |
| Support | Labels, secondary bullets | Faster; does not compete |
| Texture | Background, grain | Nearly static |

If two elements fight for attention in the same frame, demote one.

### What not to animate

- The entire screen at once.
- Text the viewer is still reading.
- Strong overshoot on serious technical content.
- More than one “wow” per video.

## 2. Narration timing (VO)

Use when estimating `target` per scene (in addition to duration requested in Step 0):

- Clear pace: **~2.3 words/s** (~140 wpm).
- Dense technical lines: **~2.0 words/s**.
- `seconds ≈ words / 2.3`, then **+0.4 s** breathing room.
- Scene without VO: **≥ 1.0 s**.

The pipeline hold (`max(target, audio_dur + 0.6)`) already applies this idea; do not shorten `target` below actual audio.

## 3. Film, not just slides

When designing visuals (and when motion exists):

1. The **subject** (editor, diagram, error) fills most of the frame; labels beside it, short.
2. Few words on screen (**≈ 3–7** per beat; even fewer in vertical).
3. Avoid empty chrome: step numbers (`01/10`), invented progress bars, badges that do not teach.
4. One coherent setting (same IDE / same desk) through the video; no new layout per scene without reason.
5. If two consecutive frames only change text under an identical diagram, the beat is weak: enrich the visual or merge scenes.

Brand and pipeline `scene-tag` (`CPP · SINTAXIS`, `Scene N · …`) are acceptable series anchors; do not add more chrome on top.

## 4. Verification loop (before closing a render)

Inspired by the `explainer-video` verify loop: **look at frames, not only the log**.

1. Grab at least one frame per scene (PNG from `produccion/frames/` or MP4 stills).
2. Build a **contact sheet** (grid) and scan at a glance.
3. Fail the beat if:
   - subject is small and empty background dominates;
   - look is generic “tech template” (navy + neon glow unrelated to topic);
   - consecutive scenes are the same slide with another paragraph;
   - text is cropped or illegible;
   - master does not meet resolution / duration / codec.
4. Only then accept the MP4.

### Local command (Windows)

```text
python produccion/pipeline/verify_output.py
python produccion/pipeline/verify_output.py --mp4 Sintaxis_Basica_CPP_Desde_Cero.mp4 --expect 1920x1080 --dur 603.7
python produccion/pipeline/verify_output.py --sheet produccion/out/contact_sheet.png
```

Requirements: `ffprobe` / `ffmpeg` on PATH.

## 5. Relation to GSAP / Remotion

- **Today:** static HTML → PNG → hold + audio.
- **Improvement:** GSAP timeline (or Remotion) synced to `target` / MP3 duration, recording scene video instead of a still.
- Before implementing motion: complete personality table (§1) and checklist §4 on a pilot scene.

## 6. What not to bring from motion-skills (yet)

| Piece | Reason |
|-------|--------|
| Full TikTok / ads / ecommerce packs | Outside current educational scope |
| Remotion as mandatory stack | Adds React + encode; optional later |
| Paid Studio `npx iart-motion` / iArt MCP | External dependency; optional, not core |
| Product problem→stakes→solution arc | This skill uses Hook→Concepts→Examples→Summary→CTA |