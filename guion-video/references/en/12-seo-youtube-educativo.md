# Educational YouTube SEO (distilled)

Adapted from [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (E-E-A-T, Who/How/Why, helpful content) and keyword-extraction ideas from [StanGirard/seo-audits-toolkit](https://github.com/StanGirard/seo-audits-toolkit). **Does not** install OSAT Docker or the full claude-seo plugin: artifact here is video metadata + description + thumbnail.

Complements [07-seo-subtitulos-tts.md](07-seo-subtitulos-tts.md).

## 1. Who / How / Why on the video listing

| Question | Signals in educational YouTube |
|----------|--------------------------------|
| **Who** | Clear channel/series; level in title or first lines (“from scratch”, “beginners”) |
| **How** | Description promises real demo/code; chapters aligned to blocks; no empty clickbait |
| **Why** | Help learn X; avoid “ranking only” or keyword stuffing |

## 2. E-E-A-T applied to teaching video

Trust matters most. Practical translation:

| Factor | How it shows in this pipeline |
|--------|--------------------------------|
| **Experience** | Scenes with real code/errors; “if you compile this you’ll see…”; not generic stock |
| **Expertise** | Technical accuracy; no invented APIs or flags; level matches audience |
| **Authoritativeness** | Coherent series (`CPP · SINTAXIS`); consistent titles; playlist/next lesson |
| **Trustworthiness** | No false stats; no misleading promises; honest timestamps; real practice CTA |

Low-quality AI content markers (avoid in title/description/script):

- Generic sentences without specificity
- No insight or own example
- Empty repetitive structure across series videos
- Factual inaccuracies

## 3. Title (long-form YouTube)

1. Keyword / concept **up front** (≤70 characters recommended).
2. Concrete benefit or angle (“from scratch”, “semicolon and main”).
3. No clickbait the video does not deliver.
4. No emoji spam or ALL CAPS.

Good example: `Basic C++ syntax from scratch: main, braces, and ;`  
Weak example: `AMAZING! Learn C++ NOW (easy)`.

## 4. Description

Suggested order:

1. **Hook** (2 lines) = learning promise.
2. **What you’ll learn** (3–6 measurable bullets).
3. **Timestamps** aligned to storyboard.
4. **Specific CTA** (practice / next video).
5. Useful links (repo, official docs) if they exist; do not invent URLs.

First keyword / topic in the first ~100 words. Natural language; no stuffing.

## 5. Tags, hashtags, chapters

- Tags: 10–25; mix primary + semantic variants + series.
- Hashtags: 3–5 in description (niche + 1 reach).
- Chapters: one timestamp per educational block; scannable names.

## 6. Thumbnail (text + brand)

From [logo-designer-skill](https://github.com/neonwatty/logo-designer-skill) only **small-size legibility** criterion:

- Thumbnail text ≤ **4 words**, high contrast.
- If channel icon/brand: must read at ~16–32 px equivalent (no fine strokes).
- Do not invent channel logo without user request (anti-slop R-23).
- One focus: face/code/result; no badge collage.

## 7. Shorts / TikTok / Reels

- Hook in caption 1st line.
- Same E-E-A-T honesty; fewer tags, more clarity.
- On-screen already defined in storyboard; do not duplicate paragraph in caption.

## 8. Course / training

- Lesson title + measurable objectives + prerequisites.
- LMS keywords; no clickbait.

## 9. What not to bring

| Piece | Reason |
|-------|--------|
| OSAT Docker + site Lighthouse | Audits websites, not YouTube listings |
| 29 claude-seo sub-skills + paid APIs | Oversized; rules in this ref suffice |
| Schema FAQPage / WebMCP / llms.txt | Website, not MP4 |
| Promising rankings | No tool guarantees positions |