# 10 · Animación, interacción y CSS/HTML/JS moderno (dic-2026)

> Complementa 01 §8 (duraciones) y 04 (CWV/INP): coreografía, APIs nativas, Baseline y código para copiar.

## 10 reglas clave

1. **Nativo primero**: CSS (transitions, `@starting-style`, scroll-driven, view transitions) antes que JS; JS solo para secuencias complejas.
2. **Anima solo `transform`, `opacity` y `filter`** (compositor). Nunca `width/height/top/left/margin` en bucle.
3. **Una animación = un propósito** (feedback, continuidad, orientación o un momento de marca). Si no sabes cuál, quítala.
4. **Coreografía**: un elemento protagonista, el resto acompaña; escalonado corto (30-60 ms), misma dirección de entrada.
5. **Easing con intención**: entradas desaceleran (`ease-out`), salidas aceleran (`ease-in`), cambios en pantalla `ease-in-out`. Nunca `linear` salvo progreso.
6. **`prefers-reduced-motion` siempre**: sustituye desplazamientos/zooms por fundidos o nada; no lo uses para quitar feedback esencial.
7. **Mejora progresiva**: envuelve lo nuevo en `@supports`; el contenido debe verse completo sin animación (nunca `opacity:0` permanente si falla JS/CSS).
8. **No secuestrar el scroll**: nada de scrolljacking ni smooth-scroll forzado en webs de contenido/reserva.
9. **INP < 200 ms**: la respuesta visual a un clic debe pintarse en el siguiente frame; animaciones largas no bloquean la interacción.
10. **Comprueba Baseline** antes de depender de una API: "Widely available" = segura; "Newly available" = con fallback.

## 1. Motion design: más allá de las duraciones

(Duraciones base: ver 01 §8.) Añadidos prácticos:

- **Escala con la distancia/tamaño**: un chip 150 ms; un panel a pantalla completa 300-400 ms. En móvil, algo más largo que en escritorio porque recorre más (verificar: Material da +30 % en tablet).
- **Tokens de motion** en variables, igual que color y espaciado:

```css
:root {
  --dur-1: 120ms;  /* feedback */
  --dur-2: 200ms;  /* menús, tooltips */
  --dur-3: 320ms;  /* modales, paneles */
  --ease-out: cubic-bezier(0.2, 0, 0, 1);      /* entradas (Material 3 "emphasized decelerate" aprox.) */
  --ease-in: cubic-bezier(0.3, 0, 1, 1);       /* salidas */
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
}
```

- **`linear()` para muelles y rebotes** sin JS (Baseline 2023-12). Genera la curva con herramientas tipo "linear() easing generator" (Jake Archibald):

```css
.pop { transition: transform 500ms linear(0, 0.6 18%, 1.1 40%, 0.97 60%, 1.01 80%, 1); }
```

- **Coreografía**: orden de lectura (arriba→abajo, izquierda→derecha); lo que sale desaparece antes de que entre lo nuevo (o se solapan ~50 %); padres antes que hijos; máximo 2-3 cosas moviéndose a la vez.
- **Continuidad espacial**: si un elemento se expande (miniatura → detalle), que crezca desde su posición (View Transitions o FLIP), no que aparezca desde el centro.
- **Personalidad de marca** (salón de belleza, spa, estética): curvas suaves, desplazamientos pequeños (8-16 px), fundidos; evitar rebotes exagerados que leen "app infantil".

## 2. Entradas/salidas sin JS: `@starting-style` + `allow-discrete`

Baseline 2024 (Chrome 117, Safari 17.5, Firefox 129). Permite animar desde `display:none` y al entrar en el DOM.

```css
.toast {
  transition: opacity var(--dur-2) var(--ease-out), translate var(--dur-2) var(--ease-out),
              display var(--dur-2) allow-discrete, overlay var(--dur-2) allow-discrete;
  opacity: 1; translate: 0 0;
}
@starting-style { .toast { opacity: 0; translate: 0 12px; } }
.toast[hidden] { display: none; opacity: 0; }
```

- `interpolate-size: allow-keywords` (animar a `height:auto`): solo Chromium (verificar). Usar como mejora; alternativa portable: `grid-template-rows: 0fr → 1fr`.

```css
.acordeon { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--dur-3) var(--ease-out); }
.acordeon.abierto { grid-template-rows: 1fr; }
.acordeon > div { overflow: hidden; }
```

- Para acordeones FAQ: `<details>`/`<summary>` nativos (accesibles por defecto); `name="faq"` en varios `<details>` = acordeón exclusivo (Baseline 2024, verificar Firefox).

## 3. Scroll-driven animations (CSS)

- **Soporte**: Chrome/Edge 115, Safari 26, Firefox 159 (activado por defecto a finales de 2026) → **Baseline Newly available** (verificar fecha exacta). Sigue usando `@supports`.
- Corren en el compositor: más fluidas que listeners de `scroll` en JS.
- `scroll()` = progreso del scroll de un contenedor; `view()` = progreso de un elemento al cruzar el viewport.

```css
/* Barra de progreso de lectura */
@supports (animation-timeline: scroll()) {
  .progreso {
    position: fixed; inset: 0 0 auto; height: 3px; transform-origin: 0 50%;
    animation: crecer linear both; animation-timeline: scroll(root);
  }
}
@keyframes crecer { from { scale: 0 1; } to { scale: 1 1; } }

/* Revelado al entrar en viewport (úsalo en 1-2 sitios, no en todo) */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .revelar {
      animation: aparecer linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}
@keyframes aparecer { from { opacity: 0; translate: 0 24px; } }
```

- Cabecera que se compacta al hacer scroll: `animation-timeline: scroll(); animation-range: 0 200px;`.
- Fallback sin soporte: el contenido simplemente se ve (por eso el `from` está en los keyframes y no en el estado base).
- Evitar: parallax de varias capas con texto, pinning largo que "atrapa" al usuario, animaciones ligadas a scroll en formularios o precios.

## 4. View Transitions API

- **Misma página** (`document.startViewTransition`): Baseline Newly available desde oct-2025 (Chrome 111, Safari 18, Firefox 144).
- **Entre páginas (MPA)** `@view-transition { navigation: auto; }`: Chrome 126, Safari 18.2; **Firefox parcial/no** (verificar) → mejora progresiva, sin coste si no hay soporte. Prioridad de Interop 2026.

```css
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }
}
/* Miniatura de servicio que "vuela" a la cabecera del detalle: mismo nombre en ambas páginas */
.servicio-foto { view-transition-name: var(--vt, none); }
::view-transition-old(root), ::view-transition-new(root) { animation-duration: 250ms; }
```

```js
// SPA / mismo documento, con fallback
function cambiarVista(actualizar) {
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    return actualizar();
  }
  document.startViewTransition(actualizar);
}
```

- Reglas: `view-transition-name` único por página (o `view-transition-name: match-element` / `auto`, verificar soporte); no más de un puñado de elementos con nombre; duración 200-300 ms; las páginas deben cargar rápido o la transición espera (cross-document bloquea hasta el primer render).
- `view-transition-class` para dar el mismo estilo a varios grupos (Chrome 125, Safari 18.2; verificar Firefox).

## 5. Layout moderno

| Técnica | Para qué | Baseline |
|---|---|---|
| Container queries (tamaño) `@container` | Tarjetas que se adaptan al hueco, no al viewport | Widely (2023-02) |
| Container style queries `@container style(--x: y)` | Variantes por custom property | Parcial; Interop 2026 (verificar Firefox) |
| Subgrid | Alinear títulos/precios/botones entre tarjetas | Widely (2023-09) |
| `:has()` | Estilo del padre según hijos/estado | Widely (2023-12) |
| Nesting nativo | Organizar CSS sin preprocesador | Widely (2023-12; sintaxis relajada 2024) |
| `@layer` | Controlar la cascada (reset < base < componentes < utilidades) | Widely (2022) |

```css
/* Tarjeta adaptativa */
.tarjetas > li { container-type: inline-size; }
@container (width > 28rem) { .tarjeta { display: grid; grid-template-columns: 10rem 1fr; } }

/* Subgrid: todas las tarjetas alinean título, texto, precio y botón */
.tarjetas { display: grid; grid-template-columns: repeat(auto-fill, minmax(16rem, 1fr)); gap: 1.5rem; }
.tarjeta { display: grid; grid-row: span 4; grid-template-rows: subgrid; }

/* :has() — resaltar campo con error, menú abierto sin JS de estado */
.campo:has(input:user-invalid) { --borde: oklch(55% 0.2 25); }
body:has(dialog[open]) { overflow: hidden; }

/* Capas */
@layer reset, base, componentes, utilidades;
@layer componentes { .btn { &:hover { background: var(--hover); } & + & { margin-inline-start: .5rem; } } }
```

- `:user-invalid` (Baseline 2023-11): muestra error solo tras interactuar, no al cargar → menos fricción en formularios de reserva.

## 6. Popover, dialog y anchor positioning (menos JS)

- **`popover`** (Baseline 2024-04): capa superior, cierre con Esc y clic fuera, accesible. Ideal para menús, tooltips ricos, selector de idioma.
- **`<dialog>` + `showModal()`** (Widely): modal con foco atrapado y `::backdrop`. `closedby="any"` para cerrar al clicar fuera (Chromium/Firefox, verificar Safari). Comandos declarativos `command`/`commandfor` (Chrome 135, Firefox y Safari recientes, verificar).
- **Anchor positioning** (`anchor-name`, `position-anchor`, `position-area`, `position-try`): Baseline Newly available desde Firefox 147 (ene-2026); Chrome 125, Safari 26. Sustituye a Popper/Floating UI en casos sencillos.

```html
<button popovertarget="menu" class="ancla">Servicios</button>
<div id="menu" popover>…</div>
```

```css
.ancla { anchor-name: --servicios; }
#menu {
  position-anchor: --servicios;
  position-area: block-end span-inline-end;
  position-try-fallbacks: flip-block;
  margin-top: .5rem;
  /* animación de entrada/salida del popover */
  opacity: 0; translate: 0 -6px;
  transition: opacity var(--dur-2), translate var(--dur-2), display var(--dur-2) allow-discrete, overlay var(--dur-2) allow-discrete;
}
#menu:popover-open { opacity: 1; translate: 0 0; }
@starting-style { #menu:popover-open { opacity: 0; translate: 0 -6px; } }
```

- Fallback de anchor: sin soporte el popover sale centrado (comportamiento por defecto); aceptable, o añadir `@supports not (anchor-name: --a)` con posición fija.
- `<select>` personalizable (`appearance: base-select`): solo Chromium (verificar); no depender aún.

## 7. Tipografía y color modernos

```css
h1, h2, h3, blockquote { text-wrap: balance; }   /* titulares equilibrados (≤ ~6 líneas) */
p, li { text-wrap: pretty; }                     /* evita viudas; Chrome 117, Safari 26, Firefox (verificar) */

:root {
  --marca: oklch(62% 0.12 15);                   /* rosa empolvado: L, C, H perceptuales */
  --marca-hover: oklch(from var(--marca) calc(l - 0.08) c h);   /* color relativo, Baseline 2024-25 (verificar) */
  --marca-suave: color-mix(in oklch, var(--marca) 15%, white);
  color-scheme: light dark;
  --fondo: light-dark(#fffaf8, #1b1517);         /* Baseline 2024 */
}
```

- **OKLCH**: aclarar/oscurecer cambiando solo L sin que el tono "se ensucie"; ideal para generar estados hover/focus coherentes. `color-mix()` y `oklch()` Widely available (2023).
- Animar color entre variables: registrar con `@property` (Baseline 2024-07) para que interpole:

```css
@property --angulo { syntax: '<angle>'; inherits: false; initial-value: 0deg; }
.borde-brillo { background: conic-gradient(from var(--angulo), var(--marca), transparent 40%); animation: girar 4s linear infinite; }
@keyframes girar { to { --angulo: 360deg; } }
```
(Animación infinita decorativa: solo si es sutil y se para con reduced-motion.)

## 8. `prefers-reduced-motion`: patrón correcto

Patrón "sin movimiento por defecto, añádelo si se permite":

```css
@media (prefers-reduced-motion: no-preference) {
  .hero-img { animation: zoom-lento 12s var(--ease-out) both; }
}
/* Red de seguridad global */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important; animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important; scroll-behavior: auto !important;
  }
}
```

```js
const reducir = matchMedia('(prefers-reduced-motion: reduce)');
if (!reducir.matches) iniciarAnimaciones();
reducir.addEventListener('change', e => e.matches && pararAnimaciones());
```

- Reduced ≠ cero: mantener fundidos cortos y cambios de color (feedback). Eliminar: parallax, zoom, desplazamientos grandes, autoplay, smooth scroll.
- Vídeos/carruseles autoplay: botón de pausa visible (WCAG 2.2.2).

## 9. GSAP, Lenis, Motion: cuándo merecen la pena

| Herramienta | Peso aprox. | Úsala si… | No la uses si… |
|---|---|---|---|
| **CSS nativo** | 0 KB | Hover, entradas, acordeones, revelados, progreso, transiciones de página | — (opción por defecto) |
| **Motion** (antes Motion One / Framer Motion) | `animate()` mini ~2-3 KB; híbrido ~17-18 KB (verificar) | Secuencias JS ligeras, muelles, animar en React/Vue, layout animations | Basta con CSS |
| **GSAP 3.13+** | core ~25 KB gz + plugins (verificar) | Timelines complejas, SplitText, morph SVG, ScrollTrigger con pinning, webs "experiencia"/portfolio | Web de negocio local con 3 animaciones |
| **Lenis** (smooth scroll) | ~3-4 KB (verificar) | Sitios inmersivos sincronizados con WebGL/ScrollTrigger | Webs de contenido, reservas, accesibilidad prioritaria |

- **GSAP es 100 % gratis desde 2025** (adquirido por Webflow), incluidos los antiguos plugins Club (SplitText, MorphSVG, ScrollSmoother) y uso comercial. Licencia propia de Webflow, no MIT: prohíbe usarlo en herramientas que compitan con Webflow (verificar texto actual).
- Smooth scroll (Lenis/ScrollSmoother) cambia la sensación nativa del scroll; desactívalo con reduced-motion y no lo uses si el objetivo es convertir/reservar (NN/g: el scroll alterado molesta).
- Cargar librerías con `defer`/import dinámico y solo en las páginas que las usan.

```js
// GSAP: respetar reduced-motion con matchMedia
gsap.registerPlugin(ScrollTrigger);
gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
  gsap.from('.servicio', { y: 24, opacity: 0, stagger: 0.05, duration: 0.4, ease: 'power2.out',
    scrollTrigger: { trigger: '.servicios', start: 'top 80%', once: true } });
});
```

## 10. Rendimiento de animaciones

- **Pipeline**: estilo → layout → paint → composite. `transform`/`opacity` saltan a composite (hilo del compositor, no bloquea el principal). Propiedades `translate`, `scale`, `rotate` individuales también.
- `will-change: transform` solo justo antes de animar y en pocos elementos; abusar consume memoria de GPU.
- Animar `box-shadow`, `filter: blur()` grande o `backdrop-filter` en áreas grandes es caro en móvil gama baja: animar la `opacity` de un pseudo-elemento con la sombra final.
- Leer/escribir layout en JS: agrupar lecturas (`getBoundingClientRect`) antes de escrituras; usar `requestAnimationFrame`; nunca animar con `setInterval`.
- `IntersectionObserver` (no `scroll` listeners) para disparar animaciones si no usas scroll-driven CSS.
- **INP**: responder primero (cambiar clase/estado visual), trabajo pesado después (`await scheduler.yield()` o `setTimeout`); animaciones de clic de 100-150 ms; no bloquear el botón hasta que termine una animación.
- **CLS**: animaciones con `transform` no generan CLS; insertar contenido que empuja (banners, avisos) sí. Reservar espacio.
- `content-visibility: auto` en secciones largas fuera de pantalla (Baseline 2025-09, verificar) reduce trabajo de render.
- Medir: DevTools > Performance (frames, "Animations" panel), Rendering > "Paint flashing" y "Layer borders"; probar con CPU 4x throttling.

## 11. Microinteracciones: convierten vs. molestan

**Suman (aportan feedback o confianza):**
- Botón de reserva: estado pulsado (scale 0.97, 100 ms) + estado "Enviando…" + check de éxito.
- Validación inline amable tras salir del campo (`:user-invalid`), con icono y texto, no solo color.
- Selector de fecha/hora: el hueco elegido se marca con transición breve; disponibilidad que aparece sin salto.
- Añadir a favoritos / reservar: confirmación visible cerca del clic (toast 3-5 s, no modal).
- Hover en tarjetas de servicio: ligera elevación (translate -2/-4 px + sombra) que indica clicable.
- Teléfono/WhatsApp flotante en móvil que aparece tras el primer scroll (no tapando contenido).

**Restan:**
- Preloaders y animaciones de intro antes de ver contenido (penalizan LCP y paciencia).
- Texto que se escribe letra a letra en el hero; contadores que suben cuando el dato es lo que importa.
- Cursores personalizados, botones "magnéticos" que se escapan, efectos de tilt 3D en formularios.
- Pop-ups de salida o de descuento animados al segundo 2.
- Revelado por scroll en cada bloque (ver 01 §8) y elementos que "bailan" en bucle llamando la atención.
- Hover como única vía para mostrar información (no existe en táctil).

## 12. Baseline: cómo decidir

- **Widely available** (≈30 meses en todos los motores): úsalo sin más.
- **Newly available** (ya en Chrome, Edge, Firefox, Safari): úsalo con fallback o como mejora.
- **Limited**: solo como mejora progresiva que no rompa nada.
- Consultar: web.dev/baseline, MDN (banner Baseline en cada página), caniuse, web-features explorer. Interop 2026 incluye scroll-driven animations, view transitions (incl. cross-document) y container style queries: esperar mejoras en 2026-27.

```css
@supports (animation-timeline: view()) { /* scroll-driven */ }
@supports (anchor-name: --a) { /* anchor positioning */ }
@supports selector(:has(*)) { /* :has */ }
```
```js
if ('startViewTransition' in document) { /* view transitions */ }
if (HTMLElement.prototype.hasOwnProperty('popover')) { /* popover */ }
```

## Checklist final

- [ ] Cada animación tiene propósito (feedback, continuidad, orientación o marca) y está en tokens `--dur-*`/`--ease-*`.
- [ ] Solo se animan `transform`/`opacity`/`filter`; sin `width/height/top/left` animados.
- [ ] Entradas `ease-out`, salidas `ease-in` y más cortas; escalonado ≤ 60 ms y ≤ 6 elementos.
- [ ] `prefers-reduced-motion` aplicado (CSS y JS, incluido GSAP/Lenis); feedback esencial se mantiene.
- [ ] El contenido es visible sin animación ni JS (estado inicial en keyframes/`@starting-style`, no en el estado base).
- [ ] Novedades (scroll-driven, view transitions MPA, anchor) dentro de `@supports`/detección.
- [ ] Menús/tooltips con `popover`; modales con `<dialog>`; FAQs con `<details>`.
- [ ] Tarjetas con container queries y subgrid; titulares `text-wrap: balance`.
- [ ] Colores derivados en OKLCH/`color-mix()` y contraste AA comprobado.
- [ ] Sin scrolljacking, preloader, intro forzada ni autoplay sin pausa.
- [ ] Librería JS solo si CSS no llega; cargada con `defer`/import dinámico y solo donde se usa.
- [ ] INP < 200 ms y CLS < 0,1 medidos con throttling de CPU en móvil.

## Fuentes

- web.dev – Baseline: https://web.dev/baseline
- web.dev – New to the web platform (oct-2026, Firefox 159 scroll-driven): https://web.dev/blog/web-platform-10-2026
- InfoQ – Firefox 159 scroll animations (dic-2026): https://infoq.com/news/2026/12/firefox-159-scroll-animations
- Mozilla dev-platform – Intent to Ship: Scroll-driven Animations: https://groups.google.com/a/mozilla.org/g/dev-platform/c/uLZPrpA5Ic0
- caniuse – Scroll-driven animations: https://caniuse.com/wf-scroll-driven-animations
- web.dev – New to the web platform in January 2026 (anchor positioning Firefox 147): https://web.dev/blog/web-platform-01-2026
- web.dev – Same-document view transitions Baseline (oct-2025): https://web.dev/blog/same-document-view-transitions-are-now-baseline-newly-available
- web-features explorer – Cross-document view transitions: https://web-platform-dx.github.io/web-features-explorer/features/cross-document-view-transitions
- Chrome for Developers – What's new in view transitions (2025): https://developer.chrome.com/blog/view-transitions-in-2025
- web.dev – Interop 2026: https://web.dev/blog/interop-2026
- Mozilla Hacks – Launching Interop 2026: https://hacks.mozilla.org/2026/02/launching-interop-2026/
- Webflow – GSAP becomes 100 % free: https://webflow.com/blog/gsap-becomes-free
- GSAP – Standard license: https://gsap.com/community/standard-license/
- GSAP 3.13 release: https://gsap.com/blog/3-13/
- Motion – Reduce bundle size / feature comparison: https://motion.dev/docs/react-reduce-bundle-size , https://motion.dev/docs/feature-comparison
- MDN – CSS scroll-driven animations: https://developer.mozilla.org/docs/Web/CSS/CSS_scroll-driven_animations
- MDN – @starting-style: https://developer.mozilla.org/docs/Web/CSS/@starting-style
- MDN – Popover API: https://developer.mozilla.org/docs/Web/API/Popover_API
- MDN – CSS anchor positioning: https://developer.mozilla.org/docs/Web/CSS/CSS_anchor_positioning
- MDN – linear() easing: https://developer.mozilla.org/docs/Web/CSS/easing-function/linear
- web.dev – Animations guide / high-performance animations: https://web.dev/articles/animations-guide
- NN/g – Scrolljacking 101: https://www.nngroup.com/articles/scrolljacking-101/
- W3C – Técnica C39 prefers-reduced-motion: https://www.w3.org/WAI/WCAG22/Techniques/css/C39
- Material Design 3 – Motion (easing y duración): https://m3.material.io/styles/motion/easing-and-duration
