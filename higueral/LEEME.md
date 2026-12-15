# Web de Higueral Restaurante

- **`higueral-completa.html`**: la web en un solo archivo, con las fotos dentro. Es el que hay que abrir o enviar.
- **`index.html` + `img/`**: la versión de trabajo, para editar. Las fotos solo se ven si la carpeta `img/` está al lado.

Después de editar `index.html`, regenera el archivo completo con `python3 empaqueta.py .` desde esta carpeta.

## Fotos
Las fotos de `img/` están recortadas de capturas de Instagram y Google, así que tienen poca resolución.
Para publicar la web conviene cambiarlas por los originales, guardadas en **WebP** (unos 1000 px de ancho) con el mismo nombre de archivo que tienen ahora en `img/` (los nombres son descriptivos para el SEO, p. ej. `fachada-higueral-calle-chiapas-las-rozas.webp`).
El logotipo está en WebP transparente: `higueral-restaurante-logo`, `higueral-logotipo` y `higueral-hoja-*`.

## SEO
Ver `INFORME-SEO.md`. El dominio provisional `https://www.higueralrestaurante.es/` aparece en `index.html`, `sitemap.xml`, `robots.txt` y `llms.txt`: cámbialo si el definitivo es otro. Las preguntas frecuentes están dos veces (en la página y en el JSON-LD): si cambias una, cambia la otra.

## Datos
El bloque `const DATOS` al principio del `<script>` contiene el horario de Google, las horas de reserva y la fecha de la cuenta atrás de Navidad.
La sección de Navidad está marcada en el HTML para borrarla cuando pasen las fiestas.

## Legal, privacidad y cookies
Ver `LEGAL-PENDIENTE.md`: qué datos faltan (en amarillo en `aviso-legal.html`, `privacidad.html` y `cookies.html`) y cómo añadir herramientas futuras sin saltarse el consentimiento.

## Versión 3 (afinado)
- **Navidad:** la sección se oculta sola a partir de `navidadHasta` (en `DATOS`, al final de `index.html`). Cámbiala o pon otra campaña.
- **Fotos de baja resolución:** comedor, gambas, zamburiñas, lámpara, mesa, salón y cartel de Navidad salen de capturas (180–443 px). Se ven bien gracias a los tamaños ajustados y al grano, pero conviene pedir al restaurante los originales (mínimo 1600 px) y sustituirlos con el mismo nombre.
- Móvil: menú a pantalla completa con teléfono, horario en vivo e Instagram.

## Versión 4 (revisión con la base de conocimiento, dic. 2026)

- Contraste WCAG 2.2 AA: el latón de los títulos y rótulos sobre fondo claro pasa a un tono más oscuro (`--laton-tit`, `--laton-tx`); en fondos oscuros se mantiene el latón original. axe-core: 0 errores en las 4 páginas (escritorio y móvil).
- Carruseles de cócteles y fotos, y tablas legales: accesibles con teclado.
- Enlace a opiniones de Google junto a la reserva y en el pie (pedir reseñas a todos los clientes, nunca a cambio de nada).
- Dirección escrita igual en toda la web (NAP).
- Alérgenos: aviso de que la información de los 14 alérgenos está disponible.
- Intro algo más corta (1,1 s).

Pendiente del restaurante (fuera de la web): carta completa con precios y alérgenos para publicarla en HTML; categoría principal y fotos en el Perfil de Empresa de Google; alta en Bing Places y Apple Business Connect; valorar CoverManager o TheFork con «Reservar con Google».
