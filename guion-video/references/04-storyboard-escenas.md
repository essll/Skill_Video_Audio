# Storyboard y escenas (módulo 07 reconstruido)

## Objetivo
Sincronizar narración y visuales escena por escena.

## Unidad de escena

| Campo | Descripción |
|-------|-------------|
| `ID` | `E01`, `E02`, … |
| `Bloque` | Hook / Intro / Concepto / Ejemplo / Código / Resumen / CTA |
| `Inicio–Fin` | Timecodes estimados |
| `Duración` | Segundos |
| `Narración` | Texto exacto o referencia al guion |
| `Visual` | Qué se ve (B-roll, diagrama, slide, código, UI) |
| `Texto en pantalla` | Máx. 3–7 palabras clave |
| `Recurso` | Imagen / clip / diagrama / captura / código |
| `Transición` | Corte / dissolve / wipe / zoom / morph |
| `Notas` | Ritmo, énfasis, zoom a línea de código, etc. |

## Reglas

1. Cada bloque educativo → ≥1 escena.
2. Escenas de código = independientes (un fragmento o una idea por escena).
3. En vertical (Shorts/TikTok/Reels): menos texto en pantalla, más contraste, cortes más cortos.
4. En curso/capacitación: más tiempo de lectura visual; no saturar.
5. La suma de duraciones de escenas ≈ duración total pedida.

## Storyboard resumido (formato salida)

```markdown
| ID | Tiempo | Visual | Narración (resumen) | Transición |
|----|--------|--------|---------------------|------------|
| E01 | 0:00–0:08 | … | … | Corte |
```

## Detalle por escena (formato salida)

```markdown
### E01 — Hook
- **Tiempo:** 0:00–0:08
- **Narración:** …
- **Visual:** …
- **Texto en pantalla:** …
- **Transición a E02:** …
```
