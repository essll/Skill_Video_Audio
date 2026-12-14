# DESIGN.md — Video URL/Txt (visual system / sistema visual)

ES · Registro del look de las diapositivas educativas.  
EN · Registry of the educational slide look.

Inspired by [Impeccable](https://github.com/pbakaus/impeccable). Render reference: `produccion/pipeline/build_video.py`.

| Field / Campo | Value / Valor |
|---------------|---------------|
| **Product / Producto** | Educational videos (e.g. Basic C++ syntax) |
| **Canvas / Lienzo** | 1920×1080 (16:9) |
| **Motion personality** | Corporate (skill `references/09-motion-y-verificacion.md` · `en/09-…`) |
| **Date / Fecha** | 2026-12-13 |
| **Languages / Idiomas** | Skill supports `español` + `english` |

---

## Overview / Resumen

Clear Microsoft / Visual Studio Light IDE-style slides: soft cool wash, white code panel, serif titles, Cascadia for code. The visual anchor is the **editor or concept**, not the gradient.

Slides claras estilo IDE Visual Studio Light: wash frío, panel de código blanco, títulos serif, Cascadia para código. El ancla es el **editor o el concepto**, no el gradiente.

## Colors / Colores

Named tokens. Prefer perceptual lightness (OKLCH L) for AA contrast: body text ≥4.5:1; large titles ≥3:1 over the wash.

| Name | Hex / value | Role / Rol |
|------|-------------|------------|
| Scene wash | `#f4f8fc` → `#dfe8f2` | Background / Fondo |
| Accent | `#0078d4` | Brand, bullets, CTA |
| Ink | `#0b1f33` | Titles / Títulos |
| Body | `#334e68` | Lead |
| Editor | `#ffffff` | Code panel |
| Keyword | `#0000ff` | Syntax |
| Type | `#2b91af` | Syntax |
| String | `#a31515` | Syntax |
| Comment | `#008000` | Syntax |
| Line highlight | `rgba(255, 213, 0, 0.35)` | Emphasis |

## Typography / Tipografía

| Role | Family | Notes |
|------|--------|-------|
| Display | Noto Serif Display | `h1` ~64px |
| UI | Noto Sans | Lead ~30px, bullets ~28px |
| Code | Cascadia Code | Monospace editor |

## Layout

- Frame padding ~72×88 px.
- Brand top-left; scene-tag top-right.
- One hero block per scene.
- Max ~3–7 on-screen keywords besides code.

## Elevation & Depth

- Soft editor shadow: `0 18px 50px rgba(15, 40, 70, 0.12)`.
- No multi-layer glow or nested cards.

## Shapes

- Editor: radius 10px, border `#d0d7de`.
- Bullets: 14px accent disc.

## Components

| Component | Use |
|-----------|-----|
| `.editor` + `.titlebar` | Code with decorative traffic lights |
| `.bullets` | Short educational lists |
| `.cta` | Closing / subscribe / practice |
| Line highlight | Soft yellow row |

## Do’s and Don’ts

**Do / Sí**

- Keep Visual Studio Light unless explicitly asked otherwise.
- One code idea per scene.
- Verify contrast and legibility at 1080p.

**Don’t / No**

- Purple gradients, default Inter, decorative pills, nested cards, neon glow.
- Put a full paragraph on the slide.
- Change IDE theme mid-series.
- Invent channel logos or fake trust stats.
