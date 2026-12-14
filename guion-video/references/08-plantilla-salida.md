# Plantilla canónica de salida

Usar este esqueleto en la respuesta final al usuario (markdown). Rellenar todas las secciones; si una no aplica, escribir `N/A` con motivo breve.

```markdown
# [TÍTULO DEL VÍDEO]

## 0. Metadatos
- Comando: /Guion_Video_Url | /Guion_Video_Txt
- Fuente: [URL o “texto usuario”]
- Idioma / Language: español | english
- Carpeta producción: `Produccion_out/<slug>/` (obligatoria si se genera vídeo)
- Archivo publicado: `D:\Freelancer\Videos_Creados\<slug>\` (al cerrar)
- Plataforma:
- Duración objetivo:
- Resolución:
- Público:
- Objetivo del vídeo:
- Formalidad:
- Voz TTS:
- Estilo / Velocidad / Emoción:
- Tema_Codigo:
- Modo_Codigo:

## 1. Objetivos de aprendizaje
- …
- …

## 2. Análisis (resumen)
- Tema principal:
- Conceptos principales:
- Conceptos secundarios:
- Nivel detectado:
- Código detectado: sí/no (lenguajes)
- Palabras clave:

## 3. Guion narrado
### Hook
…
### Introducción
…
### Bloque 1 — …
…
### Resumen
…
### CTA
…

## 4. Storyboard
| ID | Tiempo | Visual | Narración (resumen) | Transición |
|----|--------|--------|---------------------|------------|
| E01 | | | | |

## 5. Escenas (detalle)
### E01 — …
- Tiempo:
- Narración:
- Visual:
- Texto en pantalla:
- Transición:

## 6. Escenas de código
### C01 — …
- Tema: Visual Studio Light
- Fuente: Cascadia Code
- Líneas / enfoque:
- Código:
- Narración pedagógica:
- Notas de edición:

## 7. Recursos visuales y prompts IA
### R01 — escena E…
- Tipo:
- Descripción:
- Prompt imagen:
- Prompt vídeo:
- Aspect ratio:

## 8. SEO
- Título:
- Descripción:
- Tags:
- Hashtags:
- Miniatura (texto):
- Timestamps / capítulos:

## 9. Subtítulos (SRT)
```srt
1
00:00:00,000 --> 00:00:00,000
…
```

## 10. Narración TTS (limpia)
- Voz:
- Velocidad:
- Emoción:

[texto con pausas]

## 11. Checklist de producción
- [ ] Guion revisado a oído (TTS)
- [ ] Claridad educativa Who/How/Why + Delivery Gate narración (ref 11)
- [ ] Storyboard cubre 100% del guion
- [ ] Escenas de código con VS Light / Cascadia / highlight / line numbers
- [ ] SEO E-E-A-T / miniatura legible (ref 12)
- [ ] SRT sincronizado
- [ ] Prompts IA coherentes con el look
- [ ] Dirección visual Corporate + anti-slop + contraste AA (refs 09–10)
- [ ] Si hay vídeo: artefactos en `Produccion_out/<slug>/` (ref 13)
- [ ] Si hay MP4: `verify_output.py` OK + contact sheet revisado
- [ ] Copia a `Videos_Creados\<slug>\` tras PASS

## 12. Verificación de render (si aplica)
- Probe: resolución / códec / duración
- Contact sheet: `Produccion_out/<slug>/out/contact_sheet.png` (nuevos) o histórico en `produccion/out/`
- Notas QA (C1–C8 / Delivery Gate slides / película vs diapositiva):
```
