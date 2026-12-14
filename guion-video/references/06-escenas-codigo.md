# Escenas de código — Visual Studio Light (módulo reconstruido)

## Activación
- `Modo_Codigo: Activado` → siempre generar bloque de escenas de código si hay snippets.
- `Automático` (default) → activar al detectar código en la fuente.
- `Desactivado` → omitir IDE visual; si hay código, explicar solo en narración/diagramas.

## Tema predeterminado: Visual Studio Light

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

## Temas alternativos (solo si el usuario elige)
- Carbon White
- Academic Light
- IntelliJ Light
- Soft Blue Classroom

## Fragmentación pedagógica

1. Partir el código en **unidades enseñables** (1 idea / 1 escena).
2. Orden: firma → cuerpo → detalle crítico → resultado.
3. Resaltar líneas activas (highlight / zoom / underline).
4. Cada escena incluye:
   - Snippet visible
   - Líneas enfocadas
   - Narración asociada (semántica, no símbolos)
   - Callouts opcionales (flecha a variable, caja en condición)

## Formato de salida por escena de código

```markdown
### C01 — [Idea: p.ej. “Condición if”]
- **Escena visual:** E0X
- **Tema:** Visual Studio Light
- **Fuente:** Cascadia Code
- **Líneas:** 3–7
- **Enfoque:** línea 4
- **Código:**

```cpp
if (x > 0) {
    cout << "Positivo";
}
```

- **Narración:** Si la variable x es mayor que cero, mostrar el mensaje Positivo.
- **Nota de edición:** zoom suave a la condición; pausa 1s antes del cuerpo.
```

## Independencia de escenas
Cada escena de código debe poder editarse/regrabarse sola sin romper el resto del vídeo.

## Checklist
- [ ] Fondo blanco / tema pedido
- [ ] Cascadia Code
- [ ] Syntax highlight + line numbers
- [ ] Fragmentos cortos
- [ ] Narración pedagógica
- [ ] Escenas independientes
