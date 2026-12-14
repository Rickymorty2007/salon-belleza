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
