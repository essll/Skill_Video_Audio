---
name: guion-video
description: >-
  Skill de guiones audiovisuales educativos (URL o texto): storyboard, escenas,
  recursos, SEO, subtítulos, narración TTS (Sabina ES-MX o Aria/Jenny EN-US), prompts IA,
  carpeta Produccion_out y QA verify_output. Usar con /Guion_Video_Url, /Guion_Video_Txt
  o pedido explícito de guion de vídeo educativo. Bilingüe: references/ y references/en/.
disable-model-invocation: true
---

# Guiones de Vídeo Educativos (`guion-video`)

Transforma una **URL** o un **texto** en un paquete de producción audiovisual educativa (guion, storyboard, escenas de código, SEO, SRT, TTS). Flujo bilingüe completo: [WORKFLOW.md](WORKFLOW.md). Idioma: `english` → `references/en/`; `español` → `references/`.

## Invocation

```text
/Guion_Video_Url [URL]
/Guion_Video_Txt
[Texto]
```

## Language Routing

| Idioma | Instrucciones | Salida | Pausas | Voz default |
|--------|---------------|--------|--------|-------------|
| `english` | [references/en/](references/en/README.md) | Inglés | `[pause Xs]` | Microsoft Aria / Jenny |
| `español` | [references/](references/00-idioma-language.md) | Español | `[pausa Xs]` | Microsoft Sabina |

Ver [00-idioma-language.md](references/00-idioma-language.md).

## Workflow Steps

Seguir en orden. Las reglas operativas están en las referencias enlazadas.

### Step 0 — Parameters

Plataforma, Duración, Público, Voz, Estilo, Velocidad, Idioma, Tema_Codigo (`Visual Studio Light`), Resolución. Defaults en [01-config-y-tts.md](references/01-config-y-tts.md).

### Step 1 — Analyze

Fetch de URL o análisis de texto → conceptos, código, keywords SEO. [02-analisis.md](references/02-analisis.md)

### Step 2 — Narrated Script

Hook → Intro → Bloques → Resumen → CTA de práctica. Claridad Who/How/Why. [03](references/03-generacion-guion.md) · [11](references/11-claridad-educativa.md)

### Step 3 — Storyboard

Escenas con timing VO ≈ `palabras/2.3 + 0.4s`. [04](references/04-storyboard-escenas.md) · [09](references/09-motion-y-verificacion.md)

### Step 3b — Visual Direction

[DESIGN.md](DESIGN.md) · [10](references/10-diseno-visual.md) · motion Corporate · Delivery Gate anti-slop.

### Step 4 — Visual Resources

[05](references/05-recursos-y-prompts.md)

### Step 5 — Code Scenes

VS Light + Cascadia. [06](references/06-escenas-codigo.md)

### Step 6 — SEO Subtitles TTS

SEO E-E-A-T educativo. [07](references/07-seo-subtitulos-tts.md) · [12](references/12-seo-youtube-educativo.md)

### Step 7 — Produccion_out

Escribir todos los artefactos en `Produccion_out/<slug>/`. [13](references/13-produccion-out.md) · [Produccion_out.README.md](Produccion_out.README.md)

### Step 8 — Package Output

Plantilla canónica [08](references/08-plantilla-salida.md)

### Step 9 — Verify Render

```text
python guion-video/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
```

Tras PASS, archivar en `D:\Freelancer\Videos_Creados\<slug>\`.

## Orchestrator Chaining

1. Ejecutar **guion-video** primero para guion + storyboard + SEO.
2. Pasar escenas/HTML a **video/** (HyperFrames / Remotion / produce_video) o HTML→PNG→ffmpeg local.
3. Usar **audio/** para limpieza/mezcla TTS si hace falta.
4. Usar **video-editing/** para mux/captions finales.
5. Siempre sondear → plan → ejecutar → verificar → mirar (reglas del skill padre).

## Philosophy

Enseñanza primero; claridad > complejidad; anti-slop + DESIGN.md; CTA de práctica; no inventar logos/stats; no re-render ciego de pipelines no portables.

## Do Not

- Copiar la fuente literalmente.
- Narrar código símbolo a símbolo.
- Omitir SEO/subtítulos/storyboard.
- Mezclar temas fuera de `Produccion_out/<slug>/`.
- Invocar sin petición explícita del usuario.
