# Configuración inicial y narración TTS

## Parámetro: Idioma / Language

| Valor | Efecto |
|-------|--------|
| `español` (default) | Refs ES; salida en español; pausas `[pausa Xs]`; voz Sabina |
| `english` | Refs en `references/en/`; salida en inglés; pausas `[pause Xs]`; voz Aria/Jenny |

Detalle: [00-idioma-language.md](00-idioma-language.md) · [en/README.md](en/README.md)

## Parámetro: Plataforma

### YouTube (largo)
- Detalle, SEO fuerte, explicación profunda.
- Duraciones típicas: 5 / 10 / 15 / 20 min.
- Resolución default: `1920x1080`.

### YouTube Shorts / TikTok / Instagram Reels / Facebook Reels
- Vertical, ritmo alto, retención inmediata.
- Duraciones: 30 / 60 / 90 s.
- Resolución default: `1080x1920`.
- Velocidad narración sugerida: Rápida o Muy Rápida.

### Curso en Línea / Capacitación Empresarial / Presentación Académica
- Aprendizaje progresivo, formalidad según caso.
- Duraciones: 10 / 15 / 20 / 30 min.
- Segmentar por objetivos de aprendizaje.

## Parámetro: Duración → estructura mínima

| Duración | Estructura |
|----------|------------|
| 30 s | Hook + idea principal + CTA |
| 1 min | Hook + intro breve + concepto + CTA |
| 3 min | Hook + intro + 2 bloques + resumen + CTA |
| 5 min | Hook + intro + 3 bloques + resumen + CTA |
| 10 min | Hook + intro + 5 bloques + resumen + CTA |
| 15+ min | Hook + intro + secciones + ejemplos/casos + resumen + CTA |

## Parámetro: Público

### Principiante
Definir conceptos, analogías, cero jerga sin explicar.

### Intermedio
Menos bases; más ejemplos prácticos y matices.

### Avanzado
Profundidad, optimizaciones, casos complejos.

## Voces Microsoft

### Predeterminada
`Microsoft Sabina` (ES-MX, femenina) — clara, técnica, ideal para programación y cursos.

### Otras ES-MX / ES-ES
Dalia, Jorge · Helena, Laura, Pablo

### EN-US / EN-GB
David, Zira, Aria, Jenny, Guy, Mark, Davis · Sonia, Ryan, George, Hazel

Si el usuario dice `Detectar voces instaladas`, listar voces del SO/herramienta TTS disponible y pedir confirmación.

## Velocidad

| Etiqueta | Factor | Uso |
|----------|--------|-----|
| Lenta | 0.8x | Principiantes / temas densos |
| Normal | 1.0x | Cursos / YouTube |
| Rápida | 1.2x | Intermedios / resúmenes |
| Muy Rápida | 1.4x | Shorts / TikTok / Reels |

## Emoción
Neutral · Informativa (default) · Entusiasta · Profesional

## Optimización TTS

- Párrafos cortos; evitar oraciones enmarañadas.
- Marcar pausas: corta 0.5s · media 1s · larga 2s.
- Compatible con: Microsoft Speech, Azure Speech, Clipchamp, ElevenLabs, Edge Read Aloud, narración humana.

## Regla de código en voz

Correcto: explicar intención (“Si x es mayor que cero, mostrar Positivo”).
Incorrecto: leer símbolos (`abre paréntesis… llave abre…`).

## Defaults si el usuario no configura

```text
Plataforma: YouTube
Duración: 10 minutos
Público: Principiante
Objetivo: Aprender
Formalidad: Semi Formal
Voz: Microsoft Sabina
Estilo: Educativo
Velocidad: Normal
Emoción: Informativa
```
