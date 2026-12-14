# SEO, subtítulos y narración TTS (módulos reconstruidos)

Reglas profundas de ficha educativa (E-E-A-T, Who/How/Why, miniatura legible): [12-seo-youtube-educativo.md](12-seo-youtube-educativo.md).

## SEO por plataforma

### YouTube (largo)
```markdown
- Título (≤70 chars, keyword delante; sin clickbait)
- Descripción (gancho 2 líneas + bullets de aprendizaje + timestamps + CTA de práctica + links reales)
- Tags (10–25)
- Hashtags (3–5 en descripción)
- Texto sugerido para miniatura (≤4 palabras, alto contraste)
- Capítulos / timestamps alineados a bloques
- Señales E-E-A-T: demo real, precisión, sin stats falsos
```

### Shorts / TikTok / Reels
```markdown
- Título / caption corto (hook en la 1ª línea)
- Hashtags (mezcla nicho + alcance; sin spam)
- Texto on-screen clave (ya en storyboard)
- Sonido / estilo: narración TTS clara; música baja si aplica
```

### Curso / Capacitación / Académico
```markdown
- Título de lección
- Objetivos medibles
- Prerrequisitos
- Palabras clave LMS
- Resumen para syllabus
```

## Subtítulos

Entregar **SRT** completo (VTT bajo petición).

Reglas:
1. Máx. ~42 caracteres por línea; máx. 2 líneas.
2. Cortes en pausas naturales.
3. Sincronizar con duraciones de escenas.
4. No subtítular marcas `[pausa …]` ni IDs internos.
5. Código en subtítulos: forma hablada/semántica, no el bloque entero.

Ejemplo:

```srt
1
00:00:00,000 --> 00:00:04,200
¿Qué hace realmente la sintaxis básica de C++?

2
00:00:04,700 --> 00:00:09,000
En dos minutos vas a reconocer main, llaves y punto y coma.
```

## Bloque narración TTS (salida limpia)

```markdown
## Narración TTS
- Voz: Microsoft Sabina
- Velocidad: Normal (1.0x)
- Emoción: Informativa
- Estilo: Educativo

[Texto corrido con pausas]

Texto del hook…
[pausa 0.5s]
Texto de intro…
[pausa 1s]
…
```

Compatibilidad: Microsoft Speech · Azure Speech · Clipchamp · ElevenLabs · Edge Read Aloud · narración humana.
