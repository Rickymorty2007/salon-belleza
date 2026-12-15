# 11 · Analítica, medición y CRO para webs de pequeño negocio (dic-2026)

> Complementa a 02 (UX/CRO de diseño y copy), 05 §9 (analítica básica) y 08 §3 (cookies). Aquí: **cómo medir de verdad** y **cómo decidir qué cambiar**. Lo dudoso va marcado "(verificar)".

## 10 reglas clave

1. **Define 1 conversión principal y 3-4 secundarias antes de instalar nada** (p. ej. reserva completada; clic en teléfono, WhatsApp, "Cómo llegar", formulario).
2. **Sin consentimiento, no hay GA4/Clarity/Hotjar con cookies**: estado por defecto `denied` y carga condicionada (LSSI art. 22.2; ver 08 §3).
3. **Si basta con visitas y clics, usa analítica sin cookies** (Plausible, Umami, Matomo sin cookies, Cloudflare WA): datos completos y sin banner solo para eso (verificar caso a caso).
4. **Todo enlace propio fuera de la web lleva UTM** (bio de Instagram, QR, GBP, WhatsApp, newsletter).
5. **Mide lo que pasa fuera de la web**: GBP (llamadas, rutas), sistema de reservas y la pregunta "¿cómo nos conociste?" en caja.
6. **Search Console siempre**: gratis, sin cookies, es la única fuente fiable de búsquedas orgánicas.
7. **Con poco tráfico no hagas A/B tests clásicos**: aplica buenas prácticas, prueba en secuencia (antes/después) y valida con grabaciones y entrevistas.
8. **Cada cambio = hipótesis escrita + métrica + fecha**; prioriza con ICE o PIE.
9. **Compara contigo mismo (mes vs. mes y año vs. año), no con benchmarks** genéricos.
10. **El dueño ve 1 pantalla, 5-6 cifras, una vez al mes**; el resto es para el técnico.

---

## 1. Qué medir en un negocio local (plan de medición)

| Nivel | Métrica | Fuente |
|---|---|---|
| Negocio | Reservas/citas nuevas, clientes nuevos, ticket medio | Software de reservas / caja |
| Conversión principal | `reserva_completada` (o clic "Reservar" si es externa) | GA4 / Plausible / proveedor de reservas |
| Microconversiones | clic `tel:`, clic WhatsApp, clic "Cómo llegar", envío formulario | Analítica web |
| Captación | Visitas por canal (orgánico, GBP, Instagram, directo, QR) | Analítica + UTMs |
| Visibilidad | Impresiones, clics, CTR, posición; búsquedas de marca | Search Console, GBP |
| Reputación | Reseñas nuevas/mes, nota media | GBP |

- Tasa de conversión útil = **contactos (todas las microconversiones únicas) / sesiones**. Con consentimiento parcial, GA4 infraestima: interpreta tendencias, no valores absolutos.
- Guarda una **línea base de 4-8 semanas** antes de rediseñar (ver 09).

## 2. GA4: configuración mínima útil

- Desde 2024 las "conversiones" de GA4 se llaman **eventos clave (key events)**; "conversión" queda para Google Ads. Se marcan en *Administrar → Eventos → Marcar como evento clave* (límite ~30 por propiedad estándar, verificar).
- **Medición mejorada** (activada por defecto): páginas, scroll 90 %, clics salientes, búsquedas internas, vídeo, descargas, interacción con formularios. Los clics salientes ya incluyen dominios como `wa.me`, pero **no** `tel:` de forma fiable (verificar): crea eventos propios.
- Eventos recomendados (nombres de Google): `generate_lead` (formulario), `purchase` (pago online), `sign_up`. Para el resto usa nombres propios en minúscula con guion bajo.
- Ajustes imprescindibles: retención de datos a **14 meses** (por defecto 2), excluir tráfico interno (IP del local), vincular **Search Console** y Google Ads si hay campañas, zona horaria y moneda (EUR) correctas.
- Las cifras con pocos usuarios pueden aparecer con umbrales/datos ocultos (thresholding) cuando hay Google Signals activado: desactívalo si no haces publicidad (verificar comportamiento actual).

### Snippet: eventos de clic (teléfono, WhatsApp, cómo llegar, reservar)

```html
<a href="tel:+34600000000" data-evento="click_telefono">Llamar</a>
<a href="https://wa.me/34600000000?text=Hola%2C%20quiero%20cita" data-evento="click_whatsapp">WhatsApp</a>
<a href="https://maps.google.com/?q=Salon+Ejemplo+Madrid" data-evento="click_como_llegar">Cómo llegar</a>
<a href="https://reservas.ejemplo.com/salon" data-evento="click_reservar">Reservar cita</a>

<script>
  // Delegación: un solo listener para todos los enlaces marcados
  document.addEventListener('click', function (e) {
    const a = e.target.closest('[data-evento]');
    if (!a) return;
    const nombre = a.dataset.evento;
    const datos = { ubicacion: a.closest('section')?.id || 'otra', texto: a.textContent.trim().slice(0, 40) };
    if (typeof gtag === 'function') gtag('event', nombre, datos);              // GA4
    if (typeof plausible === 'function') plausible(nombre, { props: datos }); // Plausible
    if (window.umami) umami.track(nombre, datos);                           // Umami
  });
</script>
```

- Registra `ubicacion` como **dimensión personalizada** (ámbito evento) en GA4 para saber si convierte más el botón del hero, el sticky móvil o el pie.
- Si la reserva está en un dominio externo (Treatwell, Booksy, Fresha…), mide el clic de salida y pide al proveedor sus datos de reservas por origen; muchos permiten pegar ID de GA4/píxel (verificar en cada plataforma). Si vuelve a una página de "gracias" en tu web, mide `reserva_completada` ahí.

### Informes de GA4 que sí mira un pequeño negocio

1. **Adquisición de tráfico** (Grupo de canales predeterminado de la sesión + "Origen/medio") con columna de eventos clave.
2. **Páginas y pantallas**: qué servicios se ven más.
3. **Eventos clave** por página de destino y por dispositivo (móvil suele ser 70-85 % en belleza/hostelería; verificar en tus datos).
4. **Exploración de embudo**: home → servicio → clic reservar → reserva completada.
5. **Referencias de IA**: filtra origen contiene `chatgpt|perplexity|gemini|copilot` (ver 03).

## 3. Consent Mode v2 y RGPD/cookies en España

- **Qué es**: API de Google que ajusta el comportamiento de sus etiquetas según el consentimiento. V2 (obligatorio para usar funciones de anuncios en el EEE desde marzo 2024) añade `ad_user_data` y `ad_personalization` a `ad_storage` y `analytics_storage`.
- **Básico**: las etiquetas no cargan hasta que el usuario acepta. Sin datos de quien rechaza. **Opción más segura en España.**
- **Avanzado**: las etiquetas cargan antes y envían *pings sin cookies* cuando se rechaza; habilita modelado de conversiones/comportamiento (requiere volumen mínimo, del orden de 1.000 usuarios/día consentidos y no consentidos según formaciones de terceros; verificar en la ayuda de Google). **Riesgo**: envía datos (IP, user agent) a Google sin consentimiento; la AEPD no lo ha avalado expresamente (verificar). Para un salón con poco tráfico el modelado no se activará: no compensa.
- Consent Mode **no sustituye al banner**: necesitas un CMP (CookieYes, Complianz, Cookiebot, iubenda…) con "Rechazar" al mismo nivel que "Aceptar" (Guía AEPD 2023; ver 08 §3).

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  // 1) Por defecto, TODO denegado (antes de cargar gtag.js)
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
    analytics_storage: 'denied', wait_for_update: 500
  });
</script>
<!-- 2) gtag.js + config (en modo básico, cárgalo solo tras aceptar) -->
<script>
  // 3) Lo llama el CMP cuando el usuario acepta analítica
  function onConsentAnalitica() {
    gtag('consent', 'update', { analytics_storage: 'granted' });
  }
</script>
```

- **Cookies analíticas exentas (AEPD, guía de medición de audiencia, enero 2024)**: pueden no requerir consentimiento si (a) solo producen estadísticas **anónimas/agregadas**, (b) se tratan **exclusivamente por cuenta del editor** (el tercero no las reutiliza), (c) no se cruzan con otros tratamientos ni permiten seguimiento entre sitios, y (d) se informa en la política de cookies/privacidad. **GA4 no encaja** (Google reutiliza datos y hay transferencias): necesita consentimiento. Matomo autoalojado y bien configurado sí puede encajar (verificar con la guía).

## 4. Alternativas sin cookies (y si piden consentimiento)

| Herramienta | Cookies | Coste aprox. | Eventos propios | Notas |
|---|---|---|---|---|
| **Plausible** | No | desde ~9 €/mes; autoalojable gratis | Sí (`plausible()` o clases CSS) | UE (servidores en Alemania/UE), script <1 KB; hash diario con sal rotada |
| **Umami** | No | Gratis autoalojado; cloud con plan gratuito (verificar límites) | Sí (`data-umami-event`) | Open source; fácil en Vercel/Docker |
| **Matomo** | Opcional (modo sin cookies) | Gratis autoalojado; cloud de pago | Sí, embudos, objetivos | El más completo; la CNIL lo ha listado como exento con configuración concreta (verificar) |
| **Cloudflare Web Analytics** | No | Gratis | **No** (solo visitas, páginas, referrers, Core Web Vitals) | Útil como mínimo; insuficiente para medir WhatsApp/llamadas |

- **¿Requieren banner?** La LSSI art. 22.2 regula *almacenar o leer información en el terminal* (cookies, localStorage). Sin cookies ni fingerprinting, en principio no aplica la obligación de consentimiento de la LSSI; **el RGPD sí aplica** si se trata la IP (aunque sea fugazmente): base legal interés legítimo + mención en la política de privacidad + contrato de encargado (DPA) con el proveedor. La AEPD **no ha emitido una lista de herramientas aprobadas** (verificar): "sin cookies" no equivale automáticamente a "exento".
- **Regla práctica**: web con solo analítica sin cookies + Search Console + sin píxeles → sin banner de consentimiento (pero con política de privacidad/cookies informativa). En cuanto añades GA4, Meta Pixel, Clarity o Maps/YouTube embebidos → banner.

```html
<!-- Umami: evento sin JS adicional -->
<a href="https://wa.me/34600000000" data-umami-event="click_whatsapp" data-umami-event-ubicacion="hero">WhatsApp</a>
<!-- Plausible: evento por clase CSS (requiere script con extensión de eventos etiquetados; verificar versión) -->
<a href="tel:+34600000000" class="plausible-event-name=click_telefono">Llamar</a>
```

## 5. Google Search Console: qué mirar (15 min/mes)

- **Rendimiento → Resultados de búsqueda**: clics, impresiones, CTR, posición, últimos 3 meses vs. anteriores. Filtra por página de cada servicio.
- **Filtro de consultas de marca vs. sin marca** (nov-2025, despliegue gradual): las de marca miden notoriedad; las sin marca ("peluquería balayage Chamberí") miden SEO real.
- **Search Console Insights + grupos de consultas** (oct-2025; solo sitios con mucho volumen).
- **Consultas con muchas impresiones y CTR bajo** (posición 3-10) → reescribir title/meta description.
- **Indexación de páginas**: errores, "Descubierta: actualmente sin indexar"; **Sitemaps** enviado y leído.
- **Experiencia → Core Web Vitals** (datos de campo; ver 04) y **Mejoras** (datos estructurados LocalBusiness/FAQ válidos).
- Nota: los AI Overviews/Modo IA cuentan en impresiones; espera CTR menor que años atrás (ver 03).

## 6. Métricas de Google Business Profile

- **Rendimiento** del perfil (desde Maps/Búsqueda, "Ver rendimiento"): *Interacciones* = llamadas + clics en chat + reservas + rutas + clics en menú + clics al sitio web. Datos hasta ~6 meses atrás (exporta mensualmente para histórico).
- **Llamadas**: solo toques en el botón de llamar; no las marcadas a mano. **Rutas**: solicitudes únicas (deduplica cancelaciones y spam). **Reservas**: solo con proveedor integrado ("Reservar con Google").
- **Búsquedas que mostraron tu perfil**: lista de términos (mensual). Útil para descubrir cómo te buscan.
- Enlace web del perfil con UTM → en GA4 aparecerá como `google / gbp` y no se mezclará con orgánico (ver 03):
  `https://www.salon.es/?utm_source=google&utm_medium=gbp&utm_campaign=ficha`
- API de Business Profile Performance para dashboards automáticos (requiere solicitar acceso; verificar).

## 7. UTMs para Instagram, QR y otros canales

- Convención **en minúsculas, sin espacios, documentada en una hoja**: `utm_source` = dónde (instagram, google, qr, whatsapp, newsletter), `utm_medium` = tipo (bio, story, gbp, flyer, escaparate, email), `utm_campaign` = qué (verano26, novias, apertura).
- GA4 clasifica en canales por `utm_medium`/`utm_source`: `medium=social`, `paid`, `email`, `referral`… Si usas "bio" o "story", el canal quedará como *Unassigned* (verificar reglas actuales) → alternativa: `utm_medium=social` y el detalle en `utm_content=bio|story`.
- **QR impresos**: URL corta propia y redirigible (`salon.es/qr-escaparate` → 301 a la URL con UTM). Así puedes cambiar destino sin reimprimir y el QR es más simple. Un QR distinto por soporte (escaparate, tarjeta, flyer, espejo).
- Instagram/TikTok: un enlace con UTM en la bio (o una página `/links` propia mejor que Linktree, con UTMs en cada botón).
- **Nunca uses UTMs en enlaces internos** de tu propia web: rompen la sesión y atribuyen mal.

```
https://www.salon.es/reservar?utm_source=instagram&utm_medium=social&utm_content=bio&utm_campaign=siempre
https://www.salon.es/?utm_source=qr&utm_medium=offline&utm_content=escaparate&utm_campaign=2026
```

## 8. Mapas de calor y grabaciones: Clarity y Hotjar

- **Microsoft Clarity**: gratis, mapas de calor, grabaciones, "rage clicks", integración con GA4. Desde el **31-10-2025** exige señal de consentimiento (API `consentv2`) para visitantes del EEE/UK/Suiza; sin ella funciona en modo limitado sin cookies.
  ```js
  // Tras aceptar en el CMP (muchos CMP ya lo envían solos)
  window.clarity && clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
  ```
- **Hotjar** (Contentsquare): plan gratuito limitado; usa cookies → consentimiento.
- Privacidad: activar enmascarado de textos/formularios (por defecto en Clarity "equilibrado"), excluir páginas con datos de salud (estética médica, fichas de cliente) y mencionarlo en la política de cookies.
- Uso práctico: con 300-1.000 visitas/mes, mira **20-30 grabaciones móviles** al mes de quien llega a servicios/precios. Busca: dónde se paran, toques en elementos no clicables, si encuentran el botón de reservar.

## 9. CRO con poco tráfico

- **Cálculo de realidad**: para detectar una mejora relativa del 20 % sobre una conversión del 3 % (95 % confianza, 80 % potencia) se necesitan del orden de **~13.000 visitas por variante** (verificar con una calculadora, p. ej. Evan Miller). Un salón con 1.500 visitas/mes tardaría más de un año → **A/B clásico inviable**.
- Alternativas válidas:
  1. **Aplicar buenas prácticas probadas** sin testear (CTA visible, precios, reseñas, sticky móvil; ver 02).
  2. **Antes/después** con periodos comparables (4 semanas vs. mismas 4 semanas del año anterior o anteriores) y anotando cualquier factor externo (campañas, festivos).
  3. **Testear cambios grandes**, no colores de botón: solo efectos de +30-50 % son detectables con poco tráfico.
  4. **Medir microconversiones** más frecuentes (clic en reservar) en vez de la reserva final.
  5. **Investigación cualitativa**: 5 tests de usuario (amigos/clientes con el móvil, "reserva un tinte para el sábado"), grabaciones, preguntas a clientes en caja, encuesta de 1 pregunta.
- Herramientas A/B si hay tráfico: Google Optimize cerró en 2023; opciones: VWO, Convert, AB Tasty, PostHog, GrowthBook (open source) (verificar precios).

### Hipótesis (plantilla)

> **Como** vimos [dato: 60 % de visitas móviles no hacen scroll hasta precios], **creemos que** [cambio: mostrar "desde 25 €" bajo cada servicio en el hero] **hará que** [métrica: clic en reservar] **suba** porque [razón: resuelve la objeción de precio]. **Lo sabremos** si en 4 semanas pasa de X % a ≥ Y %.

### Priorización

- **ICE** (Sean Ellis): Impacto × Confianza × Facilidad, cada uno 1-10. Rápido y subjetivo.
- **PIE** (WiderFunnel): Potencial × Importancia (tráfico/valor de la página) × Facilidad (*Ease*).
- Regla: puntúa en una hoja, haz primero lo de más puntuación con facilidad ≥ 7; máximo 1-2 cambios a la vez para poder atribuir.

## 10. Benchmarks de conversión (usar con cautela)

- Unbounce Conversion Benchmark Report 2024: **mediana 6,6 %** en landing pages de todos los sectores; servicios profesionales ~6,1 % (landings de campaña, no webs completas).
- Webs completas de negocios locales: tasas de "contacto" (llamada + WhatsApp + formulario + reserva) del **2-8 %** de sesiones son habituales (estimación de mercado, **débil**, verificar).
- Belleza/estética: no hay un benchmark público fiable por sector en España (**débil**). Comparativas de agencias citan 3-10 % en webs con reserva online visible (verificar).
- Ecommerce general: ~1-3 % (verificar con fuentes actuales).
- Conclusión: **el benchmark útil es tu propia línea base**; mejorar del 2 % al 3 % es +50 % de clientes por web.

## 11. Dashboard simple para el dueño

- **Looker Studio** (gratis): conectores nativos GA4 y Search Console; GBP vía exportación manual a Google Sheets o conectores de pago. Plausible/Umami tienen panel compartible por enlace público/privado (suele bastar).
- Una página, **mensual**, con comparación vs. mes anterior y vs. mismo mes del año pasado:

| Cifra | Fuente |
|---|---|
| Contactos desde la web (llamadas + WhatsApp + reservas + formularios) | Analítica |
| Reservas online completadas | Software de reservas |
| Visitas y de dónde vienen (top 4 canales) | Analítica |
| Llamadas y rutas desde Google Maps | GBP |
| Clics desde Google (sin marca) | Search Console |
| Reseñas nuevas y nota media | GBP |

- Añade **3 líneas de texto**: qué pasó, por qué (hipótesis), qué haremos el mes que viene.
- Anota cambios de web, campañas y festivos (anotaciones en el informe o en una hoja) para interpretar picos.

## 12. Errores frecuentes

- Instalar GA4 "a pelo" en el `<head>` antes del banner (multa AEPD típica; ver 08 §11).
- Contar el clic en `tel:` desde escritorio como llamada: segmenta por dispositivo.
- Duplicar eventos (GTM + gtag + plugin a la vez): revisar en DebugView que cada clic sale una vez.
- Marcar `page_view` o `scroll` como evento clave: infla la conversión y no significa nada.
- UTMs con mayúsculas mezcladas (`Instagram` vs `instagram`): GA4 los separa.
- Juzgar un cambio con 1 semana de datos o con menos de ~100 conversiones por periodo.
- No medir la reserva final porque está en otro dominio: pide el informe al proveedor.

---

## Checklist final

- [ ] Conversión principal y microconversiones definidas y documentadas
- [ ] Analítica elegida: sin cookies (sin banner) o GA4 con CMP + Consent Mode v2 básico (`default: denied`)
- [ ] Eventos: `click_telefono`, `click_whatsapp`, `click_como_llegar`, `click_reservar`, `generate_lead`/`reserva_completada`
- [ ] Eventos marcados como **eventos clave** en GA4 (u objetivos en Plausible/Umami/Matomo)
- [ ] Dimensión `ubicacion` del botón registrada
- [ ] Retención GA4 a 14 meses; IP del local excluida; Search Console vinculada
- [ ] Search Console verificada (propiedad de dominio) y sitemap enviado
- [ ] Enlace de GBP con UTM; exportación mensual del rendimiento de GBP
- [ ] Hoja de convención de UTMs; QR con URL corta redirigible por soporte
- [ ] Clarity/Hotjar solo tras consentimiento (`consentv2`), enmascarado activo, páginas sensibles excluidas
- [ ] Política de cookies/privacidad actualizada con cada herramienta (y DPA con proveedores)
- [ ] Línea base 4-8 semanas antes de cambios grandes
- [ ] Backlog de hipótesis priorizado (ICE/PIE); 1-2 cambios a la vez
- [ ] Dashboard mensual de 1 página con 5-6 cifras y 3 líneas de conclusiones
- [ ] Probar en móvil real que cada evento aparece (DebugView de GA4 / panel en tiempo real)

## Fuentes (consultadas dic-2026)

- Google Analytics — Eventos y eventos clave: https://support.google.com/analytics/answer/13965727 ; marcar eventos clave: https://support.google.com/analytics/answer/13128484
- Cambio "conversions → key events": https://searchengineland.com/ga4-conversions-key-events-game-changer-439671
- Consent Mode (Google Developers): https://developers.google.com/tag-platform/security/concepts/consent-mode ; Google Ads: https://support.google.com/google-ads/answer/10000067
- Básico vs. avanzado: https://cookie-script.com/blog/basic-advanced-google-consent-mode-v2 ; umbral de modelado (curso Cookiebot): https://cookiebot.com/en/wp-content/uploads/sites/7/2024/07/Key-Takeaways-Unit-2-Consent-Mode-V2-Course.pdf
- AEPD — Guía cookies medición de audiencia (2024) y nota de prensa: https://www.aepd.es/es/prensa-y-comunicacion/notas-de-prensa/la-aepd-presenta-junto-la-industria-una-guia-sobre-el-uso-de ; Guía cookies analíticas externas: https://www.aepd.es/guias/guia-cookies-analiticas-externas.pdf ; Orientaciones analítica web AAPP: https://www.aepd.es/guias/orientaciones-analitica-web-aapp.pdf
- Plausible (sin cookies): https://plausible.io/cookieless-web-analytics ; evaluación legal (no independiente): https://plausible.io/blog/legal-assessment-gdpr-eprivacy
- Comparativas: https://posthog.com/blog/best-gdpr-compliant-analytics-tools ; https://themeisle.com/blog/privacy-friendly-analytics-wordpress/
- Search Console — filtro de marca: https://developers.google.com/search/blog/2025/11/search-console-branded-filter ; grupos de consultas: https://developers.google.com/search/blog/2025/10/search-console-query-groups ; Insights: https://support.google.com/webmasters/answer/16308503
- Google Business Profile — rendimiento: https://support.google.com/business/answer/9918094 ; BrightLocal: https://www.brightlocal.com/learn/google-business-profile/reporting/google-business-profile-insights/
- Microsoft Clarity — Consent API v2: https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-consent-api-v2 ; gestión de consentimiento: https://learn.microsoft.com/en-us/clarity/setup-and-installation/consent-management ; resumen: https://www.cookieyes.com/knowledge-base/cookie-consent/microsoft-clarity-consentv2-eea-uk-tracking/
- Unbounce Conversion Benchmark Report: https://unbounce.com/conversion-benchmark-report/ ; resumen 2024: https://marketingprofs.com/charts/2024/52374/landing-page-conversion-benchmarks
- Tamaño de muestra A/B: https://www.evanmiller.org/ab-testing/sample-size.html
- Nota: iubenda.com no fue accesible desde este entorno; sus resúmenes de la guía AEPD no se consultaron directamente.
