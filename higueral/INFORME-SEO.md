# Informe SEO · Higueral Restaurante (Las Rozas de Madrid)

Fecha: 14/12/2026 · Web: una sola página (`index.html`). Diseño, colores, tipografías, fotos y animaciones no se han tocado.

> Dominio provisional usado en canonical, Open Graph, JSON-LD, sitemap y robots: `https://www.higueralrestaurante.es/`. Si el dominio final es otro, hay que buscarlo y reemplazarlo en `index.html`, `sitemap.xml`, `robots.txt` y `llms.txt`.

---

## 1. Auditoría inicial

**Lo que estaba bien:**
- HTML semántico: `header`, `main`, `section`, `address`, `footer` y un enlace para saltar al contenido.
- Teléfono clicable.
- Diseño responsive.
- Las animaciones se desactivan con `prefers-reduced-motion`.
- Las fotos se cargaban de forma diferida (lazy).

| Problema | Impacto |
|---|---|
| El H1 solo contenía el logotipo («Higueral»), sin «restaurante» ni «Las Rozas» | Alto |
| Sin canonical, Open Graph, Twitter Cards ni datos estructurados | Alto |
| Meta description sin una intención de búsqueda clara | Medio |
| Sin sitemap.xml, robots.txt ni página 404 | Medio |
| El horario solo existía si se ejecutaba JavaScript; buscadores e IA podían no leerlo | Alto |
| Los textos animados quedaban invisibles sin JavaScript | Medio |
| Los titulares H2 se leían pegados («Tradiciónespañola») | Medio |
| Imágenes en JPG/PNG sin `width`/`height` (riesgo de saltos de diseño, CLS) y con nombres genéricos (`gambas.jpg`) | Medio |
| Pocos enlaces internos dentro de los textos; «Dónde» no estaba en el menú | Medio |
| No había preguntas frecuentes, una fuente clave para Google y las IA | Alto |
| Textos breves, sin referencias a «comer / cenar en Las Rozas» | Medio |

## 2. Palabras clave

No tengo acceso a herramientas de volumen de búsqueda (Google Keyword Planner, Semrush). La selección se basa en:
- búsquedas reales observadas en Google para la zona, donde dominan TripAdvisor, OpenTable y Wanderlog con listados del tipo «mejores restaurantes en Las Rozas», «restaurantes románticos» y «cocina española tradicional»;
- lo que el restaurante ofrece de verdad.

**Principales (página de inicio):**
- restaurante en Las Rozas de Madrid
- restaurantes en Las Rozas
- dónde comer en Las Rozas
- dónde cenar en Las Rozas
- cocina española en Las Rozas
- reservar mesa en Las Rozas

**Secundarias, repartidas por secciones:**
- **Cocina:** cocina española tradicional con enfoque actual, chef Jesús Padilla, platos para compartir, comidas y cenas, abierto todos los días.
- **Carta:** tabla de quesos, zamburiñas, gambas, opciones veganas, alérgenos.
- **Coctelería:** cócteles de autor, sobremesa, cena en pareja.
- **El lugar:** restaurante con terraza en Las Rozas, salón, comedor.
- **Celebraciones:** comidas de empresa, cenas de Navidad, comidas en familia, grupos y celebraciones.
- **Ubicación:** Calle Chiapas, horario, cómo llegar, precio medio de 20–30 €.

Se han descartado de forma deliberada las palabras clave de cosas que no consta que ofrezcan: menú del día, arroces, carnes a la brasa, parking, eventos privados, «el mejor restaurante», etc.

## 3. Cambios realizados

- **Title:** `Higueral | Restaurante en Las Rozas de Madrid · Cocina española` (63 caracteres).
- **Meta description:** 156 caracteres, con ubicación, tipo de cocina, terraza, coctelería, horario y teléfono.
- **H1:** «Higueral · Restaurante en Las Rozas de Madrid». El logotipo se mantiene y el rótulo bajo él pasa de «Restaurante» a ese texto.
- **H2:** se mantienen los titulares creativos, ahora legibles con espacios. Las etiquetas de sección son descriptivas: «Cocina española en Las Rozas», «La carta · Para compartir», «Ubicación y horario».
- **H3:** platos, cócteles y preguntas.
- **Textos:** ampliados en Cocina, Carta, Coctelería, El lugar, Navidad, Reservas y Ubicación, con referencias naturales a comer, cenar y celebrar en Las Rozas.
- **Nueva sección «07 — Preguntas frecuentes»:** 7 preguntas reales (ubicación, cocina, horario, reservas, precio, terraza y veganos, grupos y empresas).
- **Pie de página:** descripción, menú de secciones y dirección completa.
- **Canonical, meta robots, Open Graph** (tipo restaurante, con dirección y teléfono) **y Twitter Card** con una imagen de 1200×630 creada a partir de su foto de la entrada.
- **Textos ALT:** reescritos en las 19 imágenes, descriptivos y sin repetir palabras clave.
- **Nada inventado:** ni premios, ni opiniones, ni platos, ni valoraciones.

## 4. SEO local

- **Nombre, dirección y teléfono idénticos** en cabecera, hero, sección de ubicación, pie, JSON-LD, Open Graph y llms.txt: Higueral Restaurante · Calle Chiapas, 4, Local 1, 28231 Las Rozas de Madrid · 917 19 47 21.
- **Horario escrito en el HTML:** ya no depende de JavaScript y coincide con Google.
- **Metadatos geográficos:** `geo.region` ES-MD y `geo.placename`.
- **Enlaces a Google Maps:** la ficha del restaurante y «Cómo llegar».
- **Zonas cercanas:** solo se menciona «noroeste de la Comunidad de Madrid». No he nombrado el barrio porque no he podido confirmarlo; quizá sea Yucatán / Las Cornisas.
- **Coordenadas GPS:** no se han puesto por el mismo motivo. Se pueden añadir (`geo`) cuando las confirméis en la ficha de Google.

## 5. Enlaces internos incorporados

- **Menú:** se añade «Dónde» (Ubicación).
- **Hero:** la dirección enlaza a Ubicación.
- **Cocina:** enlaza a Carta, Coctelería, Reservas y Ubicación.
- **Carta:** enlaza a Reservas y a Preguntas frecuentes.
- **Coctelería:** enlaza a Reservas.
- **El lugar:** enlaza a Ubicación y horario.
- **Navidad:** enlaza a Reservas y al teléfono.
- **Preguntas frecuentes:** enlazan a Ubicación, Carta, Coctelería y Reservas, además del teléfono e Instagram.
- **Pie:** menú con las 7 secciones.

Comprobado con navegador: **0 anclas rotas**.

## 6. Enlaces externos incorporados (salientes)

- Google Maps: la ficha y la ruta de «Cómo llegar».
- Instagram oficial (perfil y mensaje directo).
- VisitLasRozas (`visitlasrozas.es`), la web oficial de turismo del Ayuntamiento.

Todos se abren en otra pestaña con `rel="noopener"`. No se han añadido plataformas de reservas porque de momento no usan ninguna.

## 7. Estrategia de backlinks (enlaces entrantes, pendientes de conseguir)

Hoy la web **no tiene ningún enlace entrante**. Por orden de prioridad:

1. **Google Business Profile:** poner la URL de la web en la ficha. Es lo más importante.
2. **Ayuntamiento de Las Rozas:**
   - participar en la *Ruta de la Tapa de Las Rozas* (lasrozas.es publica cada año el listado de locales con enlaces);
   - pedir el alta en VisitLasRozas.
3. **Plataformas gastronómicas con perfil propio:** TripAdvisor, TheFork y, si la contratan, CoverManager. En cada una, enlace a la web y los mismos datos.
4. **Medios locales:** Las Rozas Info, revista municipal, prensa del noroeste de Madrid. Propuesta: una nota sobre el chef Jesús Padilla o la apertura.
5. **Bloggers e *influencers* gastronómicos de Madrid noroeste:** invitarles a comer y contarlo con enlace, sin pagar por el enlace.
6. **Asociaciones de empresarios y hostelería de Las Rozas.**

No conviene comprar enlaces ni darse de alta en directorios masivos de baja calidad.

## 8. Mejoras técnicas y rendimiento

- **Imágenes a WebP con nombres descriptivos** (ej.: `fachada-higueral-calle-chiapas-las-rozas.webp`): pasan de 1,65 MB a 0,88 MB (−47 %). Las grandes se han reducido a un máximo de 1000 px.
- **`width` y `height` en todas las imágenes:** evitan saltos de diseño (CLS).
- **LCP:** la foto de la entrada se precarga con prioridad alta.
- **`<noscript>`:** sin JavaScript, el texto se ve igual.
- **Archivos nuevos:**
  - `sitemap.xml` con sitemap de imágenes;
  - `robots.txt`;
  - `404.html` con enlaces de vuelta;
  - favicon y `apple-touch-icon`.
- **Versión de un solo archivo:** pasa de 2,3 MB a 1,1 MB.
- **Pruebas en escritorio (1440 px) y móvil (390 px):** 0 errores, 0 imágenes rotas, 0 desbordamiento horizontal, 1 solo H1, JSON-LD válido.

## 9. GEO (buscadores con IA)

- **JSON-LD `@graph`** con:
  - Restaurant (LocalBusiness): dirección, teléfono, horario por días, precio, cocina, servicios, chef, Instagram, mapa y una muestra de la carta (Menu → MenuSection → MenuItem, sin precios);
  - WebSite;
  - WebPage;
  - BreadcrumbList;
  - FAQPage, con las mismas preguntas que se ven en la página.
- **`llms.txt`:** ficha resumida y en texto plano para asistentes de IA.
- **Preguntas y respuestas** con frases completas y autocontenidas, que es lo que suelen citar las IA.
- **Misma identidad y lema** en toda la web: «Nuestras raíces, nuestro sabor».

## 10. Problemas pendientes (requieren acción vuestra)

1. **Dominio y alojamiento:** comprar el dominio, subir la web por HTTPS (Netlify o Vercel lo dan gratis) y, si el dominio cambia, sustituirlo donde se indica arriba.
2. **Google Search Console:**
   - verificar el dominio y enviar `sitemap.xml`;
   - probar los datos estructurados con la Prueba de resultados enriquecidos de Google.
3. **Google Business Profile:**
   - añadir la web;
   - comprobar que nombre, dirección, teléfono y horario sean idénticos;
   - subir fotos;
   - publicar novedades;
   - responder a las reseñas.
4. **Carta completa:** ahora enlaza a Google. Es la mayor oportunidad de contenido: publicarla en la web, como texto y no como foto o PDF, con precios y alérgenos.
5. **Fotos originales:** varias salen de capturas de Google y tienen baja resolución (comedor, gambas, zamburiñas, mesa, salón, lámpara, Navidad). Hacen falta las originales.
6. **Sección de Navidad:** quitarla o cambiarla en enero.
7. **Datos por confirmar:** barrio, coordenadas, aparcamiento, accesibilidad, si se aceptan mascotas, y un correo de contacto. Con ellos se amplían las preguntas frecuentes y el JSON-LD.
8. **Reservas online:** si contratáis CoverManager o TheFork, añadir su enlace en la web y en Google («Reservar con Google»).

## 11. Prioridades siguientes

1. Publicar la web con dominio y HTTPS, y enlazarla desde Google Business Profile.
2. Search Console y sitemap.
3. Carta completa en HTML.
4. Reseñas en Google: pedirlas en mesa o con un QR, y responderlas todas.
5. Ruta de la Tapa y VisitLasRozas: los primeros enlaces de autoridad local.
6. Fotos originales en alta calidad.
7. Páginas propias más adelante, cuando haya contenido real para ellas: carta, celebraciones y comidas de empresa, Navidad.

No se puede garantizar ninguna posición en Google: estas mejoras ponen la web en condiciones de competir, pero el resultado depende sobre todo de la ficha de Google, las reseñas y los enlaces locales.
