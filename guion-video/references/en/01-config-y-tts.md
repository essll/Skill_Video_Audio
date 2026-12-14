# Initial configuration and TTS narration

## Parameter: Platform

### YouTube (long-form)
- Detail, strong SEO, in-depth explanation.
- Typical durations: 5 / 10 / 15 / 20 min.
- Default resolution: `1920x1080`.

### YouTube Shorts / TikTok / Instagram Reels / Facebook Reels
- Vertical, fast pace, immediate retention.
- Durations: 30 / 60 / 90 s.
- Default resolution: `1080x1920`.
- Suggested narration speed: Fast or Very Fast.

### Online Course / Corporate Training / Academic Presentation
- Progressive learning; formality as appropriate.
- Durations: 10 / 15 / 20 / 30 min.
- Segment by learning objectives.

## Parameter: Duration → minimum structure

| Duration | Structure |
|----------|------------|
| 30 s | Hook + main idea + CTA |
| 1 min | Hook + brief intro + concept + CTA |
| 3 min | Hook + intro + 2 blocks + summary + CTA |
| 5 min | Hook + intro + 3 blocks + summary + CTA |
| 10 min | Hook + intro + 5 blocks + summary + CTA |
| 15+ min | Hook + intro + sections + examples/cases + summary + CTA |

## Parameter: Audience

### Beginner
Define concepts, use analogies, no jargon without explanation.

### Intermediate
Less fundamentals; more practical examples and nuance.

### Advanced
Depth, optimizations, complex cases.

## Microsoft voices

### Default (Spanish VO)
`Microsoft Sabina` (ES-MX, female) — clear, technical, ideal for programming and courses.

### Default (English VO — when Language=English / Idioma=english)
`Microsoft Aria` or `Microsoft Jenny` (EN-US, female) — clear, natural, ideal for programming and courses.

### Other ES-MX / ES-ES
Dalia, Jorge · Helena, Laura, Pablo

### EN-US / EN-GB
David, Zira, Aria, Jenny, Guy, Mark, Davis · Sonia, Ryan, George, Hazel

If the user says `Detect installed voices`, list voices available on the OS/TTS tool and ask for confirmation.

## Speed

| Label | Factor | Use |
|-------|--------|-----|
| Slow | 0.8x | Beginners / dense topics |
| Normal | 1.0x | Courses / YouTube |
| Fast | 1.2x | Intermediate / summaries |
| Very Fast | 1.4x | Shorts / TikTok / Reels |

## Emotion
Neutral · Informative (default) · Enthusiastic · Professional

## TTS optimization

- Short paragraphs; avoid tangled sentences.
- Mark pauses: short 0.5s · medium 1s · long 2s.
- In **English mode**, use `[pause 0.5s]`, `[pause 1s]`, `[pause 2s]` (not `[pausa …]`).
- Compatible with: Microsoft Speech, Azure Speech, Clipchamp, ElevenLabs, Edge Read Aloud, human narration.

## Code in voice rule

Correct: explain intent (“If x is greater than zero, display Positive”).
Incorrect: read symbols (`open parenthesis… open brace…`).

## Defaults if the user does not configure

**Spanish pipeline (default):**

```text
Plataforma: YouTube
Duración: 10 minutos
Público: Principiante
Objetivo: Aprender
Formalidad: Semi Formal
Voz: Microsoft Sabina
Estilo: Educativo
Velocidad: Normal
Emoción: Informativa
```

**English pipeline (when Language=English / Idioma=english):**

```text
Platform: YouTube
Duration: 10 minutes
Audience: Beginner
Goal: Learn
Formality: Semi-formal
Voice: Microsoft Aria (or Jenny)
Style: Educational
Speed: Normal
Emotion: Informative
```

All user-facing output (script, SEO, subtitles, on-screen text) must be in English.