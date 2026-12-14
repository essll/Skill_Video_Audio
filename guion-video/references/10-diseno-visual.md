# Diseño visual de slides (inspirado en Impeccable + anti-slop + Design Checklist)

Adaptado de [pbakaus/impeccable](https://github.com/pbakaus/impeccable), [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) (filtro, no guía de estilo), [Front-End-Design-Checklist](https://github.com/thedaviddias/Front-End-Design-Checklist) y el criterio perceptual de [oklch-color-picker](https://github.com/eero-lehtinen/oklch-color-picker.nvim) (**sin** instalar el plugin de Neovim). Aplica a **diapositivas educativas 1920×1080** (HTML → frame → MP4).

El registro vivo del sistema visual de este workspace está en [`Documentation_Proyect/DESIGN.md`](../../../Documentation_Proyect/DESIGN.md). Anti-slop **limpia** slop; `DESIGN.md` da la **dirección**. Sin ambos, el resultado queda genérico o estéril.

## 1. Intención (PRODUCT, resumido)

| Pregunta | Respuesta de este proyecto |
|----------|----------------------------|
| ¿Para quién? | Principiante de programación / Ingeniería en Sistemas |
| ¿Qué debe lograr? | Entender un concepto (p. ej. sintaxis C++) y poder repetirlo |
| ¿Dónde se ve? | YouTube 16:9 (vertical solo si la plataforma lo pide) |
| ¿Qué no es? | Landing marketing, dashboard, app con formularios |

## 2. Tokens del look actual (Visual Studio Light)

| Token | Valor | Uso |
|-------|-------|-----|
| Fondo escena | Gradiente frío `#f4f8fc` → `#e8eef5` → `#dfe8f2` + radiales suaves | Atmósfera, no el ancla |
| Accent | `#0078d4` | Brand, bullets, CTA |
| Texto principal | `#0b1f33` / `#102a43` | Títulos y cuerpo |
| Texto secundario | `#334e68` / `#486581` | Lead, tags |
| Editor fondo | `#ffffff` | Panel de código |
| Keyword | `#0000ff` | Sintaxis |
| Tipo | `#2b91af` | Sintaxis |
| String | `#a31515` | Sintaxis |
| Comment | `#008000` | Sintaxis |
| Highlight | `rgba(255, 213, 0, 0.35)` | Línea enfocada |
| Display font | Noto Serif Display | `h1` |
| UI font | Noto Sans | Cuerpo |
| Code font | Cascadia Code | Editor |
| Lienzo | 1920×1080 | Fijo salvo Shorts |

## 3. Anti-slop (no usar en slides)

Filtro (anti-slop + Impeccable + motion-skills). Técnica permitida solo con **propósito escrito**; si no enseña, fuera:

1. No Inter/Roboto/Arial como identidad; preferir las fuentes del §2.
2. No gradiente púrpura→índigo / cyan / pink ni glow neón como “look tech” por defecto.
3. No cards anidadas (nested boxes) ni iconos en cajas tintadas apiladas.
4. No filas de iconos / pills / badges / “AI Powered” / sparkle-robot.
5. No hero con overlay de chips sueltos ni eyebrow badge redundante.
6. No texto gris sobre fondo de color con contraste pobre (ver §3b).
7. No saltarse jerarquía: un `h1` claro, lead, luego detalle.
8. No saturar el primer frame con stats o metadatos inventados.
9. No dark mode “porque es tech” si el look de la serie es VS Light.
10. No terminal falso / bento / trusted-by como decoración de slide educativa.
11. No inventar logo de canal sin pedirlo el usuario; placeholder honesto o brand text.
12. Motion: no template fade-up en todo; ver personalidad Corporate en ref 09.

### 3b. Contraste y claridad perceptual (OKLCH)

Sin plugin: al elegir o ajustar color de texto/accent, pensar en **claridad (L)** y croma, no solo en hex “bonito”.

| Regla | Umbral |
|-------|--------|
| Texto normal sobre fondo | Contraste ≥ **4.5:1** (WCAG AA) |
| Texto grande (títulos ~18px+ efectivos en slide) | ≥ **3:1** |
| Probar | Sobre **toda** la zona del wash/gradiente, no un solo píxel |
| Ajuste | Preferir subir/bajar luminosidad del ink o del fondo; no “gris medio” a ojo |
| Tokens | Colores **nombrados** en DESIGN.md (`accent`, `ink`, `body`) — Design Checklist § colores |

Herramienta opcional humana: contrastchecker.com / Color Safe. El agente valida contra tokens del §2.

## 4. Checklist de crítica (Impeccable C1–C8 + Delivery Gate slides)

Antes de cerrar storyboard o un set de HTML/PNG, revisar:

| ID | Pregunta | Señal roja |
|----|----------|------------|
| C1 | ¿El sujeto (código/diagrama) se lee a distancia de thumbnail? | Editor diminuto |
| C2 | ¿Hay un solo foco por escena? | Dos bloques compitiendo |
| C3 | ¿On-screen text ≤ 7 palabras clave? | Párrafo entero en slide |
| C4 | ¿Contraste texto/fondo suficiente? | Gris sobre pastel |
| C5 | ¿La tipografía de código es legible a 1080p? | Fuente &lt; ~18 px efectiva |
| C6 | ¿La escena enseña o solo decora? | Solo gradiente |
| C7 | ¿Es coherente con DESIGN.md? | Otro tema de IDE sin pedirlo |
| C8 | ¿Funciona sin audio? (muted) | Idea solo en la VO |

**Delivery Gate (slides) — FAIL = no entregar artefacto visual:**

- [ ] ¿Hay patrón anti-slop §3 sin propósito pedagógico escrito?
- [ ] ¿Contraste bajo AA (§3b)?
- [ ] ¿Layout de plantilla AI (3 cards idénticas, how-it-works forzado a 3, etc.)?
- [ ] ¿CTA on-screen genérico (“Learn More”) en vez de acción de aprendizaje?
- [ ] ¿Si quitas la marca, la slide podría ser de cualquier curso tech genérico? (fallo de identidad)

Severidad: P0 bloquea publicación; P1 arreglar antes del master; P2/P3 backlog.

### Rejilla y entrega (Design Checklist → slides)

- Misma **rejilla** mental en toda la serie (padding ~72×88, brand / scene-tag / hero).
- Fuentes y pesos fijados en DESIGN.md; fallbacks conscientes (Noto → Georgia/system).
- Iconos: SVG consistentes, nombres claros; no mezclar librerías “Lucide default” sin motivo.
- Marca/canal: legible a tamaño favicon (16–32 px mental); trazos ≥6 en SVG de icono (logo-designer).

## 5. Typeset en pantalla

| Rol | Tratamiento |
|-----|-------------|
| Título | Serif display, una idea |
| Lead | Sans, una frase de apoyo |
| Bullet | Sans, frase corta; bullet accent |
| Código | Cascadia; una idea por escena |
| CTA | Una acción (“Suscríbete y comenta…”) |

No mezclar tres familias distintas. No centrar párrafos largos.

## 6. Animate (cuando exista motion)

Criterio Impeccable: motion que **explica** (feedback, continuidad), no ornamenta.

En slides educativas, priorizar:

1. Revelar la línea de código que se narra.
2. Resaltar el token (`;`, `{`, nombre).
3. Crossfade mal→bien.

Aplicar personalidad **Corporate** de [09-motion-y-verificacion.md](09-motion-y-verificacion.md). Respetar `prefers-reduced-motion` si el HTML se abre en navegador; en render a MP4 el motion va bakeado.

## 7. Qué no instalar (aún)

| Pieza | Motivo |
|-------|--------|
| `npx impeccable install` / `npx antislop-ai` | UI web, hooks, skills de formularios/mobile |
| `oklch-color-picker.nvim` | Editor Neovim; aquí basta la regla §3b |
| Canvas-Designer completo | Whiteboard colaborativo; opcional solo como *tipo* de escena en ref 11 |
| logo-designer skill completo | Solo si el usuario pide logo de canal; criterio de legibilidad ya en §4 |

Sí conviene: `DESIGN.md` + anti-slop §3 + Delivery Gate + typeset + contraste OKLCH.
