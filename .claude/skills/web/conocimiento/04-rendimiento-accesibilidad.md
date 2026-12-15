# 04 · Rendimiento, accesibilidad y calidad técnica (actualizado 12-2026)

> Base de conocimiento para construir webs de pequeños negocios (HTML/CSS/JS sin framework o ligeros).
> Objetivo por defecto: **CWV "buenos" en móvil (p75)**, **WCAG 2.2 AA**, **Lighthouse ≥ 90 en las 4 categorías**.

## 10 reglas clave

1. **La imagen del hero es el LCP**: nunca `loading="lazy"` en ella; ponle `fetchpriority="high"`, `width/height` y sírvela en AVIF/WebP con `srcset`.
2. **Todo lo que ocupe espacio lleva dimensiones** (`width`/`height` o `aspect-ratio`) → CLS ≈ 0.
3. **JS mínimo y con `defer`**; nada de librerías para lo que hace CSS/HTML nativo (`<details>`, `<dialog>`, `scroll-snap`, `:has()`).
4. **Máx. 2 familias tipográficas, WOFF2, subset latino, `font-display: swap`**, precarga solo la del titular.
5. **Contraste 4,5:1 texto normal / 3:1 texto grande y componentes UI**; comprobar siempre, también en hover/foco.
6. **Todo usable con teclado y foco visible** (`:focus-visible`, nunca `outline: none` sin sustituto).
7. **HTML semántico antes que ARIA**: `<button>`, `<a href>`, `<nav>`, `<main>`, `<label>`. La primera regla de ARIA es no usar ARIA.
8. **Respeta `prefers-reduced-motion`**: animaciones decorativas desactivables; nada parpadea > 3 veces/s.
9. **HTTPS + cabeceras de seguridad + caché larga en assets con hash**; HTML con caché corta.
10. **Mide con datos de campo (CrUX/PageSpeed)**, no solo Lighthouse: Lighthouse es laboratorio y no mide INP.

---

## 1. Core Web Vitals (vigentes desde 03-2024, INP sustituyó a FID)

| Métrica | Bueno | Mejorable | Malo | Mide |
|---|---|---|---|---|
| **LCP** | ≤ 2,5 s | 2,5–4 s | > 4 s | carga del elemento principal |
| **INP** | ≤ 200 ms | 200–500 ms | > 500 ms | respuesta a interacciones |
| **CLS** | ≤ 0,1 | 0,1–0,25 | > 0,25 | estabilidad visual |

- Se evalúan en el **percentil 75** de visitas reales, separando móvil y escritorio. Pasar = las 3 en "bueno".
- Contexto (Web Almanac 2025, CrUX jul-2025): solo **48 % de webs móviles** pasan las 3 CWV (56 % escritorio); las home pages peor (45 %). Pasar ya es diferenciarse.
- Métricas de diagnóstico: **TTFB ≤ 0,8 s**, **FCP ≤ 1,8 s**, TBT (laboratorio, proxy de INP) < 200 ms.

### LCP: técnicas concretas
- Desglose de LCP: TTFB → retraso de carga del recurso → tiempo de descarga → retraso de render. Ataca el mayor.
- El recurso LCP debe ser **descubrible en el HTML** (no como `background-image` en CSS ni inyectado por JS). Si es imprescindible en CSS: `<link rel="preload" as="image" fetchpriority="high">`.
- `fetchpriority="high"` en la imagen LCP; `loading="lazy"` solo bajo el pliegue.
- Sin sliders/carruseles en el hero (retrasan LCP y dañan accesibilidad); si se usan, primera diapositiva estática en HTML.
- Evitar animaciones de entrada (fade-in con JS) sobre el elemento LCP: retrasan el render.
- TTFB bajo: HTML estático en CDN; nada de redirecciones encadenadas (`http→https→www`: hazlo en un salto).
- `preconnect` solo a 1–2 orígenes críticos de terceros (p. ej., CDN de imágenes).

### INP: técnicas concretas
- Causa típica: tareas largas (> 50 ms) en el hilo principal (scripts de terceros, chat widgets, analítica, tag managers).
- Mantén los manejadores de eventos cortos: actualiza la UI primero, el trabajo pesado después.
- Ceder el hilo principal (Chrome 129+, Firefox 142+; Safari no → fallback):
```js
const ceder = () => globalThis.scheduler?.yield ? scheduler.yield() : new Promise(r => setTimeout(r, 0));
boton.addEventListener('click', async () => { mostrarSpinner(); await ceder(); procesarPesado(); });
```
- Evita DOM gigante (> ~1.400 nodos) y "layout thrashing" (leer y escribir geometría en bucle).
- Usa `content-visibility: auto` + `contain-intrinsic-size` en secciones largas bajo el pliegue.
- Carga widgets de terceros (WhatsApp, chat, mapas, reseñas) **bajo interacción** o con fachada (imagen + clic).

### CLS: técnicas concretas
- `width`/`height` en `<img>`, `<video>`, `<iframe>`; o `aspect-ratio` en CSS.
- Reservar espacio a banners de cookies, anuncios y embeds (`min-height`); el banner de cookies mejor como overlay fijo abajo.
- Nunca insertar contenido por encima del existente tras la carga (salvo respuesta a interacción del usuario).
- Fuentes: `size-adjust`/`ascent-override` en el `@font-face` de reserva para que el swap no mueva el texto.
- Animar solo `transform` y `opacity` (no `top`, `height`, `margin`).
- Permitir bfcache (no usar `unload`, evitar `Cache-Control: no-store` en HTML) → navegaciones atrás instantáneas.

## 2. Imágenes

- **Formatos**: AVIF (≈ 50 % menos que JPEG) > WebP (≈ 25–35 % menos) > JPEG. AVIF y WebP son Baseline (todos los navegadores actuales). Logos/iconos: **SVG**.
- Calidad orientativa: AVIF q≈50–60, WebP q≈75–80. Hero ≤ ~150–200 KB; miniaturas ≤ 50 KB.
- Herramientas: Squoosh (manual), `sharp`/`@squoosh/cli`/`avifenc` (lotes), o CDN de imágenes (Cloudflare Images, Bunny Optimizer).
- Patrón recomendado:
```html
<picture>
  <source type="image/avif" srcset="hero-640.avif 640w, hero-1280.avif 1280w, hero-1920.avif 1920w" sizes="100vw">
  <source type="image/webp" srcset="hero-640.webp 640w, hero-1280.webp 1280w, hero-1920.webp 1920w" sizes="100vw">
  <img src="hero-1280.jpg" alt="Estilista peinando a una clienta en el salón" width="1280" height="720"
       fetchpriority="high" decoding="async">
</picture>
<!-- Bajo el pliegue -->
<img src="galeria-1.webp" alt="Mechas balayage en tono miel" width="600" height="800" loading="lazy" decoding="async">
```
- `sizes` debe reflejar el ancho real de layout (p. ej. `(min-width: 768px) 33vw, 100vw`); un `sizes` incorrecto descarga imágenes enormes.
- Generar anchos 400/800/1200/1600/1920; no servir más de 2× el tamaño mostrado.
- `alt`: describe la función/contenido; imágenes decorativas `alt=""`. No empezar por "imagen de".
- Vídeo de fondo: evítalo en móvil; si se usa: `muted playsinline autoplay loop preload="none"` + `poster`, pausa con `prefers-reduced-motion`, y botón de pausa (WCAG 2.2.2).
- Iframes (mapas, YouTube): `loading="lazy"` o fachada (miniatura + clic) — un embed de YouTube pesa ~1 MB de JS.

## 3. Fuentes

- **WOFF2 autoalojado** (mejor que Google Fonts remoto: evita una conexión extra; Google Fonts además plantea dudas RGPD en la UE por enviar la IP).
- Subset `latin` (incluye á é í ó ú ñ ü ¿ ¡ €): `pyftsubset` o `glyphhanger`. Fuente variable si se usan ≥ 3 pesos.
- Precargar **solo** la fuente del titular/LCP (máx. 1–2 ficheros):
```html
<link rel="preload" href="/fonts/marca-var.woff2" as="font" type="font/woff2" crossorigin>
```
```css
@font-face { font-family: "Marca"; src: url(/fonts/marca-var.woff2) format("woff2");
  font-weight: 300 800; font-display: swap; unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+20AC; }
@font-face { font-family: "Marca-fallback"; src: local("Arial"); size-adjust: 104%; ascent-override: 92%; }
body { font-family: "Marca", "Marca-fallback", system-ui, sans-serif; }
```
- `font-display: swap` para texto de cuerpo/titular; `optional` si se prioriza CLS cero absoluto.
- Alternativa de coste cero: pila de sistema (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`).

## 4. CSS y JavaScript

- **CSS crítico** (above the fold, < ~14 KB comprimido) inline en `<head>`; resto en un único fichero cacheable. Para webs pequeñas basta **un CSS < 30 KB** enlazado en `<head>`.
- Diferir CSS no crítico: `<link rel="stylesheet" href="extra.css" media="print" onload="this.media='all'">`.
- JS: `<script src="app.js" defer></script>` (orden garantizado, tras parseo) o `type="module"` (diferido por defecto). `async` solo para scripts independientes (analítica).
- Presupuesto orientativo por página: **HTML+CSS+JS < 150 KB comprimidos**, JS < 100 KB, total < 1 MB, < 50 peticiones.
- Terceros: cada script (pixel, chat, reservas embebidas) cuesta INP. Cárgalos tras `load` o en interacción; analítica ligera (Plausible, Umami, GoatCounter, Cloudflare Web Analytics) en vez de GA4 + GTM cuando sea posible.
- Navegación casi instantánea entre páginas (Chromium): Speculation Rules.
```html
<script type="speculationrules">{"prerender":[{"where":{"href_matches":"/*"},"eagerness":"moderate"}]}</script>
```
- Transiciones entre páginas sin JS: `@view-transition { navigation: auto; }` (envolver en `prefers-reduced-motion: no-preference`).
- Minificar (esbuild, lightningcss) y comprimir con **Brotli** (el CDN suele hacerlo).

## 5. Caché

- Assets con hash en el nombre (`app.3f9a1c.css`): `Cache-Control: public, max-age=31536000, immutable`.
- HTML: `Cache-Control: no-cache` (revalida con ETag) o `max-age=0, must-revalidate`; en CDN, `s-maxage` corto + purga al desplegar.
- Imágenes sin hash: `max-age=2592000` (30 días) mínimo.
- Ejemplo `_headers` (Netlify / Cloudflare Pages-Workers):
```
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; script-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'self'
```

## 6. Hosting y CDN para pequeños negocios (web estática)

| Opción | Coste | Notas |
|---|---|---|
| **Cloudflare Workers Static Assets / Pages** | Gratis (peticiones a estáticos ilimitadas) | CDN global, HTTPS y Brotli automáticos. Cloudflare recomienda Workers Static Assets para proyectos nuevos; Pages sigue soportado (Free: 500 builds/mes, 20.000 ficheros). |
| **Netlify** | Free tier limitado por créditos/ancho de banda | Formularios integrados (útil para contacto), `_headers`, previews. |
| **GitHub Pages** | Gratis | Sin cabeceras personalizadas (limitación para CSP/caché); poner Cloudflare delante. |
| **Vercel (Hobby)** | Gratis solo uso no comercial | Para un negocio, plan Pro de pago. |
| **Bunny.net (CDN + Storage)** | Céntimos/GB, pago por uso | Muy barato en Europa, PoPs en Madrid; optimizador de imágenes de pago. |
| Hosting compartido español (Raiola, Dinahosting, SiteGround…) | 3–10 €/mes | Para WordPress; poner Cloudflare gratis delante. |

- Para un salón/tienda local con web estática: **Cloudflare (gratis) + dominio .es** es la opción con mejor relación rendimiento/coste.
- Formularios sin backend: Netlify Forms, Formspree, Web3Forms, o un Worker que envíe email.
- Datos personales (formularios, reservas): proveedor con servidores/garantías UE para RGPD.

## 7. Impacto medido de la velocidad en negocio

- Deloitte/Google "Milliseconds Make Millions" (2020): **−0,1 s en móvil → +8,4 % conversiones en retail**, +10,1 % en viajes, +9,2 % valor medio de pedido retail (mejorando 0,1 s en todo el recorrido, no solo en la home).
- Casos web.dev: Vodafone (LCP −31 % → +8 % ventas), Renault (−1 s LCP → −14 % rebote), redBus (mejor INP → +7 % ventas), Swappie (−55 % LCP → +42 % ingresos móviles).
- Google: la probabilidad de rebote crece ~32 % cuando la carga pasa de 1 s a 3 s (Think with Google, 2017).
- CWV son señal de ranking de Google (experiencia de página): desempata, no sustituye a contenido relevante.

## 8. Accesibilidad WCAG 2.2 nivel AA

WCAG 2.2 (W3C Rec. 10-2023, ISO/IEC 40500:2025) = 2.1 + 9 criterios nuevos; elimina 4.1.1 Parsing. Principios POUR.

### Contraste y color
- Texto normal **4,5:1**; texto grande (≥ 24 px o ≥ 18,66 px negrita) **3:1**; iconos, bordes de inputs, indicadores de foco **3:1** (1.4.11).
- No transmitir información solo con color (errores en rojo + icono + texto).
- Texto sobre imagen: overlay oscuro (`linear-gradient(rgb(0 0 0/.55), …)`) y comprobar en el punto más claro.
- Reflow a 320 px sin scroll horizontal (1.4.10); zoom 200 % sin pérdida; no bloquear zoom (`user-scalable=no` prohibido).
- Espaciado de texto ajustable sin cortes (1.4.12): no fijar `height` en contenedores de texto.

### Foco y teclado
- Todo operable con Tab/Shift+Tab/Enter/Espacio/Esc; orden lógico = orden del DOM; sin `tabindex` > 0.
- **2.4.11 Foco no oculto (nuevo 2.2)**: el elemento con foco no puede quedar tapado por cabeceras fijas o banners de cookies → `scroll-padding-top: <alto header>`.
- **2.4.7 Foco visible**:
```css
:focus-visible { outline: 3px solid #1a1a1a; outline-offset: 3px; box-shadow: 0 0 0 6px #fff; }
```
- Enlace "Saltar al contenido" como primer elemento: `<a class="skip" href="#main">Saltar al contenido</a>`.
- Menú móvil: `<button aria-expanded="false" aria-controls="menu">`, cerrar con Esc, devolver el foco al botón. Modales: `<dialog>` + `showModal()` (gestiona foco e inert de serie).
- **2.5.8 Tamaño de objetivo (nuevo, AA)**: mínimo **24×24 px** CSS (recomendado 44×44 en móvil) o separación suficiente.
- **2.5.7 Movimientos de arrastre (nuevo)**: todo lo que se arrastra (sliders antes/después, carruseles) debe tener alternativa con clic/botones.

### ARIA correcto
- Preferir nativo: `<button>` (no `div onclick`), `<a href>` para navegar, `<details>/<summary>` para acordeones.
- Landmarks: un `<header>`, `<nav aria-label="Principal">`, un `<main id="main">`, `<footer>`. Jerarquía de encabezados sin saltos, un solo `<h1>`.
- `aria-label` en botones solo-icono (`<button aria-label="Abrir menú">`); iconos decorativos `aria-hidden="true"`.
- `aria-live="polite"` para mensajes dinámicos (confirmación de reserva, errores de envío).
- `<html lang="es">`; `lang="en"` en fragmentos en otro idioma. `<title>` único y descriptivo por página.
- Enlaces con texto comprensible fuera de contexto (no "Haz clic aquí"; sí "Ver precios de coloración").

### Formularios
- Cada campo con `<label for>` visible (el placeholder no es etiqueta). Agrupar radios con `<fieldset><legend>`.
- `autocomplete` correcto (`name`, `email`, `tel`, `postal-code`) → 1.3.5 y menos fricción; `type="email|tel"` e `inputmode`.
- Errores: texto específico junto al campo + `aria-invalid="true"` + `aria-describedby="id-error"`; resumen al enviar con foco en él.
- **3.3.7 Entrada redundante (nuevo, A)**: no pedir dos veces el mismo dato en un proceso.
- **3.3.8 Autenticación accesible (nuevo, AA)**: sin CAPTCHAs cognitivos ni prohibir pegar contraseñas; permitir gestores de contraseñas. Anti-spam: honeypot o Turnstile.
- **3.2.6 Ayuda consistente (nuevo, A)**: el contacto/ayuda (teléfono, WhatsApp) en el mismo sitio en todas las páginas.
```html
<label for="tel">Teléfono <span aria-hidden="true">*</span></label>
<input id="tel" name="tel" type="tel" autocomplete="tel" required aria-describedby="tel-err">
<p id="tel-err" class="error" hidden>Introduce un teléfono de 9 cifras.</p>
```

### Movimiento y medios
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
- Carruseles/autoplay > 5 s: botón de pausa (2.2.2). Parallax y animaciones al scroll: solo con `no-preference`.
- Vídeos con subtítulos; audio no autoreproducido.

## 9. European Accessibility Act (Directiva UE 2019/882) en España

- Transpuesta por la **Ley 11/2023, de 8 de mayo** (BOE-A-2023-11022). Obligaciones aplicables desde el **28-06-2025**.
- **Servicios afectados**: comercio electrónico (venta de productos o servicios online a consumidores: tiendas, **reservas y pagos online**), banca a consumidores, transporte de viajeros (webs, apps, billetes), comunicaciones electrónicas, libros electrónicos, acceso a servicios audiovisuales. Una web puramente informativa (sin contratación) no entra en el ámbito EAA.
- **Excepción microempresas**: las **microempresas que prestan servicios** (< 10 personas empleadas **y** volumen de negocio anual o balance ≤ 2 M €) están **exentas** de los requisitos de accesibilidad de servicios. Las microempresas que fabrican/comercializan **productos** sí deben cumplir (con obligaciones administrativas aligeradas).
- Ejemplo: salón de belleza con 6 empleados y reserva online → **exento legalmente**; aun así se recomienda AA (SEO, clientela mayor, crecimiento futuro, reputación). Con ≥ 10 empleados o > 2 M € → obligado si vende/reserva online.
- **Carga desproporcionada / alteración fundamental**: excepción que debe justificarse por escrito y documentarse; no es automática.
- **Estándar técnico**: EN 301 549 (≈ WCAG 2.1 AA para web; usar **WCAG 2.2 AA** cubre y anticipa la próxima versión).
- Obligaciones de los obligados: cumplir requisitos, **publicar información/declaración de accesibilidad** del servicio (cómo cumple), y mantener conformidad.
- Transitorio (Directiva art. 32): servicios que usaban productos ya en uso antes del 28-06-2025 pueden seguir hasta **28-06-2030**; contratos previos hasta su vencimiento (máx. 5 años).
- Relacionado: **Ley 10/2025 de Servicios de Atención a la Clientela** (BOE 27-12-2025; adaptación hasta ~28-12-2026): exige atención accesible a grandes empresas y servicios básicos; no aplica a pymes fuera de esos sectores.
- Sector público: RD 1112/2018 (otro régimen). Verificar siempre con asesoría jurídica el caso concreto.

## 10. Móvil y PWA básica

- `<meta name="viewport" content="width=device-width, initial-scale=1">` (nunca `maximum-scale=1`).
- Mobile-first: Google indexa la versión móvil. Diseñar a 360 px; probar 320 px y orientación horizontal (1.3.4 no bloquear orientación).
- Botones de acción en zona del pulgar; `tel:` y `https://wa.me/34XXXXXXXXX` como enlaces reales; dirección con enlace a mapa.
- Unidades `dvh`/`svh` en lugar de `100vh` (barra del navegador móvil). `env(safe-area-inset-*)` con `viewport-fit=cover`.
- PWA mínima (opcional para un negocio local; útil para "añadir a inicio"):
```html
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#1f1f1f">
<link rel="apple-touch-icon" href="/icons/180.png">
```
```json
{ "name": "Salón X", "short_name": "Salón X", "start_url": "/", "display": "standalone",
  "background_color": "#ffffff", "theme_color": "#1f1f1f",
  "icons": [{"src":"/icons/192.png","sizes":"192x192","type":"image/png"},
            {"src":"/icons/512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}] }
```
- Service worker solo si aporta (página offline con teléfono y horario); estrategia cache-first para assets con hash, network-first para HTML. Un SW mal hecho sirve contenido obsoleto: versionar la caché.

## 11. Seguridad

- **HTTPS obligatorio** (Let's Encrypt/CDN), redirección 301 única a la URL canónica, HSTS (`preload` solo cuando todo el dominio esté en HTTPS).
- Cabeceras mínimas: `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, `frame-ancestors` en CSP (sustituye a `X-Frame-Options`). Ver ejemplo en §5.
- CSP: evitar `unsafe-inline` en scripts; mover JS inline a ficheros o usar hashes/nonces. Empezar con `Content-Security-Policy-Report-Only`.
- Scripts de terceros por CDN: `integrity="sha384-…" crossorigin="anonymous"` (SRI) o, mejor, autoalojar.
- Enlaces externos `target="_blank"`: los navegadores ya aplican `noopener` por defecto; añadir `rel="noopener"` no cuesta.
- Formularios: validación también en servidor, honeypot/Turnstile, no exponer emails en claro (o aceptar spam).
- Cumplimiento ES: aviso legal (LSSI), política de privacidad (RGPD), banner de cookies con rechazo igual de fácil que aceptar (AEPD) — y accesible por teclado.
- Verificar: securityheaders.com, Mozilla HTTP Observatory, SSL Labs.

## 12. Herramientas de verificación

| Herramienta | Para qué | Nota |
|---|---|---|
| **PageSpeed Insights** | CWV de campo (CrUX, 28 días) + Lighthouse | Primera parada; el bloque superior (usuarios reales) es el que cuenta. |
| **Lighthouse** (DevTools / CLI / CI) | Laboratorio: rendimiento, accesibilidad, buenas prácticas, SEO | Móvil con throttling; no mide INP (usa TBT). `npx lighthouse URL --view`. |
| **Search Console → Core Web Vitals** | Grupos de URLs con problemas | Requiere tráfico suficiente. |
| **DevTools → Performance** | CWV locales en vivo, INP por interacción, desglose LCP | Panel con métricas en tiempo real. |
| **web-vitals.js** | RUM propio (enviar a analítica) | `onLCP`, `onINP`, `onCLS` con atribución. |
| **WebPageTest** | Waterfall, filmstrip, pruebas desde Europa | Gratis con cuenta. |
| **axe DevTools / axe-core** | Errores WCAG automatizables | `npx @axe-core/cli URL`; 0 errores = mínimo, no garantía. |
| **WAVE** (WebAIM) | Visualiza errores, contraste, estructura | Extensión de navegador. |
| **Contrast checkers** | WebAIM Contrast Checker, DevTools selector de color | Probar estados hover/foco/disabled. |
| **Lectores de pantalla** | NVDA (Windows), VoiceOver (macOS/iOS), TalkBack | Prueba manual: recorrido de reserva/contacto. |
| **Validador W3C / securityheaders.com** | HTML válido, cabeceras | |

- Las pruebas automáticas detectan solo ~30–40 % de problemas WCAG: siempre prueba manual de teclado (Tab por toda la página) y zoom 200 %/400 %.

---

## Checklist final (antes de entregar)

**Rendimiento**
- [ ] PageSpeed móvil: LCP ≤ 2,5 s, CLS ≤ 0,1, TBT < 200 ms; Lighthouse rendimiento ≥ 90.
- [ ] Imagen LCP en HTML, `fetchpriority="high"`, sin lazy, AVIF/WebP con `srcset` + `sizes` correctos.
- [ ] Todas las `<img>/<iframe>` con `width`/`height`; bajo el pliegue `loading="lazy"`.
- [ ] Fuentes WOFF2 subset, `font-display: swap`, ≤ 2 precargas; fallback ajustado.
- [ ] JS con `defer`/módulo; terceros diferidos o con fachada; peso total < 1 MB.
- [ ] Brotli activo; caché `immutable` en assets con hash; HTML revalidado; redirecciones en un salto.

**Accesibilidad (WCAG 2.2 AA)**
- [ ] axe/WAVE sin errores; Lighthouse accesibilidad ≥ 95.
- [ ] Contraste 4,5:1 / 3:1 comprobado (incluido texto sobre imágenes y estados).
- [ ] Recorrido completo con teclado; foco visible y no tapado por header/cookies; enlace "saltar al contenido".
- [ ] Objetivos táctiles ≥ 24×24 px (ideal 44); alternativas a arrastrar.
- [ ] `lang="es"`, un `<h1>`, landmarks, `alt` adecuados, botones de icono con nombre accesible.
- [ ] Formularios con `<label>`, `autocomplete`, errores descriptivos y anunciados; sin CAPTCHA cognitivo.
- [ ] `prefers-reduced-motion` respetado; carruseles/vídeos con pausa.
- [ ] Reflow a 320 px y zoom 200 % sin pérdida; viewport sin bloquear zoom.
- [ ] Si el cliente está obligado por EAA (≥ 10 empleados o > 2 M € y venta/reserva online): declaración de accesibilidad publicada.

**Calidad técnica y seguridad**
- [ ] HTTPS + HSTS; CSP y cabeceras OK en securityheaders.com (nota A o superior).
- [ ] Manifest + iconos + `theme-color` (si PWA); página 404 útil.
- [ ] Aviso legal, privacidad, cookies (rechazar tan fácil como aceptar).
- [ ] Probado en Chrome, Safari iOS, Firefox y un Android de gama media real.

---

## Fuentes

- web.dev – Umbrales de Core Web Vitals: https://web.dev/articles/defining-core-web-vitals-thresholds (2020, act. 2024)
- web.dev – Optimize LCP / INP / CLS: https://web.dev/articles/optimize-lcp · https://web.dev/articles/optimize-inp (2025) · https://web.dev/articles/optimize-cls
- web.dev – Optimize long tasks: https://web.dev/articles/optimize-long-tasks (2024)
- Chrome for Developers – scheduler.yield(): https://developer.chrome.com/blog/use-scheduler-yield (2025)
- HTTP Archive Web Almanac 2025 – Performance: https://almanac.httparchive.org/en/2025/performance (2025)
- Deloitte/Google – Milliseconds Make Millions: https://www.deloitte.com/ie/en/services/consulting/research/milliseconds-make-millions.html (2020); caso web.dev: https://web.dev/case-studies/milliseconds-make-millions
- web.dev – Case studies (Vodafone, Renault, redBus, Swappie): https://web.dev/case-studies (2021–2024)
- MDN – Responsive images, fetchpriority, font-display, Speculation Rules, CSP: https://developer.mozilla.org (2025)
- W3C – WCAG 2.2: https://www.w3.org/TR/WCAG22/ (2023, ISO/IEC 40500:2025) · What's new: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- W3C WAI – ARIA Authoring Practices: https://www.w3.org/WAI/ARIA/apg/ (2024)
- BOE – Ley 11/2023 (EAA): https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022 (2023)
- Directiva (UE) 2019/882: https://eur-lex.europa.eu/eli/dir/2019/882/oj (2019)
- BOE – Ley 10/2025 Servicios de Atención a la Clientela: https://www.boe.es/eli/es/l/2025/12/26/10/con (2025)
- Análisis jurídicos EAA España (microempresas): Fieldfisher, ECIJA, Comunidad de Madrid (2024–2025)
- Cloudflare Docs – Pages limits / Workers Static Assets: https://developers.cloudflare.com/pages/platform/limits · https://developers.cloudflare.com/workers/static-assets/ (2025–2026)
- WebAIM – WAVE y Contrast Checker: https://wave.webaim.org · https://webaim.org/resources/contrastchecker/
- Deque – axe-core: https://github.com/dequelabs/axe-core (2025)
