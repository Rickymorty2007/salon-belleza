---
name: web
description: Prompts guardados por el usuario para diseñar, programar y mejorar páginas web (dirección creativa, dirección artística, revisión anti-IA, hero, tipografía, animaciones, fotografía, auditoría UX, responsive, crítica externa, 8 estilos visuales y los que se vayan añadiendo). Usar cuando el usuario escriba /web o pida «usa el prompt de …», «aplica el skill web» o una tarea de página web que corresponda a uno de estos prompts.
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
| 6 | Animaciones y microinteracciones | `prompts/06-animaciones.md` | Añadir o revisar animaciones de scroll, hover, botones, tipografía e imágenes, respetando prefers-reduced-motion |
| 7 | Fotografía y dirección de imagen | `prompts/07-fotografia.md` | Elegir, encuadrar y tratar las imágenes con criterio editorial, o detectar qué fotos faltan |
| 8 | Auditoría UX y conversión | `prompts/08-auditoria-ux-conversion.md` | Auditar navegación, jerarquía, accesibilidad, CTA y fricciones, y proponer mejoras concretas |
| 9 | Revisión responsive | `prompts/09-responsive.md` | Revisar y corregir la web en escritorio grande, portátil, tablet, móvil y móvil pequeño |
| 10 | Crítica externa y corrección | `prompts/10-critica-externa.md` | Puntuar la web del 1 al 10 en 11 criterios, detectar los 5 problemas visuales principales y **corregirlos en el código** |

## Estilos visuales

Hay 8 estilos guardados en `estilos.md` (Swiss Design, Luxury Editorial, Brutalism, Japanese Minimalism, Digital Experimental, Editorial, Modern Tech, Retro Futurism). Si el usuario pide un estilo por número o nombre, lee `estilos.md` y úsalo como dirección artística.

## Base de conocimiento (investigada en dic. 2026)

En `conocimiento/` hay guías con datos y fuentes. **Antes de diseñar, auditar o asesorar sobre una web, lee los ficheros que apliquen** (siempre el del sector del negocio) y úsalos como criterio. Las cifras marcadas como débiles, «≈», «[S]» o «verificar» no se presentan como seguras.

| Fichero | Tema |
|---|---|
| `conocimiento/01-diseno-visual.md` | Tipografía, color, retícula, imagen, animación, tendencias y qué delata «plantilla/IA» |
| `conocimiento/02-ux-conversion-copy.md` | Conversión, CTA, formularios, prueba social, copywriting |
| `conocimiento/03-seo-local-ia.md` | SEO técnico y on-page, Google Business Profile, Bing Places, aparecer en IAs |
| `conocimiento/04-rendimiento-accesibilidad.md` | Core Web Vitals, imágenes, fuentes, WCAG 2.2, EAA, seguridad |
| `conocimiento/05-marketing-crecimiento.md` | Canales, redes, reseñas, email/WhatsApp, anuncios, analítica, plan de 90 días |
| `conocimiento/06-sectores-1.md` | Restaurantes, belleza, salud y bienestar, comercio/tiendas online |
| `conocimiento/07-sectores-2.md` | Profesionales, inmobiliaria y oficios, alojamiento y turismo, formación, SaaS/marca personal, eventos |
| `conocimiento/08-legal-confianza.md` | LSSI, RGPD, cookies, e-commerce, reseñas, AI Act (no sustituye a un abogado) |
| `conocimiento/09-exito-casos-proceso.md` | Qué hace que una web funcione, casos medidos, proceso, precios, cuestionario y brief |

<!-- Para añadir uno nuevo: crear prompts/NN-nombre.md y añadir su fila a la tabla. -->
