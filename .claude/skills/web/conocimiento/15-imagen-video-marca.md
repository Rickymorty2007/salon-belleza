# 15 · Imagen, vídeo y marca: activos visuales para webs de negocio (dic-2026)

> Complementa (no repite) a: **01 §6-7** (dirección de arte e iconos, principios), **04 §2** (patrón `<picture>`, calidades AVIF/WebP, vídeo de fondo básico), **08 §8 y §10** (derechos de autor y AI Act). Aquí: cómo **conseguir, encargar, preparar y gobernar** los activos visuales.

## 10 reglas clave

1. **Foto real del negocio > cualquier stock o IA** para local, equipo, producto y resultados. Stock/IA solo para texturas, fondos o conceptos abstractos.
2. **Lista de tomas antes que fotógrafo**: cada foto debe tener sección y ratio de destino (shot list). Sin lista, salen 200 fotos bonitas e inútiles.
3. **Una sola luz y un solo tratamiento** (preset) para toda la web e Instagram; la coherencia pesa más que la calidad individual.
4. **Consentimiento escrito** de toda persona reconocible (clientes y empleados), con usos y canales detallados.
5. **Licencia guardada** de cada imagen de banco (captura + URL + fecha) en `/docs/licencias/`.
6. **Imagen IA realista de personas o del local = no**; si se usa IA fotorrealista, **etiquetar** (AI Act art. 50.4 desde 02-08-2026).
7. **Vídeo hero ≤ 1-2 MB**, sin audio, `muted playsinline`, con `poster`, botón de pausa y alternativa estática con `prefers-reduced-motion`.
8. **Servir siempre AVIF/WebP + `srcset`/`sizes` correctos**; recortes distintos móvil/escritorio con `<picture media>` (art direction).
9. **Marca mínima viable**: logo en SVG (2 versiones), 1 color principal + neutros + 1 acento, 2 tipografías, guía de 1 página.
10. **Favicon + OG image** son parte de la marca: se ven en pestañas, WhatsApp e Instagram antes que la web.

## 1. Qué fotos necesita cada sección (shot list base)

| Sección | Foto | Ratio | Notas |
|---|---|---|---|
| Hero | Ambiente o persona en acción (no posado) | 16:9 escritorio / 4:5 móvil | Zona "limpia" para el titular; sujeto a un lado (regla de tercios) |
| Servicios | 1 foto por servicio: detalle (manos, producto, resultado) | 4:5 o 1:1 | Misma distancia y fondo en toda la serie |
| Equipo / Sobre nosotros | Retrato individual + foto de grupo trabajando | 4:5 individual, 3:2 grupo | Mismo fondo/luz en todos los retratos; mirada a cámara en individuales |
| Local | Fachada (para que te encuentren), recepción, zona de trabajo, detalles | 3:2 | Fachada de día con rótulo legible; sirve también para Google Business Profile |
| Galería / Resultados | Antes/después con mismo encuadre, luz y fondo | 1:1 o 4:5 | Sin filtros que alteren el resultado (engañoso) |
| Testimonios | Retrato real del cliente (con consentimiento) o sin foto | 1:1 | Mejor sin foto que con foto de stock |
| Contacto | Fachada/acceso o mapa | 3:2 | Ayuda a llegar |
| Blog / OG | Imagen 1200×630 con título | 1.91:1 | Plantilla fija (ver §10) |

Reglas de dirección:
- **Luz**: natural lateral (ventana) suave para cercanía; evitar flash directo y mezcla de temperaturas (fluorescente + ventana = dominantes verdes). Hora dorada para fachadas/exteriores; cielo nublado = softbox gratis.
- **Encuadres por serie**: plano general (contexto), medio (persona + acción), detalle (manos, textura, producto). Pedir siempre las tres escalas de cada escena.
- **Doble orientación**: cada toma clave en horizontal **y** vertical (web escritorio vs. móvil/Instagram/Stories).
- **Espacio negativo**: tomas con aire a un lado para poder poner texto encima.
- **Personas**: acción real (atendiendo, cortando, cocinando) mejor que sonrisa a cámara; ropa sin logos ajenos; colores de vestuario dentro de la paleta.
- **Atrezo y fondo**: ordenar el espacio, quitar cables, carteles y botes; añadir 1-2 elementos de marca (color, producto propio).

## 2. Brief de sesión de fotos (plantilla)

```text
Negocio / web: ...            Fecha y franja: ... (luz: mañana/tarde)
Objetivo: web nueva + 3 meses de Instagram
Estilo: [3-5 referencias, enlaces]  Evitar: [ejemplos]
Paleta y vestuario: tonos X, Y; sin logos ni estampados grandes
Shot list: (tabla §1, con nº, sección, ratio, horizontal/vertical)
Personas: equipo (n), clientes-modelo (n) -> consentimientos firmados el día
Entregables: nº fotos editadas, JPG/TIFF máx. resolución + versión web, plazo
Edición: corrección de color y limpieza básica; sin retoque de piel excesivo
Licencia: uso ilimitado en web, RRSS, Google Business, impresos locales,
          sin límite temporal; ¿anuncios pagados? (indicarlo); crédito: sí/no
Material bruto: ¿se entrega? (normalmente no)
```

- Pedir **licencia de uso por escrito** (en España el fotógrafo conserva los derechos de autor; se ceden derechos de explotación: medios, ámbito, duración). Si no se especifica, la cesión se interpreta restrictivamente (TRLPI art. 43) (verificar con asesor).
- Cuánto rinde: una sesión de media jornada bien planificada da **20-40 fotos editadas**, suficientes para la web y varios meses de RRSS.
- Repetir mini-sesiones (1-2 h) cada 6-12 meses para estacionalidad y novedades.

### Precios orientativos en España (2025-2026, verificar localmente)

| Servicio | Rango habitual | Fuente/nota |
|---|---|---|
| Sesión corta para web pequeño negocio (1-2 h, 10-20 fotos) | 150-500 € | Cronoshare, Páxinas Galegas (verificar) |
| Media jornada (3-4 h, 25-40 fotos) | 300-700 € | estimación de mercado (verificar) |
| Jornada completa con producción | 600-1.500 € + extras | varía por ciudad y licencia |
| Retrato corporativo individual | 35-150 €/persona | Cronoshare |
| Producto e-commerce fondo blanco | 5-30 €/foto en volumen; 25-120 € gran formato | Cronoshare (verificar) |
| Vídeo corto de marca (1 jornada, 3-5 piezas verticales + hero) | 500-1.500 € (verificar) | |

Factores que suben precio: licencia publicitaria, modelos, estilista, desplazamiento, retoque avanzado, entrega urgente. Pedir 2-3 presupuestos con la **misma** shot list.

## 3. Fotos del cliente hechas con móvil e Instagram

Muchas pymes solo tienen esto. Se pueden aprovechar con criterio:

- **Pedir el original**, no la descarga de Instagram/WhatsApp (recomprimidas, ~1080 px, sin metadatos). En iPhone: compartir "Tamaño real"; desactivar HEIC→ convertir con `sharp`/Squoosh.
- **Filtrar sin piedad**: desenfoque, ruido fuerte o luz mixta no se arreglan; mejor 6 fotos buenas que 30 regulares.
- **Mejoras rápidas**: enderezar horizontes y verticales, recortar al ratio destino, unificar balance de blancos y exposición, aplicar el **mismo preset** a toda la serie (Lightroom móvil, Snapseed).
- **Escalado con IA** (Topaz, Upscayl, Photoshop Super Resolution): aceptable ×2 para fotos pequeñas; no inventa detalle fiable en caras/texto. Revisar artefactos.
- **Borrado de objetos/fondos con IA** (cables, papeleras, cielo): OK si no cambia lo que se vende. **No** alterar resultados (pelo, uñas, platos, reformas): sería publicidad engañosa.
- **Guía para que el cliente dispare mejor**: modo normal (no retrato forzado), lente 1× (evita la gran angular que deforma), limpiar la lente, luz de ventana, móvil en vertical **y** horizontal, sin zoom digital, sin filtros.
- Si las fotos salen de clientes etiquetados en Instagram: **pedir permiso** expreso para la web (no basta con que estén publicadas).

## 4. Bancos de imágenes y licencias

| Banco | Coste | Lo esencial de la licencia |
|---|---|---|
| **Unsplash** | Gratis | Uso comercial sin atribución obligatoria; no vender copias sin modificar; no recopilar para crear un servicio similar. Sin garantía legal (modelos/propiedad). |
| **Unsplash+** | Suscripción | Garantía legal hasta 10.000 US$ por foto; releases de modelo. |
| **Pexels** | Gratis | Similar a Unsplash: uso libre, no revender sin cambios, no usar personas identificables de forma ofensiva o que sugiera respaldo. |
| **Adobe Stock** | Suscripción/créditos (precios variables, verificar en web) | Licencia estándar: web y hasta 500.000 copias impresas; Extendida para merch/reventa (verificar). Incluye indemnización. |
| Getty/iStock, Shutterstock | De pago | Revisar si es "editorial only": **no** usar editorial en publicidad. |

Reglas:
- El banco gratuito **no** garantiza que la persona fotografiada firmó un *model release*: evitar personas en contextos sensibles (salud, estética "antes/después").
- Nunca usar stock como si fuera el equipo, el local o un cliente real (engañoso; ver 08 §7).
- Guardar: URL, autor, captura de la licencia y fecha. Una línea por imagen en `docs/licencias.csv`.
- Descartar la foto "demasiado vista" (búsqueda inversa en Google Lens/TinEye: si aparece en miles de webs, fuera).

### Derechos de imagen y RGPD de las personas que salen
- La imagen de una persona identificable es **dato personal** (RGPD) y además está protegida por la **LO 1/1982** (derecho a la propia imagen).
- Base: **consentimiento** explícito, libre, informado y por escrito; separar canales (web / Instagram / anuncios) para que pueda aceptar unos y no otros.
- **Empleados**: el contrato laboral no basta para publicar su imagen; consentimiento aparte y revocable (verificar criterio AEPD actual). Al irse, retirar fotos en plazo razonable.
- **Menores de 14**: consentimiento de padres/tutores (LOPDGDD art. 7).
- Revocación: debe poder retirarse; las fotos deben poder localizarse (nombrar archivos con ID de consentimiento).
- Fotos de grupo en eventos: aviso visible + opción de no salir; mejor pixelar/descartar a quien no consienta.

```text
Consentimiento (resumen): Yo, [nombre, DNI], autorizo a [negocio, CIF] a publicar
mi imagen tomada el [fecha] en: [ ] web  [ ] Instagram/Facebook  [ ] anuncios
[ ] impresos. Plazo: hasta revocación. Puedo retirarlo en [email]. Info RGPD: [enlace].
```

## 5. Imágenes generadas con IA

**Cuándo sí**: fondos, texturas, patrones, ilustraciones conceptuales claramente no fotográficas, mockups internos, bocetos para el brief del fotógrafo, ampliar fondo (outpainting) para encajar un ratio.
**Cuándo no**: el local, el equipo, clientes, productos o resultados; testimonios; "antes/después"; cualquier cosa que el cliente va a comprobar en persona.

- **AI Act art. 50** (aplicable desde **02-08-2026**): el proveedor marca técnicamente el contenido (metadatos/watermark); el **responsable del despliegue** (el negocio) debe **revelar** los *deepfakes* (imagen/vídeo/audio que se parece a personas, lugares u objetos reales y podría pasar por auténtico). Excepción atenuada para obras claramente artísticas/creativas: basta una revelación que no estorbe.
- **Código de buenas prácticas** de marcado y etiquetado (Comisión, versión final 10-06-2026, voluntario): propone iconos comunes para etiquetar contenido IA. Usarlos cuando estén disponibles (verificar diseño oficial).
- Etiqueta práctica: pie de foto "Imagen generada con IA" o icono + `alt` que lo diga. No borrar los metadatos C2PA/Content Credentials al optimizar (muchos compresores los eliminan; comprobar).
- Revisar la licencia de la herramienta (uso comercial, titularidad) y no imitar estilo de artistas vivos o marcas.
- Riesgo reputacional: el público detecta la estética IA (piel plastificada, manos, texto raro) → baja confianza (ver 01 §6).

## 6. Vídeo en la web

### Hero en vídeo
- ¿Hace falta? Solo si el movimiento **comunica** (ambiente, proceso). Si no, una foto rinde mejor en LCP.
- **Especificación**: 6-15 s en bucle, sin cortes bruscos, 720p (máx. 1080p), 24-30 fps, **sin pista de audio**, **≤ 1-2 MB** (móvil idealmente < 1 MB o servir solo el poster).
- **Formatos** (el navegador usa la primera `<source>` que puede reproducir): AV1 (más ligero; Safari solo en dispositivos con decodificador hardware) → VP9 WebM → H.264 MP4 (universal).
- **Poster** obligatorio: primer fotograma en AVIF/WebP, es el que puntúa como LCP; precargarlo.

```html
<video autoplay muted loop playsinline preload="metadata"
       poster="/img/hero-poster.avif" width="1280" height="720" aria-hidden="true">
  <source src="/v/hero-av1.mp4" type='video/mp4; codecs="av01.0.05M.08"'>
  <source src="/v/hero-vp9.webm" type="video/webm">
  <source src="/v/hero-h264.mp4" type="video/mp4">
</video>
<button class="video-toggle" aria-pressed="false">Pausar vídeo</button>
```
```css
@media (prefers-reduced-motion: reduce) { .hero video { display: none; } .hero { background: url(/img/hero-poster.avif) center/cover; } }
```
```bash
# Codificación (sin audio: -an)
ffmpeg -i in.mov -vf scale=1280:-2 -an -c:v libsvtav1 -crf 38 -preset 6 hero-av1.mp4
ffmpeg -i in.mov -vf scale=1280:-2 -an -c:v libvpx-vp9 -crf 40 -b:v 0 hero-vp9.webm
ffmpeg -i in.mov -vf scale=1280:-2 -an -c:v libx264 -crf 28 -preset slow -movflags +faststart hero-h264.mp4
ffmpeg -i in.mov -frames:v 1 -vf scale=1280:-2 hero-poster.png   # luego a AVIF
```

### Accesibilidad del vídeo
- Movimiento automático > 5 s → **mecanismo de pausa** (WCAG 2.2.2). Decorativo: `aria-hidden="true"` y sin información solo en el vídeo.
- Vídeos con información (testimonio, tutorial): **subtítulos** `<track kind="captions" srclang="es">` (WebVTT), controles visibles, transcripción si hay mucha voz. Nada de autoplay con sonido.
- Vídeo de YouTube/Vimeo: fachada (miniatura + clic), `youtube-nocookie.com` y consentimiento de cookies (ver 08 §3).
- Reels verticales en la web: máx. 1-2 embebidos; mejor clip propio MP4 corto + enlace al perfil.

## 7. Formatos de imagen: lo que no está en 04 §2

- **Art direction** (recorte distinto, no solo tamaño):
```html
<picture>
  <source media="(max-width: 767px)" type="image/avif" srcset="hero-m-600.avif 600w, hero-m-1000.avif 1000w">
  <source media="(min-width: 768px)" type="image/avif" srcset="hero-d-1280.avif 1280w, hero-d-1920.avif 1920w">
  <img src="hero-d-1280.jpg" alt="..." width="1280" height="720" sizes="100vw" fetchpriority="high">
</picture>
```
  (cada `source` con su propia proporción; el CLS se controla con `aspect-ratio` por breakpoint en CSS.)
- **`object-fit: cover` + `object-position`** para centrar el sujeto sin recortar archivos nuevos.
- **Pipeline por lotes** (`sharp`):
```js
import sharp from "sharp";
for (const w of [480, 800, 1200, 1600]) {
  await sharp("in.jpg").rotate().resize({ width: w }).avif({ quality: 55 }).toFile(`out-${w}.avif`);
  await sharp("in.jpg").rotate().resize({ width: w }).webp({ quality: 78 }).toFile(`out-${w}.webp`);
}
```
  `.rotate()` aplica la orientación EXIF; sharp **elimina metadatos por defecto** (bueno para privacidad: quita GPS; malo si hay que conservar C2PA en imágenes IA → `.keepMetadata()` en ese caso, verificar).
- **Quitar el GPS** de las fotos del móvil antes de publicar (revela domicilios en fotos tomadas en casa).
- **PNG** solo para capturas/transparencia compleja; **JPEG XL**: no usar todavía en producción (soporte parcial) (verificar).
- Nombres de archivo descriptivos en minúsculas con guiones: `corte-bob-salon-centro-valencia.avif` (SEO de imágenes).
- Placeholder: color dominante o LQIP de < 1 KB como `background` del contenedor; evitar blur pesados en JS.

## 8. Identidad de marca mínima (para pymes sin marca)

- **Logo**: versión principal (horizontal) + versión compacta (símbolo o monograma para avatar y favicon). Ambas en **SVG** + PNG de respaldo, en positivo, negativo y monocromo. Área de respeto = altura de una letra. Tamaño mínimo legible (p. ej. 24 px alto en web).
- **Paleta**: 1 principal, 1 acento (CTA), 2-3 neutros (fondo, texto, bordes). Documentar HEX + RGB (+ CMYK si hay impresos). Comprobar contraste AA de texto y botones.
- **Tipografías**: 1 para titulares con carácter + 1 de lectura (o una familia variable). Licencia web clara; autoalojar.
- **Tono fotográfico**: 3 adjetivos (p. ej. "cálida, natural, cercana") + preset de color exportado (.xmp/.dng) para que cualquiera edite igual.
- **Guía de 1 página** (PDF o página `/marca` oculta):

```text
[Logo principal] [Logo compacto]  Usos correctos / 2 incorrectos (estirar, cambiar color)
Colores: Principal #.... | Acento #.... | Texto #.... | Fondo #.... | Borde #....
Tipos: Titular "X" 600 / Texto "Y" 400, tamaños base 18 px móvil
Foto: luz natural lateral, tonos cálidos, personas en acción, preset "Marca-01"
Iconos: Lucide trazo 1.5, color texto | Radios: 12 px | Sombras: ninguna/suave
Voz: tú/usted, 3 palabras que sí, 3 que no
```

- Tokens en CSS para que web y guía no diverjan:
```css
:root { --c-primario:#2E4A3F; --c-acento:#D98E5F; --c-texto:#1E1E1E; --c-fondo:#FAF7F2;
        --f-titular:"Fraunces", serif; --f-texto:"Inter", sans-serif; --radio:12px; }
```
- Si el cliente ya tiene logo malo: no rediseñar sin pedirlo; como mínimo, **vectorizar** y limpiar (Illustrator/Inkscape), nunca usar un JPG pixelado.

## 9. Iconografía SVG (implementación)

- SVG **inline** o sprite `<symbol>` + `<use>`; nada de fuentes de iconos (peor accesibilidad y rendimiento).
- `fill="currentColor"`/`stroke="currentColor"` para heredar color y modo oscuro.
- Decorativo: `aria-hidden="true" focusable="false"`; con significado sin texto: `role="img"` + `<title>` o `aria-label` en el botón.
- Optimizar con **SVGO** (quitar metadatos de editor, `viewBox` sí, `width/height` fijos no).
- Iconos propios: misma retícula (24×24), mismo grosor que el set elegido; si mezclas sets, se nota.
```html
<svg class="ico" aria-hidden="true" focusable="false"><use href="/icons.svg#telefono"></use></svg>
```

## 10. Favicons y OG images

**Favicon** (set mínimo, Evil Martians):
```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><!-- 180×180, fondo opaco -->
<link rel="manifest" href="/manifest.webmanifest"><!-- icons 192 y 512 (+ maskable) -->
```
- Usar el **logo compacto**, no el logo completo (ilegible a 16 px). El SVG puede adaptarse a modo oscuro con `@media (prefers-color-scheme: dark)` dentro del propio SVG.
- Apple touch: margen ~10-15 % y fondo de color de marca (iOS no respeta transparencia).

**Open Graph** (lo que se ve al compartir en WhatsApp, Facebook, LinkedIn, X):
```html
<meta property="og:image" content="https://dominio.es/og/home.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Interior del salón con logo">
<meta name="twitter:card" content="summary_large_image">
```
- 1200×630 px, JPG/PNG **< 300 KB** (WhatsApp falla con imágenes pesadas; verificar límite actual), URL absoluta.
- Contenido seguro en el centro (~1000×520): algunas apps recortan a cuadrado.
- Plantilla: foto real + logo + titular corto en tipografía de marca. Una por página clave (home, servicios, cada post).
- Probar con el Sharing Debugger de Facebook y la vista previa de LinkedIn Post Inspector; refrescar caché tras cambiar.

## 11. Consistencia visual web ↔ Instagram

- **Mismo preset** de color y mismas reglas de encuadre en ambos canales; la persona que llega desde Instagram debe "reconocer" la web en 1 s.
- Instagram cambió en 2025 la **cuadrícula del perfil a 3:4** (miniaturas recortadas al centro). Publicar fotos a **1080×1440 (3:4)** o 1080×1350 (4:5) y vigilar que el sujeto quede centrado. Portadas de Reels: diseñar para el recorte 3:4.
- Exportar desde la sesión: horizontal 3:2 (web), vertical 4:5/3:4 (feed), 9:16 (Stories/Reels) → planificarlo en la shot list.
- **Avatar** = logo compacto (círculo, se ve a ~110 px): igual que favicon.
- Bio con enlace a una página de destino de la web (no a la home genérica) con la misma estética de la última publicación destacada.
- Integrar Instagram en la web: **no** embeber el feed con widgets pesados (JS de terceros, cookies). Mejor 6-9 fotos seleccionadas, optimizadas y estáticas + botón "Ver en Instagram"; actualizarlas cada trimestre.
- Las fotos de Instagram reutilizadas en la web pasan por el mismo pipeline (§7) y el mismo control de consentimientos (§4).

## Checklist final

- [ ] Shot list con sección, ratio y orientación por cada foto; brief enviado al fotógrafo.
- [ ] Licencia de uso del fotógrafo por escrito (medios, duración, anuncios).
- [ ] Consentimientos firmados de todas las personas reconocibles, archivados y vinculados a archivos.
- [ ] Registro de licencias de bancos (URL, autor, fecha, captura).
- [ ] Ninguna foto de stock/IA representa local, equipo, clientes o resultados.
- [ ] Imágenes IA fotorrealistas etiquetadas; metadatos C2PA conservados si aplica.
- [ ] Preset único aplicado; balance de blancos coherente en toda la web.
- [ ] GPS/EXIF eliminado; nombres de archivo descriptivos; `alt` útil.
- [ ] AVIF/WebP, `srcset`+`sizes` reales, art direction en hero móvil/escritorio.
- [ ] Vídeo hero ≤ 2 MB, sin audio, AV1/WebM/MP4, poster, pausa, `prefers-reduced-motion`.
- [ ] Vídeos con voz subtitulados; embeds con fachada y consentimiento.
- [ ] Logo SVG (principal + compacto), paleta, tipos y guía de 1 página; tokens CSS.
- [ ] Iconos SVG de un solo set, `currentColor`, accesibles, optimizados con SVGO.
- [ ] Favicon ICO+SVG+apple-touch 180+manifest; OG 1200×630 probado en Facebook/WhatsApp.
- [ ] Web e Instagram: mismo preset, avatar = favicon, grid 3:4 revisado.

## Fuentes

- Cronoshare, precios fotografía corporativa/producto/book (2025): https://cronoshare.com/cuanto-cuesta/fotografia-corporativa · https://www.cronoshare.com/cuanto-cuesta/fotografia-producto-ecommerce · https://www.cronoshare.com/cuanto-cuesta/book-fotos
- Páxinas Galegas, sesión fotográfica para webs: https://www.paxinasgalegas.es/sesion-fotografica
- Trustlocal, coste fotógrafo por hora: https://trustlocal.es/coste/fotografo-coste/
- Unsplash License y FAQ: https://unsplash.com/license · https://help.unsplash.com/en/articles/2612331-why-can-t-i-compile-photos-from-unsplash-to-replicate-a-similar-or-competing-service · Unsplash+ License: https://unsplash.com/plus/license
- Pexels License: https://www.pexels.com/license/
- Adobe Stock, tipos de licencia: https://stock.adobe.com/license-terms (verificar precios)
- Comisión Europea, Code of Practice on marking and labelling AI-generated content (10-06-2026): https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content · FAQ: https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content
- Jones Day, resumen del código final (06-2026): https://www.jonesday.com/en/insights/2026/06/european-commission-publishes-final-code-of-practice-on-marking-and-labelling-aigenerated-content
- Reglamento (UE) 2024/1689, art. 50: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- LO 1/1982 (propia imagen): https://www.boe.es/buscar/act.php?id=BOE-A-1982-11196 · TRLPI: https://www.boe.es/buscar/act.php?id=BOE-A-1996-8930
- AEPD, guías sobre imagen y datos personales: https://www.aepd.es
- C2PA / Content Credentials: https://c2pa.org
- Can I use AV1: https://caniuse.com/av1 · Bitmovin, soporte AV1 en Apple: https://bitmovin.com/blog/apple-av1-support/
- web.dev, imágenes responsive y vídeo: https://web.dev/learn/design/responsive-images · https://web.dev/articles/replace-gifs-with-videos
- MDN, `<picture>` y art direction: https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images
- W3C WCAG 2.2, 2.2.2 Pausar, detener, ocultar: https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide
- sharp (documentación): https://sharp.pixelplumbing.com
- Evil Martians, How to Favicon: https://evilmartians.com/chronicles/how-to-favicon-in-six-files-that-fit-most-needs
- Open Graph protocol: https://ogp.me · Facebook Sharing Debugger: https://developers.facebook.com/tools/debug/
- Buffer, cambio de cuadrícula de Instagram a 3:4: https://buffer.com/resources/instagram-grid/ · Kapwing: https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/
- NN/g, fotos como contenido: https://www.nngroup.com/articles/photos-as-web-content/
