---
name: skill-video-audio-image-rendering
description: Local-first deterministic thumbnail composition, ImageMagick 2D image processing, headless Blender 3D inspection/optimization/baking/rendering, and Artifact Verification Receipts for companion documents and media. Consolidates thumbnail-skill, imagemagick-skill, blender-skill, and artifacts-skill. Use for video thumbnails, social/OG/README images, EXIF stripping, brand kits, 3D model conversion/optimization/rendering, and pre-delivery artifact verification.
---

# Image, 3D & Artifact Rendering (`image-rendering`)

Unified sub-skill for deterministic 2D image manipulation, social/video thumbnail rendering, headless 3D asset processing, and visual/structural artifact verification. Consolidates `thumbnail-skill`, `imagemagick-skill`, `blender-skill`, and `artifacts-skill`.

## Triggers

### When to Use
- Composing video/social thumbnails (`youtube`, `youtube-shorts`, `tiktok`, `instagram-reels`, `instagram-feed`, `x`) with exact timestamps, face-clear text placement, CSV batch rendering, 320px legibility variants, or pixel-exact PNG layers.
- Converting, resizing, cropping, padding, rotating, optimizing to `--max-kb`, stripping GPS/EXIF, trimming borders, overlaying watermarks/logos, generating favicons/icons/brandkits, building montages, or comparing 2D images (SSIM/PSNR) locally.
- Inspecting, converting, decimating, baking textures (AO/normal/roughness/diffuse/combined), generating LODs, checking engine budgets (`three.js`, `unity`, `unreal`, `godot`, `ios-ar`, `android-ar`, `webxr`, `3d-print`, `sketchfab`), or rendering thumbnails/turntables/4-view sheets/alpha passes from 3D models (`glb/gltf`, `fbx`, `obj`, `stl`, `usd/usdz`, `ply`, `abc`, `.blend`).
- Inspecting, safely mutating, rendering to PNG evidence, structurally verifying (`PASS/WARN/FAIL/UNKNOWN`), and issuing `artifact-receipt/v1` receipts for PDF, PPTX, DOCX, XLSX, PNG/JPEG/WebP, HTML, SVG, CSV, Markdown, EPUB, or media deliverables (including source grounding, credits attribution, and event-source checks).

### When NOT to Use
- Editing video timelines, cutting clips, burning subtitles, or animating GIFs/video -> use [`../video-editing/SKILL.md`](../video-editing/SKILL.md) or [`../video/SKILL.md`](../video/SKILL.md).
- Interactive 3D modeling, UV unwrapping from scratch, or automatic non-manifold/self-intersection mesh repair -> use Blender interactively.
- Generating documents (PDF/PPTX/DOCX/XLSX) from prompts, OCR on scanned documents, or decrypting password-protected PDFs.

## Decision Matrix & Tool Routing

| Need / Asset Type | Tool | Key Operations & Capabilities |
|---|---|---|
| Video/social thumbnails with strict layout, face-clear text, platform presets, brand kits (`kit@1`/`brand.json`), CSV batch, variants, or layered PNG export | **`thumbnail-skill`** | `thumbnail/validate`, `render`, `extract_frame`, `choose_frame` (eyes-open/sharpness ranking), `place_text`, `render_batch`, `render_variants` (320px check), `render_layers`, optional local `generate_background` (FLUX.2). |
| General 2D image editing (HEIC/JPEG/PNG/WebP), OG/README assets, EXIF/GPS strip, size budget (`--max-kb`), favicons, brandkits, alpha key/fill/defringe, SSIM/PSNR diff | **`imagemagick-skill`** | `probe.py`, `convert.py`, `resize.py`, `thumb.py`, `crop.py`, `pad.py`, `rotate.py`, `optimize.py`, `strip.py`, `trim.py`, `overlay.py`, `adjust.py`, `montage.py`, `icons.py`, `alpha.py`, `brandkit.py`, `preset.py`, `batch.py`, `check.py`, `compare.py`, `look.py`. |
| Headless 3D asset pipeline (`glb/gltf`, `fbx`, `obj`, `stl`, `usd/usdz`, `ply`, `abc`, `.blend`) via `blender -b --factory-startup` | **`blender-skill`** | `info.py`, `convert.py --verify`, `optimize.py` (`--decimate-ratio`, `--texture-max`, `--draco`/`--meshopt`/`--ktx2`, `--flip-normal-map-green`), `fit.py`, `lod.py`, `bake.py`, `anim.py`, `split.py`, `scene.py`, `render.py` (`--turntable`, `--sheet`, `--transparent`, `--passes`), `check.py --target`, `look.py` (`--wireframe`, `--textures`, `--uv` SVG, `--compare`). |
| Pre-delivery inspection, PNG evidence rendering, structural policy checks, and verification receipts for companion documents & media | **`artifacts-skill`** | `inspect`, `plan`, `execute`, `render`, `verify --policy-preset`, `receipt` (`artifact-receipt/v1`). Policies: `print-a4`, `print-letter`, `slides-16x9`, `spreadsheet-no-cached-errors`, `web-no-external`, `grounding_sources`, `licence_records`, `event_source`. |

## Step-by-Step Workflow

### 1. Probe & Environment Check
- **2D Images**: `imagemagick-skill` `probe.py <file> --json` (format, dimensions, colorspace, alpha, GPS). Run `_contract.py doctor --json` once per session before HEIC/WebP or `magick`-only tools (`strip`, `trim`, `look`, `compare`, `overlay`, `icons`, `alpha`, `brandkit`).
- **Thumbnails**: `thumbnail doctor --json` to verify resolvable `font_id`s, `ffmpeg-skill` (needed only for `video_frame` assets), and optional background providers.
- **3D Assets**: `blender-skill` `info.py <file> --json` (triangles, materials, UVs, non-manifold edges, colorspace tags, draw calls, wall thickness). Never assume Blender is installed.
- **Artifacts**: `artifacts-skill inspect <file> --json` (content-sniffed; never trust file extensions alone).

### 2. Plan & Dry-Run
- Run `--dry-run --json` (`artifacts-skill plan`, `thumbnail/validate`, `blender-skill --dry-run`) before mutating or running heavy renders/bakes.
- Confirm explicit user-supplied values for dimensions, aspect ratios, pad colors, explicit video timestamps, text lines (with literal `\n`), `font_id`, and target budgets.

### 3. Execute Deterministically
- **Thumbnails**: Pipe `{"tool": "thumbnail/<name>", "params": {...}}` to `thumbnail run - --json`. Use `output.preset` (`youtube`, `tiktok`, etc.) to enforce platform limits automatically.
- **ImageMagick**: Call only scripts in `scripts/` with `-o <new_path> --json`. Always `strip.py` GPS/EXIF before publishing photos.
- **Blender**: Use the narrowest tool (`convert.py --verify` for format swaps; `fit.py --target <name>` for escalating budget compliance; `render.py --transparent --alpha-mode straight|premultiplied` for compositing over video).
- **Artifacts**: Run `artifacts-skill receipt <file> --policy-preset <preset> --json` (or `execute -> render -> verify -> receipt`) to produce `reports/<run-id>/receipt.json` + PNG page renders.

### 4. Verify & Visual QA (Look)
- **ImageMagick**: `check.py <output> --input <source> --expect-width W --expect-height H --json`, then `look.py` (or `look.py --pair before after` / `compare.py`).
- **Blender**: `check.py <output> --target <name>` + `look.py --wireframe` / `--textures` / `--uv` / `--compare BEFORE AFTER` (PSNR/SSIM). For `bake.py`, verify pixel `min/max/mean` from JSON.
- **Artifacts**: Inspect rendered PNGs and read `checks[].status` by `id` (do not collapse `UNKNOWN` into `PASS`). Surface any `FAIL` (placeholder text, ungrounded numbers/names, missing licence credits, misspelled speaker/honorific) without silently editing the document.

## Inputs, Outputs & Strict Guardrails

- **Inputs**: Local images, videos (for frame extraction), 3D models, companion documents (PDF/PPTX/DOCX/XLSX/HTML/SVG/CSV/MD/EPUB), brand kits, and typed JSON requests.
- **Outputs**: New PNG/JPEG/WebP/EXR/ProRes files, converted/optimized 3D assets, SVG UV maps, and `artifact-receipt/v1` JSON + evidence PNGs. Inputs are never modified in place.
- **Hard Guardrails**:
  - **No raw CLI bypass**: Never run raw `magick`, `convert`, `mogrify` (strictly banned—overwrites in place), `sips`, or custom inline `bpy` scripts outside the skill scripts.
  - **No guessing creative parameters**: Never invent thumbnail text, video timestamps, resize dimensions, pad colors, or `adjust.py` values ("a bit brighter"). Ask the user.
  - **Font safety (`thumbnail-skill`)**: Reference fonts only by registry `font_id`, never raw font paths; missing `font_id` fails `MISSING_INPUT` rather than silently substituting.
  - **No HTML/CSS/JS or shell keys**: `thumbnail-skill` rejects `command`, `argv`, `shell`, `filter`, `executable`, `env`, and HTML/CSS/JS payloads.
  - **Alpha & normal-map honesty (`blender-skill`)**: Refuses `.mp4`/`.jpg` with `--transparent`; declares `alpha.mode` (`straight` for PNG/MOV, `premultiplied` for EXR) for downstream `color-grading-skill`. Never auto-detects OpenGL vs. DirectX normal maps—only flips green channel when explicitly requested (`--flip-normal-map-green`).
  - **Non-empty verification policies (`artifacts-skill`)**: Always pass `--policy` or `--policy-preset` (an empty policy only WARNs on "Lorem ipsum"/"TODO", whereas presets FAIL).
  - **Visual QA is the agent's/human's job**: No rendering tool self-certifies aesthetic quality; inspect the output images or explicitly state `pixels not inspected`.

## Dependencies & Windows/PowerShell Notes

- **Core tools**: Python `>= 3.10` (`3.9+` for `imagemagick-skill`), ImageMagick 7 (`magick` on `PATH`), Blender `4.2+` (`blender` on `PATH` or `--blender` / `$env:BLENDER`), FFmpeg/ffprobe + `ffmpeg-skill` (for video frames & media artifacts).
- **Optional extras**: `gltf-transform` & KTX-Software `ktx` (for `--draco`/`--meshopt`/`--ktx2` in Blender), LibreOffice (`soffice` for PPTX/DOCX/XLSX rendering in `artifacts-skill`), Playwright + Chromium (`playwright install chromium` for HTML/SVG/CSV/MD/EPUB rendering).
- **Windows/PowerShell**:
  - Use `magick` (IM7) on Windows—never `convert` (which collides with Windows' built-in disk utility `convert.exe`).
  - Pipe JSON to `thumbnail run - --json` via `Get-Content -Raw thumb.json | thumbnail run - --json`.
  - Pass `--timeout` on heavy Blender renders/bakes (`1800 s` default) or ImageMagick batch jobs (`300 s` default).
  - Point to Blender on Windows if not in `PATH`, e.g. `--blender "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"`.

## Additional & Companion Image/UI Tools

### `fresnel-main` — Liquid Glass Layered Icon Composer (Apple Platforms)
- **What it is**: Open-source cross-platform Liquid Glass app icon composer (web, Tauri desktop, CLI, and MCP server) that reads and writes real Apple `.icon` bundles with Default / Dark / Mono appearances and iOS / macOS / watchOS variants.
- **When to use**: Creating, editing, validating (10 Apple HIG icon checks), or exporting layered Liquid Glass app icons from SVG/PNG/JPEG layers on Windows, macOS, or Linux.
- **When NOT to use**: Video thumbnails, general photo/EXIF batch processing, or 3D mesh rendering (use `thumbnail-skill`, `imagemagick-skill`, or `blender-skill`).
- **Key entry points**: `npx fresnel-icon --help` (`packages/cli/src/cli.ts`), `npx -y fresnel-mcp --root <dir>` (`packages/mcp/src/server.ts`), web app (`apps/web`), desktop Tauri app (`apps/desktop`).
- **Inputs / Outputs**: 1024×1024 SVG/PNG/JPEG layers or `.icon` bundles -> `.icon`, `.icns`, `AppIcon.appiconset`, PNG sets (and `Assets.car` on macOS with Xcode 26).
- **Caveats**: MIT license; CLI and MCP require Node.js 20+; `Assets.car` export requires macOS with Xcode 26.

### `hig-design-skill-main` — Apple HIG Design Specs & SVG/PNG Mockups
- **What it is**: Agent Skill for designing Apple Human Interface Guidelines (HIG) app screens across iPhone, iPhone Duo (foldable), iPad, Mac, and Apple Watch, outputting structured design specs plus light/dark SVG mockups and App Store-sized PNG previews.
- **When to use**: Producing HIG-compliant screen specs, light/dark SVG/PNG mockups, device-framed comparison pairs, and automated dimension/contrast/sRGB checks before app implementation.
- **When NOT to use**: Writing production app code, using real people/company data in mockups, or generating official Apple marketing bezels (bundled frames are generic internal review frames only).
- **Key entry points**: `SKILL.md`, `references/hig-specs.md`, `templates/design-spec.md`, and Python scripts `scripts/frame.py`, `scripts/export_png.py`, `scripts/check_mocks.py` (`scripts/devices.py`).
- **Inputs / Outputs**: App specification/idea -> `design/design-spec.md` + `design/mocks/*.svg` & `*.png` (opaque sRGB) + automated check report.
- **Caveats**: MIT license; PNG export requires `cairosvg`, `pillow` (`requirements.txt`), system Cairo library, and CJK fonts (Hiragino on macOS, `fonts-noto-cjk` on Linux); iPhone Duo point dimensions are approximations.

### `stepcap-main` — Local Step-by-Step Guide & Agent Skill Recorder
- **What it is**: Fully local desktop and browser task recorder (Python 3.11+ CLI + GUI) that captures clicks/windows and generates both human-facing how-to guides (`guide.html`, `guide.md`, `checklist.html` with numbered annotations/arrows/blur) and Agent Skills (`SKILL.md` + annotated screenshots).
- **When to use**: Documenting repeatable desktop or browser workflows offline into self-contained HTML/Markdown visual guides or reusable `SKILL.md` reference screenshots.
- **When NOT to use**: Recording full-motion video tutorials or editing timelines (use `video/` or `video-editing/`).
- **Key entry points**: `stepcap doctor`, `stepcap record -o <dir>` (F9 stop, F8 pause, F7 manual step), `stepcap build <dir>`, `stepcap export <dir> --format both -o dist`, `stepcap skill <dir>`, `stepcap edit`, `stepcap app` (`src/stepcap/cli.py`, `skills/stepcap/SKILL.md`).
- **Inputs / Outputs**: Live desktop/browser UI interactions -> self-contained `guide.html`, `guide.md`, `checklist.html`, annotated `images/` (WebP/PNG), and `SKILL.md` + `references/step-NN.png`.
- **Caveats**: MIT license; Python 3.11+ (or PyInstaller release binaries, currently unsigned on Windows/macOS); requires OS accessibility/screen-capture permissions (`stepcap doctor` checks them); optional voice-notes edition on Linux needs `libportaudio2`.
