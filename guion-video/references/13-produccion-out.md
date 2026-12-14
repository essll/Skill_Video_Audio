# Carpeta de producción: `Produccion_out`

Cuando el usuario pida **generar el vídeo** (no solo el guion en chat), todo el taller de esa corrida vive bajo **`Produccion_out/`** en la raíz del workspace (`Video_URL_Txt`), no mezclado con el paquete histórico `produccion/` del vídeo C++ ya entregado.

## 1. Cuándo crear la carpeta

Al **empezar** la generación de vídeo (HTML/frames/audio/MP4/SEO de archivo):

1. Derivar un **slug** del título (ASCII, guiones bajos, sin espacios). Ejemplo: `Sintaxis_Basica_CPP_Desde_Cero`.
2. Crear (si no existe):

```text
Produccion_out/<slug>/
```

3. Escribir ahí **todos** los artefactos de esa corrida (ver §2).
4. No sobrescribir otra carpeta de tema distinta; cada vídeo = un subdirectorio.

Si solo se genera el **guion markdown** (sin render), se puede guardar en `Produccion_out/<slug>/guion.md` o en `guion/<slug>.md`; si el usuario pidió vídeo, usar siempre `Produccion_out/<slug>/`.

## 2. Estructura obligatoria por tema

```text
Produccion_out/
└── <slug>/
    ├── guion.md                 # Salida completa del skill (plantilla 08)
    ├── html/                    # Diapositivas por escena
    ├── frames/                  # PNG 1920×1080
    ├── audio/                   # MP3 / wav por escena
    ├── out/
    │   ├── <slug>.mp4           # Master
    │   ├── contact_sheet.png    # QA
    │   └── segments.txt         # Concat / holds
    ├── YOUTUBE.txt
    ├── descripcion_youtube.md
    └── metadata.json            # Duraciones, paths relativos a este slug
```

Scripts de pipeline (si se portan) deben apuntar `ROOT` a `Produccion_out/<slug>/`, no a `produccion/pipeline/`.

## 3. Relación con otras carpetas

| Carpeta | Rol |
|---------|-----|
| `Produccion_out/<slug>/` | **Trabajo y salida** de una generación nueva |
| `produccion/pipeline/` | Scripts `build_video.py` + `verify_output.py` (únicos restos de `produccion/`) |
| `D:\Freelancer\Videos_Creados\<slug>\` | **Archivo publicado** post-verify |
| `D:\Freelancer\Videos_Creados\Produccion\` | **Histórico**: taller C++ (html/frames/audio), docs CAIO, Graphify, stub Git |

Al terminar con verify PASS, copiar a `Videos_Creados` al menos: MP4, `YOUTUBE.txt`, `descripcion_youtube.md`, `metadata.json`, `contact_sheet.png`.

## 4. Verificación

```text
python produccion/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
```

(Ajustar `--dur` según `metadata.json` del slug.)

## 5. Do not

- Tirar HTML/frames/audio en la raíz del repo ni en `produccion/` al generar un **nuevo** tema.
- Reutilizar `Produccion_out/` sin subcarpeta de slug (mezclaría temas).
- Sustituir el master histórico en `produccion/` o en la raíz sin backup + verify.
