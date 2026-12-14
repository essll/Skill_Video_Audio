# Idioma / Language

| ES | EN |
|----|----|
| Parámetro **Idioma** (`español` \| `english`) | **Language** parameter (`español` \| `english`) |
| Default: `español` | Default: `español` (Spanish) |
| Si el usuario escribe en inglés o pide English, usar `english` | If the user writes in English or asks for English, use `english` |

## Routing

| Idioma / Language | Instrucciones / Instructions | Salida al usuario / User-facing output |
|-------------------|------------------------------|----------------------------------------|
| `español` | `references/*.md` (ES) | Guion, SEO, SRT, on-screen en **español**; pausas `[pausa Xs]` |
| `english` | `references/en/*.md` | Script, SEO, SRT, on-screen in **English**; pauses `[pause Xs]` |
| Mixto / Mixed | Preguntar una vez / Ask once | Un solo idioma por paquete / One language per package |

Voz default ES: Microsoft Sabina (ES-MX).  
Default EN voice: Microsoft Aria or Jenny (EN-US).

Paths (`Produccion_out`, `Videos_Creados`, Visual Studio Light, hex tokens) **no se traducen**.
