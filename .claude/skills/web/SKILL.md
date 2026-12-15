---
name: web
description: Prompts guardados por el usuario para diseñar, programar y mejorar páginas web (dirección creativa, dirección artística, revisión anti-IA, hero, tipografía y los que se vayan añadiendo). Usar cuando el usuario escriba /web o pida «usa el prompt de …», «aplica el skill web» o una tarea de página web que corresponda a uno de estos prompts.
---

# Skill «web»: prompts para páginas web

Cada prompt está en `prompts/`. Cuando el usuario pida uno, **lee el archivo correspondiente y síguelo tal cual**, aplicado a la web o proyecto que indique. Si pide «todo el skill», aplícalos en el orden de la tabla.

Si no queda claro a qué web o proyecto aplicarlo, pregúntalo antes de empezar.

| Nº | Prompt | Archivo | Cuándo usarlo |
|---|---|---|---|
| 1 | Director creativo y frontend senior | `prompts/01-diseno-director-creativo.md` | Diseñar o rediseñar una web con dirección artística propia, sin aspecto de plantilla |
| 2 | Dirección artística (propuesta previa) | `prompts/02-direccion-artistica.md` | Antes de programar: presentar concepto, dirección de arte, sistema de diseño y diferenciación, y **esperar aprobación** |
| 3 | Revisión anti-IA | `prompts/03-revision-anti-ia.md` | Revisar un diseño (propuesto o hecho) y eliminar lo que parezca plantilla o generado por IA |
| 4 | Hero section | `prompts/04-hero-section.md` | Diseñar o rediseñar la cabecera principal (hero) con impacto y composición original |
| 5 | Sistema tipográfico | `prompts/05-sistema-tipografico.md` | Definir o rediseñar tipografías, jerarquía H1–párrafo, tamaños con clamp(), interlineado y espaciado |

<!-- Para añadir uno nuevo: crear prompts/NN-nombre.md y añadir su fila a la tabla. -->
