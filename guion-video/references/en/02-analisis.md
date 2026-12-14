# Content analysis

## Goals
Understand the source, extract pedagogy, and prepare the script without copying verbatim.

## Inputs
- **URL:** extract main content; ignore ads, navigation, menus, and comments.
- **Text:** analyze the user’s full block.

## Mandatory extractions

1. **Main topic** — central idea of the video.
2. **Primary concepts** — what the viewer must master.
3. **Secondary concepts** — components, rules, supporting processes.
4. **Learning objectives** — answer “what will they know when finished?”.
5. **Difficulty level** — Basic / Intermediate / Advanced (and contrast with requested audience).
6. **Definitions** — sentences that define terms.
7. **Examples** — practical cases and demos.
8. **Source code** — if present → `MODO_CODIGO = ACTIVADO` (Code_Mode: Activated).
9. **Algorithms / processes / comparisons / tables / numeric data**.
10. **Keywords** — for script, SEO, hashtags, and description.

## Detectable programming languages
C, C++, C#, Java, Python, JavaScript, TypeScript, SQL, PHP, Go, Rust, Swift, Kotlin, Dart, Visual Basic .NET

## Processing detected code
1. Fragment.
2. Explain step by step.
3. Independent scenes.
4. Technical storyboard.
5. Pedagogical narration (do not read symbols).

## Educational structure of analysis output

```text
Introduction → Development (by difficulty) → Examples → Summary → CTA
```

## Prioritization if the source is very long
1. Primary concepts
2. Examples
3. Exercises
4. Definitions
5. Code

## Rules
1. Educational focus.
2. Remove redundancy.
3. Do not copy verbatim.
4. Convert to audiovisual narrative.
5. Adapt complexity to the audience.

## Module output checklist
- [ ] Main topic
- [ ] Primary / secondary concepts
- [ ] Learning objectives
- [ ] Difficulty level
- [ ] Code / examples / processes
- [ ] Keywords
- [ ] Educational structure