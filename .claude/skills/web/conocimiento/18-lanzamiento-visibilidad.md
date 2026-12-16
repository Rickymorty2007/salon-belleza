# 18 · Lanzamiento y primera visibilidad: qué hacer el día que se sube la web (dic-2026)

Ámbito: las primeras horas, días y semanas después de publicar la web de un pequeño negocio (salón, restaurante, tienda, clínica…).
No repite lo que ya está en otros ficheros. Remite a:
- **03** SEO técnico, GBP, NAP y citas, Bing Places/Apple, IAs.
- **05** marketing, reseñas, PR local, plan de 90 días comercial.
- **11** GA4, consentimiento, qué mirar en Search Console cada mes, UTMs.
- **12** dominio, DNS, HTTPS, hosting, checklist técnico de puesta en producción.
- **14** redes, anuncios, QR, PR local y directorios (ampliación).

---

## 10 reglas clave

1. **Primero comprueba que la web se puede indexar** y después pide que la indexen: quita `noindex`, `Disallow: /` y la contraseña de staging, y revisa los canonical.
2. **Search Console como propiedad de dominio** (verificada por DNS TXT). Cubre http/https, www y subdominios, y no se pierde si cambias la plantilla.
3. **Bing Webmaster Tools el mismo día**: puedes importarlo desde GSC en 2 minutos. Bing alimenta a ChatGPT Search, Copilot y DuckDuckGo.
4. **Sitemap enviado e IndexNow activo**. "Solicitar indexación" solo para la home y las 3-5 páginas clave, no para todas.
5. **Cuenta con días o semanas, no horas.** Lo que acelera de verdad es tener enlaces desde sitios que Google ya rastrea (GBP, redes, directorios, prensa local).
6. **Pon la URL definitiva en todo lo que ya existe**: Google Business Profile, Apple Business, Bing Places, la bio de Instagram, Facebook, WhatsApp Business, TikTok y las plataformas de reservas.
7. **NAP idéntico, carácter por carácter**, en la web, las fichas y los directorios (detalle en 03 §5).
8. **Prueba la vista previa antes de anunciarla**: Open Graph correcto, Sharing Debugger con "Volver a extraer" y prueba real en WhatsApp.
9. **Pocos enlaces, pero locales y reales** (ayuntamiento, asociación, proveedores, prensa). Nada de packs de backlinks.
10. **Revisa a los 3, 7, 14 y 30 días**: informe "Páginas", inspección de URL, Core Web Vitals de campo y búsquedas por la marca.

---

## 1. Antes de pulsar "publicar": lo que impide indexar

Son los errores más frecuentes en webs recién lanzadas. Revísalos en este orden.

| Error | Cómo detectarlo | Arreglo |
|---|---|---|
| `<meta name="robots" content="noindex">` heredado de staging o de la opción de WordPress "Disuadir a los motores de búsqueda" | Ver código fuente; GSC → Inspección de URL → "Indexación permitida: No" | Quitarlo y volver a solicitar la indexación |
| Cabecera HTTP `X-Robots-Tag: noindex` (la ponen hosting/CDN en previews, p. ej. Vercel y Netlify en URLs de deploy) | `curl -I https://dominio` | Que solo afecte a los dominios de preview, no al de producción (verificar en cada proveedor) |
| `robots.txt` con `Disallow: /` | Abrir `/robots.txt`; probador de robots.txt de GSC (Configuración → robots.txt) | Dejarlo en `Allow: /` y añadir la línea `Sitemap:` |
| Canonical que apunta al staging, a `http://`, a otra página o a la home en todas las páginas | Ver código fuente; GSC → "Canónica elegida por Google" | Canonical autorreferente y absoluto en el dominio final (03 §1) |
| Web protegida con contraseña o con login (Basic Auth, "modo mantenimiento", página "próximamente") | Abrir en una ventana de incógnito | Quitarlo; el modo mantenimiento debe responder 503, no 200 |
| SPA que entrega el HTML vacío (React/Vue sin SSR) | GSC → Inspección → "Probar URL publicada" → ver HTML renderizado y captura | Prerender/SSG (Astro, Next export, Eleventy) o HTML estático. Google renderiza JS, pero con retraso, y Bing y los bots de IA lo hacen peor |
| Enlaces de navegación hechos con `onclick` o `#` y sin `<a href>` real | Inspeccionar el menú | Usar `<a href="/servicios/">`. En webs multipágina, cada sección tiene su propia URL |
| Dominio de preview indexado (`*.vercel.app`, `*.netlify.app`, `*.github.io`, artifacts) que compite con el dominio real | `site:nombre-proyecto.vercel.app` | 301 al dominio propio o `noindex` en el de preview |
| Sitemap con URLs de staging, http, 404 o redirigidas | Abrir el XML | Solo URLs finales, canónicas y que respondan 200 (03 §1) |
| Redirecciones en cadena o en bucle entre www/no-www y http/https | `curl -IL` | Una sola 301 a la versión canónica (12 §1) |

Regla: **una web recién publicada sin enlaces entrantes y con un `noindex` olvidado puede pasar semanas invisible sin que nadie se dé cuenta.** Mira siempre la Inspección de URL de la home el mismo día.

---

## 2. Google Search Console (GSC), paso a paso

1. Entra en `search.google.com/search-console` con la **cuenta de Google del cliente**, o añade al cliente como propietario. No dejes la propiedad solo a nombre de la agencia (12 §12).
2. **Añadir propiedad → Dominio** → copiar el registro TXT `google-site-verification=…` → pegarlo en el DNS del registrador o de Cloudflare.
   - La propagación suele tardar de minutos a unas horas. Si falla, reintenta más tarde y no borres el TXT nunca.
   - Alternativa si no hay acceso al DNS: propiedad de **prefijo de URL** verificada con meta tag, archivo HTML, GA4 o GTM.
3. **Sitemaps** → enviar `https://dominio/sitemap.xml` (o `sitemap-index.xml`). Estado esperado: "Correcto" con N URLs descubiertas.
4. **Inspección de URL** de la home → "Probar URL publicada" → si dice "La URL se puede indexar", pulsa **Solicitar indexación**.
   - Repite con las 3-5 páginas clave (servicios, carta, reservas, contacto).
   - Hay una cuota diaria por propiedad que Google no publica; se habla de ~10-12 al día por propiedad (verificar). Si sale "Cuota superada", espera 24 h.
   - Google lo dice claramente: solicitar varias veces la misma URL no la acelera.
5. **Configuración → Usuarios y permisos**: añade a la agencia como "Completo" y al dueño como "Propietario".
6. **Asociaciones**: vincula GA4 (11 §2) y, si hay anuncios, Google Ads.
7. Si la web sustituye a otra en un dominio distinto: usa **Cambio de dirección** (Configuración) después de poner las 301.

### Cuánto tarda Google
- Documentación oficial: rastrear puede llevar "de unos días a unas semanas". Ni el sitemap ni la solicitud garantizan la indexación.
- Gary Illyes (Search Central, 2025-2026): en el caso típico, una URL nueva se descubre en ~20 horas; los casos lentos tardan semanas o nunca llegan (verificar cifra exacta).
- John Mueller (nov-2026): en un sitio nuevo, Google necesita tiempo para entender el valor único del contenido. Recomienda confiar en el rastreo normal y no obsesionarse con "Solicitar indexación".
- Expectativa realista para un negocio local:
  - **Home** indexada en 1-7 días si está enlazada desde GBP o redes.
  - **Resto de páginas**: 1-4 semanas.
  - **Posicionamiento estable para búsquedas no de marca**: 2-6 meses.
- `site:dominio.com` es solo orientativo. La fuente fiable es el informe **Páginas** de GSC, que se actualiza con unos días de retraso.

### Qué acelera de verdad (por orden de impacto)
1. Que existan enlaces desde páginas que Google rastrea a menudo: la ficha de GBP (campo "Sitio web"), Facebook, directorios ya indexados y una noticia local.
2. Enlazado interno: todas las páginas a ≤ 2 clics de la home, con menú y pie en HTML.
3. Sitemap con `lastmod` real.
4. Rendimiento y servidor estables: TTFB bajo y sin 5xx. Google rastrea menos un servidor lento.
5. Contenido único: textos propios del negocio, no plantilla genérica. Las páginas finas acaban en "Rastreada: actualmente sin indexar".
- **No sirve**: la Indexing API de Google para webs normales (solo admite JobPosting y BroadcastEvent), los servicios de "indexación instantánea" de pago ni los pings de sitemap (Google retiró el endpoint `ping` en 2023).

---

## 3. Bing Webmaster Tools + IndexNow

- `bing.com/webmasters` → **Importar desde Google Search Console**: trae los sitios verificados y los sitemaps sin volver a verificar.
  - Si más adelante se revoca el acceso a GSC, hay que reimportar o verificar por otro método. Lo más robusto a largo plazo es un **CNAME o TXT de DNS**.
- Envía el sitemap también allí si no se importó.
- **Envío de URL**: herramienta manual en BWT. La cuota la ajusta Bing según el sitio; para un sitio pequeño sobra.
- **IndexNow** (Bing, Yandex, Seznam, Naver, Yep; Google **no** lo usa):
  - Genera una clave, publícala en `https://dominio/{clave}.txt` y haz un ping a `https://api.indexnow.org/indexnow?url=URL&key=CLAVE` cada vez que publiques o cambies una página.
  - Lo traen de serie: Cloudflare ("Crawler Hints"), Yoast, Rank Math, el plugin de IndexNow de Microsoft para WordPress y Wix, entre otros (verificar estado por plataforma).
  - En una web estática basta con un script en el deploy (GitHub Action o curl en el build).
- Por qué importa en 2026: ChatGPT Search y Copilot tiran del índice de Bing, y BWT ya incluye un informe de rendimiento en IA/Copilot (verificar disponibilidad en ES).
- Bing Places → ver 03 §6. Puede importar la ficha desde GBP.

---

## 4. Conectar la web con todo lo que ya existe (día 0-1)

Objetivo: que cada perfil del negocio enlace al dominio definitivo. Son los primeros enlaces y las primeras señales de entidad.

| Dónde | Qué cambiar | Nota |
|---|---|---|
| **Google Business Profile** | Campo "Sitio web" → URL final con UTM (`?utm_source=google&utm_medium=organic&utm_campaign=gbp`, ver 11 §7). Enlace de reservas, de menú y de pedidos si aplica | Cambiar el sitio web **no** suele pedir reverificación, a diferencia de cambiar el nombre o la dirección (verificar) |
| **Apple Business** (antes Business Connect, renombrado en abr-2026) | Sitio web y "acciones" (reservar, menú) | Los datos se migraron automáticamente; la ficha alimenta Maps, Siri y Spotlight |
| **Bing Places** | Sitio web | Si se importó de GBP, revisa que se haya actualizado |
| **Instagram** | Bio → "Enlaces" (hasta 5). Botón de acción (Reservar/Contactar) | Pon la web como primer enlace; evita acortadores raros |
| **Facebook (página)** | Información → Sitio web; botón CTA ("Reservar", "Enviar mensaje" o "Visitar sitio web") | Publica un post con el enlace y una buena vista previa (§6) |
| **WhatsApp Business** | Perfil → Sitio web (hasta 2) | Añade la web a las respuestas rápidas y al mensaje de bienvenida |
| **TikTok / YouTube / LinkedIn / X** | Enlace en la bio o el perfil | Solo en las redes que el negocio usa de verdad |
| **Reservas y marketplaces** (Treatwell, Booksy, Fresha, TheFork, Glovo, Doctoralia…) | Campo web si existe | Comprueba que el NAP coincide |
| **Email, firmas, Google Maps de los empleados** | Firma con la URL | También facturas, tickets, tarjetas, carta y QR del local (14 §10) |

- **En la web**: enlaces a las redes con `rel="me"` o simplemente con `<a href>`. Añade `sameAs` en el JSON-LD `LocalBusiness` con las URLs de Instagram, Facebook, TikTok y GBP (03 §1, datos estructurados). Así se cierra el círculo web ↔ perfiles.

---

## 5. Directorios y citas locales en España

Lista priorizada para la primera semana. El detalle y la estrategia están en 03 §5 y 14 §11; aquí va el **orden práctico**.

**Semana 1 (imprescindibles, gratis):**
1. Google Business Profile, Apple Business y Bing Places (los tres mapas).
2. Facebook e Instagram (ya hechos en §4).
3. **Vertical del sector**:
   - Restaurante: TripAdvisor, TheFork y Restaurant Guru (este se autogenera; reclámalo).
   - Belleza: Treatwell, Booksy o Fresha.
   - Salud: Doctoralia.
   - Hogar: Habitissimo o Cronoshare.
4. **Foursquare** (Foursquare for Business / City Guide). Sus datos alimentan apps y servicios de terceros (verificar uso actual).

**Semana 2-3 (generalistas españoles):**
- Páginas Amarillas (paginasamarillas.es), QDQ, Cylex España, Hotfrog, Yelp España, Infoisinfo, Tupalo (verificar que siga activo) y Waze (Waze for Cities / ficha de negocio).
- Cámara de Comercio local y guía municipal o de comercio del ayuntamiento.

**Reglas NAP para dar de alta:**
- Prepara una **ficha maestra** (texto que se copia y pega):
  - Nombre comercial exacto.
  - Dirección en un formato único ("C/ Mayor, 12, 28001 Madrid"; elige "C/" o "Calle" y no cambies).
  - Teléfono con el mismo formato.
  - URL con https y la versión canónica (con o sin www).
  - Horario, categoría, descripción de 250 y 750 caracteres, logo, 5 fotos.
- Usa un solo email de gestión (p. ej. `marketing@dominio`) y guarda las credenciales en el gestor de contraseñas del cliente.
- Antes de crear una ficha, **busca si ya existe** (muchas se autogeneran) y reclámala. No dupliques.
- Ojo con las llamadas de venta de "posicionamiento en Páginas Amarillas/QDQ": la ficha básica es gratuita.

---

## 6. Vista previa al compartir (WhatsApp, Facebook, Instagram, LinkedIn, X)

La primera vez que el dueño comparta la web por WhatsApp, la vista previa es la portada. Prepárala bien.

**Etiquetas mínimas en `<head>` de cada página:**
```html
<meta property="og:type" content="website">
<meta property="og:url" content="https://dominio.es/">
<meta property="og:title" content="Higueral · Restaurante en …">
<meta property="og:description" content="Cocina de mercado… Reserva online.">
<meta property="og:image" content="https://dominio.es/og/portada.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
```
- **Imagen**: 1200×630 px, en JPG o WebP. Usa JPG si dudas, porque algunos clientes no aceptan WebP (verificar).
  - **Peso por debajo de 300 KB** para ir sobre seguro en WhatsApp. La documentación oficial de Meta habla de ≤ 600 KB, ancho ≥ 300 px y proporción ≤ 4:1; los 300 KB son una cifra comunitaria.
  - Deja el texto importante en el centro, porque WhatsApp e iMessage recortan a cuadrado o a miniatura.
- **URL absoluta con https**. El servidor no debe bloquear `facebookexternalhit`, `WhatsApp`, `Twitterbot` ni `LinkedInBot`: cuidado con el "modo bot" de Cloudflare, el WAF y el Basic Auth.
- Las etiquetas OG tienen que estar en el **HTML inicial**. Si las inyecta JS, los rastreadores sociales no las ven.

**Limpiar caché:**
- **Facebook/Instagram/WhatsApp**: `developers.facebook.com/tools/debug/` → pegar la URL → **Volver a extraer** (a veces hay que hacerlo dos veces). Los cambios solo afectan a compartidos futuros.
  - Si cambias la imagen, **no borres la antigua** del servidor: los posts viejos mostrarían un hueco.
- WhatsApp guarda su propia caché por URL en el dispositivo. Para probar, añade `?v=2` a la URL.
- **LinkedIn**: Post Inspector (`linkedin.com/post-inspector/`).
- **X**: ya no existe el Card Validator público. Prueba creando un borrador de post (verificar).
- Herramientas de comprobación rápida: opengraph.xyz, metatags.io.

---

## 7. Primeros enlaces (backlinks) locales realistas

Para un negocio local valen más 5-10 enlaces de su ciudad que 100 genéricos. Ideas, de más fácil a menos:
1. **Proveedores y marcas** con las que trabaja (bodegas, cosmética profesional, distribuidores): suelen tener "Dónde encontrarnos" o "Clientes".
2. **Asociación de comerciantes / hosteleros / gremio**, Cámara de Comercio y centro comercial abierto. A veces la cuota de socio incluye la ficha con enlace.
3. **Ayuntamiento**: guía de comercio local, campañas de bonos y comercio de proximidad, programas de digitalización (Kit Digital u otros). Son enlaces `.es` de autoridad.
4. **Prensa local y digital del barrio o la comarca**: nota de prensa por la apertura o la nueva web, un plato o servicio nuevo, un evento o una causa local. Más detalle en 05 §7 y 14 §11.
5. **Patrocinios pequeños**: club deportivo, fiestas del barrio, colegio (AMPA). Suelen enlazar a los patrocinadores.
6. **Bloggers, guías y foodies locales**: invitación, nunca pago encubierto. Las colaboraciones pagadas se señalizan como publicidad (14 §3).
7. **Negocios vecinos complementarios**: peluquería ↔ estética ↔ fotógrafo de bodas ↔ restaurante de celebraciones.

**Evitar**: compra de enlaces, granjas de PBN, intercambio masivo, comentarios con spam o "500 directorios por 29 €". Google lo ignora en el mejor de los casos y lo penaliza en el peor (spam policies).

---

## 8. Monitorización después del lanzamiento

| Cuándo | Qué mirar | Dónde |
|---|---|---|
| Día 0 | Inspección de URL de la home: "La URL se puede indexar"; captura renderizada correcta | GSC |
| Día 0 | Sitemap "Correcto"; `robots.txt` OK; 301 www/http OK | GSC, `curl -IL` |
| Día 1-3 | Vista previa en WhatsApp/Facebook; botones de llamada y WhatsApp funcionando; eventos en GA4 en tiempo real | Móvil real, GA4 (11 §2) |
| Día 7 | Informe **Páginas**: indexadas vs. "Descubierta / Rastreada: actualmente sin indexar", "Excluida por noindex", "Página alternativa con canonical", 404 | GSC |
| Día 7 | ¿Aparece con `site:` y al buscar el nombre del negocio? | Google, Bing |
| Día 14 | Rendimiento: primeras impresiones y consultas de marca. Bing: páginas indexadas | GSC, BWT |
| Día 28-30 | **Core Web Vitals de campo** (CrUX). Hace falta tráfico suficiente; si no hay datos, usa PageSpeed Insights de laboratorio + la extensión Web Vitals | GSC "Core Web Vitals", PageSpeed Insights (04) |
| Mensual | La rutina de 15 minutos de 11 §5 | GSC |

- Activa los **avisos por email** de GSC y BWT para el propietario.
- Si al día 14 la home no está indexada: revisa §1 entero, busca la home con Inspección de URL y comprueba que GBP y Facebook enlazan al dominio exacto.
- "Rastreada: actualmente sin indexar" en páginas finas (p. ej. "Gracias" o legales) es **normal**. Preocúpate solo si afecta a servicios o carta.
- Si reutilizas el dominio, revisa **Acciones manuales** y **Problemas de seguridad**: un dominio expirado puede traer historial de spam.

---

## 9. Plan 30-60-90 días (visibilidad; lo comercial está en 05)

**Días 0-30: indexación y presencia básica**
- Checklist del día de lanzamiento (§10) completo.
- Mapas (GBP, Apple, Bing) con la web enlazada y la misma ficha maestra.
- 5-8 directorios prioritarios + vertical del sector.
- Pedir 10-20 reseñas a clientes habituales (05 §3).
- 1-2 enlaces locales (proveedor y asociación).
- Revisión del informe Páginas en los días 7, 14 y 30.

**Días 31-60: señales y contenido**
- Nota de prensa o mención local.
- 2-3 enlaces locales más.
- Publicaciones semanales en GBP.
- Añadir o mejorar páginas de servicio con texto propio (precios orientativos, FAQs reales).
- Revisar consultas en GSC y reforzar las páginas que aparecen en posiciones 8-20.
- Primera lectura de CWV de campo.

**Días 61-90: consolidar**
- Auditoría NAP: buscar en Google el teléfono o la dirección antiguos entre comillas.
- Corregir duplicados en directorios.
- Comparar llamadas, rutas y reservas antes y después (11 §11).
- Decidir si se invierte en anuncios (14 §4-5) o en contenido (14 §9).
- Prueba de visibilidad en IA: preguntar a ChatGPT, Gemini y Copilot "mejor [servicio] en [barrio]" (03 §7).

---

## 10. Checklist del día de lanzamiento

**Antes de publicar**
- [ ] Sin `noindex` (meta ni cabecera) en producción; `robots.txt` sin `Disallow: /` y con `Sitemap:`
- [ ] Canonical absolutos al dominio final; sitemap solo con URLs 200 canónicas
- [ ] Sin contraseña ni "próximamente"; dominios de preview con `noindex` o 301
- [ ] HTML renderizado con contenido (no una SPA vacía); menú con `<a href>` reales
- [ ] OG completo (1200×630, < 300 KB, URL absoluta) en cada página; `og:locale es_ES`
- [ ] JSON-LD `LocalBusiness` con NAP y `sameAs` (03)
- [ ] Checklist técnico de 12 §11 hecho (HTTPS, 301, email, legal)

**Al publicar (en la primera hora)**
- [ ] GSC: propiedad de dominio por DNS, sitemap enviado, Inspección de la home → Solicitar indexación (+ 3-5 páginas clave)
- [ ] BWT: importar desde GSC, sitemap, IndexNow activo
- [ ] GA4 recibiendo datos en Tiempo real; eventos de clic probados (11)
- [ ] Sharing Debugger → "Volver a extraer"; prueba enviando la URL por WhatsApp a otro móvil

**Ese mismo día**
- [ ] URL definitiva (con UTM) en GBP, Apple Business, Bing Places
- [ ] Bio de Instagram, página de Facebook (web + botón CTA), WhatsApp Business, TikTok si existe
- [ ] Plataformas de reservas/verticales actualizadas
- [ ] Post de lanzamiento en redes + estado de WhatsApp + email a clientes (05 §4)
- [ ] Firma de email, carta, tarjetas y QR del local apuntando a la web

**Semana 1**
- [ ] Altas en directorios prioritarios con la ficha maestra; reclamar las fichas autogeneradas
- [ ] Pedir enlaces a 2-3 proveedores/asociaciones
- [ ] Día 7: informe Páginas + búsqueda de marca en Google y Bing

---

## Fuentes (consultadas dic-2026)

- Google Search Central, "Pedir a Google que vuelva a rastrear tus URLs": https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl
- Google Search Console, verificar propiedad / propiedad de dominio: https://support.google.com/webmasters/answer/9008080
- Google, herramienta de Inspección de URLs: https://support.google.com/webmasters/answer/9012289
- Google Search Central, robots meta tag y X-Robots-Tag: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
- Google Search Central, JavaScript SEO basics: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Google, Indexing API (solo JobPosting/BroadcastEvent): https://developers.google.com/search/apis/indexing-api/v3/quickstart
- Google, retirada del ping de sitemaps (2023): https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping
- Google, políticas de spam (enlaces): https://developers.google.com/search/docs/essentials/spam-policies
- Search Engine Roundtable, Mueller sobre sitios nuevos (nov-2026): https://www.seroundtable.com/google-new-sites-time-value-42489.html
- Search Engine Journal, rangos de tiempo de rastreo/indexación (Illyes): https://www.searchenginejournal.com/google-crawling-indexing-recovery-timing-ranges/
- Search Engine Land, "de horas a semanas": https://searchengineland.com/google-on-how-long-it-takes-for-seos-to-be-indexed-and-ranked-349998
- Ahrefs, cómo conseguir que Google indexe tu web: https://ahrefs.com/blog/google-index/
- Bing Webmaster Blog, importar desde Search Console: https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools
- Bing, URL Submission API: https://www.bing.com/webmasters/url-submission-api
- Bing Webmaster Blog, BWT vs GSC (2024): https://blogs.bing.com/webmaster/August-2024/Bing-Webmaster-Tools-or-Google-Search-Console-A-Comparison
- IndexNow (protocolo): https://www.indexnow.org/documentation
- Apple Newsroom, "Introducing Apple Business" (mar-2026): https://www.apple.com/newsroom/2026/03/introducing-apple-business-a-new-all-in-one-platform-for-businesses-of-all-sizes
- Meta, Link Sharing FAQ y Sharing Debugger: https://developers.facebook.com/docs/sharing/webmasters/faq · https://developers.facebook.com/tools/debug/
- Meta, imágenes en enlaces compartidos: https://developers.facebook.com/docs/sharing/webmasters/images
- Meta, WhatsApp link previews (requisitos de imagen): https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/
- Open Graph protocol: https://ogp.me/
- LinkedIn Post Inspector: https://www.linkedin.com/post-inspector/
