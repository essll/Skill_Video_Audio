---
name: guion-video
description: >-
  Educational audiovisual script skill (URL or text): storyboard, scenes, visuals,
  SEO, subtitles, TTS narration (Microsoft Aria/Jenny EN-US or Sabina ES-MX), AI prompts,
  Produccion_out layout, and verify_output QA. Use for /Guion_Video_Url, /Guion_Video_Txt,
  or explicit educational video-script requests. Bilingual with references/ and references/en/.
disable-model-invocation: true
---

# Educational Video Scripts (`guion-video`)

Transforms a **URL** or **text** into an educational audiovisual production pack (script, storyboard, code scenes, SEO, SRT, TTS). Full bilingual workflow: [WORKFLOW.md](WORKFLOW.md). Language: `english` → `references/en/`; `español` → `references/`.

## Invocation

```text
/Guion_Video_Url [URL]
/Guion_Video_Txt
[Text]
```

## Language Routing

| Language | Instructions | Output | Pauses | Default voice |
|----------|--------------|--------|--------|---------------|
| `english` | [references/en/](references/en/README.md) | English | `[pause Xs]` | Microsoft Aria / Jenny |
| `español` | [references/](references/00-idioma-language.md) | Spanish | `[pausa Xs]` | Microsoft Sabina |

See [00-idioma-language.md](references/00-idioma-language.md).

## Workflow Steps

Follow in order. Operational rules live in the references linked below.

### Step 0 — Parameters

Platform, Duration, Audience, Voice, Style, Speed, Language, Code_Theme (`Visual Studio Light`), Resolution. Defaults in [en/01-config-y-tts.md](references/en/01-config-y-tts.md).

### Step 1 — Analyze

URL fetch or text analysis → concepts, code, SEO keywords. [en/02-analisis.md](references/en/02-analisis.md)

### Step 2 — Narrated Script

Hook → Intro → Blocks → Summary → practice CTA. Clarity Who/How/Why. [en/03](references/en/03-generacion-guion.md) · [en/11](references/en/11-claridad-educativa.md)

### Step 3 — Storyboard

Scenes with VO timing ≈ `words/2.3 + 0.4s`. [en/04](references/en/04-storyboard-escenas.md) · [en/09](references/en/09-motion-y-verificacion.md)

### Step 3b — Visual Direction

[DESIGN.md](DESIGN.md) · [en/10](references/en/10-diseno-visual.md) · Corporate motion · anti-slop Delivery Gate.

### Step 4 — Visual Resources

[en/05](references/en/05-recursos-y-prompts.md)

### Step 5 — Code Scenes

VS Light + Cascadia. [en/06](references/en/06-escenas-codigo.md)

### Step 6 — SEO Subtitles TTS

E-E-A-T educational SEO. [en/07](references/en/07-seo-subtitulos-tts.md) · [en/12](references/en/12-seo-youtube-educativo.md)

### Step 7 — Produccion_out

Write all run artifacts under `Produccion_out/<slug>/`. [en/13](references/en/13-produccion-out.md) · [Produccion_out.README.md](Produccion_out.README.md)

### Step 8 — Package Output

Canonical template [en/08](references/en/08-plantilla-salida.md)

### Step 9 — Verify Render

```text
python guion-video/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
```

After PASS, archive to `D:\Freelancer\Videos_Creados\<slug>\`.

## Orchestrator Chaining

1. Run **guion-video** first for educational script + storyboard + SEO.
2. Hand off scene JSON / HTML to **video/** (HyperFrames / Remotion / produce_video) or local HTML→PNG→ffmpeg.
3. Use **audio/** for TTS cleanup/mix when needed.
4. Use **video-editing/** for final mux/captions.
5. Always probe → plan → execute → verify → look (parent skill rules).

## Philosophy

Teaching first; clarity over complexity; anti-slop + DESIGN.md; practice CTAs; never invent logos/stats; never blind re-render non-portable pipelines.

## Do Not

- Copy source verbatim.
- Narrate code symbol-by-symbol.
- Skip SEO/subtitles/storyboard.
- Mix topics outside `Produccion_out/<slug>/`.
- Invoke without explicit user request.
