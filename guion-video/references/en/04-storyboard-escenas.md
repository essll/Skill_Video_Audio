# Storyboard and scenes (module 07 reconstructed)

## Objective
Synchronize narration and visuals scene by scene.

## Scene unit

| Field | Description |
|-------|-------------|
| `ID` | `E01`, `E02`, … |
| `Block` | Hook / Intro / Concept / Example / Code / Summary / CTA |
| `Start–End` | Estimated timecodes |
| `Duration` | Seconds |
| `Narration` | Exact text or reference to script |
| `Visual` | What is shown (B-roll, diagram, slide, code, UI) |
| `On-screen text` | Max. 3–7 keywords |
| `Asset` | Image / clip / diagram / capture / code |
| `Transition` | Cut / dissolve / wipe / zoom / morph |
| `Notes` | Pace, emphasis, zoom to code line, etc. |

## Rules

1. Each educational block → ≥1 scene.
2. Code scenes = independent (one fragment or one idea per scene).
3. In vertical (Shorts/TikTok/Reels): less on-screen text, more contrast, shorter cuts.
4. In course/training: more visual reading time; do not overload.
5. Sum of scene durations ≈ requested total duration.

## Summary storyboard (output format)

```markdown
| ID | Time | Visual | Narration (summary) | Transition |
|----|--------|--------|---------------------|------------|
| E01 | 0:00–0:08 | … | … | Cut |
```

## Per-scene detail (output format)

```markdown
### E01 — Hook
- **Time:** 0:00–0:08
- **Narration:** …
- **Visual:** …
- **On-screen text:** …
- **Transition to E02:** …
```