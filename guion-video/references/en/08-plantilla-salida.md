# Canonical output template

Use this skeleton in the final response to the user (markdown). Fill all sections; if one does not apply, write `N/A` with a brief reason.

```markdown
# [VIDEO TITLE]

## 0. Metadata
- Command: /Guion_Video_Url | /Guion_Video_Txt
- Source: [URL or “user text”]
- Production folder: `Produccion_out/<slug>/` (required if generating video)
- Published file: `D:\Freelancer\Videos_Creados\<slug>\` (on close)
- Platform:
- Target duration:
- Resolution:
- Audience:
- Video goal:
- Formality:
- TTS voice:
- Style / Speed / Emotion:
- Tema_Codigo / Code_Theme:
- Modo_Codigo / Code_Mode:

## 1. Learning objectives
- …
- …

## 2. Analysis (summary)
- Main topic:
- Primary concepts:
- Secondary concepts:
- Detected level:
- Code detected: yes/no (languages)
- Keywords:

## 3. Narrated script
### Hook
…
### Introduction
…
### Block 1 — …
…
### Summary
…
### CTA
…

## 4. Storyboard
| ID | Time | Visual | Narration (summary) | Transition |
|----|--------|--------|---------------------|------------|
| E01 | | | | |

## 5. Scenes (detail)
### E01 — …
- Time:
- Narration:
- Visual:
- On-screen text:
- Transition:

## 6. Code scenes
### C01 — …
- Theme: Visual Studio Light
- Font: Cascadia Code
- Lines / focus:
- Code:
- Pedagogical narration:
- Edit notes:

## 7. Visual assets and AI prompts
### R01 — scene E…
- Type:
- Description:
- Image prompt:
- Video prompt:
- Aspect ratio:

## 8. SEO
- Title:
- Description:
- Tags:
- Hashtags:
- Thumbnail (text):
- Timestamps / chapters:

## 9. Subtitles (SRT)
```srt
1
00:00:00,000 --> 00:00:00,000
…
```

## 10. TTS narration (clean)
- Voice:
- Speed:
- Emotion:

[text with pauses — use [pause Xs] in English mode]

## 11. Production checklist
- [ ] Script reviewed by ear (TTS)
- [ ] Educational clarity Who/How/Why + narration Delivery Gate (ref 11)
- [ ] Storyboard covers 100% of script
- [ ] Code scenes with VS Light / Cascadia / highlight / line numbers
- [ ] SEO E-E-A-T / legible thumbnail (ref 12)
- [ ] SRT synced
- [ ] AI prompts consistent with look
- [ ] Visual direction Corporate + anti-slop + AA contrast (refs 09–10)
- [ ] If video: artifacts in `Produccion_out/<slug>/` (ref 13)
- [ ] If MP4: `verify_output.py` OK + contact sheet reviewed
- [ ] Copy to `Videos_Creados\<slug>\` after PASS

## 12. Render verification (if applicable)
- Probe: resolution / codec / duration
- Contact sheet: `Produccion_out/<slug>/out/contact_sheet.png` (new) or historical in `produccion/out/`
- QA notes (C1–C8 / Delivery Gate slides / film vs slide):
```