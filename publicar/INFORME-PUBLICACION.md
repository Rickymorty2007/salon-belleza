# Informe de publicación · Higueral Restaurante

Fecha: 16-12-2026 · Protocolo: prompt 11 del skill `/web` (10 fases)

Leyenda: ✅ comprobado por mí · 💡 recomendación · ⏳ pendiente (tuyo o del cliente) · (verificar) = dato que no he podido confirmar en la fuente oficial

---

## Qué hay preparado

| Carpeta | Qué es | Ficheros |
|---|---|---|
| `opcion-a/` (y `higueral-opcion-a.zip`) | Web de una página (scroll) | 42 |
| `opcion-b/` (y `higueral-opcion-b.zip`) | Web de varias páginas | 49 |

Las dos están en **modo demo**: llevan `noindex`, así que Google no las indexa. Así no compiten con la web definitiva cuando el cliente la compre. Para la versión final se ejecuta `python3 higueral/publicar.py --final`.

---

## Fase 1 · Análisis
- ✅ Es una web estática (HTML, CSS y JS), sin base de datos ni servidor. Es el caso más fácil y barato de publicar.
- ✅ No carga nada de terceros: ni Google Fonts, ni mapas incrustados, ni analítica. Las fuentes y las imágenes están en la propia web.
- ✅ El formulario de reservas no envía datos a ningún servidor. Prepara el mensaje para WhatsApp, Instagram o una llamada.

## Fase 2 · Preparación
- ✅ He quitado los ficheros internos: scripts, notas, capturas y la versión de un solo fichero.
- ✅ La página 404 funciona y la estructura de carpetas está lista para arrastrar.
- ✅ He corregido un fallo poco frecuente del aviso de cookies: daba un error si se rechazaba en los primeros milisegundos.

## Fase 3 · Alojamiento
- 💡 **Netlify, plan gratuito**: arrastras la carpeta y queda publicada con HTTPS. Alternativa: **Cloudflare Pages**, también gratis. Las dos leen el fichero `_headers` que he preparado.
- ⏳ Tienes que crear la cuenta tú; yo no puedo crear cuentas por ti. Los pasos están más abajo.
- 💡 Vercel Hobby y GitHub Pages no sirven para webs de clientes con fines comerciales (verificar las condiciones actuales).

## Fase 4 · Dominio
- 💡 Para las demos: `higueral-restaurante.netlify.app` y `higueral-restaurante-b.netlify.app`. El nombre queda libre si nadie lo ha cogido (verificar al ponerlo).
- ⏳ El canonical, el sitemap y los datos para Google apuntan a `www.higueralrestaurante.es`. **No he comprobado si ese dominio está libre** (verificar). Si el cliente compra otro, hay que cambiarlo en `index.html`, `robots.txt` y `sitemap.xml`.
- 💡 El dominio debe comprarse **a nombre del cliente**, no del tuyo.

## Fase 5 · Seguridad
Cabeceras incluidas en `_headers`:
- ✅ Content-Security-Policy estricta: solo ejecuta los scripts propios, con huella sha256, sin `unsafe-inline` para scripts.
- ✅ X-Content-Type-Options, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy y HSTS.

Prueba hecha:
- ✅ Con la CSP activa, en un servidor local que imita a Netlify: **0 errores de JavaScript** en todas las páginas, en escritorio y en móvil.

Lo que **no** he podido comprobar:
- ⏳ Las cabeceras en el Netlify real; aún no está subido.
- ⏳ El certificado HTTPS.
- ⏳ La nota en securityheaders.com.

Ninguna web es 100 % segura. Esta tiene poca superficie de ataque: no tiene login, base de datos ni plugins.

## Fase 6 · Comprobación
Lo revisado en 17 páginas × 2 tamaños (escritorio 1366 px y móvil 390 px):
- ✅ 0 enlaces internos rotos.
- ✅ 0 anclas rotas.
- ✅ 0 recursos que fallen.
- ✅ Accesibilidad (axe-core): **0 fallos**, después de corregir la etiqueta del botón «Enviar mensaje» de Instagram.
- ✅ **Responsive** probado en 13 tamaños (de 320 px a 2560 px, más móvil en horizontal) × 9 páginas: **sin scroll horizontal en ninguno**. En móvil y tablet el texto tiene como mínimo unos 12 px y los enlaces del pie, las migas y los iconos tienen una zona de toque de 44 px.
- ⏳ Falta probarlo en un móvil real: iPhone y Android, abriendo el enlace desde WhatsApp.

## Fase 7 · SEO
- ✅ Título, descripción, canonical, Open Graph, sitemap y robots.txt.
- ✅ Datos estructurados de tipo Restaurant y FAQ.
- ✅ Las imágenes tienen texto alternativo.
- 💡 **Lo que más posiciona a un restaurante local es su ficha de Google (Perfil de Empresa)**, más que la web. Hay que enlazar la web desde la ficha y desde Instagram y Facebook.
- No puedo prometer posiciones en Google; nadie puede.

## Fase 8 · Legalidad
- ✅ La web tiene aviso legal, privacidad, cookies y un banner de consentimiento con «Rechazar» al mismo nivel que «Aceptar».
- ⏳ **Bloqueante para la versión final:** faltan los datos del titular (razón social, NIF, domicilio y email), marcados en amarillo. Ver `higueral/LEGAL-PENDIENTE.md`.
- ⏳ La carta de alérgenos debe estar disponible en el local (verificar con el cliente).

## Fase 9 · Optimización
- ✅ Imágenes en WebP: unos 860 KB en total. Las fuentes se sirven desde la propia web.
- ✅ Caché larga para fuentes (1 año) y de 30 días para imágenes.
- ⏳ Falta medir con PageSpeed Insights una vez subida; aquí no tengo acceso.

## Fase 10 · Crecimiento
- 💡 Ficha de Google:
  - añadir la web, fotos, horario y la carta;
  - pedir reseñas a los clientes con un QR en la mesa.
- 💡 Poner el enlace en la bio de Instagram y en la página de Facebook.
- 💡 Medir las visitas con Cloudflare Web Analytics o Plausible, que no usan cookies. Si se añaden, hay que actualizar la CSP.
- 💡 Ofrecer mantenimiento mensual: cambios de carta, menú de Navidad y copias de seguridad.

---

## Paso a paso para subirla (Netlify, gratis)

1. En un **ordenador**, descarga y descomprime `higueral-opcion-a.zip`.
2. Entra en **app.netlify.com/drop** y crea una cuenta gratis (con email o GitHub).
3. Arrastra la **carpeta** `opcion-a` (no el ZIP) a la zona de la página. En unos segundos te da un enlace con letras al azar.
4. Ve a **Site configuration → Change site name** y escribe `higueral-restaurante`. Tu enlace será `https://higueral-restaurante.netlify.app`.
5. Repite con `opcion-b` y el nombre `higueral-restaurante-b`.
6. Pásame los dos enlaces y compruebo las cabeceras, el HTTPS y la vista previa en WhatsApp (verificar que la red de esta sesión me deja entrar en netlify.app).

## Estado final
- Lista para subir como demo: **sí**.
- Lista como web definitiva: **no**. Faltan:
  1. los datos legales del titular;
  2. el dominio comprado por el cliente;
  3. ejecutar `publicar.py --final`.
