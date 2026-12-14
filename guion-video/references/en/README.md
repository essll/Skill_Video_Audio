# English reference files (`references/en/`)

Parallel English versions of the video script skill references. Filename numbers match the Spanish originals in `../`.

## When to use

When **Language=English** or **Idioma=english**, the agent **MUST**:

1. Follow these EN references (not the Spanish `../` files) for workflow rules, checklists, and output structure.
2. Produce **all user-facing output in English**: narrated script, SEO (title, description, tags, hashtags), subtitles (SRT), on-screen text, CTAs, and TTS clean block.
3. Use English pause markers in narration and TTS: `[pause 0.5s]`, `[pause 1s]`, `[pause 2s]`. Do not use `[pausa …]` in English mode. If Spanish VO is explicitly forced despite English copy, you may keep `[pausa …]` for that VO pipeline—**prefer `[pause Xs]` whenever Language=English**.

Default TTS voice when Language=English: **Microsoft Aria** or **Microsoft Jenny** (EN-US).

Keep unchanged unless the user overrides: technical paths, folder names (`Produccion_out`, `Videos_Creados`), code theme names (`Visual Studio Light`), font names (`Cascadia Code`), and hex color tokens.

## File index

| File | Topic |
|------|--------|
| [01-config-y-tts.md](01-config-y-tts.md) | Platform, duration, audience, TTS voices, speed, emotion, defaults |
| [02-analisis.md](02-analisis.md) | Content analysis, extractions, code mode, checklist |
| [03-generacion-guion.md](03-generacion-guion.md) | Script structure, writing rules, hook, CTA, quality control |
| [04-storyboard-escenas.md](04-storyboard-escenas.md) | Scene units, storyboard tables, per-scene detail |
| [05-recursos-y-prompts.md](05-recursos-y-prompts.md) | Visual assets, AI image/video prompts, inventory |
| [06-escenas-codigo.md](06-escenas-codigo.md) | Code scenes, Visual Studio Light, fragmentation, format |
| [07-seo-subtitulos-tts.md](07-seo-subtitulos-tts.md) | SEO by platform, SRT rules, TTS output block |
| [08-plantilla-salida.md](08-plantilla-salida.md) | Canonical markdown output template |
| [09-motion-y-verificacion.md](09-motion-y-verificacion.md) | Motion personality, VO timing, verify loop, GSAP/Remotion notes |
| [10-diseno-visual.md](10-diseno-visual.md) | Slide design tokens, anti-slop, contrast, Delivery Gate C1–C8 |
| [11-claridad-educativa.md](11-claridad-educativa.md) | Who/How/Why, one idea per beat, narration anti-slop |
| [12-seo-youtube-educativo.md](12-seo-youtube-educativo.md) | E-E-A-T, titles, descriptions, thumbnails, Shorts/course SEO |
| [13-produccion-out.md](13-produccion-out.md) | `Produccion_out/<slug>/` layout, verify, copy to `Videos_Creados` |

Spanish sources remain in `../` for default (Spanish) runs.