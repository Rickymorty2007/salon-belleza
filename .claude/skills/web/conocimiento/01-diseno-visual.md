# 01 · Diseño visual web: principios y tendencias (2025-2026)

> Base de conocimiento para diseñar y mejorar webs de negocios (restaurantes, salones, clínicas, tiendas, servicios).
> Prioridad: datos (NN/g, Google Research, W3C, web.dev) > guías de oficio (Smashing, Utopia) > listas de tendencias (vendedores; usar con cautela).
> Fecha de compilación: 15-12-2026.

## 10 reglas clave

1. **Simple + reconocible gana en 50 ms.** Las webs con baja complejidad visual y alta "prototipicidad" (se parecen a lo que el usuario espera de ese tipo de negocio) se juzgan más atractivas en 17–50 ms (Google/Tuch 2012). Innova en la ejecución (tipo, foto, color), no en la estructura.
2. **Texto legible:** cuerpo ≥16 px (mejor 17–20 px en webs editoriales/premium), interlineado 1,5 (WCAG pide poder llegar a 1,5), 45–75 caracteres por línea (ideal ~66).
3. **Contraste mínimo WCAG 2.2 AA:** 4,5:1 texto normal, 3:1 texto grande (≥24 px, o ≥18,66 px negrita) y componentes/iconos/bordes de inputs. Apunta a 7:1 en cuerpo de texto. Verifica también en modo oscuro.
4. **Una escala tipográfica modular** (ratio 1,2–1,25 en móvil, 1,25–1,333 en escritorio; fluida con `clamp()` y límites en `rem`) y **máx. 2 familias** (3 si una es mono/acento).
5. **Fotos reales > fotos de stock.** NN/g: los usuarios ignoran el stock genérico de personas y escrutan fotos reales de producto, local y personal. Para un negocio local, la foto propia es el mayor diferenciador.
6. **Animación corta y con propósito:** 100–500 ms (feedback ~100 ms, transiciones de panel/modal 200–300 ms, >500 ms "se arrastra"). Respeta `prefers-reduced-motion`.
7. **No secuestres el scroll** (scrolljacking): NN/g lo asocia a pérdida de control, descubribilidad y éxito en tareas, sobre todo si hay que leer texto mientras se anima.
8. **Iconos siempre con etiqueta de texto visible.** Muy pocos iconos son universales; ocultar la navegación principal (hamburguesa en escritorio) reduce casi a la mitad su descubribilidad.
9. **Jerarquía por contraste de tamaño/peso/espacio, no por decoración:** un único foco por pantalla, un CTA primario por sección, espacio en blanco generoso y consistente (sistema de 4/8 px).
10. **Huye del "look IA/plantilla":** degradado morado-azul, hero centrado con pastilla "✨ New", Inter en todo, 3 tarjetas con iconos-emoji, glassmorphism gratuito. Decide antes marca, tipo, color e imagen; elige **un gesto distintivo**.

---

## 1. Primera impresión y prototipicidad (con datos)

- Tuch et al. / Google Research (2012): complejidad visual (VC) y prototipicidad (PT) afectan al juicio estético ya a **17–50 ms**; VC pesa más al principio, PT iguala con más tiempo. Mejor combinación: **baja complejidad + alta prototipicidad**.
- Implicación: un restaurante debe "parecer restaurante" (carta, fotos de platos, reservar, horario, ubicación) en el primer pantallazo; un salón, "salón" (servicios, precios, reservar, galería de trabajos).
- Ley de Jakob (Nielsen): los usuarios pasan la mayor parte del tiempo en *otras* webs; esperan que la tuya funcione igual. Logo arriba-izquierda, nav arriba, CTA arriba-derecha, contacto/pie abajo.
- Complejidad baja = pocos elementos compitiendo, pocos colores, alineaciones limpias, no muros de texto en el hero.

## 2. Tipografía

**Tamaños y medidas (reglas medibles)**
- Cuerpo: 16 px mínimo; 17–20 px en escritorio para webs con lectura; nunca <14 px salvo metadatos/legales (y ≥12 px).
- Interlineado: cuerpo 1,4–1,6; titulares 1,0–1,2 (más grande = más apretado). Líneas más largas necesitan más interlineado.
- Longitud de línea: 45–75 caracteres (ideal 60–70); en móvil 35–50. Usa `max-width: 65ch` en bloques de texto.
- Espaciado de párrafo ≥ 1× tamaño de fuente; WCAG 1.4.12 exige que el layout aguante: interlineado 1,5, párrafo 2×, letra 0,12 em, palabra 0,16 em.
- Tracking: titulares grandes −1 % a −3 % (`letter-spacing: -0.02em`); MAYÚSCULAS pequeñas +5 % a +10 %. No uses mayúsculas en textos largos.
- Alineación: izquierda (en LTR). Evita justificado en web (ríos) y centrado en >3 líneas.
- Peso del cuerpo 400–450; titulares 500–800. Contraste de peso entre niveles ≥ 200 unidades o de tamaño ≥ 1,25×.

**Escala**
- Escala modular: ratio 1,2 (menor tercera) en móvil, 1,25 (tercera mayor) o 1,333 (cuarta) en escritorio; 1,5–1,618 solo para webs editoriales con titulares "display".
- Tipografía fluida con `clamp()` (calculadora Utopia: p. ej. 18→20 px base, 1,2→1,333 de ratio entre 320 y 1240 px).
- Accesibilidad: usa `rem` en mínimo y máximo de `clamp()`; nunca solo `vw` (rompe el zoom, WCAG 1.4.4 ampliar al 200 %).
- 5–6 pasos bastan: small, body, h4, h3, h2, h1/display.

**Pares de fuentes**
- Máx. 2 familias. Fórmulas seguras: serif display + sans de texto (elegancia: salones, restaurantes, clínicas estéticas); grotesca con carácter + misma familia en varios pesos (moderno/tech); sans humanista + serif de texto (editorial).
- Contraste claro entre ambas (clasificación distinta) pero proporciones similares (altura de x parecida).
- Señal de calidad: fuente display con personalidad en titulares + fuente de texto muy legible. Evitar Inter/Roboto/Poppins/Montserrat como *única* tipografía en todo: hoy delatan plantilla/IA.
- Alternativas con carácter (Google Fonts/libres): Fraunces, Instrument Serif, Playfair Display, DM Serif Display, Cormorant (solo display) / Manrope, DM Sans, Figtree, Onest, Geist, Satoshi, General Sans, Space Grotesk, Bricolage Grotesque. De pago para premium (Söhne, GT, Neue Haas…).
- Por sector: lujo/belleza → serif de alto contraste o didona en display + sans limpia; restaurante casual → grotesca expresiva o serif "cálida"; clínica → sans humanista sobria (confianza), serif suave para calidez; tienda → sans neutra para producto, display para campaña.

**Fuentes variables y rendimiento (web.dev)**
- Variable font = un archivo con todos los pesos/ejes (`wght`, `opsz`, `wdth`); conviene si usas ≥3 pesos. Usa el eje `opsz` (tamaño óptico) si existe.
- Solo WOFF2 (≈30 % mejor compresión que WOFF); subconjunto latino (`unicode-range`); autoalojar.
- `font-display: swap` + `<link rel="preload" as="font" type="font/woff2" crossorigin>` solo para la fuente del LCP (1–2 archivos).
- Evitar CLS al cambiar de fuente: ajusta fallback con `size-adjust`, `ascent-override`, `descent-override`.
- Presupuesto orientativo: ≤ 2 familias, ≤ 4 archivos, ≤ ~100 KB de fuentes en total.

## 3. Color

**Paleta**
- Estructura: 1 color de marca/acento + neutros (8–10 tonos) + semánticos (éxito, error, aviso, info). Regla 60-30-10 como punto de partida (60 % neutro de fondo, 30 % secundario, 10 % acento).
- El acento se reserva para acciones (CTA, enlaces, estados). Si todo es acento, nada lo es.
- Neutros "tintados" (con un toque del matiz de marca, croma muy bajo) en vez de gris puro #808080; negro de texto ≈ #111–#1a1a1a en vez de #000 sobre blanco puro (menos vibración).
- Genera rampas en **OKLCH** (luminosidad perceptualmente uniforme; Tailwind v4 ya usa OKLCH): `oklch(from var(--marca) calc(l * 1.15) c h)`, tintes con `color-mix(in oklch, …)`. OKLCH no garantiza contraste: verifícalo.
- Fotografía y paleta deben dialogar: extrae acento/neutros de las propias fotos del negocio.
- Sector (orientativo, no dogma): belleza → nude, terracota, verde salvia, borgoña, negro + crema; restaurante → cálidos, tierra, alto contraste; clínica → azules/verdes calmos pero evitar "azul hospital" genérico; añadir un cálido humaniza.

**Contraste (WCAG 2.2 AA, sigue siendo la norma vigente)**
- Texto normal 4,5:1; texto grande 3:1; componentes UI, iconos informativos, bordes de campos y foco 3:1. AAA: 7:1.
- Texto sobre foto: capa/degradado oscuro (p. ej. 40–60 % negro) o caja sólida; mide el contraste sobre la zona más clara de la imagen.
- No transmitir información solo por color (WCAG 1.4.1): añade icono, texto o subrayado (enlaces subrayados en cuerpo de texto).
- APCA (candidato para WCAG 3) es útil como complemento, sobre todo en modo oscuro, pero no sustituye a 2.2.
- Indicador de foco visible, ≥2 px, contraste ≥3:1 (WCAG 2.4.11/2.4.13).

**Modo oscuro**
- Evidencia (NN/g): para visión normal, el modo claro rinde mejor en legibilidad (sobre todo texto pequeño); preferencias divididas. Recomendación: claro por defecto en webs de negocio; ofrecer oscuro si el público lo pide o si la marca es nocturna (bar, coctelería, estudio de tatuaje).
- Si se ofrece: respeta `prefers-color-scheme`, usa `color-scheme: light dark` y `light-dark()`.
- Fondo gris muy oscuro (#121212–#1a1a1a), no negro puro; texto ≈ 87 % blanco, secundario ≈ 60 %; reduce saturación de acentos ~10–20 %; elevación con superficies más claras, no con sombras.
- El contraste debe cumplir en ambos modos; ofrecer modo oscuro no arregla un mal contraste.

## 4. Composición, retícula y espacio en blanco

- Retícula: 12 columnas escritorio, 8 tablet, 4 móvil; medianil 16–32 px; márgenes laterales móvil 16–24 px, escritorio ≥ 5 % del ancho. Contenedor máx. 1200–1440 px; texto máx. ~65ch.
- Sistema de espaciado en múltiplos de 4/8 px (4, 8, 12, 16, 24, 32, 48, 64, 96, 128). Espaciado vertical entre secciones: 64–96 px móvil, 96–160 px escritorio.
- Proximidad: espacio dentro de un grupo < espacio entre grupos (aprox. 1:2). Es la herramienta de jerarquía más barata.
- El espacio en blanco comunica "premium" y mejora comprensión; el error típico de pymes es el amontonamiento, no el vacío.
- Rompe la retícula de forma deliberada y escasa (una imagen a sangre, un titular que desborda columna), no por todas partes.
- Asimetría controlada (texto 5 col / imagen 7 col) se siente más editorial y menos plantilla que todo centrado.
- Lectura: patrones F (texto) y Z (páginas visuales); la información clave al inicio de bloques y líneas (los usuarios escanean).
- Bento grids: útiles para mostrar varios servicios/productos de un vistazo; costosos en móvil (se apilan) y ya muy vistos en SaaS; para pymes, solo si el contenido es realmente modular.
- Objetivos táctiles: mínimo WCAG 2.5.8 = 24×24 px; recomendado 44×44 (Apple) / 48×48 dp (Material) con ≥8 px de separación.

## 5. Jerarquía visual

- Un punto focal por pantalla; prueba del entrecerrar ojos (o desenfoque 5–10 px): ¿se ve primero lo más importante?
- Herramientas por orden de eficacia: tamaño > peso/contraste > color > posición > espacio > decoración.
- Máx. 3 niveles de énfasis visibles a la vez (primario, secundario, terciario).
- Botones: 1 primario (relleno, acento) por vista; secundario (contorno o texto); altura 44–56 px; texto con verbo concreto ("Reservar cita", "Ver carta"), no "Enviar"/"Más info".
- Titulares que digan algo (beneficio, propuesta), no "Bienvenidos a nuestra web".
- Desescala lo secundario (gris, más pequeño) en lugar de escalar todo lo importante.

## 6. Fotografía e imagen (dirección de arte)

- NN/g: las imágenes que *aportan información* (producto, personas reales del equipo, el local) se miran; el stock genérico y lo que parece anuncio se ignora. En retratos de equipo, los usuarios pasan incluso más tiempo en la foto que en la bio.
- Dirección de arte: define antes de disparar → luz (natural/cálida vs flash editorial), paleta, encuadre (planos detalle, manos, texturas, ambiente), personas reales, coherencia de serie. Una dirección coherente vale más que fotos sueltas "bonitas".
- Tratamiento uniforme: mismo grading/preset, mismo ratio por tipo de bloque (p. ej. 4:5 retrato para servicios, 3:2 o 16:9 para ambiente, 1:1 para producto).
- Restaurante: platos en luz natural lateral, cenital para composición, el local lleno; salón: antes/después reales, detalle de manos/cabello, equipo trabajando; clínica: instalaciones reales y personal (confianza), evitar bata+sonrisa de stock.
- Imágenes generadas por IA: evitarlas para representar el negocio real (producto, local, resultados); el público las detecta y erosionan confianza. Aceptables como texturas/fondos abstractos.
- Rendimiento: AVIF/WebP, `srcset`+`sizes`, `width`/`height` o `aspect-ratio` (evita CLS), `loading="lazy"` excepto la imagen LCP (que lleva `fetchpriority="high"`). Hero ≤ ~200 KB.
- Texto sobre imagen solo con contraste garantizado (ver §3).
- Granulado/textura sutil (noise 2–5 % de opacidad) da calidez "analógica" y aleja del pulido IA; no más.

## 7. Iconografía

- Un solo set coherente (mismo grosor de trazo 1,5–2 px a 24 px, mismas terminaciones, mismo estilo línea o relleno). Ej.: Lucide, Phosphor, Tabler, Material Symbols.
- Etiqueta de texto visible siempre (NN/g), sobre todo en navegación. Icono solo sin texto únicamente para universales: buscar, cerrar, carrito, inicio, teléfono — y aun así con `aria-label`.
- Tamaños: 16/20/24 px alineados a la altura de la tipografía adyacente; área táctil ≥44 px aunque el icono mida 20.
- Contraste ≥3:1 si transmite información.
- Nada de emojis como iconos de sección ni de "iconos decorativos por cada tarjeta": es la firma más clara de web hecha con IA.
- Hamburguesa: aceptable en móvil; en escritorio, navegación visible (≤ 5–7 ítems).

## 8. Microinteracciones y animación

**Duraciones (NN/g, Material)**
- Feedback (hover, toggle, checkbox, pulsar botón): 100–150 ms.
- Elementos pequeños entrando/saliendo, desplegables, tooltips: 150–250 ms.
- Modales, paneles, cambios de vista: 200–300 ms (escritorio) / hasta 300–400 ms en móvil para recorridos grandes.
- >500 ms se percibe lenta; reservada para momentos únicos (intro de marca, una sola vez).
- Salidas ~20–30 % más rápidas que entradas. Escalonado (stagger) 30–60 ms por elemento, máx. ~6 elementos.
- Easing: `ease-out` / `cubic-bezier(0.2, 0, 0, 1)` para entradas; `ease-in` para salidas; nunca `linear` salvo progreso/rotación continua.

**Cuándo ayudan**
- Confirmar una acción (botón, añadido al carrito, formulario enviado).
- Explicar un cambio de estado o de dónde viene algo (continuidad espacial).
- Dirigir la atención a un único elemento.
- Reducir la espera percibida (skeletons en vez de spinners para >1 s).

**Cuándo estorban**
- Scrolljacking (velocidad/dirección del scroll alterada): NN/g lo documenta como dañino, especialmente con texto.
- Revelado al hacer scroll de *todo* el contenido (fade-up en cada bloque): retrasa la lectura y es cliché de plantilla. Úsalo en ≤ 1–2 momentos.
- Parallax intenso, carruseles automáticos (rotan antes de leer; si se usan, pausables y ≥5 s/diapositiva), cursores personalizados que ocultan el puntero, preloaders artificiales.
- Animar propiedades que causan layout: anima solo `transform` y `opacity` (60 fps); usar `view-transition` y animaciones ligadas a scroll en CSS antes que librerías pesadas.

**Accesibilidad**
- `@media (prefers-reduced-motion: reduce)`: desactivar parallax, transiciones de página, zooms y revelados por scroll (técnica W3C C39). Mantener fundidos breves.
- Nada que parpadee >3 veces/segundo (WCAG 2.3.1). Contenido en movimiento >5 s debe poder pausarse (WCAG 2.2.2).

## 9. Tendencias 2025-2026

**Vigentes y aprovechables (con criterio)**
- Tipografía expresiva y grande en titulares (display serif o grotescas con carácter), a veces como elemento gráfico principal.
- Calidez "hecha por humanos": grano, texturas de papel, ilustración o trazos a mano, fotografía con imperfección real, collage. Respuesta directa a la homogeneidad IA.
- Paletas más saturadas o inesperadas frente al "gris SaaS"; tonos tierra y cálidos en hostelería/belleza.
- Layouts editoriales (estilo revista): asimetría, columnas, pies de foto, numeración.
- Neobrutalismo/anti-diseño: bordes gruesos, contraste duro, tipografía enorme. Funciona en marcas jóvenes/creativas; arriesgado en clínicas o lujo.
- Bento grids para resumir servicios/beneficios.
- Brevedad: menos secciones, mejor editadas (Webflow: la brevedad indica que alguien se tomó el trabajo de editar).
- CSS moderno sustituye a JS: `clamp()`, `container queries`, `:has()`, `view transitions`, `scroll-driven animations`, OKLCH, `light-dark()`.

**En retirada / evitar**
- Imaginería genérica generada por IA, scrolljacking, glassmorphism por defecto, degradados de malla morado-azul, ilustraciones corporativas tipo "Corporate Memphis", mockups 3D flotantes sin propósito.

**Señales de "plantilla" o "hecho con IA" (auditar y eliminar)**
- Degradado índigo→morado o azul→cian en hero/botones (origen: valores por defecto de Tailwind/UI kits).
- Hero centrado: pastilla/badge "✨ Nuevo" + titular de 2 líneas con palabra en degradado + 2 botones + captura flotante.
- Inter (o Roboto/Poppins) para todo, mismo peso, sin contraste tipográfico.
- Fila de 3 tarjetas idénticas redondeadas (radius 12–16 px) con icono/emoji arriba, título y 2 líneas de texto.
- Sombras suaves difusas en todo, bordes 1 px gris claro, fondos con "blobs" desenfocados.
- Fade-up en cada sección, contadores animados ("+500 clientes felices") sin fuente.
- Copys vacíos: "Eleva tu experiencia", "Descubre la diferencia", "Soluciones innovadoras", testimonios sin nombre ni foto real.
- Fotos de stock/IA de personas sonrientes en vez del negocio real.
- Footer de 4 columnas idénticas y secciones en orden canónico de landing SaaS para un negocio que no es SaaS.
- **Antídoto:** decisiones explícitas previas (tipo display + texto, paleta derivada de las fotos, radio de esquina propio —0, 2–4 px o muy grande—, un gesto firma: p. ej. titulares enormes en serif, un color de acento inesperado, fotos a sangre con pies de foto, un detalle hecho a mano).

## 10. Referentes y qué tienen en común las webs premiadas

- **Galerías:** Awwwards (puntuación de jurado: Diseño 40 %, Usabilidad 30 %, Creatividad 20 %, Contenido 10 %; distinciones SOTD/Developer/Mobile), Siteinspire (curaduría sobria, filtrable por tipo/sector: mejor referente para pymes), Godly (lo más vanguardista/animado), Lapa Ninja, One Page Love, Land-book, Httpster, Minimal Gallery, CSS Design Awards, FWA, Webby Awards.
- **Uso correcto:** buscar referentes por *sector* y por *problema* (carta de restaurante, galería de trabajos, reserva), no copiar la home premiada de una agencia: muchas SOTD sacrifican rendimiento y usabilidad (WebGL, preloaders) que un negocio local no se puede permitir.
- **Rasgos comunes de lo premiado (observación recurrente):**
  - Tipografía como protagonista: 1 display con mucha personalidad, tamaños muy contrastados (titular 5–10× el cuerpo).
  - Paleta restringida (2–3 colores + neutros) aplicada con disciplina.
  - Fotografía o ilustración propia, con dirección de arte coherente; nunca stock genérico.
  - Retícula rigurosa con roturas deliberadas; mucho espacio en blanco.
  - Un concepto o idea central (metáfora de marca) que se repite en todos los detalles.
  - Microinteracciones cuidadas en estados (hover, cursor, transiciones) más que efectos espectaculares por doquier.
  - Detalle tipográfico fino: kerning, comillas tipográficas, números alineados, sin viudas (`text-wrap: balance` en titulares, `pretty` en párrafos).
  - Copy breve y con voz propia.
- **Para un negocio:** toma de lo premiado la disciplina (tipo, paleta, foto, espacio); de lo prototípico, la estructura y la usabilidad.

---

## Checklist aplicable (auditoría rápida)

**Primera impresión**
- [ ] En 5 s se entiende qué es, para quién, dónde y cómo actuar (reservar/llamar/comprar).
- [ ] Estructura reconocible para el sector; ≤ 1 punto focal y 1 CTA primario en el hero.
- [ ] Sin señales de plantilla/IA de §9 (degradado morado, badge ✨, 3 tarjetas con emoji, Inter en todo, stock genérico).

**Tipografía**
- [ ] ≤ 2 familias; display con carácter + texto legible.
- [ ] Cuerpo ≥16 px, interlineado 1,4–1,6, líneas ≤ 75 caracteres (`max-width: 65ch`).
- [ ] Escala modular con `clamp()` y límites en `rem`; zoom al 200 % sin romperse.
- [ ] WOFF2, subconjunto, `font-display: swap`, preload solo de la fuente crítica; sin CLS por fuentes.
- [ ] `text-wrap: balance` en titulares; sin viudas en titulares clave.

**Color**
- [ ] Contraste ≥4,5:1 texto, ≥3:1 texto grande/UI/iconos/foco (medido, también sobre fotos y en modo oscuro).
- [ ] Acento reservado a acciones; neutros tintados; paleta derivada de la identidad/fotos.
- [ ] Información no transmitida solo por color; enlaces distinguibles.

**Composición**
- [ ] Espaciado en múltiplos de 4/8; secciones con 64–160 px de aire; proximidad coherente.
- [ ] Retícula consistente; roturas deliberadas y escasas.
- [ ] Objetivos táctiles ≥44 px (mínimo 24 px) y separados ≥8 px.

**Imagen e iconos**
- [ ] Fotos reales del negocio con tratamiento uniforme y ratios consistentes.
- [ ] AVIF/WebP, `srcset`, dimensiones declaradas, LCP sin lazy y con `fetchpriority="high"`.
- [ ] Un solo set de iconos, mismo trazo, siempre con etiqueta; sin emojis como iconos.

**Movimiento**
- [ ] Duraciones 100–300 ms (≤500 ms); easing `ease-out`; solo `transform`/`opacity`.
- [ ] Sin scrolljacking, sin carrusel automático sin pausa, revelados por scroll ≤ 1–2.
- [ ] `prefers-reduced-motion` respetado; nada parpadea >3 Hz.

**Distinción**
- [ ] Hay un gesto firma reconocible (tipo, color, foto, detalle a mano) y una idea central de marca.
- [ ] Copy concreto y con voz propia; testimonios con nombre y foto reales.

---

## Fuentes

- Tuch, Presslaber, Stöcklin, Opwis, Bargas-Avila – *The role of visual complexity and prototypicality regarding first impression of websites* (Google Research, 2012): https://research.google/pubs/pub38315/ · blog: https://research.google/blog/users-love-simple-and-familiar-designs-why-websites-need-to-make-a-great-first-impression/ (2012)
- NN/g – Executing UX Animations: Duration and Motion Characteristics: https://www.nngroup.com/articles/animation-duration/ (2020, vigente)
- NN/g – Scrolljacking 101: https://www.nngroup.com/articles/scrolljacking-101/ (2022)
- NN/g – Photos as Web Content / Not All Images Are the Same: https://www.nngroup.com/articles/photos-as-web-content/ (2010, actualizado)
- NN/g – Icon Usability: https://www.nngroup.com/articles/icon-usability/ (2014, actualizado) · Hamburger menus: https://www.nngroup.com/articles/hamburger-menus/ (2016/2023)
- NN/g – Dark Mode vs. Light Mode: https://www.nngroup.com/articles/dark-mode/ (2020)
- Jakob Nielsen – Jakob's Law: https://jakobnielsenphd.substack.com/p/jakobs-law (2024)
- W3C – WCAG 2.2 (contraste 1.4.3/1.4.11, espaciado 1.4.12, foco 2.4.11, objetivo 2.5.8): https://www.w3.org/TR/WCAG22/ (2023)
- W3C – Understanding 2.3.3 Animation from Interactions + técnica C39 prefers-reduced-motion: https://www.w3.org/WAI/WCAG22/Techniques/css/C39 (2023-2024)
- WebAIM – Contrast and Color Accessibility: https://webaim.org/articles/contrast/ (2024)
- web.dev – Color and contrast accessibility: https://web.dev/articles/color-and-contrast-accessibility (2023)
- web.dev – Color themes with Baseline CSS features (OKLCH, color-mix, light-dark): https://web.dev/articles/baseline-in-action-color-theme (2025)
- web.dev – Responsive and fluid typography with Baseline CSS features: https://web.dev/articles/baseline-in-action-fluid-type (2025)
- web.dev – Best practices for fonts: https://web.dev/articles/font-best-practices (2022) · Optimize web fonts: https://web.dev/learn/performance/optimize-web-fonts (2023)
- Utopia – fluid type scale calculator / clamp: https://utopia.fyi/type/ · https://utopia.fyi/blog/clamp/ (2021-2024)
- Smashing Magazine – Modern Fluid Typography Using CSS Clamp: https://www.smashingmagazine.com/2022/01/modern-fluid-typography-css-clamp (2022) · Balancing Line Length and Font Size: https://www.smashingmagazine.com/2014/09/balancing-line-length-font-size-responsive-web-design (2014)
- Evil Martians – OKLCH in CSS: https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl (2023)
- Flavio Copes – Modern CSS colors: oklch() and color-mix(): https://flaviocopes.com/css-oklch-color-mix/ (2026)
- Awwwards – Evaluation system: https://www.awwwards.com/about-evaluation (consultado 2026)
- Webflow – 8 web design trends to watch in 2026: https://webflow.com/blog/web-design-trends-2026 (2025)
- DesignRush – 17 Web Design Trends for 2026: https://www.designrush.com/trends/web-design-trends (2025-2026)
- Bubble – Web Design Trends 2026: What's In, What's Out: https://bubble.io/blog/web-design-trends/ (2025-2026; vendedor, cautela)
- Figma – Web design trends: https://www.figma.com/resource-library/web-design-trends/ (2025)
- CodeMySpec – Why vibe-coded websites look the same: https://codemyspec.com/blog/vibe-coded-websites-look-the-same (2025)
- Nota: las listas de tendencias proceden en parte de vendedores de constructores web; se han usado solo donde coinciden entre sí y con principios respaldados por datos.
