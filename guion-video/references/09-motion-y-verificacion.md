# Motion, dirección y verificación (inspirado en motion-skills)

Adaptado de [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) (`explainer-video`, `motion-art-direction`, `animation-principles`). No sustituye el pipeline HTML→PNG→ffmpeg: lo refuerza con reglas de ritmo y un loop de QA.

## 1. Dirección antes de animar

Antes de pedir motion (GSAP, Remotion u otro), fijar **una** personalidad y reutilizarla en todas las escenas.

| Personalidad | Duración típica | Easing | Uso en este proyecto |
|--------------|-----------------|--------|----------------------|
| **Corporate** (default educativo) | 200–400 ms | `cubic-bezier(0.2, 0, 0, 1)` | Cursos, sintaxis, VS Light |
| Premium | 350–600 ms | `cubic-bezier(0.4, 0, 0.2, 1)` | Marca / calm |
| Playful | 150–300 ms | ease-out-back | Solo si el usuario lo pide |
| Energetic | 100–250 ms | ease-out-expo | Shorts hype |

**Una curva “in” y una “out”.** Un tercer easing necesita justificación.

| Propiedad | Elegir una | Default educativo |
|-----------|------------|-------------------|
| Easing familia | Una firma | Decelerate / ease-out al aterrizar |
| Unidad de tiempo | Atómica | 0.4 s (micro 0.2, grande 0.8) |
| Transiciones | Familia corta | Corte + crossfade; sin wipes/spins |
| Stagger | Ritmo de lista | 40–80 ms entre ítems; tope ~700 ms |
| Intensidad | Viaje / escala | Viaje ≤ 24 px, scale 0.96→1.0 |
| Hold | Silencio visual | ≥ 0.3 s de quietud tras cada beat |

### Jerarquía de motion

| Nivel | Qué es | Cómo se mueve |
|-------|--------|---------------|
| Hero | Lo que enseña la escena (línea de código, diagrama) | Movimiento más lento y claro |
| Support | Labels, bullets secundarios | Más rápido; no compite |
| Texture | Fondo, grain | Casi inmóvil |

Si dos elementos pelean por la mirada en el mismo frame, demotar uno.

### Qué no animar

- Toda la pantalla a la vez.
- Texto que el espectador aún está leyendo.
- Overshoot fuerte en contenido técnico serio.
- Más de un “wow” por vídeo.

## 2. Timing de narración (VO)

Usar al estimar `target` por escena (además de la duración pedida en Step 0):

- Ritmo claro: **~2.3 palabras/s** (~140 wpm).
- Líneas técnicas densas: **~2.0 palabras/s**.
- `segundos ≈ palabras / 2.3`, luego **+0.4 s** de respiración.
- Escena sin VO: **≥ 1.0 s**.

El hold del pipeline (`max(target, audio_dur + 0.6)`) ya aplica esa idea; no acortar `target` por debajo del audio real.

## 3. Película, no solo diapositivas

Al diseñar visuales (y cuando exista motion):

1. El **sujeto** (editor, diagrama, error) ocupa la mayor parte del frame; labels al lado, cortos.
2. Pocos palabras en pantalla (**≈ 3–7** por beat; en vertical aún menos).
3. Evitar chrome vacío: números de paso (`01/10`), barras de progreso inventadas, badges que no enseñan.
4. Un escenario coherente (mismo IDE / misma mesa) a lo largo del vídeo; no un layout nuevo por escena sin motivo.
5. Si dos fotogramas seguidos solo cambian el texto bajo un diagrama idéntico, el beat es débil: enriquecer el visual o fusionar escenas.

Marca y `scene-tag` del pipeline actual (`CPP · SINTAXIS`, `Escena N · …`) son aceptables como anclas de serie; no añadir más chrome encima.

## 4. Loop de verificación (antes de dar por cerrado un render)

Inspirado en el verify loop de `explainer-video`: **mirar fotogramas, no solo el log**.

1. Tomar al menos un frame por escena (los PNG de `produccion/frames/` o stills del MP4).
2. Armar un **contact sheet** (rejilla) y mirarlo de un vistazo.
3. Fallar el beat si:
   - el sujeto es pequeño y el fondo vacío domina;
   - el look es “plantilla tech” genérica (navy + glow neón sin relación al tema);
   - escenas consecutivas son la misma diapositiva con otro párrafo;
   - texto cortado o ilegible;
   - el master no cumple resolución / duración / códec.
4. Solo entonces aceptar el MP4.

### Comando local (Windows)

```text
python produccion/pipeline/verify_output.py
python produccion/pipeline/verify_output.py --mp4 Sintaxis_Basica_CPP_Desde_Cero.mp4 --expect 1920x1080 --dur 603.7
python produccion/pipeline/verify_output.py --sheet produccion/out/contact_sheet.png
```

Requisitos: `ffprobe` / `ffmpeg` en el PATH.

## 5. Relación con GSAP / Remotion

- **Hoy:** HTML estático → PNG → hold + audio.
- **Mejora:** timeline GSAP (o Remotion) sincronizada a `target` / duración del MP3, grabando vídeo de la escena en lugar de un still.
- Antes de implementar motion: completar la tabla de personalidad (§1) y el checklist §4 en una escena piloto.

## 6. Qué no traer de motion-skills (aún)

| Pieza | Motivo |
|-------|--------|
| Packs TikTok / ads / ecommerce enteros | Fuera del alcance educativo actual |
| Remotion como stack obligatorio | Añade React + encode; opcional más adelante |
| Studio `npx iart-motion` / MCP iArt de pago | Dependencia externa; opcional, no núcleo |
| Arco problem→stakes→solution de producto | Este skill usa Hook→Conceptos→Ejemplos→Resumen→CTA |
