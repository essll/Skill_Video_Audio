# Script generation (module 06 reconstructed)

## Objective
Turn the analysis into a narratable, pedagogical script optimized for TTS.

## Canonical structure

```text
1. HOOK
2. INTRODUCTION (what they’ll see / why it matters)
3. EDUCATIONAL BLOCKS (1 concept = 1 block)
4. EXAMPLES / DEMO (if applicable)
5. SUMMARY
6. CTA
```

## Writing rules

1. One idea per sentence when possible.
2. Language aligned with audience and formality.
3. Explicit transitions between blocks (“Now let’s look at…”, “Before we continue…”).
4. Insert pause markers where rhythm requires it — in English mode: `[pause 0.5s]`, `[pause 1s]`, `[pause 2s]`.
5. Do not dump dense lists into voice: convert to oral sequence.
6. Code: narrate meaning, not raw syntax.
7. Estimated narration duration ≈ requested duration (±10%).

## Block format in the script

```markdown
### Block N — [Concept name]
**Estimated duration:** Xm Xs
**Learning objective:** …

[Narration]

[pause 1s]
```

## Hook (required)
First 3–8 seconds / first 1–3 sentences:
- Problem, curiosity, or learning promise.
- No filler (“Hi everyone, today…” generic is forbidden unless conversational style is requested).

## Final CTA
Adapt to platform:
- YouTube / course: subscribe, next lesson, practice.
- Shorts / TikTok / Reels: follow, comment, save, duet/stitch if applicable.

## Educational clarity (required)

Before the storyboard, run the script through [11-claridad-educativa.md](11-claridad-educativa.md): Who/How/Why, one idea per beat, narration anti-slop (no empty hook, buzzwords, invented stats, or generic CTA).

## Script quality control
- [ ] Fits the duration
- [ ] Language level = audience
- [ ] Each block teaches something verifiable (objective + example)
- [ ] Who/How/Why clear (ref 11)
- [ ] Ready for Aria/Jenny (EN) or chosen voice (natural to the ear)
- [ ] Pauses marked (`[pause …]` in English mode)
- [ ] No literal reading of symbols
- [ ] No AI filler / empty CTA (narration Delivery Gate)