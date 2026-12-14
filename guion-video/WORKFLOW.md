---
name: guion-video
description: >-
  Generates educational audiovisual scripts from URL or text (ES/EN): storyboard,
  scenes, visuals, SEO, subtitles, TTS narration (Microsoft Sabina ES-MX default;
  Aria/Jenny for English) and AI prompts. Use when the user invokes
  /Guion_Video_Url, /Guion_Video_Txt, or clearly asks for a video script with AI narration.
  Also: genera guiones audiovisuales educativos desde URL o texto (ES/EN).
disable-model-invocation: true
---

# Skill — Educational Video Scripts / Guiones de Vídeo Educativos

Version: **1.1** (bilingual ES + EN).

Transforms a **URL** or **text** into an educational audiovisual production pack for YouTube, Shorts, TikTok, Reels, online courses, and training.

**Language / Idioma:** follow [references/00-idioma-language.md](references/00-idioma-language.md).  
- `español` → Spanish refs + Spanish output (`[pausa Xs]`, Sabina).  
- `english` → [references/en/](references/en/README.md) + English output (`[pause Xs]`, Aria/Jenny).

## Invocation

```text
/Guion_Video_Url [URL]
/Guion_Video_Txt
[Texto / Text]
```

Also when the user explicitly asks for a video script with AI narration, storyboard, SEO, or code scenes.

## What You Must Do When Invoked

Follow these steps **in order**. Do not skip modules.  
(Sigue estos pasos **en orden**. No saltes módulos.)

### Step 0 — Parameters / Parámetros

If missing, ask once (or use defaults).

| Parameter / Parámetro | Required | Default |
|-----------------------|----------|---------|
| **Idioma / Language** | Required | `español` (`english` if user writes/asks in English) |
| Plataforma / Platform | Required | `YouTube` |
| Duración / Duration | Required | `10 minutos` / `10 minutes` |
| Público / Audience | Required | `Principiante` / `Beginner` |
| Voz / Voice | Required | `Microsoft Sabina` (EN: `Microsoft Aria`) |
| Estilo / Style | Required | `Educativo` / `Educational` |
| Velocidad / Speed | Required | `Normal` (`1.0x`) |
| Objetivo / Goal | Optional | `Aprender` / `Learn` |
| Formalidad / Formality | Optional | `Semi Formal` |
| Emoción / Emotion | Optional | `Informativa` / `Informative` |
| Tema_Codigo / Code_Theme | Optional | `Visual Studio Light` |
| Modo_Codigo / Code_Mode | Optional | `Automático` / `Automatic` |
| Resolución / Resolution | Optional | `1920x1080` (vertical `1080x1920` for Shorts/TikTok/Reels) |

**Platforms:** YouTube · YouTube Shorts · TikTok · Instagram Reel · Facebook Reel · Online Course · Corporate Training · Academic Presentation

**Microsoft voices:** Sabina (default ES-MX) · Dalia · Jorge · Helena · Laura · Pablo · Aria · Jenny · David · Zira · Custom

Config detail: ES [01-config-y-tts.md](references/01-config-y-tts.md) · EN [en/01-config-y-tts.md](references/en/01-config-y-tts.md)

### Step 1 — Obtain & analyze / Obtener y analizar

**URL mode (`/Guion_Video_Url`):** fetch → extract useful text → detect concepts, examples, code.  
**Text mode (`/Guion_Video_Txt`):** analyze full user text the same way.

Internal analysis report: main topic, concepts, learning objectives, difficulty, code/examples, SEO keywords, educational structure (Intro → Development → Examples → Summary → CTA).

ES [02-analisis.md](references/02-analisis.md) · EN [en/02-analisis.md](references/en/02-analisis.md)

### Step 2 — Narrated script (TTS-ready) / Guion narrado

Hook → Intro → Educational blocks → Summary → CTA.  
Short sentences; pause markers; **never** read code symbols literally — explain semantics.  
Pass educational clarity (Who/How/Why, one idea per beat, anti-slop narration).

ES [03](references/03-generacion-guion.md) + [11](references/11-claridad-educativa.md) · EN [en/03](references/en/03-generacion-guion.md) + [en/11](references/en/11-claridad-educativa.md)

### Step 3 — Storyboard + scenes

Per block: ID, duration, VO, visual / on-screen text, transition, edit notes.  
VO timing ≈ `words / 2.3 + 0.4s`.

ES [04](references/04-storyboard-escenas.md) · EN [en/04](references/en/04-storyboard-escenas.md) · motion [09](references/09-motion-y-verificacion.md) / [en/09](references/en/09-motion-y-verificacion.md)

### Step 3b — Visual direction & motion

1. Confirm look: [10](references/10-diseno-visual.md) / [en/10](references/en/10-diseno-visual.md) + `Documentation_Proyect/DESIGN.md`.  
2. Motion personality **Corporate** (educational default).  
3. Anti-slop + OKLCH/AA contrast + critique C1–C8 + Delivery Gate.

### Step 4 — Visual resources & AI prompts

Per scene when needed: graphic suggestions, image prompt, video prompt.

ES [05](references/05-recursos-y-prompts.md) · EN [en/05](references/en/05-recursos-y-prompts.md)

### Step 5 — Code scenes (if applicable)

If Code_Mode is On/Automatic and code exists: fragment into independent scenes; pedagogical step-by-step; default **Visual Studio Light** + Cascadia Code + syntax highlight + line numbers.

ES [06](references/06-escenas-codigo.md) · EN [en/06](references/en/06-escenas-codigo.md)

### Step 6 — SEO + subtitles + TTS block

1. Platform SEO with educational E-E-A-T.  
2. SRT (VTT on request), synced to scenes.  
3. Clean TTS block with voice + speed.

ES [07](references/07-seo-subtitulos-tts.md) + [12](references/12-seo-youtube-educativo.md) · EN [en/07](references/en/07-seo-subtitulos-tts.md) + [en/12](references/en/12-seo-youtube-educativo.md)

### Step 7 — `Produccion_out` folder (when generating video)

Before writing artifacts:

1. Create `Produccion_out/<slug>/` at workspace root.  
2. Put **all** run assets there: `guion.md` / `script.md`, `html/`, `frames/`, `audio/`, `out/`, `YOUTUBE.txt`, description, `metadata.json`.  
3. Do not mix topics; do not use archived historical assets for new topics.

ES [13](references/13-produccion-out.md) · EN [en/13](references/en/13-produccion-out.md)

After verify PASS, copy clean deliverable to `D:\Freelancer\Videos_Creados\<slug>\`.

### Step 8 — Package output / Empaquetar salida

One markdown document (also save under `Produccion_out/<slug>/`):

1. Metadata (include Language/Idioma)  
2. Title + learning objectives  
3. Full narrated script  
4. Storyboard  
5. Scenes  
6. Code scenes (if any)  
7. Visual resources + AI prompts  
8. SEO  
9. Subtitles (SRT)  
10. TTS narration  
11. Production checklist  
12. Verification (if render exists)

ES [08](references/08-plantilla-salida.md) · EN [en/08](references/en/08-plantilla-salida.md)

### Step 9 — Render verification

Do not close an MP4 without probe + contact sheet + “film not just slides” QA.

```text
python produccion/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
```

If the pipeline is not Windows-portable yet, verify existing assets; do not blindly re-render.

## Philosophy (non-negotiable) / Filosofía

- Teaching first — do not copy the source literally.  
- Clarity > complexity; match audience (Who/How/Why).  
- Progressive audiovisual narrative.  
- Strong hook, short blocks, practice CTA (not generic).  
- Code: independent scenes + pedagogical explanation.  
- Anti-slop + `DESIGN.md`: filter AI generic look **and** keep VS Light identity.

## Quick defaults / Defaults rápidos

```text
Idioma / Language: español
Plataforma / Platform: YouTube
Duración / Duration: 10 minutos / 10 minutes
Público / Audience: Principiante / Beginner
Voz / Voice: Microsoft Sabina (EN → Microsoft Aria)
Estilo / Style: Educativo / Educational
Velocidad / Speed: Normal (1.0x)
Tema_Codigo / Code_Theme: Visual Studio Light
Modo_Codigo / Code_Mode: Automático / Automatic
```

## Do not

- Copy source URL/text verbatim.  
- Narrate code symbol-by-symbol.  
- Omit SEO, subtitles, or storyboard.  
- Change code theme away from Visual Studio Light unless asked.  
- Close a render without probe/contact sheet when video/QA was requested.  
- Blindly re-run a non-ported Linux pipeline.  
- Generate a new video outside `Produccion_out/<slug>/` or mix topics.  
- Ship narration/SEO slop, fake stats, or empty CTAs.  
- Invoke this skill without an explicit user request.

## Additional resources

### Español
- [00 idioma](references/00-idioma-language.md) · [01](references/01-config-y-tts.md) · [02](references/02-analisis.md) · [03](references/03-generacion-guion.md) · [04](references/04-storyboard-escenas.md) · [05](references/05-recursos-y-prompts.md) · [06](references/06-escenas-codigo.md) · [07](references/07-seo-subtitulos-tts.md) · [08](references/08-plantilla-salida.md) · [09](references/09-motion-y-verificacion.md) · [10](references/10-diseno-visual.md) · [11](references/11-claridad-educativa.md) · [12](references/12-seo-youtube-educativo.md) · [13](references/13-produccion-out.md)

### English
- [en/README](references/en/README.md) · [01](references/en/01-config-y-tts.md) · [02](references/en/02-analisis.md) · [03](references/en/03-generacion-guion.md) · [04](references/en/04-storyboard-escenas.md) · [05](references/en/05-recursos-y-prompts.md) · [06](references/en/06-escenas-codigo.md) · [07](references/en/07-seo-subtitulos-tts.md) · [08](references/en/08-plantilla-salida.md) · [09](references/en/09-motion-y-verificacion.md) · [10](references/en/10-diseno-visual.md) · [11](references/en/11-claridad-educativa.md) · [12](references/en/12-seo-youtube-educativo.md) · [13](references/en/13-produccion-out.md)
