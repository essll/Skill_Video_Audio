# Production folder: `Produccion_out`

When the user asks to **generate the video** (not only the script in chat), the entire run workshop lives under **`Produccion_out/`** at the workspace root (`Video_URL_Txt`), not mixed with the historical `produccion/` package for the already-delivered C++ video.

## 1. When to create the folder

At the **start** of video generation (HTML/frames/audio/MP4/file SEO):

1. Derive a **slug** from the title (ASCII, underscores, no spaces). Example: `Sintaxis_Basica_CPP_Desde_Cero`.
2. Create (if it does not exist):

```text
Produccion_out/<slug>/
```

3. Write **all** artifacts for that run there (see §2).
4. Do not overwrite another folder for a different topic; each video = one subdirectory.

If only the **markdown script** is generated (no render), it may be saved in `Produccion_out/<slug>/guion.md` or `guion/<slug>.md`; if the user requested video, always use `Produccion_out/<slug>/`.

## 2. Mandatory structure per topic

```text
Produccion_out/
└── <slug>/
    ├── guion.md                 # Full skill output (template 08)
    ├── html/                    # Per-scene slides
    ├── frames/                  # PNG 1920×1080
    ├── audio/                   # MP3 / wav per scene
    ├── out/
    │   ├── <slug>.mp4           # Master
    │   ├── contact_sheet.png    # QA
    │   └── segments.txt         # Concat / holds
    ├── YOUTUBE.txt
    ├── descripcion_youtube.md
    └── metadata.json            # Durations, paths relative to this slug
```

Pipeline scripts (if ported) must point `ROOT` to `Produccion_out/<slug>/`, not `produccion/pipeline/`.

## 3. Relation to other folders

| Folder | Role |
|--------|------|
| `Produccion_out/<slug>/` | **Work and output** for a new generation |
| `produccion/pipeline/` | Scripts `build_video.py` + `verify_output.py` (only remnants of `produccion/`) |
| `D:\Freelancer\Videos_Creados\<slug>\` | **Published archive** post-verify |
| `D:\Freelancer\Videos_Creados\Produccion\` | **Historical**: C++ workshop (html/frames/audio), CAIO docs, Graphify, Git stub |

On finish with verify PASS, copy to `Videos_Creados` at least: MP4, `YOUTUBE.txt`, `descripcion_youtube.md`, `metadata.json`, `contact_sheet.png`.

## 4. Verification

```text
python produccion/pipeline/verify_output.py --mp4 Produccion_out/<slug>/out/<slug>.mp4 --expect 1920x1080 --frames-dir Produccion_out/<slug>/frames --sheet Produccion_out/<slug>/out/contact_sheet.png
```

(Adjust `--dur` per slug `metadata.json`.)

## 5. Do not

- Drop HTML/frames/audio in repo root or `produccion/` when generating a **new** topic.
- Reuse `Produccion_out/` without a slug subfolder (would mix topics).
- Replace historical master in `produccion/` or root without backup + verify.