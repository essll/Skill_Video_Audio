# SEO, subtitles, and TTS narration (reconstructed modules)

Deep rules for educational listings (E-E-A-T, Who/How/Why, legible thumbnail): [12-seo-youtube-educativo.md](12-seo-youtube-educativo.md).

## SEO by platform

### YouTube (long-form)
```markdown
- Title (≤70 chars, keyword upfront; no clickbait)
- Description (2-line hook + learning bullets + timestamps + practice CTA + real links)
- Tags (10–25)
- Hashtags (3–5 in description)
- Suggested thumbnail text (≤4 words, high contrast)
- Chapters / timestamps aligned to blocks
- E-E-A-T signals: real demo, accuracy, no false stats
```

### Shorts / TikTok / Reels
```markdown
- Short title / caption (hook in 1st line)
- Hashtags (mix niche + reach; no spam)
- Key on-screen text (already in storyboard)
- Sound / style: clear TTS narration; low music if applicable
```

### Course / Training / Academic
```markdown
- Lesson title
- Measurable objectives
- Prerequisites
- LMS keywords
- Syllabus summary
```

## Subtitles

Deliver complete **SRT** (VTT on request).

Rules:
1. Max. ~42 characters per line; max. 2 lines.
2. Breaks at natural pauses.
3. Sync with scene durations.
4. Do not subtitle `[pause …]` markers or internal IDs (or legacy `[pausa …]` if Spanish VO is forced).
5. Code in subtitles: spoken/semantic form, not the full block.

Example (English mode):

```srt
1
00:00:00,000 --> 00:00:04,200
What does basic C++ syntax actually do?

2
00:00:04,700 --> 00:00:09,000
In two minutes you’ll recognize main, braces, and semicolons.
```

## TTS narration block (clean output)

```markdown
## Narración TTS / TTS Narration
- Voz / Voice: Microsoft Aria (or Jenny) — EN-US
- Velocidad / Speed: Normal (1.0x)
- Emoción / Emotion: Informative
- Estilo / Style: Educational

[Continuous text with pauses]

Hook text…
[pause 0.5s]
Intro text…
[pause 1s]
…
```

Compatibility: Microsoft Speech · Azure Speech · Clipchamp · ElevenLabs · Edge Read Aloud · human narration.