# Slide visual design (inspired by Impeccable + anti-slop + Design Checklist)

Adapted from [pbakaus/impeccable](https://github.com/pbakaus/impeccable), [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) (filter, not style guide), [Front-End-Design-Checklist](https://github.com/thedaviddias/Front-End-Design-Checklist), and perceptual criteria from [oklch-color-picker](https://github.com/eero-lehtinen/oklch-color-picker.nvim) (**without** installing the Neovim plugin). Applies to **educational slides 1920×1080** (HTML → frame → MP4).

The live visual system registry for this workspace is in [`Documentation_Proyect/DESIGN.md`](../../../Documentation_Proyect/DESIGN.md). Anti-slop **cleans** slop; `DESIGN.md` gives **direction**. Without both, output stays generic or sterile.

## 1. Intent (PRODUCT, summarized)

| Question | This project’s answer |
|----------|----------------------|
| For whom? | Programming beginner / computer science student |
| What must it achieve? | Understand a concept (e.g. C++ syntax) and be able to repeat it |
| Where is it viewed? | YouTube 16:9 (vertical only if platform requires) |
| What is it not? | Marketing landing, dashboard, form-based app |

## 2. Current look tokens (Visual Studio Light)

| Token | Value | Use |
|-------|-------|-----|
| Scene background | Cold gradient `#f4f8fc` → `#e8eef5` → `#dfe8f2` + soft radials | Atmosphere, not the anchor |
| Accent | `#0078d4` | Brand, bullets, CTA |
| Primary text | `#0b1f33` / `#102a43` | Titles and body |
| Secondary text | `#334e68` / `#486581` | Lead, tags |
| Editor background | `#ffffff` | Code panel |
| Keyword | `#0000ff` | Syntax |
| Type | `#2b91af` | Syntax |
| String | `#a31515` | Syntax |
| Comment | `#008000` | Syntax |
| Highlight | `rgba(255, 213, 0, 0.35)` | Focused line |
| Display font | Noto Serif Display | `h1` |
| UI font | Noto Sans | Body |
| Code font | Cascadia Code | Editor |
| Canvas | 1920×1080 | Fixed except Shorts |

## 3. Anti-slop (do not use on slides)

Filter (anti-slop + Impeccable + motion-skills). Technique allowed only with **written purpose**; if it does not teach, remove:

1. No Inter/Roboto/Arial as identity; prefer fonts from §2.
2. No purple→indigo / cyan / pink gradients or neon glow as default “tech look”.
3. No nested cards (nested boxes) or icons in stacked tinted boxes.
4. No rows of icons / pills / badges / “AI Powered” / sparkle-robot.
5. No hero with loose chip overlay or redundant eyebrow badge.
6. No gray text on colored background with poor contrast (see §3b).
7. Do not skip hierarchy: one clear `h1`, lead, then detail.
8. Do not saturate the first frame with invented stats or metadata.
9. No dark mode “because it’s tech” if the series look is VS Light.
10. No fake terminal / bento / trusted-by as decorative educational slide.
11. Do not invent channel logo without user request; honest placeholder or brand text.
12. Motion: no template fade-up on everything; see Corporate personality in ref 09.

### 3b. Contrast and perceptual clarity (OKLCH)

Without plugin: when choosing or adjusting text/accent color, think **lightness (L)** and chroma, not only “pretty” hex.

| Rule | Threshold |
|------|-----------|
| Normal text on background | Contrast ≥ **4.5:1** (WCAG AA) |
| Large text (~18px+ effective on slide) | ≥ **3:1** |
| Test | On **entire** wash/gradient zone, not a single pixel |
| Tweak | Prefer raising/lowering ink or background lightness; not “medium gray” by eye |
| Tokens | **Named** colors in DESIGN.md (`accent`, `ink`, `body`) — Design Checklist § colors |

Optional human tools: contrastchecker.com / Color Safe. Agent validates against §2 tokens.

## 4. Critique checklist (Impeccable C1–C8 + Delivery Gate slides)

Before closing storyboard or an HTML/PNG set, review:

| ID | Question | Red flag |
|----|----------|----------|
| C1 | Does the subject (code/diagram) read at thumbnail distance? | Tiny editor |
| C2 | Is there a single focus per scene? | Two blocks competing |
| C3 | On-screen text ≤ 7 keywords? | Full paragraph on slide |
| C4 | Sufficient text/background contrast? | Gray on pastel |
| C5 | Is code typography legible at 1080p? | Font &lt; ~18 px effective |
| C6 | Does the scene teach or only decorate? | Gradient only |
| C7 | Consistent with DESIGN.md? | Other IDE theme without request |
| C8 | Works without audio? (muted) | Idea only in VO |

**Delivery Gate (slides) — FAIL = do not deliver visual artifact:**

- [ ] Anti-slop §3 pattern without written pedagogical purpose?
- [ ] Contrast below AA (§3b)?
- [ ] AI template layout (3 identical cards, forced 3-step how-it-works, etc.)?
- [ ] Generic on-screen CTA (“Learn More”) instead of learning action?
- [ ] If you remove the brand, could the slide be any generic tech course? (identity failure)

Severity: P0 blocks publish; P1 fix before master; P2/P3 backlog.

### Grid and delivery (Design Checklist → slides)

- Same mental **grid** across the series (~72×88 padding, brand / scene-tag / hero).
- Fonts and weights fixed in DESIGN.md; conscious fallbacks (Noto → Georgia/system).
- Icons: consistent SVG, clear names; do not mix “Lucide default” libraries without reason.
- Brand/channel: readable at favicon size (16–32 px mental); SVG icon strokes ≥6 (logo-designer).

## 5. On-screen typesetting

| Role | Treatment |
|------|-------------|
| Title | Serif display, one idea |
| Lead | Sans, one supporting sentence |
| Bullet | Sans, short phrase; accent bullet |
| Code | Cascadia; one idea per scene |
| CTA | One action (“Subscribe and comment…”) |

Do not mix three distinct families. Do not center long paragraphs.

## 6. Animate (when motion exists)

Impeccable criterion: motion that **explains** (feedback, continuity), not ornaments.

In educational slides, prioritize:

1. Reveal the code line being narrated.
2. Highlight the token (`;`, `{`, name).
3. Crossfade wrong→right.

Apply **Corporate** personality from [09-motion-y-verificacion.md](09-motion-y-verificacion.md). Respect `prefers-reduced-motion` if HTML opens in browser; in MP4 render motion is baked.

## 7. What not to install (yet)

| Piece | Reason |
|-------|--------|
| `npx impeccable install` / `npx antislop-ai` | Web UI, hooks, form/mobile skills |
| `oklch-color-picker.nvim` | Neovim editor; §3b rule is enough here |
| Full Canvas-Designer | Collaborative whiteboard; optional only as scene *type* in ref 11 |
| Full logo-designer skill | Only if user asks for channel logo; legibility criterion already in §4 |

Recommended: `DESIGN.md` + anti-slop §3 + Delivery Gate + typeset + OKLCH contrast.