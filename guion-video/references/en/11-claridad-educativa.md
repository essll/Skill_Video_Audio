# Educational clarity (impeccable explanation)

Distilled for **educational video** from anti-slop ([miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) copy + Delivery Gate), Front-End Design Checklist ([thedaviddias/Front-End-Design-Checklist](https://github.com/thedaviddias/Front-End-Design-Checklist)), and oral teaching patterns. Does not install those repos: only rules applicable to script, VO, and slides.

## 1. Who / How / Why test (before writing)

Adapted from Google helpful-content via claude-seo; here it applies to **video**, not a landing page:

| Question | In this skill |
|----------|----------------|
| **Who** | Exact audience (beginner / intermediate) and prerequisites? |
| **How** | Taught with real demo (code, error→fix, step by step), not only generic summary? |
| **Why** | Goal is learner **can do X**, not only “get clicks”? |

If Who/How/Why are weak, rewrite analysis (Step 1) before the script.

## 2. One idea → one beat

1. **One concept per script block**; one visual focus per scene.
2. Fixed pedagogical order: **context → rule → example → common mistake → brief practice**.
3. Each block ends with a **check** (“if you see X, you understood Y”).
4. Vocabulary: define a technical term the **first** time; do not stack jargon.
5. VO density: ~2.3 words/s; dense lines ~2.0 (see [09-motion-y-verificacion.md](09-motion-y-verificacion.md)).

## 3. Narration and copy anti-slop (PASS/FAIL)

Inspired by antislop-copywriting. In VO, titles, CTA, and on-screen text:

| FAIL | Replace with |
|------|----------------|
| Generic “Hi everyone, today we’re going to talk about…” | Hook with concrete problem or promise in 1–3 sentences |
| Empty CTA “Subscribe / Learn More / Explore” | Learning-action CTA (“Try an empty `main` and comment what it prints”) |
| Buzzwords (“revolutionary”, “seamless”, “next-gen”) | Measurable benefit or concrete skill |
| Invented stats (“99% of programmers…”) | Verifiable claim or “in practice you’ll see…” |
| Decorative em dash marketing (“fast — and powerful”) | Short sentences; one idea per sentence |
| Dense lists read aloud | Oral sequence with pauses |
| Narrating symbols (`;` “semicolon” in a loop) | Semantics (“ends the statement”) |

**Delivery Gate (script):** do not deliver Step 7 if there is FAIL in the table above or if a block lacks a verifiable learning objective.

## 4. Impeccable explanation (oral checklist)

Before closing the script:

- [ ] Hook in ≤8 s with learning promise, not empty greeting
- [ ] Each block has **objective** + **example** + **typical mistake** (if applicable)
- [ ] Explicit transitions (“Before braces, let’s see main”)
- [ ] Code: semantics, not spelling syntax
- [ ] Summary lists 3–5 checkable learnings
- [ ] CTA asks for practice or next lesson, not only empty engagement
- [ ] Language level = audience (Step 0)
- [ ] No AI filler (“In today’s world…”, “It’s important to note that…”)

## 5. On-screen = anchor, not paragraph

From Design Checklist (typography / hierarchy) adapted to 1920×1080:

- Title = one idea; lead = one supporting sentence.
- On-screen ≤ **7 keywords** per beat (besides code).
- WCAG AA contrast: normal text ≥ 4.5:1; large titles ≥ 3:1 (see [10-diseno-visual.md](10-diseno-visual.md)).
- Same mental grid: brand / scene-tag / hero; do not reinvent layout per scene.

## 6. Visual assets that teach

- Prefer **real demo** (editor, compiler error, arrow to token) over generic illustration.
- Canvas / whiteboard (idea from [Canvas-Designer](https://github.com/muaz-khan/Canvas-Designer), **without installing**): useful as scene type “annotate diagram step by step”; generate HTML/SVG or AI prompt, do not embed the library.
- Icons: only if they reinforce the concept; forbid generic sparkle/robot without reason (anti-slop R-04).

## 7. What not to bring from those repos

| Source | Omit |
|--------|------|
| Full anti-slop + `npx antislop-ai` | Web UI oriented; distilled rules + `DESIGN.md` suffice here |
| Canvas-Designer JS | Collaborative app; not the PNG→MP4 pipeline |
| Web form / navbar checklists | Outside educational slides |