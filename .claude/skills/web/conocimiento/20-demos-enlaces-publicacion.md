# 20 · Publicar demos para clientes: enlaces bonitos, protección, vista previa y traspaso (dic-2026)

> Complementa a **12** (dominio, DNS, hosting de producción, email, seguridad, checklist de traspaso). Aquí solo lo específico de **enseñar una demo antes de vender**: dónde subirla gratis, cómo elegir el nombre del enlace, cómo ocultarla/protegerla, cómo se ve al mandarla por WhatsApp y cómo pasarla luego al dominio del cliente. Para precios de dominio, registradores, DNS y uso comercial en producción → ver **12 §1–2**.
> Precios y límites cambian a menudo (Netlify pasó a créditos, Render recortó ancho de banda en 2026): lo marcado "(verificar)" hay que comprobarlo en la web oficial antes de prometer nada.

## 10 reglas clave

1. **Demo ≠ producción.** La demo vive en un subdominio gratuito tuyo (`*.netlify.app`, `*.pages.dev`) o de tu estudio; la web definitiva, en el dominio del cliente y en cuentas del cliente (ver 12 §12).
2. **Nombre legible y sin faltas:** `higueral-restaurante.netlify.app` mejor que `inspiring-kepler-3f9a2.netlify.app`. Solo minúsculas, números y guiones; sin tildes ni ñ.
3. **Letras al azar solo para ocultar**, no para impresionar. Un nombre bonito vende; uno aleatorio (`higueral-x7k2.pages.dev`) solo evita que lo adivinen, no es seguridad.
4. **Toda demo lleva `noindex`** (meta + cabecera). Si Google la indexa, puede competir con la web real del cliente o enseñar precios/textos provisionales.
5. **Dos niveles de "privado":** *oculto* (noindex + enlace no publicado: lo ve quien tenga el enlace) y *protegido* (contraseña/login). Para enseñar a un cliente suele bastar el oculto.
6. **Vista previa de WhatsApp cuidada:** `og:title`, `og:description`, `og:image` 1200×630 JPG < 300 KB con URL absoluta. Es lo primero que ve el cliente.
7. **Sin acortadores en lo que se imprime.** Un QR o un enlace corto que dependa de un plan gratis puede morir. Usa la URL real o tu propio dominio.
8. **Uso comercial:** para una demo enseñada a un cliente lo prudente es Netlify Free o Cloudflare (permiten negocio). **Vercel Hobby** es solo personal/no comercial → no lo uses para clientes.
9. **Git desde el principio:** subir con arrastrar está bien el primer día; luego repositorio → cada cambio se publica solo y hay historial.
10. **Al vender, se migra**: el dominio del cliente apunta a la web (ver §9) y la demo se borra o se redirige 301.

---

## 1. Comparativa de plataformas gratuitas para una web estática de varias páginas

| Plataforma | URL gratuita | ¿Se puede elegir/cambiar el nombre? | Subida sin Git | Contraseña en gratis | Uso comercial en gratis | Límites clave del gratis |
|---|---|---|---|---|---|---|
| **Netlify** | `nombre.netlify.app` | Sí, en cualquier momento (Configuración del proyecto → *Change project/site name*) | Sí: **Netlify Drop** (arrastrar carpeta) | No (contraseña de sitio = Pro, ~20 $/mes) (verificar) | Sí | 300 créditos/mes; cada deploy de producción gasta créditos (~15) → ~20 deploys/mes; si se agotan, el sitio se pausa hasta el mes siguiente (verificar) |
| **Cloudflare Pages / Workers Static Assets** | `nombre.pages.dev` | El nombre se elige al crear el proyecto; renombrar = crear proyecto nuevo (verificar) | Sí: subida directa de carpeta / **Cloudflare Drop** (2026, ventana de reclamación 60 min) | **Sí**, con Cloudflare Access (Zero Trust gratis hasta 50 usuarios) | Sí | 500 builds/mes, 1 build a la vez, 20.000 archivos, ancho de banda sin medir, 100 dominios por proyecto |
| **GitHub Pages** | `usuario.github.io/repo` (o `usuario.github.io`) | El nombre es tu usuario + nombre del repo | Subir archivos por la web de GitHub | No | **No** para negocio/e-commerce ("not intended… to run your online business") | 1 GB, 100 GB/mes (blando), 10 builds/hora |
| **Vercel** | `nombre.vercel.app` | Sí, desde *Domains* del proyecto (verificar) | Sí: Vercel Drop / deploy sin login (temporal) | No en Hobby (protección en Pro) (verificar) | **No** (Hobby = personal, no comercial) | — usar solo para pruebas propias |
| **Surge** | `nombre.surge.sh` | Sí, lo eliges al publicar (`surge ./ nombre.surge.sh`) | Por terminal (`npm i -g surge`) | No (Pro ~30 $/mes) (verificar) | Sí (verificar condiciones) | Sin panel visual; ideal para pruebas rápidas |
| **Render (Static Site)** | `nombre.onrender.com` | Se elige al crear | No (pide Git) | No | Sí | Ancho de banda gratis recortado a ~5 GB/mes en 2026 (verificar) |
| **tiiny.host** | `nombre.tiiny.site` | Sí, al subir | Sí (ZIP) | No (planes de pago ~13–18 $/mes) (verificar) | Limitado | 1 proyecto, ~3 MB, banner de tiiny, sin dominio propio |

**Recomendación para este proyecto:**
- **Enlace "público/presentable"** → Netlify (más fácil para principiante y renombrable) **o** Cloudflare Pages (sin límite de deploys, gratis comercial).
- **Enlace "solo con el enlace"** → segundo proyecto con nombre menos adivinable + `noindex`; si de verdad hace falta contraseña gratis → Cloudflare Pages + Access.
- Evitar Vercel Hobby y GitHub Pages para webs de clientes (condiciones de uso).

---

## 2. Netlify paso a paso (principiante, sin Git)

1. Prepara la carpeta: `index.html` en la raíz, rutas **relativas** (`css/estilo.css`, `carta.html`), nombres de archivo sin espacios ni tildes.
2. Entra en `app.netlify.com/drop` y **crea cuenta antes** (si subes sin cuenta el sitio es temporal: queda protegido con contraseña provisional y se borra si no lo reclamas; el plazo ha variado entre 1 h y días) (verificar).
3. Arrastra la carpeta entera. Netlify da un nombre aleatorio tipo `silly-name-123.netlify.app`.
4. **Cambiar nombre:** Proyecto → *Project configuration* → *General* → *Project details* → **Change project name** → `higueral-restaurante` → Guardar. La URL pasa a ser `higueral-restaurante.netlify.app` (si está libre). El nombre antiguo deja de funcionar.
5. Para actualizar: *Deploys* → arrastrar la carpeta de nuevo (cada deploy consume créditos en el plan Free).
6. Segundo enlace: crea **otro proyecto** (otra subida) con otro nombre, p. ej. `higueral-propuesta-b` o `higueral-k4m9`.

## 3. Cloudflare Pages paso a paso (sin Git)

1. Crea cuenta en `dash.cloudflare.com` → *Workers & Pages* → *Create* → *Pages* → **Upload assets** (subida directa).
2. **Nombre del proyecto = subdominio**: escribe `higueral-restaurante` → quedará `higueral-restaurante.pages.dev`. Piénsalo bien: cambiarlo implica crear otro proyecto (verificar).
3. Sube la carpeta o ZIP → *Deploy*.
4. Para actualizar: *Create new deployment* y vuelve a subir.
5. Cada deploy además tiene una URL hash (`a1b2c3.higueral-restaurante.pages.dev`): no la envíes al cliente, envía la principal.

---

## 4. Elegir el nombre del enlace

| Opción | Ejemplo | Pros | Contras |
|---|---|---|---|
| Nombre del negocio | `higueral-restaurante.netlify.app` | Profesional, el cliente lo reconoce, se recuerda | Cualquiera puede adivinarlo; puede parecer la web oficial |
| Negocio + "demo/propuesta" | `higueral-propuesta.pages.dev` | Deja claro que es borrador; evita confusión con la oficial | Algo más largo |
| Negocio + sufijo aleatorio | `higueral-x7k2.netlify.app` | Difícil de adivinar → "privado por enlace" | Menos bonito; no es seguridad real |
| Letras al azar | `q8f3zt1.pages.dev` | Máxima ocultación | Parece spam/phishing en WhatsApp; desconfianza |
| Tu marca + cliente | `higueral.tuestudio.es` | Lo más profesional, refuerza tu marca | Requiere dominio propio (~10 €/año, ver §6) |

**Regla práctica:** opción pública = nombre del negocio (o + "propuesta"); opción "solo con el enlace" = negocio + sufijo corto aleatorio. Nunca solo letras al azar si se va a enviar por WhatsApp a alguien que no te conoce.

Reglas técnicas del subdominio: 3–63 caracteres, `a-z`, `0-9` y `-`, sin empezar/terminar en guion; único en toda la plataforma.

---

## 5. Ocultar o proteger la demo

### 5.1 `noindex` (siempre en demos)

En cada página HTML, dentro de `<head>`:
```html
<meta name="robots" content="noindex, nofollow">
```
Y además como cabecera, en un archivo `_headers` en la raíz (Netlify y Cloudflare Pages lo leen):
```
/*
  X-Robots-Tag: noindex, nofollow
```
- **No** bloquees con `robots.txt` (`Disallow: /`) a la vez: si Google no puede rastrear, no ve el `noindex` y podría indexar la URL igualmente.
- Al pasar a producción **quita** el noindex (error clásico: web real que no aparece en Google). Ver checklist de 12 §11.

### 5.2 Niveles de protección

| Nivel | Cómo | Coste | Para qué |
|---|---|---|---|
| Oculto por enlace | noindex + no enlazarlo desde ningún sitio + nombre poco adivinable | 0 € | Enseñar al cliente; lo ve quien reciba el enlace |
| Contraseña simple (Basic Auth) | Netlify: *Visitor access → Password protection* o `Basic-Auth` en `_headers` | Netlify Pro (~20 $/mes) (verificar) | Webs con datos sensibles o competencia |
| Login por email (código de un solo uso) | Cloudflare Zero Trust → Access → aplicación self-hosted sobre `higueral-x.pages.dev` y su comodín de previews, política "emails permitidos" | 0 € (hasta 50 usuarios) | Demo realmente privada, gratis |
| Contraseña en JavaScript | Script que pide clave en la página | 0 € | **No recomendado**: el código es visible, se salta en segundos |

Nota Cloudflare: la opción de proyecto *Enable access policy* solo protege las **previews** (URLs hash), no `nombre.pages.dev`; para la principal hay que crear la aplicación en Zero Trust a mano (verificar pasos actuales).

---

## 6. Dominio propio de portafolio y subdominios por cliente

Comprar un dominio tuyo (`tuestudio.es`, ~7–15 €/año; registradores y precios en **12 §1**) permite enlaces como `higueral.tuestudio.es`:

1. Registra `tuestudio.es` y pon sus DNS en Cloudflare (gratis).
2. En la plataforma (Netlify: *Domain management → Add domain*; Cloudflare Pages: *Custom domains → Set up*) añade `higueral.tuestudio.es`.
3. Crea el registro **CNAME** `higueral` → `higueral-restaurante.netlify.app` (o `.pages.dev`). En Cloudflare Pages con DNS en Cloudflare se crea solo.
4. Espera el certificado HTTPS (minutos) y prueba en móvil.
5. Repite por cliente: `clientea.tuestudio.es`, `clienteb.tuestudio.es`. Un dominio, demos ilimitadas.

Ventajas: imagen profesional, enlaces que no dependen del nombre que quede libre en la plataforma, puedes cambiar de hosting sin cambiar el enlace. Desventaja: si dejas de pagar el dominio, mueren todos los enlaces → renovación automática.

`tuestudio.es` raíz = tu portafolio (casos, contacto, precios). Las demos de clientes, siempre con noindex.

---

## 7. Acortadores, enlaces personalizados y QR

| Herramienta | Uso correcto | Riesgo |
|---|---|---|
| Acortador (bit.ly, t.ly, cutt.ly…) | Medir clics en una campaña puntual | Plan gratis con límites/caducidad; si el servicio cierra o cambia condiciones, el enlace muere; en WhatsApp/email los acortadores genéricos **parecen phishing** y a veces los filtros los bloquean |
| Enlace en tu dominio (`tuestudio.es/higueral` con `_redirects`) | Enlace corto y propio | Solo depende de ti |
| QR **estático** (codifica la URL directa) | Tarjetas, flyers, mesa del restaurante | Ninguno mientras la URL exista |
| QR **dinámico** (pasa por servidor del proveedor) | Cambiar destino sin reimprimir | Si caduca la suscripción, **todos los QR impresos dejan de funcionar** |

Redirección propia en Netlify/Cloudflare (`_redirects` en la raíz de tu portafolio):
```
/higueral   https://higueral-restaurante.netlify.app   302
```
QR: generar **estático**, en SVG o PNG grande, con la URL final (mejor el dominio del cliente cuando exista), probar con 2–3 móviles, margen blanco alrededor, contraste oscuro sobre claro.

---

## 8. Vista previa del enlace en WhatsApp (Open Graph)

Al pegar el enlace, WhatsApp lee estas etiquetas del `<head>` de la página enviada:
```html
<meta property="og:title" content="Higueral Restaurante · Cocina de temporada">
<meta property="og:description" content="Carta, reservas y cómo llegar.">
<meta property="og:image" content="https://higueral-restaurante.netlify.app/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="https://higueral-restaurante.netlify.app/">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
```
- Imagen **1200×630** (1,91:1), **JPG/PNG, < 300 KB** (con más peso a veces no sale; la doc de Meta habla de < 600 KB), **URL absoluta https**, nada de SVG/WebP para asegurar compatibilidad (verificar WebP).
- Lo importante centrado: WhatsApp puede recortar a cuadrado en algunos tamaños.
- Cada página (carta.html, contacto.html…) puede tener su propio OG; si no, pon al menos el de inicio.
- **Caché:** WhatsApp guarda la vista previa y no tiene herramienta oficial para refrescar. Truco: enviar `https://…/?v=2`. Prueba siempre en un chat contigo mismo antes de enviar al cliente.
- Con contraseña/login, WhatsApp **no** puede leer la página → no hay vista previa. Otra razón para que la demo de venta sea "oculta por enlace" y no protegida.
- Comprobar también con el depurador de Facebook (Sharing Debugger), que fuerza nueva lectura para Facebook/Messenger.
- Añade `favicon` y `apple-touch-icon`: también aparecen en pestañas y accesos directos.

---

## 9. Pasar la demo al dominio del cliente

Opciones (de más simple a más limpia):

| Opción | Cuándo | Pasos |
|---|---|---|
| A. Añadir el dominio del cliente a tu proyecto | Tú haces el mantenimiento | Añadir `www.cliente.es` en el proyecto → CNAME/A según la plataforma → HTTPS → quitar noindex |
| B. **Transferir el proyecto** a una cuenta/equipo del cliente | Recomendado si el cliente quiere ser dueño | Netlify: *Transfer project* a un equipo donde seas miembro (entre cuentas sin relación, vía soporte) (verificar); Cloudflare: no hay transferencia directa → redeploy en la cuenta del cliente |
| C. Redesplegar en la cuenta del cliente desde el repo | Lo más limpio | Cliente crea cuenta con su email → te invita → conectas el repo (transferido a su GitHub o compartido) → dominio → HTTPS |

Después:
1. Quitar `noindex` (meta y `_headers`) en la versión de producción.
2. Actualizar `og:url`, `og:image`, `canonical` y `sitemap.xml` al dominio nuevo.
3. Redirigir la demo al dominio final (`_redirects`: `/*  https://www.cliente.es/:splat  301`) o borrarla.
4. Rehacer QR con el dominio definitivo.
5. Seguir **12 §11 y §12** (checklist de lanzamiento y traspaso).

---

## 10. Desplegar desde Git (flujo para principiante)

1. Crea cuenta en **GitHub** (gratis). Repositorio nuevo, p. ej. `higueral-web`, **privado** si quieres (Netlify y Cloudflare pueden leer repos privados).
2. Sube los archivos: botón *Add file → Upload files* y arrastra la carpeta (o con terminal: `git init`, `git add .`, `git commit -m "Primera versión"`, `git remote add origin …`, `git push -u origin main`).
3. En Netlify: *Add new project → Import an existing project → GitHub* → autoriza → elige el repo. En Cloudflare: *Workers & Pages → Create → Pages → Connect to Git*.
4. Configuración de build para HTML puro: **comando de build vacío**, carpeta de publicación `/` (o la carpeta donde esté `index.html`).
5. *Deploy*. Cambia el nombre del proyecto como en §2/§3.
6. A partir de ahora: editas → *commit* en `main` → se publica solo en 1–2 minutos.
7. Para la **opción B** del cliente: crea una rama `propuesta-b`; Netlify/Cloudflare generan una URL de rama (`propuesta-b--higueral.netlify.app` / `propuesta-b.higueral.pages.dev`). Dos diseños, un solo repo. Alternativa más simple: dos proyectos apuntando al mismo repo con distinta rama.
8. Si algo se rompe: en *Deploys* → elige un deploy anterior → *Publish deploy* (Netlify) / *Rollback* (Cloudflare).

Ojo: en Netlify Free cada deploy de producción gasta créditos → agrupa cambios en un solo commit; desactiva deploys automáticos de ramas que no uses (verificar).

---

## 11. Checklist antes de enviar el enlace a un cliente

- [ ] Nombre del subdominio revisado (sin faltas, minúsculas, guiones) y abre en móvil y ordenador
- [ ] Todas las páginas y enlaces del menú funcionan (sin 404, rutas relativas correctas)
- [ ] `noindex` en meta **y** `_headers`; ningún `robots.txt` bloqueando
- [ ] Enlaces externos (Instagram, Facebook, Maps, teléfono `tel:`, WhatsApp `wa.me`) abren directamente
- [ ] OG completo: título, descripción, imagen 1200×630 < 300 KB, URL absoluta
- [ ] Vista previa probada en WhatsApp (chat contigo mismo); si cambió, enviar con `?v=2`
- [ ] Favicon visible
- [ ] Textos de ejemplo/lorem eliminados o marcados como provisionales; fotos con licencia o del cliente
- [ ] Si hay dos opciones: dos URLs claras (`…-propuesta-a`, `…-propuesta-b`) y mensaje que explique la diferencia
- [ ] HTTPS activo (candado) en ambos enlaces
- [ ] Sin acortador; QR estático si se imprime
- [ ] Anotado en tu inventario: plataforma, proyecto, cuenta, fecha, qué hacer al vender (§9) o al descartar (borrar)

---

## Fuentes (consultadas dic-2026)

- Netlify – planes por créditos: https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/
- Netlify – actualización de precios abril 2026: https://www.netlify.com/changelog/2026-04-14-pricing-updates-april-2026.md
- Netlify – dominios y nombre del sitio: https://docs.netlify.com/manage/domains/domains-fundamentals/understand-domains/
- Netlify – cambiar nombre (tutorial): https://curriculum.codeyourfuture.io/guides/deploying/netlify/renaming-site/
- Netlify – protección con contraseña: https://docs.netlify.com/manage/security/secure-access-to-sites/password-protection/
- Netlify – KB contraseña sitio/previews: https://www.netlify.com/knowledge-base/how-to-password-protect-a-netlify-site-or-deploy-previews/
- Netlify – Drop: https://docs.netlify.com/start/get-started-with-drop/ y https://www.netlify.com/changelog/2026-07-27-netlify-drop-refresh/
- Netlify – transferir proyecto: https://docs.netlify.com/manage/projects/transfer-project/
- Cloudflare Pages – límites: https://developers.cloudflare.com/pages/platform/limits/
- Cloudflare Pages – previews y Access: https://developers.cloudflare.com/pages/configuration/preview-deployments/
- Cloudflare Pages – known issues (proteger *.pages.dev): https://developers.cloudflare.com/pages/platform/known-issues/
- Cloudflare Drop (jul-2026): https://developers.cloudflare.com/changelog/2026-07-08-cloudflare-drag-and-drop/
- Cloudflare Access (gratis < 50 usuarios): https://www.cloudflare.com/products/access/
- GitHub Pages – límites y uso: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- Vercel – Hobby solo no comercial: https://vercel.com/docs/plans/hobby y https://vercel.com/docs/v2/platform/fair-use-policy
- Surge – planes: https://surge.sh/docs/platform/plans y dominios: https://surge.sh/docs/platform/custom-domains
- Render – free / ancho de banda: https://render.com/docs/free y https://render.com/docs/outbound-bandwidth ; análisis recorte 2026: https://jwatte.com/blog/render-com-platform-review.md
- Comparativa tiers gratis (sep-2026): https://flaviocopes.com/hosting-free-tiers/
- tiiny.host – review 2026: https://makerstack.co/reviews/tiiny-host-review/
- WhatsApp – link previews (Meta): https://developers.facebook.com/documentation/business-messaging/whatsapp/link-previews/
- WhatsApp – imagen incorrecta y caché: https://wildandfreetools.com/blog/whatsapp-link-preview-wrong-image-fix
- Meta – imágenes para compartir: https://developers.facebook.com/documentation/sharing/webmasters/images
- QR dinámicos que caducan: https://www.qrstuff.com/feeds/blog/dynamic-qr-codes-no-longer-scannable
- Riesgos de acortadores y propiedad de enlaces: https://bitly.com/blog/importance-of-owning-your-short-links-and-qr-codes/
