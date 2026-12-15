# 13 · Integraciones de terceros: reservas, pagos, tienda, facturación, mensajería y delivery (España, dic-2026)

> Complementa a 04 (rendimiento), 06-07 (sectores) y 08 (legal/cookies). Aquí: **qué conectar, cuánto cuesta, cómo incrustarlo sin romper la web**.
> Precios orientativos, sin IVA, recogidos de webs oficiales y comparadores en 2025-2026. Cambian a menudo: lo marcado "(verificar)" debe confirmarse antes de presupuestar.

## 1. Principios generales (leer primero)

1. **Enlace > popup > iframe > script inyectado**: elegir la opción más ligera que cumpla el objetivo. Un botón "Reservar" que abre la página del proveedor cuesta 0 KB y 0 cookies en tu web.
2. **Un solo sistema de reservas por negocio**: conectar varios marketplaces sin sincronizar agenda = dobles reservas. Si hay marketplace + web, la web debe usar el widget del mismo software.
3. **Nunca cargar terceros en el `<head>` ni antes del consentimiento** si ponen cookies no técnicas (chat, píxeles, vídeos, mapas). Ver patrón *facade* en §11.
4. **El canal propio no paga comisión**: los marketplaces (Treatwell, Booksy Boost, Fresha, TheFork, Glovo) cobran por cliente/comensal/pedido. La web debe empujar a reservar/pedir por el canal propio (enlace directo, código QR en local, WhatsApp).
5. **Los datos del cliente**: con marketplace, el cliente "es" en parte de la plataforma. Con software propio (o widget del SaaS en modo "solo agenda") la base de datos es tuya → newsletters, fidelización.
6. **Informar en la política de privacidad y de cookies** de cada proveedor que trate datos (encargado del tratamiento) y de las transferencias fuera del EEE (Calendly, Cal.com, Mailchimp → EE. UU., marco DPF).

## 2. Reservas por sector

### 2.1 Restauración

| Herramienta | Modelo de coste | Integración web | Notas |
|---|---|---|---|
| **CoverManager** | Cuota mensual por local, precio a consultar; extras por SMS y % en prepagos (verificar) | Widget JS / iframe / enlace a página de reservas | Referente en alta restauración en España; gestión de no-shows con tarjeta en garantía |
| **TheFork Manager** | Software desde ~39 €/mes (verificar); **comisión por comensal** que llega desde el marketplace TheFork (≈1,5-5 €/cubierto según comparadores, no publicada) | Widget/botón "Reservar" y enlace; reservas desde la propia web sin comisión de red (verificar) | Visibilidad fuerte; promociones -30/-50 % erosionan margen |
| **Zenchef, Dish (Hostelería), Qamarero, Restoo** | Cuota fija por local, sin comisión por cubierto (en general) | Widget / iframe / enlace | Alternativas sin comisión |
| **Reservar con Google** | Gratis para el negocio; requiere un proveedor *partner* conectado | Botón "Reservar" en Perfil de Empresa de Google y Maps | Activar desde el software de reservas (no se programa en la web) |

Reglas:
- Si el restaurante ya usa TheFork, pon en la web **su widget propio** (las reservas directas no deberían llevar comisión de red; comprobar contrato).
- Pide en el software: confirmación por email/SMS, recordatorio 24 h, lista de espera, **tarjeta en garantía** para grupos/fines de semana.
- Carta en HTML (no PDF) y botón "Reservar" fijo en móvil; ver 06-sectores.

### 2.2 Belleza y bienestar (peluquería, estética, barbería, uñas)

| Herramienta | Cuota | Comisión marketplace | Pagos | Integración |
|---|---|---|---|---|
| **Treatwell** | Mensual no publicada (≈ desde 29 €? verificar); contrato 12 meses habitual | **25 % sobre la 1.ª reserva** de cada cliente nuevo del marketplace (España); repetidas 0 % | ~2 % por pago online | Widget "Reservar" / enlace a ficha; Reservar con Google (verificar) |
| **Booksy** | ≈34,99 €/mes + 8 €/miembro extra (verificar) | **Boost** opcional: 30 % de la 1.ª visita de cliente nuevo (tope ~50 €, verificar) | ~2 % + 0,15 € pago móvil (verificar) | Botón/widget, enlace, **Reservar con Google** (anunciado por Booksy España) |
| **Fresha** | ≈19,95 $/mes autónomo; ≈14,95 $/miembro en equipo (verificar en EUR) | **20 % (mín. ~6) sobre la 1.ª cita** de cliente nuevo del marketplace | ~2,3-2,8 % + 0,20 (verificar) | Botón "Reservar" (script), enlace, Reservar con Google (verificar) |
| **Software sin marketplace** (Bewe, Koibox, Flowww, SimplyBook) | 20-80 €/mes | 0 % | Según pasarela | Widget/iframe/enlace |

Reglas:
- Para un salón pequeño: **Booksy o Fresha como agenda + botón en la web enlazando a la página de reserva** (sin iframe) suele bastar.
- Desactivar en lo posible la "captación de nuevos clientes" del marketplace cuando el cliente llega desde tu web/Instagram (las plataformas suelen distinguir por enlace directo; comprobar).
- Mostrar en la web precios y duración de servicios aunque se reserve fuera (SEO + confianza).

### 2.3 Salud (clínicas, fisioterapia, psicología, dentistas)

| Herramienta | Coste | Integración |
|---|---|---|
| **Doctoralia Pro** | Planes ≈69-129 €/mes según plan (fuentes no coinciden, verificar); comisión en pagos online no publicada | Widget "Pedir cita" (script), enlace a perfil, botón de opiniones |
| **Top Doctors, Clinic Cloud, Doctoralia/Docplanner** | Variable | Widget / enlace |
| **Calendly/Cal.com** | Ver 2.4 | Solo si no hay datos clínicos en el formulario |

- Datos de salud = **categoría especial (art. 9 RGPD)**: no pedir motivos de consulta detallados en formularios genéricos; usar el software sanitario con contrato de encargado y servidores UE.
- Perfil de Doctoralia: renovación anual con aviso de baja 30-60 días (verificar en contrato).

### 2.4 Generalistas (servicios profesionales, academias, asesorías, talleres)

| Herramienta | Plan gratuito | De pago (aprox.) | Embed | Observaciones |
|---|---|---|---|---|
| **Calendly** | 1 tipo de evento, 1 calendario, embed web | ~10 $/usuario/mes (Standard, anual) | Inline, popup widget, popup texto | Muy pesado si se carga inline (~varios cientos de KB JS) |
| **Cal.com** | 1 usuario, eventos ilimitados | ~12-16 $/usuario/mes equipos (verificar) | Inline, floating button, element-click | Autoalojable (licencia: verificar cambio 2026) |
| **SimplyBook.me** | Hasta 50 reservas/mes, 1 proveedor | Basic 100 / Standard 500 / Premium 2.000 reservas | Widget iframe, botón, página propia | Cobro con Stripe/PayPal, bonos y paquetes |
| **Google Calendar (agenda de citas)** | Requiere Workspace de pago para funciones completas | Incluido en Workspace | Enlace/botón | Opción barata si ya hay Workspace |

## 3. Formas de integrar una reserva

| Método | Peso en tu web | Cookies en tu dominio | UX | Cuándo |
|---|---|---|---|---|
| **Enlace** (`<a href>` a la página del proveedor) | 0 | Ninguna | Sale de la web (nueva pestaña opcional) | Por defecto en webs pequeñas |
| **Popup al clic** (script cargado al pulsar) | 0 hasta el clic | Tras clic | Se queda en la web | Equilibrio ideal |
| **Iframe inline** | Alto (carga todo al entrar) | Cookies de terceros del iframe | Integrado | Página "/reservar" dedicada, con `loading="lazy"` |
| **Script widget en todas las páginas** | Alto y bloqueante | Sí | Botón flotante | Evitar salvo que se cargue diferido |
| **Reservar con Google** | 0 | — | Reserva desde Maps/Búsqueda | Siempre que el proveedor lo ofrezca |
| **Enlace de reserva en Perfil de Empresa** | 0 | — | Botón "Reservar"/"Pedir" en Google | Gratis, sin partner: pegar la URL del proveedor |

Snippet: popup de Calendly cargado solo al clic.
```html
<button id="reservar" data-url="https://calendly.com/negocio/cita">Reservar cita</button>
<script>
document.getElementById('reservar').addEventListener('click', async e => {
  const url = e.currentTarget.dataset.url;
  if (!window.Calendly) {
    const l = document.createElement('link'); l.rel='stylesheet';
    l.href='https://assets.calendly.com/assets/external/widget.css'; document.head.append(l);
    await new Promise(r => { const s=document.createElement('script');
      s.src='https://assets.calendly.com/assets/external/widget.js'; s.onload=r; document.head.append(s); });
  }
  Calendly.initPopupWidget({ url });
}, { once:false });
</script>
<noscript><a href="https://calendly.com/negocio/cita">Reservar cita</a></noscript>
```
Iframe en página dedicada: `<iframe src="…" title="Reserva online" loading="lazy" width="100%" height="900" style="border:0"></iframe>` y siempre un enlace alternativo debajo.

## 4. Pagos

| Pasarela | Comisión orientativa | Alta/cuota | Bizum | Integración | Ideal para |
|---|---|---|---|---|---|
| **Stripe** | 1,5 % + 0,25 € tarjetas estándar EEE; 2,5 % + 0,25 € Reino Unido/internacional | 0 € | Sí (Stripe ofrece Bizum en España; tarifa: verificar) | Payment Links, Checkout, Payment Element, plugins WooCommerce | Señales, bonos, cursos, pagos sueltos sin programar |
| **Redsys (TPV virtual bancario)** | Negociada con el banco; ej. ~1,1 % tarjetas nacionales/Bizum (BBVA, verificar) | Alta ~0-100 €, cuota 0-6 €/mes según banco | Sí (vía TPV virtual) | Redirección/inSite; plugins WooCommerce/PrestaShop | Volumen medio-alto, comercio con banco de confianza |
| **PayPal** | ~2,9 % + 0,35 € nacional (verificar) | 0 € | No | Botones JS, plugins | Público mayor/internacional; añadir como segunda opción |
| **SumUp** | Online ~2,5 % (verificar); TPV físico ~1,5 % | 0 € cuota | Sí en algunos productos (verificar) | Enlaces de pago, tienda SumUp | Negocio que ya usa datáfono SumUp |
| **Bizum "a pelo"** (móvil personal) | — | — | — | — | **No** para negocio: sin conciliación ni factura; usar Bizum para comercios |

Reglas:
- **Pago o señal en la reserva** reduce no-shows: tarjeta en garantía o depósito 10-20 € (informar en condiciones y en el email de confirmación).
- **Stripe Payment Links** = la forma más rápida de cobrar en una web estática: enlace/QR, sin código, admite Bizum/Apple Pay/Google Pay si se activan en el dashboard.
- El formulario de pago debe estar **alojado por la pasarela** (Checkout/redirección/iframe del proveedor) → la web queda fuera del alcance PCI más exigente (SAQ A).
- SCA/PSD2: 3-D Secure obligatorio en la UE; ya lo gestionan las pasarelas.
- Los scripts de Stripe (`js.stripe.com`) instalan cookies antifraude consideradas necesarias para el pago; cargarlos **solo en la página de pago**, no en todo el sitio.

## 5. Tienda online

| Opción | Coste aproximado | Cuándo |
|---|---|---|
| **Stripe Payment Links / Checkout** | Solo comisión | <10 productos, bonos, señales, entradas |
| **Shopify Buy Button** | Requiere plan Shopify; el plan **Starter (~5 $/mes) ya no se ofrece a tiendas nuevas** (verificar) y Lite desapareció en 2022 | Añadir unos productos a una web existente |
| **Shopify Basic** | ~27-36 €/mes + comisión de pago | Tienda completa sin mantenimiento técnico |
| **WooCommerce** | Plugin gratis + hosting WordPress, plugins Redsys/Stripe, mantenimiento | Ya hay WordPress, control total |
| **Tienda del propio SaaS** (Booksy, Fresha, SumUp, Square) | Incluida | Venta de productos/bonos ligada a la agenda |

Regla: no montar una tienda completa si el catálogo es <10 artículos o el producto es "reserva + señal". Con tienda real: condiciones de venta, derecho de desistimiento 14 días (bienes; excepciones en servicios con fecha), gastos de envío visibles (ver 08-legal).

## 6. Bonos regalo y tarjetas regalo

- **Formas**: (a) tarjeta regalo del software de reservas (Fresha, Booksy, Treatwell, SimplyBook: canje automático en la agenda); (b) Stripe Payment Link + PDF/email con código; (c) WooCommerce + plugin "Gift Cards".
- Reglas: fecha de caducidad clara (habitual 12 meses; informar antes de la compra), servicio/importe canjeable, si es transferible, política de no reembolso **compatible con la normativa de consumo** (verificar con asesor).
- Fiscalidad: un **bono polivalente** (canjeable por varios servicios con distintos tipos de IVA) no devenga IVA hasta el canje; uno **univalente** (servicio concreto) tributa al venderlo (art. 75 LIVA tras Directiva 2016/1065, verificar con gestoría).
- Marketing: página `/bonos-regalo` indexable; picos en Navidad, San Valentín, Día de la Madre.

## 7. Facturación: Verifactu y factura electrónica

| Norma | Qué exige | Fecha (estado dic-2026) |
|---|---|---|
| **Ley 11/2021 antifraude + RD 1007/2023 (Reglamento SIF / Verifactu)** | El software de facturación debe garantizar integridad, trazabilidad e inalterabilidad; QR en la factura; opción de remitir cada registro a la AEAT ("VERI*FACTU") | RDL 15/2025 fijó **1-1-2027 sociedades y 1-7-2027 resto**; Hacienda **anunció el 5-10-2026 un nuevo aplazamiento a octubre de 2028** pendiente de norma en BOE (**verificar**) |
| **Ley 18/2022 "Crea y Crece" + RD 238/2026** | Factura electrónica obligatoria entre empresas/profesionales (B2B) | Calendario anunciado: oct-2027 (>8 M€) y oct-2028 resto (**verificar**) |
| **TicketBAI / Batuz** (País Vasco) y Navarra | Régimen foral propio | Ya vigente; Verifactu no aplica allí |

Implicaciones para la web:
- La web/tienda **no es** el sistema de facturación: los pedidos de Shopify/WooCommerce/Stripe deben acabar en un software de facturación **adaptado a Verifactu** (Holded, Quipu, Billin, Sage, Alegra, el TPV de hostelería…) por integración o exportación.
- Plugins de facturas de WooCommerce que generan PDF **no bastan** salvo que el proveedor declare conformidad con el RD 1007/2023.
- Los SaaS de reservas con TPV (Booksy, Fresha, Treatwell, Koibox) deben certificar que su módulo de cobro/ticket cumple; preguntarlo por escrito.
- Sanción prevista por usar software no conforme: hasta **50.000 €** por ejercicio (verificar vigencia); el aplazamiento no reduce la obligación.
- Quedan fuera quienes llevan el SII y, en general, actividades sin obligación de facturar (algunos módulos/recargo de equivalencia: verificar con gestoría).

## 8. WhatsApp Business

| Nivel | Coste | Uso |
|---|---|---|
| **Enlace `wa.me`** | 0 € | Botón "Escríbenos por WhatsApp" con mensaje prerrellenado |
| **App WhatsApp Business** | 0 € | Perfil de empresa, horario, respuestas rápidas, **catálogo** (productos/servicios con precio), etiquetas, mensaje de ausencia; 1 número, pocos dispositivos |
| **WhatsApp Business Platform (API)** vía BSP (Brevo, Twilio, 360dialog, Wati…) | Desde 1-7-2025 Meta cobra **por plantilla entregada**: marketing (más caro), utilidad (gratis dentro de la ventana de 24 h), autenticación; servicio gratis respondiendo al cliente. Cuota del BSP aparte | Recordatorios de cita automáticos, chatbot, varios agentes, integración CRM |

Snippet:
```html
<a href="https://wa.me/34600000000?text=Hola%2C%20quiero%20reservar%20una%20cita"
   rel="noopener" aria-label="Escribir por WhatsApp">WhatsApp</a>
```
Reglas: número en formato internacional sin `+`, espacios ni ceros; texto con `encodeURIComponent`. No usar widgets flotantes de terceros (cargan JS y cookies): un `<a>` con SVG inline basta. Mensajes de marketing por WhatsApp requieren **consentimiento previo específico** (LSSI/RGPD). En escritorio `wa.me` abre WhatsApp Web.

## 9. Chat y chatbots

| Opción | Peso/cookies | Comentario |
|---|---|---|
| Enlace WhatsApp / teléfono `tel:` | 0 | Suficiente para el 90 % de pequeños negocios |
| Tidio, Crisp, Tawk.to, Intercom | 150-600 KB JS, cookies de terceros, a veces trackers | Cargar con facade (botón falso que carga el chat al clic) |
| Chatbot IA (propio o SaaS) | Variable | Informar de que es un bot (AI Act, obligación de transparencia desde ago-2026, verificar alcance); no dar precios/horarios distintos de la web; derivar a humano |

Regla: un chat sin nadie que responda en <5 min empeora la conversión; mejor FAQ + WhatsApp con horario visible.

## 10. Newsletter y email marketing

| Herramienta | Plan gratuito (aprox., cambian a menudo) | Fuerte en | Servidores |
|---|---|---|---|
| **Mailchimp** | ~250-500 contactos, ~500-1.000 envíos/mes, sin automatizaciones (verificar) | Marca conocida, integraciones | EE. UU. (DPF) |
| **Brevo** (ex-Sendinblue) | 300 emails/día; contactos: límites cambiados a finales de 2025 (verificar) | SMS, WhatsApp, transaccional, empresa europea | UE |
| **MailerLite** | ~500-1.000 suscriptores, ~12.000 envíos/mes (verificar) | Sencillez, landing y formularios ligeros | UE/EE. UU. (verificar) |

**Doble opt-in** (recomendado, prácticamente obligatorio para probar el consentimiento):
1. Formulario: email + casilla **no premarcada** "Quiero recibir novedades y ofertas" + enlace a privacidad + capa informativa (responsable, finalidad, base, derechos).
2. Email de confirmación → el alta solo se completa al clicar.
3. Guardar fecha, IP y texto aceptado (prueba del consentimiento, art. 7 RGPD).
4. Baja en un clic en cada envío (art. 21-22 LSSI). Excepción de cliente previo (productos similares) solo si se ofreció oponerse al recoger el email.
- Integración ligera: formulario HTML propio que hace `POST` al endpoint del proveedor o a una función serverless → **sin cargar su JS** ni sus cookies. Evitar popups de suscripción en la primera visita en móvil (penaliza UX y Google intersticiales).

## 11. Pedidos y delivery (restauración, panaderías, comercio)

| Canal | Comisión orientativa | Ventaja | Inconveniente |
|---|---|---|---|
| **Glovo** | 15-30 %, hasta ~35 % con reparto incluido | Mayor red en España | Margen, precios inflados |
| **Uber Eats** | ~30 % (menos con exclusividad o reparto propio) | Público urbano | Igual |
| **Just Eat** | ~14-25 %; ~13 % solo marketplace con reparto propio (+cuota/fijo por pedido) | Comisión base menor | Cuotas fijas |
| **Pedidos propios** (Qamarero, Last.app, Cheerfy, Flipdish, menú QR + Stripe) | Cuota fija + pasarela (~1,5-3 %) | Datos del cliente, sin comisión de plataforma | Reparto y marketing propios |

Reglas: en la web, botón principal **"Pide aquí (precio mejor / recogida en local)"** al canal propio y enlaces secundarios a plataformas. Los precios en plataformas suelen subirse un 10-20 %; la web puede anunciar "mejor precio en web". Enlazar el canal propio desde el Perfil de Empresa de Google ("Pedir online").

## 12. Impacto en rendimiento y cookies (resumen)

| Integración | Peso típico si se carga al inicio | Cookies no técnicas | Estrategia |
|---|---|---|---|
| Widget reservas (Calendly, Cal, Booksy, Fresha) | 200-800 KB JS + iframe | Sí (analítica del proveedor) | Enlace o popup al clic |
| Google Maps embed | ~500 KB-1 MB, muchas peticiones | Sí | Imagen estática + enlace "Cómo llegar"; iframe tras clic/consentimiento |
| YouTube | ~500 KB-1 MB | Sí (usar `youtube-nocookie.com` igualmente tras consentimiento) | `lite-youtube` / miniatura facade |
| Chat (Tidio, Tawk…) | 150-600 KB | Sí | Facade al clic |
| Instagram feed / widgets sociales | 300 KB-1 MB | Sí | Capturas estáticas enlazadas o build-time |
| Stripe.js | ~100 KB | Antifraude (necesarias) | Solo en página de pago |
| PayPal botones | ~150-300 KB | Sí | Solo en checkout |
| Píxeles (Meta, TikTok) | 50-150 KB | Sí | Solo tras consentimiento de marketing |
| Enlace `wa.me`, `tel:`, `mailto:` | 0 | No | Siempre |

Patrón facade + consentimiento:
```html
<div class="facade" data-src="https://www.google.com/maps/embed?pb=…" data-consent="preferencias">
  <img src="/img/mapa-estatico.webp" alt="Mapa: Calle Mayor 1, Madrid" width="800" height="450" loading="lazy">
  <button>Cargar mapa interactivo (Google, usa cookies)</button>
  <a href="https://maps.app.goo.gl/xxxx">Abrir en Google Maps</a>
</div>
<script>
document.querySelectorAll('.facade button').forEach(b => b.addEventListener('click', () => {
  const box = b.closest('.facade'), f = document.createElement('iframe');
  Object.assign(f, { src: box.dataset.src, title: 'Mapa', loading: 'lazy', width: 800, height: 450 });
  f.style.border = 0; box.replaceChildren(f);
}));
// Si el CMP ya registró consentimiento para la categoría, cargar automáticamente:
// window.addEventListener('consent:preferencias', () => document.querySelectorAll('.facade button').forEach(b=>b.click()));
</script>
```
Reglas técnicas:
- Scripts de terceros con `type="text/plain" data-category="…"` (gestores tipo CookieConsent/Klaro) y activación tras aceptar; **rechazar debe ser tan fácil como aceptar** (ver 08).
- `defer`/inyección al clic; nunca `document.write`; `preconnect` solo al dominio que se va a usar seguro (ej. pasarela en checkout).
- Reservar espacio (width/height o `aspect-ratio`) para iframes y botones flotantes → CLS 0.
- Medir antes/después con Lighthouse/PageSpeed: una integración no debe empeorar LCP >200 ms ni INP en móvil.
- Siempre fallback: si el widget falla o JS está bloqueado, enlace visible + teléfono.

## 13. Recomendación por tipo de negocio (punto de partida)

| Negocio | Reservas | Pagos | Extras |
|---|---|---|---|
| Peluquería/estética pequeña | Booksy o Fresha (agenda) + botón-enlace en web + Reservar con Google | Señal vía la propia app o Stripe | Bonos regalo de la app, WhatsApp `wa.me`, newsletter Brevo/MailerLite |
| Restaurante | CoverManager / Zenchef / TheFork Manager (widget propio) | Tarjeta en garantía del software | Pedidos propios + plataformas secundarias; carta HTML |
| Clínica / consulta | Doctoralia o software clínico | TPV del software | Formularios mínimos (datos de salud) |
| Profesional / formación | Cal.com o Calendly (popup al clic) | Stripe Payment Links | Newsletter con doble opt-in |
| Comercio con <10 productos | — | Stripe Payment Links / Bizum vía Redsys | Facturación Verifactu-ready |

## Checklist final

- [ ] ¿Un solo sistema de agenda sincronizado (sin dobles reservas)?
- [ ] ¿Botón "Reservar/Pedir" visible en móvil, con enlace de respaldo y teléfono?
- [ ] ¿La integración es enlace o popup al clic, no script global en `<head>`?
- [ ] ¿Reservar con Google / enlace de reserva activo en el Perfil de Empresa?
- [ ] ¿Comisiones de marketplace calculadas por cliente nuevo y canal propio priorizado?
- [ ] ¿Señal o tarjeta en garantía configurada y explicada en las condiciones?
- [ ] ¿Pago alojado por la pasarela (Checkout/Payment Link/redirección)? ¿Bizum disponible?
- [ ] ¿Ventas conectadas a un software de facturación conforme a Verifactu (fecha vigente comprobada en BOE/AEAT)?
- [ ] ¿Bonos regalo con caducidad, condiciones y tratamiento de IVA definido?
- [ ] ¿WhatsApp como enlace `wa.me` (sin widget de terceros)? ¿Consentimiento para mensajes de marketing?
- [ ] ¿Newsletter con casilla no premarcada, doble opt-in y baja en un clic?
- [ ] ¿Mapas, vídeos, chat y píxeles bloqueados hasta consentimiento, con facade?
- [ ] ¿Proveedores listados en privacidad/cookies como encargados, con transferencias internacionales?
- [ ] ¿Lighthouse móvil sin regresión tras añadir cada integración (LCP, INP, CLS)?

## Fuentes

- Treatwell precios partners: https://www.treatwell.es/partners/precios/
- Treatwell condiciones profesionales: https://www.treatwell.es/info/terminos-y-condiciones-para-profesionales/
- Booksy España precios: https://biz.booksy.com/es-es/precios · Boost: https://biz.booksy.com/es-es/funcionalidades/boost
- Booksy precio (tercero): https://koalendar.com/es/blog/precios-booksy
- Fresha pricing: https://fresha.com/pricing · análisis: https://glossgenius.com/blog/fresha-pricing
- Comparativa Treatwell vs Booksy: https://pabau.com/es/blog/treatwell-vs-booksy/
- Doctoralia Pro precios (tercero): https://pabau.com/es/blog/precios-de-doctoralia-pro/
- Software reservas restaurante 2026: https://hackceleration.com/es/labs/mejor/software-reservas-restaurante
- CoverManager vs TheFork: https://www.covermanager.com/es/covermanager-vs-thefork
- Calendly/Cal.com embed: https://cal.com/blog/best-embed-scheduling-widget · https://www.zoho.com/bookings/explore/calendly-pricing-plans.html
- Stripe tarifas España: https://stripe.com/es/pricing · Bizum en Stripe: https://stripe.com/es/payment-method/bizum
- Redsys TPV virtual: https://sincomisiones.org/tpv-virtual/tpv-virtual-redsys · Bizum BBVA: https://www.bbva.com/es/es/empresas/guia-para-cobrar-con-bizum-en-tu-negocio-soluciones-de-bbva-para-tienda-fisica-online-y-venta-a-distancia/
- Shopify Starter: https://help.shopify.com/en/manual/intro-to-shopify/pricing-plans/plans-features/shopify-starter-plan · https://getkanal.com/blog/shopify-starter-plan
- Verifactu aplazamiento 2028: https://www.fieldfisher.com/es-es/locations/espana/actualidad/verifactu-aplazamiento-octubre-2028 · https://www.xataka.com/legislacion-y-derechos/hacienda-vuelve-a-retrasar-verifactu-da-a-empresas-autonomos-octubre-2028-para-adaptarse
- Verifactu RDL 15/2025: https://www.infoautonomos.com/blog/verifactu-cuando-es-obligatorio-a-quien-afecta/
- WhatsApp precios por mensaje: https://respond.io/es/help/whatsapp/whatsapp-pricing · https://help.sleekflow.io/es_/whatsapp/pricing
- Comisiones delivery: https://qamarero.com/blog/comisiones-delivery-cuanto-cobran-realmente-las-plataformas/
- Email marketing gratuito: https://www.emailtooltester.com/es/opiniones/mailchimp/precios/ · https://mailtrap.io/es/blog/free-email-marketing-platforms/
- Facade/terceros (web.dev): https://web.dev/articles/third-party-facades
