# Claridad educativa (explicar impecable)

Destilado para **vídeo educativo** de anti-slop ([miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) copy + Delivery Gate), Front-End Design Checklist ([thedaviddias/Front-End-Design-Checklist](https://github.com/thedaviddias/Front-End-Design-Checklist)) y patrones de enseñanza oral. No instala esos repos: solo reglas aplicables al guion, VO y slides.

## 1. Test Who / How / Why (antes de escribir)

Adaptado del helpful-content de Google vía claude-seo; aquí aplica al **vídeo**, no a una landing:

| Pregunta | En este skill |
|----------|----------------|
| **Who** | ¿Para qué público exacto (principiante / intermedio) y con qué prerequisitos? |
| **How** | ¿Se enseña con demo real (código, error→fix, paso a paso), no solo resumen genérico? |
| **Why** | ¿El objetivo es que el alumno **pueda hacer X**, no solo “atraer clics”? |

Si Who/How/Why son débiles, reescribir el análisis (Step 1) antes del guion.

## 2. Una idea → un beat

1. **Un concepto por bloque** del guion; un foco visual por escena.
2. Orden pedagógico fijo: **contexto → regla → ejemplo → error común → práctica breve**.
3. Cada bloque cierra con una **comprobación** (“si ves X, ya entendiste Y”).
4. Vocabulario: definir un término técnico la **primera** vez; no acumular jerga.
5. Densidad VO: ~2.3 palabras/s; líneas densas ~2.0 (ver [09-motion-y-verificacion.md](09-motion-y-verificacion.md)).

## 3. Anti-slop de narración y copy (PASS/FAIL)

Inspirado en antislop-copywriting. En VO, títulos, CTA y texto on-screen:

| FAIL | Sustituir por |
|------|----------------|
| “Hola a todos, hoy vamos a hablar de…” genérico | Hook con problema o promesa concreta en 1–3 frases |
| CTA “Suscríbete / Learn More / Explora” vacío | CTA con acción de aprendizaje (“Prueba el `main` vacío y comenta qué imprime”) |
| Buzzwords (“revolucionario”, “seamless”, “next-gen”) | Beneficio medible o habilidad concreta |
| Stats inventados (“el 99% de programadores…”) | Afirmación verificable o “en la práctica verás…” |
| Em dash decorativo en marketing (“rápido — y potente”) | Frases cortas; una idea por frase |
| Listas densas leídas en voz | Secuencia oral con pausas |
| Narrar símbolos (`;` “punto y coma” en bucle) | Semántica (“cierra la instrucción”) |

**Delivery Gate (guion):** no entregar Step 7 si hay FAIL en la tabla de arriba o si un bloque no tiene objetivo de aprendizaje verificable.

## 4. Explicación impecable (checklist oral)

Antes de cerrar el guion:

- [ ] Hook en ≤8 s con promesa de aprendizaje, no saludo vacío
- [ ] Cada bloque tiene **objetivo** + **ejemplo** + **error típico** (si aplica)
- [ ] Transiciones explícitas (“Antes de las llaves, veamos main”)
- [ ] Código: semántica, no deletreo de sintaxis
- [ ] Resumen enumera 3–5 aprendizajes comprobables
- [ ] CTA pide práctica o siguiente lección, no solo engagement vacío
- [ ] Nivel de lenguaje = público (Step 0)
- [ ] Sin relleno AI (“En el mundo de hoy…”, “Es importante destacar que…”)

## 5. On-screen = ancla, no párrafo

Del Design Checklist (tipografía / jerarquía) adaptado a 1920×1080:

- Título = una idea; lead = una frase de apoyo.
- On-screen ≤ **7 palabras clave** por beat (además del código).
- Contraste WCAG AA: texto normal ≥ 4.5:1; títulos grandes ≥ 3:1 (ver [10-diseno-visual.md](10-diseno-visual.md)).
- Misma “rejilla” mental: brand / scene-tag / hero; no reinventar layout por escena.

## 6. Recursos visuales que enseñan

- Preferir **demo real** (editor, error del compilador, flecha al token) sobre ilustración genérica.
- Canvas / pizarra (idea de [Canvas-Designer](https://github.com/muaz-khan/Canvas-Designer), **sin instalarlo**): útil como tipo de escena “anotar diagrama paso a paso”; generar HTML/SVG o prompt IA, no embeber la librería.
- Iconos: solo si refuerzan el concepto; prohibidos sparkle/robot genéricos sin motivo (anti-slop R-04).

## 7. Qué no traer de esos repos

| Fuente | Omitir |
|--------|--------|
| anti-slop completo + `npx antislop-ai` | Orientado a UI web; aquí bastan reglas destiladas + `DESIGN.md` |
| Canvas-Designer JS | App colaborativa; no es el pipeline PNG→MP4 |
| Checklists de formularios / navbar web | Fuera de slides educativas |
