# Code scenes — Visual Studio Light (reconstructed module)

## Activation
- `Modo_Codigo: Activado` (Code_Mode: Activated) → always generate code scene block if snippets exist.
- `Automático` (Automatic) (default) → activate when code is detected in the source.
- `Desactivado` (Deactivated) → skip IDE visual; if code exists, explain only in narration/diagrams.

## Default theme: Visual Studio Light

```text
Nombre: Visual Studio Light
Fondo: #FFFFFF (blanco)
Fuente: Cascadia Code
Tamaño sugerido pantalla: legible a 1080p / 4K (evitar <18px equivalentes en export)
Resaltado de sintaxis: activado
Números de línea: activados
Cursor / caret: visible en demos paso a paso
Mínimo chrome de IDE: barra de título discreta opcional; sin distracciones
```

(English labels for agents: Name: Visual Studio Light · Background: #FFFFFF · Font: Cascadia Code · Syntax highlighting: on · Line numbers: on.)

## Alternate themes (only if the user chooses)
- Carbon White
- Academic Light
- IntelliJ Light
- Soft Blue Classroom

## Pedagogical fragmentation

1. Split code into **teachable units** (1 idea / 1 scene).
2. Order: signature → body → critical detail → result.
3. Highlight active lines (highlight / zoom / underline).
4. Each scene includes:
   - Visible snippet
   - Focused lines
   - Associated narration (semantic, not symbols)
   - Optional callouts (arrow to variable, box on condition)

## Output format per code scene

```markdown
### C01 — [Idea: e.g. “if condition”]
- **Visual scene:** E0X
- **Theme:** Visual Studio Light
- **Font:** Cascadia Code
- **Lines:** 3–7
- **Focus:** line 4
- **Code:**

```cpp
if (x > 0) {
    cout << "Positivo";
}
```

- **Narration:** If variable x is greater than zero, display the message Positive.
- **Edit note:** gentle zoom on the condition; [pause 1s] before the body.
```

## Scene independence
Each code scene must be editable/re-recordable alone without breaking the rest of the video.

## Checklist
- [ ] White background / requested theme
- [ ] Cascadia Code
- [ ] Syntax highlight + line numbers
- [ ] Short fragments
- [ ] Pedagogical narration
- [ ] Independent scenes