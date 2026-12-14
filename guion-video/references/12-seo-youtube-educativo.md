# SEO YouTube educativo (destilado)

Adaptado de [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) (E-E-A-T, Who/How/Why, contenido útil) y de la idea de extracción de keywords de [StanGirard/seo-audits-toolkit](https://github.com/StanGirard/seo-audits-toolkit). **No** instala Docker OSAT ni el plugin claude-seo completo: aquí el artefacto es metadatos de vídeo + descripción + miniatura.

Complementa [07-seo-subtitulos-tts.md](07-seo-subtitulos-tts.md).

## 1. Who / How / Why en la ficha del vídeo

| Pregunta | Señales en YouTube educativo |
|----------|------------------------------|
| **Who** | Canal/serie claros; nivel en título o primeras líneas (“desde cero”, “principiantes”) |
| **How** | Descripción promete demo/código real; capítulos alineados a bloques; no clickbait vacío |
| **Why** | Ayudar a aprender X; evitar “solo ranking” o keyword stuffing |

## 2. E-E-A-T aplicado a vídeo de enseñanza

Trust es lo más importante. Traducción práctica:

| Factor | Cómo se ve en este pipeline |
|--------|-----------------------------|
| **Experience** | Escenas con código/error reales; “si compilas esto verás…”; no stock genérico |
| **Expertise** | Precisión técnica; no inventar APIs ni flags; nivel acorde al público |
| **Authoritativeness** | Serie coherente (`CPP · SINTAXIS`); títulos consistentes; playlist/siguiente lección |
| **Trustworthiness** | Sin stats falsos; sin promesas engañosas; timestamps honestos; CTA de práctica real |

Markers de contenido AI de baja calidad (evitar en título/descripción/guion):

- Frases genéricas sin especificidad
- Sin insight ni ejemplo propio
- Estructura repetitiva vacía entre vídeos de la serie
- Inexactitudes factales

## 3. Título (YouTube largo)

1. Keyword / concepto **delante** (≤70 caracteres recomendado).
2. Beneficio o ángulo concreto (“desde cero”, “punto y coma y main”).
3. Sin clickbait que el vídeo no cumple.
4. Sin emojis spam ni ALL CAPS.

Ejemplo bueno: `Sintaxis básica de C++ desde cero: main, llaves y ;`  
Ejemplo flojo: `¡INCREÍBLE! Aprende C++ YA (fácil)`.

## 4. Descripción

Orden sugerido:

1. **Gancho** (2 líneas) = promesa de aprendizaje.
2. **Qué aprenderás** (3–6 bullets medibles).
3. **Timestamps** alineados al storyboard.
4. **CTA** específico (práctica / siguiente vídeo).
5. Links útiles (repo, docs oficiales) si existen; no inventar URLs.

Primera keyword / tema en las primeras ~100 palabras. Lenguaje natural; sin stuffing.

## 5. Tags, hashtags, capítulos

- Tags: 10–25; mezcla primario + variantes semánticas + serie.
- Hashtags: 3–5 en descripción (nicho + 1 alcance).
- Capítulos: un timestamp por bloque educativo; nombres escaneables.

## 6. Miniatura (texto + marca)

De [logo-designer-skill](https://github.com/neonwatty/logo-designer-skill) solo el criterio de **legibilidad a tamaño pequeño**:

- Texto de miniatura ≤ **4 palabras**, alto contraste.
- Si hay icono/marca de canal: debe leerse a ~16–32 px equivalentes (sin trazos finos).
- No inventar logo del canal sin que el usuario lo pida (anti-slop R-23).
- Un foco: cara/código/resultado; no collage de badges.

## 7. Shorts / TikTok / Reels

- Hook en la 1ª línea del caption.
- Misma honestidad E-E-A-T; menos tags, más claridad.
- On-screen ya definido en storyboard; no duplicar párrafo en caption.

## 8. Curso / capacitación

- Título de lección + objetivos medibles + prerrequisitos.
- Palabras clave LMS; sin clickbait.

## 9. Qué no traer

| Pieza | Motivo |
|-------|--------|
| OSAT Docker + Lighthouse de sitios | Audita webs, no fichas de YouTube |
| 29 sub-skills claude-seo + APIs de pago | Sobredimensionado; bastan reglas de esta ref |
| Schema FAQPage / WebMCP / llms.txt | Sitio web, no MP4 |
| Prometer rankings | Ninguna herramienta garantiza posiciones |
