# 12 · Puesta en producción: dominio, hosting, email, seguridad y traspaso (España, dic-2026)

> Complementa a **04** (rendimiento, cabeceras básicas, EAA técnica) y **08** (textos legales, cookies, RGPD de formularios). Aquí: **decisiones de infraestructura, costes, configuración y entrega al cliente**. Precios orientativos, IVA no incluido salvo indicación; las promociones de primer año cambian a menudo → comparar siempre **precio de renovación**.

## 10 reglas clave

1. **El dominio, a nombre del cliente** (titular = empresa/autónomo del cliente, email de contacto suyo). Tú, como mucho, contacto técnico.
2. **Separar piezas**: registrador ≠ DNS ≠ hosting ≠ email. Si una falla o se cambia, las demás siguen.
3. Web informativa de pequeño negocio → **estática en CDN gratuito** (Cloudflare) salvo que el cliente necesite editar mucho él solo → entonces CMS.
4. Nunca planes gratuitos con prohibición de uso comercial (Vercel Hobby, GitHub Pages para negocio transaccional).
5. **Email profesional fuera del hosting compartido** (Workspace/Zoho/M365) y con **SPF + DKIM + DMARC** desde el día 1.
6. HTTPS con renovación **automática**: los certificados duran cada vez menos (200 días desde 03-2026, 47 en 2029).
7. Formularios: proveedor con **anti-spam** (honeypot + Turnstile) y, si es posible, datos en UE.
8. Copias de seguridad **fuera** del proveedor principal y **probadas** (restaurar al menos una vez).
9. Inventario de proveedores fuera de UE → mencionarlos en la política de privacidad (transferencias internacionales).
10. Traspaso con **documento de accesos + gestor de contraseñas compartido + 2FA**, nunca contraseñas por WhatsApp/email.

---

## 1. Dominio

### .es vs .com (y otros)

| Criterio | .es | .com | .com.es / .eu / .salon, .beauty… |
|---|---|---|---|
| Percepción en España | Local, confianza, cliente español | Internacional, neutro | .com.es poco conocido; nuevos gTLD parecen spam a algunos usuarios |
| Precio renovación aprox. | 7–25 €/año según registrador | 10–20 €/año (mayorista Verisign subió a 10,97 $ el 1-11-2026) | .eu ~8–15 €; gTLD de nicho a menudo 30–60 € (verificar) |
| SEO local | Señal geográfica implícita (ccTLD) | Requiere señales locales (GBP, idioma, hreflang) | Sin ventaja |
| Requisitos | Cualquiera con interés/vínculo con España (verificar condiciones en dominios.es) | Ninguno | .eu: residencia/sede en UE/EEE |

**Regla:** negocio local en España → **.es como principal**; registrar también el **.com** si está libre (≈ 12 €/año) y redirigir 301 al .es para evitar que lo use otro (o un estafador para phishing).

### Registradores (agentes acreditados .es)

| Registrador | Notas |
|---|---|
| **DonDominio** (ES) | Barato, panel claro, DNS gratis, sin "upsells" agresivos. Muy usado por profesionales. |
| **Dinahosting / Arsys / IONOS** (ES) | Soporte en español; Arsys lista .es ~25 €/año (caro); IONOS barato el 1er año, renovaciones más altas. |
| **OVHcloud** (FR, UE) | .es ~7 € + IVA renovación; DNS incluido. |
| **Hostinger** | 1er año casi gratis (0,01 €), renovación ~10 €. Ojo a renovaciones. |
| **Cloudflare Registrar** | A precio de coste, pero **no admite .es** (verificar); útil para .com. |
| **Dominios.es (Red.es)** | Registro directo oficial, **más caro** y sin valor añadido. |

- Activar **bloqueo de transferencia** (en .com) y **renovación automática** con tarjeta del cliente; .es tiene breve periodo de gracia antes de suspensión (≈10 días según OVH, verificar).
- Datos de titular reales y actualizados (un .es puede cancelarse por datos falsos).
- Guardar el **código de autorización (EPP/authcode)** en el documento de traspaso.

### DNS: configuración tipo

| Registro | Ejemplo | Para qué |
|---|---|---|
| `A`/`AAAA` o `CNAME` (flattening) en raíz | según hosting | Web en `ejemplo.es` |
| `CNAME www` | → proveedor | Redirigir 301 `www` ↔ raíz (elegir UNA canónica) |
| `MX` | Google/Zoho/Microsoft | Correo |
| `TXT` SPF | `v=spf1 include:_spf.google.com ~all` | Autoriza servidores de envío |
| `TXT`/`CNAME` DKIM | `google._domainkey` | Firma del correo |
| `TXT _dmarc` | `v=DMARC1; p=none; rua=mailto:dmarc@ejemplo.es` | Política y informes |
| `TXT` verificación | Google Search Console, Meta… | Propiedad del dominio |
| `CAA` (opcional) | `0 issue "letsencrypt.org"` | Limita qué CA emite certificados |

- **DNS recomendado:** Cloudflare (gratis, rápido, DNSSEC con un clic). Alternativa: DNS del registrador. Activar **DNSSEC** si registrador y DNS lo soportan.
- TTL bajo (300 s) **antes** de una migración; subir después.
- Antes de cambiar nameservers, **copiar todos los registros existentes** (sobre todo MX): el error clásico es dejar al cliente sin correo.

---

## 2. Dónde alojar: estático vs compartido vs CMS

### 2.1 Hosting estático / CDN (para webs HTML/CSS/JS, Astro, Eleventy…)

| Servicio | Plan útil para negocio | Coste | Pros | Contras |
|---|---|---|---|---|
| **Cloudflare Workers Static Assets / Pages** | Free (uso comercial permitido) | 0 € | CDN global con PoP en Madrid, HTTPS auto, `_headers`, `_redirects`, Turnstile, analítica sin cookies | Formularios requieren Worker o servicio externo; empresa EE. UU. (DPF) |
| **Netlify** | Free (300 créditos/mes; deploy de producción = 15 créditos) / Personal 9 $ / Pro 20 $ | 0–20 $/mes | **Netlify Forms** gratis en planes de créditos, previews, `_headers` | Free limita a ~20 despliegues/mes; si se agotan créditos el sitio se pausa (verificar) |
| **Vercel** | **Pro 20 $/mes** (Hobby = solo uso personal/no comercial) | 20 $/mes | Excelente para Next.js | Caro para una web estática simple; Hobby prohibido para negocio |
| **GitHub Pages** | Gratis | 0 € | Simple, versionado | Sin cabeceras propias; **no permitido como hosting de negocio/e-commerce**; 1 GB, 100 GB/mes |
| **Bunny.net / Hetzner+Coolify** | Pago por uso | céntimos–5 €/mes | Empresas UE (SI/DE) → RGPD más sencillo | Más configuración |

### 2.2 Hosting compartido (PHP/WordPress), proveedores con soporte en España

| Proveedor | Precio orientativo | Notas |
|---|---|---|
| **Raiola Networks** (ES) | ~6–10 €/mes plan inicial (verificar) | Soporte en español muy valorado, servidores en UE, orientado a WordPress |
| **Webempresa / Dinahosting / SW Hosting** (ES) | ~5–15 €/mes | Datos en España/UE, soporte local |
| **SiteGround** (BG/UE) | Promo ~3–4 €/mes, **renovación ~18 €/mes** (verificar) | Rápido, buen panel; renovación muy superior |
| **Hostinger** (LT/UE) | Promo ~2–3 €/mes con 48 meses, renovación ~8–12 € | Barato; upsells; soporte por chat |

**Regla:** comparar a 3 años incluyendo renovación; exigir backups diarios, PHP actual, SSL gratuito y servidores en UE.

### 2.3 CMS / constructores

| Plataforma | Precio aprox. (plan con dominio propio) | Ideal cuando | Contras |
|---|---|---|---|
| **WordPress** (autoalojado) | Hosting 5–15 €/mes + plugins premium | Cliente edita blog/servicios; ecosistema enorme | Mantenimiento y seguridad (plugins = principal vector de ataque) |
| **Webflow** | Basic ~14 $/mes; CMS ~23–29 $/mes | Diseño a medida + CMS visual | Curva de aprendizaje, en $; e-commerce aparte |
| **Wix** | ~17 $/mes (Light); e-commerce desde ~29 $ | Cliente muy autónomo, presupuesto bajo | Rendimiento mediocre, difícil migrar (lock-in) |
| **Squarespace** | ~16 $/mes (desde ~11 € anual según fuente) | Plantillas elegantes, portfolio | Comisión 3 % en ventas planes básicos |
| **Framer** | Basic ~10 $/mes (planes reestructurados oct-2025) | Landing visual, animaciones | CMS limitado, en EE. UU. |

### ¿Qué elijo?

| Situación del cliente | Recomendación |
|---|---|
| Web informativa, cambios ocasionales que haces tú | **Estática + Cloudflare** (0 €/mes) + dominio .es |
| Quiere publicar novedades/precios él mismo, sin técnico | WordPress en hosting español gestionado, o Webflow/Squarespace |
| Quiere tienda online grande | Shopify/WooCommerce (fuera del alcance de este fichero) |
| Reservas online | No montar sistema propio: integrar Booksy/Treatwell/SimplyBook/Calendly vía enlace o embed |
| Presupuesto cero y nadie mantiene | Estática (no tiene nada que actualizar ni hackear) |

---

## 3. Email profesional

| Servicio | Precio 2025-26 | Datos / notas |
|---|---|---|
| **Google Workspace Business Starter** | **6,80 €/usuario/mes anual; 8,10 € flexible** (subida 17-03-2025 por Gemini) | Gmail familiar; regiones de datos solo en planes superiores (verificar) |
| **Microsoft 365 Business Basic** | ~5,60–6 €/usuario/mes; **subida anunciada 1-07-2026** (~+1 €, verificar importe) | Outlook + Teams; Data Boundary UE |
| **Zoho Mail Lite** | ~1 $/usuario/mes (anual); **Free** hasta 5 usuarios, 5 GB, 1 dominio, sin IMAP | Centro de datos UE (zoho.eu); free no disponible en todos los DC (verificar) |
| Correo del hosting compartido | Incluido | Peor entregabilidad, buzones pequeños, se pierde al cambiar de hosting |
| Proton Mail / Tuta / Mailbox.org | ~4–7 €/mes | Proveedores UE/CH orientados a privacidad |

**Regla:** 1–2 buzones + alias (`citas@`, `info@` → mismo buzón) bastan para un salón. No crear buzón por empleado si no hace falta (cuesta por usuario).

### SPF, DKIM, DMARC (obligatorio de facto)

- Desde 2024 Gmail/Yahoo y desde **05-05-2025 Outlook.com** exigen autenticación; a los remitentes masivos (>5.000/día) SPF+DKIM+DMARC alineados; a los pequeños, al menos SPF o DKIM. Desde nov-2025 Google rechaza (550) en vez de solo filtrar.
- **SPF:** un único registro TXT `v=spf1 … ~all`; incluir TODO lo que envía en nombre del dominio (Workspace, Brevo/Mailchimp, la web si envía correos, el software de reservas). Máximo **10 consultas DNS**.
- **DKIM:** activarlo en el panel del proveedor (clave 2048 bits) y en cada herramienta de envío (newsletter, reservas).
- **DMARC:** empezar `p=none` con `rua` → revisar informes 2–4 semanas (EasyDMARC/Postmark DMARC gratuitos) → `p=quarantine` → `p=reject`.
- Dominio que **no envía correo** (p. ej. el .com de redirección): `v=spf1 -all` y `v=DMARC1; p=reject;` para evitar suplantación.
- Verificar con mail-tester.com, MXToolbox, `dig TXT _dmarc.ejemplo.es`.

---

## 4. HTTPS y cabeceras de seguridad

- Certificado gratuito automático (Let's Encrypt / CDN). Calendario CA/B Forum: **máx. 200 días desde 15-03-2026, 100 días en 2027, 47 días en 2029**. Let's Encrypt: 64 días en feb-2027 y 45 días en feb-2028; ya no envía emails de caducidad → **renovación automática obligatoria** y monitorizar.
- Una sola URL canónica (`https://ejemplo.es` o `https://www.ejemplo.es`), resto 301.
- Cabeceras (detalle en 04 §11). Plantilla para `_headers` (Cloudflare/Netlify):

```
/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; script-src 'self' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com https://www.google.com; form-action 'self' https://formspree.io; frame-ancestors 'none'; base-uri 'self'; object-src 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
```

- Ajustar CSP a cada tercero real (mapa de Google, widget de reservas, Instagram). Probar primero con `Content-Security-Policy-Report-Only`.
- HSTS `preload` solo cuando todos los subdominios tienen HTTPS y es definitivo (difícil de deshacer).
- Objetivo: **A/A+** en securityheaders.com y Mozilla Observatory; **A** en SSL Labs.
- WordPress: además, 2FA en admin, limitar intentos de login, desactivar XML-RPC si no se usa, actualizaciones automáticas de menores, mínimo de plugins, WAF (Cloudflare gratis o Wordfence).

---

## 5. Formularios sin backend y anti-spam

| Servicio | Free | Notas |
|---|---|---|
| **Netlify Forms** | Incluido en planes de créditos | Solo si alojas en Netlify; filtro Akismet + honeypot |
| **Formspree** | 50 envíos/mes | Planes desde ~10 $/mes; reCAPTCHA/hCaptcha; empresa EE. UU. |
| **Web3Forms** | ~250 envíos/mes (verificar) | Sin almacenamiento de datos (solo reenvía email) |
| **Cloudflare Worker + Email/Resend/Brevo** | Gratis/barato | Control total; Brevo es UE (FR) |
| Tally / Google Forms (embed) | Gratis | Rápido, pero estética y datos fuera |

**Anti-spam por capas:** campo honeypot oculto + **Cloudflare Turnstile** (gratis, sin cookies de seguimiento, mejor que reCAPTCHA en RGPD) + validación de servidor + límite de tasa. No publicar el email en texto plano si se quiere evitar spam (o aceptar filtrado).

**RGPD en formularios:** pedir solo datos necesarios, casilla/aviso con capa básica de privacidad (ver 08), no guardar datos de salud/especiales; si el proveedor guarda envíos, fijar retención y firmar/aceptar su **DPA**.

---

## 6. Ubicación de datos y RGPD (proveedores fuera de UE)

- Transferencias a EE. UU. legales si el proveedor está certificado en el **EU-US Data Privacy Framework** (DPF) o usa Cláusulas Contractuales Tipo. El Tribunal General **confirmó el DPF el 3-09-2025** (Latombe, T-553/23); **recurso pendiente ante el TJUE (C-703/25 P)** → riesgo de invalidación como Schrems II (verificar estado).
- Reglas prácticas:
  - Inventariar proveedores con datos personales: hosting, CDN, formularios, email, reservas, analítica, newsletter.
  - Preferir **UE** cuando cueste lo mismo (Zoho EU, Brevo, Bunny, Hetzner, OVH, hostings españoles, Plausible/Matomo).
  - Comprobar certificación en dataprivacyframework.gov y aceptar el **DPA/contrato de encargado** (art. 28 RGPD) de cada proveedor.
  - Listar las transferencias internacionales en la política de privacidad (ver 08).
  - Google Fonts: autoalojar (evita enviar IP a Google; sentencia alemana 2022 como referencia).

---

## 7. CDN y rendimiento de infraestructura

- Estática en Cloudflare/Netlify ya va por CDN. Con hosting compartido: **Cloudflare gratis delante** (proxy naranja) → caché, HTTPS, WAF básico, protección DDoS.
- Cache-Control largo para assets con hash, corto para HTML (detalle en 04 §5).
- No cachear páginas con datos de usuario (carritos, áreas privadas).

---

## 8. Accesibilidad legal (resumen; detalle en 04 §9 y 08 §5)

- **Ley 11/2023** (transpone la EAA, Directiva 2019/882), aplicable desde **28-06-2025** a servicios como **comercio electrónico** (incl. reservas/pagos online a consumidores), banca, transporte, telecom, e-books.
- **Exentas: microempresas que prestan servicios** (<10 empleados y ≤2 M€ facturación o balance). Web solo informativa sin contratación: fuera del ámbito EAA.
- Obligadas: cumplir EN 301 549 (≈WCAG 2.1 AA) y publicar información/declaración de accesibilidad.
- Recomendación: WCAG 2.2 AA siempre (crecimiento del negocio, SEO, clientela mayor). Revisar al traspasar si el cliente supera 10 empleados.

---

## 9. Copias de seguridad y mantenimiento

| Tipo de web | Backup | Mantenimiento mínimo |
|---|---|---|
| Estática en Git | El repositorio **es** el backup (GitHub/GitLab + copia local/clon en cuenta del cliente) | Revisar enlaces, textos y precios cada 3–6 meses; dependencias al rebuild |
| WordPress | Diario automático del hosting **+** copia externa semanal (UpdraftPlus → Drive/S3/Dropbox), retención 30 días | Actualizaciones semanales (core, plugins, tema), comprobar formularios, revisar usuarios admin |
| Webflow/Wix/Squarespace | Historial/versiones de la plataforma; exportar contenido (CSV/XML) periódicamente | Renovaciones de plan; revisar integraciones |

- **Regla 3-2-1:** 3 copias, 2 soportes, 1 fuera del proveedor.
- **Probar restauración** al menos una vez antes de entregar.
- Monitorización gratuita: UptimeRobot / Better Stack (caída y caducidad de SSL/dominio), Google Search Console (errores, seguridad).
- Ofrecer **contrato de mantenimiento** (p. ej. 15–60 €/mes WordPress; 0–20 €/mes estática con cambios menores) con alcance escrito: qué incluye, tiempo de respuesta, horas de cambios.

---

## 10. Costes anuales tipo (salón pequeño, orientativo)

| Concepto | Opción estática | Opción WordPress | Opción Wix/Squarespace |
|---|---|---|---|
| Dominio .es (+ .com) | 10–30 € | 10–30 € | 0 € 1er año, luego 15–30 € |
| Hosting | 0 € (Cloudflare) | 70–180 € | 150–250 € (plan) |
| Email (1–2 buzones) | 0–165 € (Zoho free → Workspace) | igual | igual |
| Formularios | 0 € | plugin 0 € | incluido |
| **Total año** | **≈ 10–200 €** | **≈ 90–380 €** | **≈ 165–450 €** |

---

## 11. Checklist de lanzamiento

**Dominio y DNS**
- [ ] Dominio a nombre del cliente, renovación automática, bloqueo de transferencia, DNSSEC si es posible
- [ ] `www` y raíz → una canónica con 301; redirecciones del .com y de URLs antiguas (si había web previa)
- [ ] MX, SPF, DKIM, DMARC configurados y probados (mail-tester ≥ 9/10)

**Servidor y seguridad**
- [ ] HTTPS en todas las variantes, renovación automática comprobada
- [ ] Cabeceras de seguridad; securityheaders.com ≥ A
- [ ] Sin entornos de prueba indexables (`noindex` o protegidos con contraseña); sin `.git`, `.env` ni backups públicos
- [ ] 2FA en registrador, DNS, hosting, email, CMS y GitHub

**Funcionalidad**
- [ ] Formularios: envío real probado, llega al email correcto, no cae en spam, anti-spam activo
- [ ] Botones de llamada (`tel:`), WhatsApp, mapa y enlace de reservas funcionan en móvil
- [ ] Página 404 propia; enlaces rotos revisados

**SEO y analítica** (detalle en 03)
- [ ] Search Console verificado (por DNS), sitemap enviado, `robots.txt` correcto
- [ ] Analítica respetuosa con cookies (o con consentimiento previo, ver 08)
- [ ] Perfil de Google Business apuntando al dominio definitivo

**Legal** (detalle en 08)
- [ ] Aviso legal, privacidad, cookies; transferencias internacionales listadas
- [ ] DPA aceptados de los proveedores; declaración de accesibilidad si aplica

**Calidad** (detalle en 04)
- [ ] Lighthouse/PageSpeed móvil, WCAG 2.2 AA básico, prueba en iPhone y Android reales

**Operación**
- [ ] Backup inicial hecho y restauración probada
- [ ] Monitor de disponibilidad y alertas de caducidad (dominio/SSL)

## 12. Checklist de traspaso al cliente

- [ ] **Cuentas a nombre del cliente** (email de la empresa, no el tuyo): registrador, DNS/Cloudflare, hosting, email, formularios, GitHub/plataforma, Google Search Console, Analytics, Google Business. Tú como usuario invitado/colaborador.
- [ ] Métodos de pago del cliente en todos los servicios; calendario de renovaciones (fechas e importes)
- [ ] Contraseñas en gestor compartido (Bitwarden/1Password) + códigos de recuperación 2FA en lugar seguro
- [ ] **Documento de traspaso** (1–2 páginas): mapa de proveedores (qué hace cada uno, URL de acceso, coste, renovación), registros DNS, authcode del dominio, ubicación de backups, cómo restaurar
- [ ] Manual breve de edición (vídeo de 5–10 min o PDF) si el cliente edita contenido
- [ ] Código fuente entregado (repo transferido o ZIP) y licencias de fotos/fuentes/plantillas a su nombre
- [ ] Contrato de mantenimiento firmado o renuncia expresa ("sin mantenimiento, el cliente asume actualizaciones")
- [ ] Contacto de soporte y plazos de garantía post-lanzamiento (p. ej. 30 días de correcciones)
- [ ] Revisión a los 30 días: formularios, spam, Search Console, informes DMARC → subir política DMARC

---

## Fuentes (consultadas dic-2026)

- Red.es / dominios .es (administración): https://administracion.gob.es/pag_Home/Tu-espacio-europeo/derechos-obligaciones/empresas/inicio-gestion-cierre/derechos/dominios-es.html
- OVHcloud .es: https://www.ovhcloud.com/es-es/domains/tld/es/ · Arsys precios: https://www.arsys.es/dominios/precios · Hostinger .es: https://www.hostinger.com/es/dominio-es
- Subida .com 2026 (Domain Name Wire): https://domainnamewire.com/2026/08/27/verisign-announces-net-price-increase/ · https://www.openprovider.com/blog/com-price-increase-domain-resellers
- Netlify precios por créditos: https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ · https://www.netlify.com/changelog/netlify-pricing-update-introducing-credit-based-plans/
- Vercel Hobby (no comercial): https://vercel.com/docs/plans/hobby · https://vercel.com/terms
- GitHub Pages límites y uso: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- Raiola (agregadores): https://www.whtop.com/compare/raiolanetworks,swhosting · https://quasa.io/es/media/raiola-networks-o-webempresa-la-renovacion-invierte-el-precio-inicial
- Comparativas constructores: https://global.techradar.com/es-es/news/mejores-plataformas-de-creacion-de-paginas-web · https://siter.io/framer-vs-webflow · https://www.elegantthemes.com/blog/business/wix-vs-webflow
- Google Workspace subida 2025: https://hosterion.com/blog/google-workspace-price-increase-from-march-17-2025 · https://support.google.com/a/answer/15400543
- Microsoft 365 precios 2026: https://www.ovhcloud.com/es-es/emails/price-microsoft-2026/ · https://heise.de/-11103991
- Zoho Mail precios: https://www.zoho.com/mail/pricing
- Requisitos remitentes Gmail/Yahoo/Microsoft: https://redsift.com/es/guides/bulk-email-sender-requirements · https://easydmarc.com/blog/google-yahoo-microsoft-icloud/
- Vida de certificados TLS: https://www.digicert.com/faq/tls-ssl-certificate-validity · https://letsencrypt.org/2025/12/02/from-90-to-45.html · https://letsencrypt.org/upcoming-features/
- Formspree límites: https://help.formspree.io/articles/account-management/account-limits · Web3Forms: https://web3forms.com/alternatives/formspree-alternative
- DPF / Latombe: https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework · https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law-blog/20251201-european-court-of-justice-to-review-challenge-to-eu-us-data-privacy-framework
- Ley 11/2023 (BOE): https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022
- Herramientas: https://securityheaders.com · https://developer.mozilla.org/en-US/observatory · https://www.ssllabs.com/ssltest/ · https://www.mail-tester.com

## Actualización 16-12-2026 (búsqueda web; precios orientativos, verificar en cada web)
- **HTTPS**: el certificado gratuito (Let's Encrypt, o el que ponen Netlify o Cloudflare automáticamente) cifra igual que uno de pago. El de pago solo añade validación OV/EV y garantía, que no compensa para un restaurante. La validez máxima es de 200 días desde marzo de 2026 (día exacto: verificar), 100 días en 2027 y 47 días en 2029. Conviene que la renovación sea automática.
- **.es**: precio de alta en oferta de 1 a 5 €; renovación habitual de 7 a 11 € + IVA. Precios vistos en comparadores: DonDominio unos 6,95 €, IONOS 1 € el primer año y luego 10 €. Una fuente da 33 € como «tasa oficial»; parece errónea (verificar). Cloudflare Registrar: no está confirmado que admita .es; en marzo de 2025 había una petición abierta para añadirlo.
- **.com**: el precio mayorista de Verisign pasó de 10,26 $ a 10,97 $ el 1-11-2026, más 0,20 $ de ICANN. Puede subir hasta un 7 % al año hasta 2029. En la tienda cuesta unos 11–20 €/año.
- **Netlify Free** (cuentas desde el 4-9-2025): 300 créditos al mes y 1 build a la vez. Si se acaban los créditos, la web se pausa hasta el mes siguiente. Incluye dominio propio y SSL. No encontré qué dice sobre uso comercial (verificar en sus condiciones).
- **Cloudflare Pages Free**: 500 builds al mes, 20.000 ficheros y 100 proyectos. El ancho de banda no tiene límite documentado, pero hay una política de uso justo.
- Fuentes: netlify.com/pricing · developers.cloudflare.com/pages/platform/limits · domainnamewire.com (Verisign, 23-04 y 27-08-2026) · cloudflare.com/tld-policies · b2bcompare.net (IONOS) · ssl.com
