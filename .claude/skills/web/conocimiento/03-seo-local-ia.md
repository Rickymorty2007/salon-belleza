# 03 · SEO, SEO local y visibilidad en IAs (base de conocimiento, dic-2026)

> Uso: guía práctica para diseñar/mejorar webs de negocios, sobre todo locales en España.
> Los datos llevan fuente y año. "(≈)" = dato de fuente secundaria o no verificado en origen.

## 10 reglas clave

1. **La ficha de Google Business Profile (GBP) pesa más que la web para el Local Pack.** Categoría principal correcta = factor nº 1 (Whitespark 2026), por delante de la proximidad. Elegirla mal limita todo lo demás.
2. **Reseñas = palanca nº 2 y creciente.** Nota 4-5, volumen con texto y recencia. El 74 % solo mira reseñas de los últimos 3 meses; el 47 % descarta negocios con <20 reseñas (BrightLocal 2026). Hay que pedirlas siempre, nunca comprarlas.
3. **NAP idéntico en todas partes** (nombre, dirección, teléfono): web, GBP, Bing, Apple, directorios y redes. Usa el mismo formato hasta en los detalles: "C/" o "Calle", y el prefijo +34.
4. **Una URL por servicio principal y por ubicación**, con contenido propio (precios, proceso, fotos reales, FAQs). Nada de páginas puerta duplicadas por ciudad.
5. **Contenido útil con experiencia real (E-E-A-T)**: fotos propias, autor/profesional con nombre, datos concretos, casos. Google premia lo original y no lo genérico; desde 2024 el "helpful content" va dentro del algoritmo principal.
6. **Técnica limpia**: indexable, HTTPS, móvil primero, sitemap, canonical, Core Web Vitals en verde (LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1). Sin esto no hay ni SEO ni IA.
7. **Datos estructurados LocalBusiness (subtipo específico) en JSON-LD**, que cuadren exactamente con lo visible y con GBP. FAQ/HowTo ya no dan rich results.
8. **Para las IAs no hacen falta trucos**: Google dice que AI Overviews/AI Mode solo exigen estar indexado y con snippet. Lo que correlaciona con salir citado son las **menciones de marca** en la web (listas de "los mejores…", prensa, YouTube, foros) más que los backlinks.
9. **Cubre Bing Places y Apple Business**: ChatGPT y Copilot tiran de Bing, y Siri/Apple Maps de Apple. Son baratos de hacer y casi nadie los cuida.
10. **Mide negocio, no solo clics**: los AI Overviews reducen el CTR de la posición 1 en un ~58 % (Ahrefs, dic-2025). Mide llamadas, rutas, reservas y formularios (GBP Insights, GA4 con eventos, UTM en el enlace de GBP).

---

## 1. SEO técnico

### Indexación y rastreo
- Comprueba en Search Console: Inspección de URL, informe "Páginas" (indexadas / excluidas y por qué).
- `robots.txt` solo bloquea el **rastreo**, no la indexación. Para que algo no aparezca usa `noindex` (meta o cabecera) y **no** lo bloquees en robots, porque si no Google no ve el noindex.
- No bloquees CSS/JS: Google renderiza la página.
- El contenido importante tiene que ir en HTML renderizable. Nada de texto dentro de imágenes, y ojo con el contenido que solo aparece tras un clic de JS.
- 1 versión canónica del dominio: https + con/sin www, con redirección 301 desde las demás.
- Las 404 reales devuelven 404 (evita los soft 404). Las páginas eliminadas con sustituto van con 301 a la más parecida, no a la home.
- Mobile-first: Google indexa la versión móvil, así que tiene que tener el mismo contenido y los mismos datos estructurados que la de escritorio.

### Sitemap
- `sitemap.xml` solo con URLs canónicas, indexables y con 200. `lastmod` real (Google ignora `priority` y `changefreq`).
- Decláralo en `robots.txt` (`Sitemap: https://…/sitemap.xml`) y envíalo en Search Console. En Bing, Bing Webmaster Tools (puede importar desde GSC).
- **IndexNow** (Bing, Yandex, Seznam…): notifica los cambios al instante. Útil porque Bing alimenta a ChatGPT y Copilot. Google no lo usa.

### Canonical
- `<link rel="canonical" href="URL absoluta">` autorreferente en cada página indexable.
- Parámetros (utm, filtros, ?ref=) → canonical a la URL limpia.
- No mezcles señales: una URL canonicalizada no puede estar en el sitemap ni tener noindex.
- Canonical es una sugerencia; Google puede elegir otra si el enlazado interno o el sitemap contradicen.

### Rendimiento (Core Web Vitals, umbrales "bueno", percentil 75 de usuarios reales)
- **LCP** ≤2,5 s: optimiza la imagen hero (AVIF/WebP, `fetchpriority="high"`, sin lazy-load en la hero) y usa un servidor/CDN rápido.
- **INP** ≤200 ms (sustituyó a FID en marzo de 2024): menos JS, sin scripts de terceros pesados (chat, widgets de reseñas, píxeles) y tareas largas troceadas.
- **CLS** ≤0,1: pon `width`/`height` en imágenes, reserva el espacio de banners/cookies y usa `font-display` con fuentes de métricas parecidas.
- CWV es un factor de desempate, no de primer orden, pero afecta a la conversión.

### Datos estructurados (schema.org, JSON-LD)
- Formato recomendado: JSON-LD en `<head>` o `<body>`. Valida con la Prueba de resultados enriquecidos y con validator.schema.org.
- Regla de oro: **lo marcado tiene que ser visible en la página y verdadero**. Marcar reseñas propias (self-serving) en LocalBusiness/Organization **no** da estrellas y puede tratarse como spam.
- **LocalBusiness, usa el subtipo más preciso**:
  - Belleza: `BeautySalon`, `HairSalon`, `NailSalon`, `DaySpa`, `HealthAndBeautyBusiness`
  - Hostelería: `Restaurant`, `CafeOrCoffeeShop`, `BarOrPub`, `Bakery`, `Hotel`, `BedAndBreakfast`
  - Salud: `Dentist`, `Physician`, `MedicalClinic`, `Optician`, `Pharmacy`, `VeterinaryCare`; fisioterapia: `MedicalBusiness` + `medicalSpecialty`
  - Profesionales: `LegalService`/`Attorney`, `AccountingService`, `Notary`, `RealEstateAgent`, `InsuranceAgency`
  - Hogar: `Plumber`, `Electrician`, `HVACBusiness`, `Locksmith`, `RoofingContractor`, `HousePainter`, `MovingCompany`
  - Otros: `AutoRepair`, `ExerciseGym`, `SportsActivityLocation`, `Store` (y subtipos: `ClothingStore`, `Florist`…), `ChildCare`, `EducationalOrganization`, `PetStore`
- Propiedades clave: `name`, `address` (PostalAddress: streetAddress, addressLocality, postalCode, addressRegion, addressCountry "ES"), `geo`, `telephone` (+34…), `url`, `image`, `logo`, `openingHoursSpecification` (con festivos/especiales), `priceRange`, `areaServed` (negocios a domicilio), `sameAs` (GBP/Maps, Instagram, Facebook, TripAdvisor, Doctoralia…), `hasMap`, `paymentAccepted`.
- Restaurantes: `servesCuisine`, `hasMenu`/`menu`, `acceptsReservations`.
- Servicios: `Service` u `OfferCatalog` con `Offer` y `price` + `priceCurrency` "EUR".
- Multi-sede: un `@id` por sede (`https://dominio/sede/#localbusiness`) y una `Organization` padre con `subOrganization`/`parentOrganization`.
- Otros útiles: `BreadcrumbList`, `Organization` (home), `Person` (profesionales y autores: E-E-A-T), `Article`/`BlogPosting`, `Event`, `Product` (+`Offer`, `MerchantReturnPolicy` en e-commerce), `VideoObject`, `Review`/`AggregateRating` **solo** sobre productos y servicios de terceros o de producto.
- **Ya no rinde**: FAQ rich results desaparecieron el 7-may-2026 (antes, desde 2023, solo los mostraban webs gubernamentales y de salud). HowTo se retiró en 2023. El marcado FAQPage sigue siendo válido y no penaliza: ayuda a entender la página, pero no esperes nada visual. En 2025 Google retiró además 7 tipos menores (Course Info, Learning Video, etc.).

### hreflang (webs multilingües: es / ca / eu / gl / en)
- Cada versión enlaza a todas, incluida ella misma: `<link rel="alternate" hreflang="es-ES" href="…">`, `ca-ES`, `en`, y además `x-default`.
- Las anotaciones tienen que ser **recíprocas**; si no, se ignoran. Códigos ISO 639-1 (+ ISO 3166-1 opcional): `ca-ES` es válido, `es-CA` significa español de Canadá.
- Cada idioma con su URL propia (`/ca/`, `/en/`). No uses cookies ni la IP para cambiar el idioma en la misma URL.
- Canonical autorreferente por idioma, nunca apuntando a la versión en español.
- Traducción humana o revisada. La traducción automática masiva sin revisar puede contar como "scaled content abuse".

---

## 2. SEO on-page

- **Title** (≈50-60 caracteres o ~580 px): `Servicio principal en Barrio/Ciudad | Marca`. Único por página. Google reescribe muchos titles (≈60 % según estudios de 2022-2023) si no encajan con la búsqueda o con el H1.
- **Meta description** (≈140-160 caracteres): no posiciona, pero mejora el CTR. Beneficio + prueba (nota, años, precio desde) + CTA. Google la reescribe a menudo.
- **H1** único y alineado con el title. H2/H3 por subtemas (servicios, precios, proceso, FAQs, zona). Jerarquía semántica, no estética.
- **Primeras líneas**: di qué haces, dónde y para quién. Responde la pregunta principal pronto; esto también facilita que la IA te cite.
- **URLs** cortas y descriptivas: `/servicios/mechas-balayage/`, `/peluqueria-chamberi/`. Sin fechas ni IDs.
- **Enlazado interno**:
  - Home → servicios → subservicios; footer con NAP y enlaces a las sedes.
  - Anclas descriptivas ("tratamiento de keratina"), no "pinche aquí".
  - Ninguna página huérfana. Las importantes, a ≤3 clics.
  - Breadcrumbs visibles + BreadcrumbList.
  - Desde el blog, enlaza a las páginas de servicio (que son las que convierten).
- **Imágenes**:
  - Fotos **reales** del local, el equipo y los trabajos (las de banco no aportan E-E-A-T y la IA las detecta).
  - `alt` descriptivo y natural ("Corte bob con flequillo en salón de Chamberí"), sin relleno de keywords.
  - Nombre de archivo descriptivo, WebP/AVIF, `srcset`, lazy-load salvo en la hero, dimensiones fijadas.
  - Pie de foto cuando aporte contexto. Las fotos con texto relevante deben tener ese texto también en HTML.
  - Geoetiquetar EXIF **no** sirve para posicionar (mito).
- **Página de contacto/ubicación**: NAP en texto (no en imagen), mapa embebido, cómo llegar (metro, parking), horario, teléfono `tel:` clicable y botón de WhatsApp.
- **Velocidad de conversión**: CTA visible ("Reservar cita", "Llamar") en el primer pantallazo del móvil. Booking online integrado (Treatwell, Booksy, TheFork, Doctoralia…) o propio.

---

## 3. Contenido: E-E-A-T, intención y actualizaciones de Google

### Intención de búsqueda
- **Local/transaccional** ("peluquería cerca de mí", "dentista urgencias Valencia"): ganan GBP y una página de servicio + ubicación con precios, horario y reserva.
- **Informacional** ("cuánto dura la keratina"): artículo o FAQ con respuesta directa arriba y detalle debajo. Hoy la responde a menudo la IA, así que el objetivo es **ser la fuente citada**.
- **Comparativa** ("mejor clínica dental en Sevilla"): aquí deciden las listas de terceros, las reseñas y las menciones. Hay que trabajar la presencia fuera de la web.
- Analiza qué tipo de página ocupa ya el top 10 (guía, ficha, listado) y produce ese formato, pero mejor.

### E-E-A-T (Experiencia, Pericia, Autoridad, Confianza)
- **Experiencia**: fotos y vídeos propios, antes/después (con consentimiento), casos, procesos explicados por quien los hace.
- **Pericia**: profesional con nombre, titulación y nº de colegiado (salud, abogacía), bio y página de autor con `Person`.
- **Autoridad**: menciones en prensa local, asociaciones y premios, enlaces de webs del sector y de la ciudad.
- **Confianza**, la más importante: NAP, CIF/razón social, aviso legal, política de privacidad y cookies (RGPD/LSSI), precios claros, reseñas reales, HTTPS, condiciones de cancelación.
- YMYL (salud, dinero, legal) exige más: revisión profesional visible y fecha de actualización.

### Contenido útil, cómo se ve
- Responde mejor que nadie a la pregunta real: precios (o rango), duración, cuidados, para quién no es adecuado, preguntas frecuentes reales (de WhatsApp, de las llamadas, de las reseñas).
- Información original: datos propios, encuestas a clientes, la experiencia del oficio. Si lo puede escribir cualquiera, no vale.
- Actualiza con fecha visible y cambios reales; cambiar solo la fecha no sirve.
- Pocas páginas buenas > muchas finas. Fusiona o elimina el contenido flojo (301).

### Actualizaciones de Google 2024-2026 (lo relevante)
- **Mar-2024**: Helpful Content integrado en el core; nuevas políticas de spam: *scaled content abuse* (contenido masivo, con IA o no, sin valor), *site reputation abuse* (contenido de terceros alojado para aprovechar la autoridad del dominio) y *expired domain abuse*.
- **INP** sustituye a FID (mar-2024).
- **May-2024**: llegan los AI Overviews (en España, después y de forma gradual). **Modo IA** en España: 8-oct-2025.
- Core updates de 2025 (mar, jun, dic) y 2026: Discover (feb), core + spam (mar), core (21-may a 2-jun). Google no da guía nueva y remite a la documentación de contenido útil.
- Recuperarse de un core update suele requerir mejoras reales y esperar al **siguiente** core update (meses).
- FAQ rich results eliminados (may-2026). Q&A de GBP retirado (API cerrada el 3-nov-2025) y sustituido por respuestas de IA ("Ask Maps").
- Contenido con IA: está permitido si es útil y supervisado. Lo que se penaliza es el **escalado sin valor**, no la herramienta.

---

## 4. SEO local: Google Business Profile

### Factores del Local Pack (Whitespark Local Search Ranking Factors 2026, 47 expertos, 187 factores, publicado en nov-2025)
- Top individual: **1) categoría principal de GBP**, 2) proximidad al usuario. Después vienen las keywords en el nombre del negocio (real, nunca inventadas) y los factores de reseñas. **El 5.º es estar abierto en el momento de la búsqueda**, y el 7.º la dirección visible.
- Tendencia 2026: **suben las reseñas y las señales de comportamiento** (clics, llamadas, rutas). Bajan ligeramente el on-page, los enlaces y las citas.
- Por grupos (≈): la ficha GBP sigue siendo el bloque mayor (~30 %); las reseñas pasan de ~16 % (2023) a ~20 % (2026); después on-page, enlaces, comportamiento, citas y personalización.
- Para el **ranking orgánico local** (los 10 azules) pesan más el on-page y los enlaces que en el pack.
- Nuevo en 2026: un bloque de **visibilidad en IA**, cuyo factor nº 1 es salir en listas curadas tipo "los mejores X en Ciudad".

### Configuración de la ficha
- **Nombre**: exactamente el real (rótulo, documentación). Meter keywords ("Salón Ana – Peluquería Barata Madrid Centro") viola las directrices y lleva a suspensión o a edición por la competencia; aun así funciona, y por eso se denuncia.
- **Categoría principal**: la más específica que describa el negocio principal (mira las de los 3 primeros del pack con extensiones como GMB Everywhere o PlePer). Añade **categorías secundarias** relevantes (hasta 9) sin pasarte.
- **Servicios y productos**: todos, con descripción y precio. Alimentan las respuestas de IA de Maps.
- **Atributos**: accesibilidad, pagos, "dirigido por mujeres", wifi, reserva online…
- **Horario**: completo y con **horarios especiales** en los festivos (nacionales, autonómicos y locales). Estar cerrado en ese momento te quita del pack.
- **Descripción** (750 caracteres): qué, dónde, para quién y qué te diferencia. Sin URLs ni promociones.
- **Zona de servicio** (negocios a domicilio): oculta la dirección si no se atiende en el local. Pon ciudades o zonas realistas.
- **Enlaces**: web (mejor a la página de la sede, con UTM), reserva y menú. Las integraciones de reserva ("Reservar con Google") vía socios.
- **Mensajería**: Business Chat retirado; Google empuja a WhatsApp/SMS.

### Fotos y vídeos
- Sube tú: logo, portada, fachada (para reconocer el local), interior, equipo y trabajos. Fotos reales, bien iluminadas, sin texto ni filtros excesivos.
- Ritmo constante (p. ej. varias al mes). El dato clásico de BrightLocal (2019): las fichas con >100 fotos reciben bastantes más llamadas y rutas. Es correlación, no causa.
- Vídeos cortos (≤30 s) del local o de los procesos.
- Las fotos sirven sobre todo para **conversión**. Que influyan en el ranking es dudoso.

### Publicaciones (Posts)
- Tipos: novedad, oferta y evento. Ahora se pueden programar y publicar en varias sedes.
- Impacto directo en ranking: bajo o incierto. Sirven para conversión, para dar señal de actividad y como fuente para la IA de Maps.
- Ritmo práctico: 1/semana o 2-4/mes con foto propia, oferta concreta y CTA.

### Reseñas y respuestas
- Datos (BrightLocal LCRS 2026): el 97 % lee reseñas; el 74 % solo se fija en las de los últimos 3 meses; el 47 % no elige un negocio con <20 reseñas; el 85 % es más propenso a ir tras leer reseñas positivas y el 77 % se echa atrás por las negativas.
- **Pide reseñas a todos los clientes** (enlace corto o QR de GBP en el ticket, por WhatsApp tras el servicio o en el mostrador). Constancia > picos.
- Anima a mencionar el **servicio concreto y el barrio** en la reseña (sin dictarla): la IA de Maps las usa para responder ("¿hacen balayage?").
- **Responde todas**: rápido, personalizadas y sin plantilla. En las negativas: agradecer, reconocer, dar una solución fuera de línea y no discutir. No incluyas datos personales ni de salud del cliente.
- Google prueba sugerencias de respuesta con IA. Revísalas antes de publicar.
- Las reseñas falsas o abusivas se denuncian desde GBP (herramienta de gestión de reseñas).
- **Legal en España**: desde 2022 (RDL 24/2021, que traspone la directiva Ómnibus) es práctica desleal publicar o encargar reseñas falsas y manipularlas, y mostrar solo las positivas eliminando las negativas. La Ley 10/2025 (≈ en vigor desde el 28-dic-2025) añade obligaciones sobre la veracidad y la recencia de las reseñas que muestre el negocio. Google además prohíbe incentivar reseñas (descuentos, regalos) y el *review gating* (pedirlas solo a los clientes satisfechos).

### Otros
- Verificación: hoy suele ser por vídeo. Hay que tener rótulo, herramientas y documentos a mano.
- Evita cambios masivos de nombre, dirección o categoría de golpe: pueden provocar una nueva verificación o una suspensión.
- Revisa con frecuencia las "ediciones sugeridas" por usuarios o por Google.
- Mide en el Rendimiento de GBP (búsquedas, llamadas, rutas, clics web) y con UTM en GA4.

---

## 5. NAP y citas (directorios)

- Las citas (menciones de NAP) pesan menos que antes en el ranking, pero **la coherencia sigue siendo base**: la usan Google, Bing, Apple y las IAs para verificar que el negocio existe y sus datos.
- Prioridad en España:
  - **Fuentes de datos**: Bing Places, Apple Business, Facebook, Instagram, Páginas Amarillas, QDQ, Cylex, Hotfrog, Foursquare (alimenta apps y algunas IAs), Yelp ES y Waze.
  - **Verticales** (más valor que los genéricos): hostelería (TripAdvisor, TheFork, Restaurant Guru), belleza (Treatwell, Booksy, Fresha), salud (Doctoralia, Top Doctors), hogar (Habitissimo, Cronoshare), abogados y asesores (colegios profesionales), alojamiento (Booking, Airbnb).
  - **Locales**: cámara de comercio, ayuntamiento y asociaciones de comerciantes, prensa local, webs del barrio y blogs de la ciudad. Dan cita, enlace y "mención de marca".
- Auditoría: busca el teléfono antiguo y las direcciones viejas entre comillas y corrige duplicados. Herramientas: BrightLocal, Whitespark Citation Finder, Yext o Uberall (estos dos, de pago recurrente; si cancelas, a veces se revierte).
- No compres "500 directorios": el spam de directorios basura no aporta y puede ensuciar los datos.

---

## 6. Bing Places y Apple Maps

- **Bing Places for Business**: se reclama gratis e **importa desde GBP** en minutos. Importa mucho porque **ChatGPT Search y Copilot usan el índice de Bing**. Da de alta la web en Bing Webmaster Tools y activa IndexNow.
- Estudio BrightLocal (datos de nov-2024, EE. UU.): en las búsquedas locales de ChatGPT, el 58 % de las fuentes eran **webs de negocios** y solo el 15 % directorios. Tener una web clara con NAP, servicios y zona cuenta mucho.
- Yelp licenció sus datos a OpenAI (2026, ≈). En España Yelp pesa poco, pero cuesta poco tener la ficha bien.
- **Apple**: Apple Business Connect pasó a **Apple Business** (abr-2026; los datos migran solos). Ficha de Apple Maps con fotos, horario, "Showcases" (promos), acciones personalizadas (reservar, pedir) y estadísticas. Alimenta Siri, Maps, Spotlight y Wallet. Las valoraciones de Apple Maps las hacen los usuarios desde el iPhone (pulgar arriba/abajo) y también muestra reseñas de socios (TripAdvisor, Yelp…).
- El iPhone ronda el ~25-30 % del mercado español, así que no es despreciable en búsquedas de "cerca de mí" por voz.

---

## 7. Aparecer en respuestas de IA (GEO / AEO)

### Contexto y datos
- AI Overviews: >2.500 M usuarios/mes; Modo IA: >1.000 M (Google, 2026). Modo IA en España desde oct-2025.
- Los AI Overviews reducen el CTR de la posición 1 un **~58 %** (Ahrefs, dic-2025; en abr-2025 era −34,5 %). Seer Interactive mide entre −49 % y −65 %. Las búsquedas locales transaccionales se ven menos afectadas que las informacionales.
- El uso de IA para buscar negocios locales pasó del 6 % (2025) al **45 %** (BrightLocal 2026, ≈). Solo el 23 % se fía únicamente del resumen; el 59 % va a ver las fichas de reseñas.
- Correlaciones (Ahrefs, 75.000 marcas, 2025): **menciones de marca en la web** (r≈0,66) >> backlinks (r≈0,22) para AI Overviews. Las menciones en **YouTube**, la señal más fuerte en ChatGPT, AI Mode y AIO (r≈0,74). La mitad inferior en menciones es prácticamente invisible. Es correlación, no causa.

### Qué dice Google (guía oficial de funciones de IA, 2025-2026)
- **No hay requisitos especiales**: basta con estar indexado y poder mostrar snippet. Valen los mismos fundamentos SEO.
- No hacen falta (Google): llms.txt, schema "para IA", trocear el contenido en "chunks" ni reescribir para la IA.
- Control: `nosnippet`, `data-nosnippet`, `max-snippet` y `noindex`. En 2026 Google prueba (empezando por Reino Unido) un interruptor en Search Console para excluirse de las funciones generativas, más informes de aparición en IA. El tráfico desde AIO y Modo IA ya cuenta dentro del de Search Console.
- **llms.txt**: ningún sistema de IA principal lo usa para descubrir o elegir fuentes (Mueller, 2025-2026). Es opcional e irrelevante para el ranking.

### Qué hacer (práctico)
1. **Bases SEO + indexación en Google y Bing.** ChatGPT y Copilot dependen de Bing; Perplexity tiene índice propio y también tira de Bing y Google. No bloquees en robots.txt a `OAI-SearchBot`, `PerplexityBot`, `Bingbot` ni `Googlebot` si quieres aparecer. `GPTBot` y `Google-Extended` son para **entrenamiento**, y bloquearlos no te quita de la búsqueda.
2. **Respuestas directas y extraíbles**: arranca cada sección con la respuesta en 1-2 frases y luego el detalle. Usa listas y tablas (precios, horarios, comparativas) y encabezados en forma de pregunta real.
3. **Datos concretos y verificables**: precios, duración, nº de profesionales, años, zona atendida, marcas que usas. La IA prefiere hechos citables a los adjetivos.
4. **Entidad clara**: el mismo nombre, NAP, descripción y `sameAs` en todas partes. Organization/LocalBusiness con `@id`. Página "Sobre nosotros" con historia y personas.
5. **Menciones de terceros (lo que más mueve la aguja)**:
   - Salir en listas de "los mejores [servicio] en [ciudad]" (blogs locales, prensa, guías).
   - Reseñas en varias plataformas.
   - Reddit, Forocoches y foros locales: participación auténtica, sin spam.
   - YouTube: vídeos propios con el nombre del negocio y la ciudad.
6. **Reseñas ricas en detalle** (servicio, barrio, profesional): la IA de Maps y ChatGPT resumen reseñas.
7. **Contenido fresco**: las IAs favorecen lo reciente en consultas con fecha. Actualiza precios y temporadas.
8. **Mide**: pregunta periódicamente a ChatGPT, Perplexity, Gemini y Modo IA las consultas clave ("mejor peluquería en Chamberí") y anota si sales y con qué fuente. En GA4, segmenta el tráfico de referencia de chatgpt.com, perplexity.ai, copilot y gemini. Herramientas: Ahrefs Brand Radar, Semrush AI Toolkit, Profound, Peec AI.

---

## 8. Qué ya NO funciona (o resta)

- Keyword stuffing en títulos, alt, textos o en el nombre de GBP. Puede dar resultados a corto plazo, pero acaba en suspensión o denuncia.
- **Páginas puerta** por ciudad o barrio con el mismo texto cambiando el topónimo (*doorway pages* / *scaled content abuse*).
- Contenido masivo generado con IA sin revisión ni valor propio.
- Comprar enlaces, PBNs, intercambios masivos y dominios caducados para redirigir (*expired domain abuse*).
- Alquilar subdirectorios a terceros (*site reputation abuse*).
- Reseñas falsas, compradas, incentivadas o con gating. Además de ilegal en España, Google las borra en bloque y puede bloquear las reseñas nuevas o mostrar un aviso en la ficha.
- Direcciones virtuales o coworkings sin atención presencial para la ficha GBP. Varias fichas para el mismo negocio.
- Meta keywords, geoetiquetar fotos, "densidad de keyword", textos larguísimos "para SEO" que nadie lee.
- Esperar estrellas en las SERP con FAQPage/HowTo o con reseñas propias marcadas en LocalBusiness.
- llms.txt o "schema para IA" como atajo para salir en IAs.
- Depender solo del tráfico orgánico informacional: la IA lo absorbe. Hay que orientarse a la conversión y a la marca.
- Q&A de GBP "sembradas" por el propio negocio: la función ya no existe. Esa información va ahora en servicios, descripción, atributos y la web.

---

## 9. Checklist final

**Técnico**
- [ ] HTTPS, un único dominio canónico (301), móvil correcto
- [ ] Search Console + Bing Webmaster Tools verificados; sitemap enviado; IndexNow
- [ ] robots.txt sin bloquear CSS/JS ni bots de búsqueda (Googlebot, Bingbot, OAI-SearchBot, PerplexityBot)
- [ ] Canonical autorreferente; sin noindex por error; 404 y 301 correctas
- [ ] CWV en verde (LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1) en datos de campo
- [ ] JSON-LD con el subtipo LocalBusiness preciso, NAP, geo, horario, sameAs y priceRange; BreadcrumbList; validados
- [ ] hreflang recíproco + x-default si hay varios idiomas

**On-page y contenido**
- [ ] Title y meta únicos por página (servicio + zona + marca)
- [ ] Un H1 por página; H2 por subtemas; respuesta directa arriba
- [ ] Una página por servicio principal y por sede, con precios, fotos reales, FAQs y CTA
- [ ] Enlazado interno lógico; ninguna página huérfana; breadcrumbs
- [ ] Imágenes WebP/AVIF, alt descriptivo, dimensiones fijadas, hero sin lazy-load
- [ ] Página "Sobre nosotros" y profesionales con nombre, credenciales y `Person`
- [ ] Aviso legal, privacidad, cookies, CIF; NAP en el footer en texto

**Local**
- [ ] GBP verificado: categoría principal óptima + secundarias, servicios, atributos, descripción
- [ ] Horario y festivos actualizados; enlace web con UTM; enlace de reserva
- [ ] Fotos reales subidas cada mes; posts 2-4 al mes
- [ ] Sistema de petición de reseñas (QR o WhatsApp) y respuesta al 100 % en menos de 48 h
- [ ] Bing Places y Apple Business reclamados y coherentes
- [ ] NAP idéntico en Facebook, Instagram, directorios verticales y generales; duplicados eliminados

**IA**
- [ ] Indexado en Google y Bing; snippets permitidos
- [ ] Datos concretos y citables (precios, duración, zona) en HTML
- [ ] Estrategia de menciones: listas "mejores de", prensa local, YouTube, colaboraciones
- [ ] Revisión mensual de presencia en ChatGPT, Perplexity, Gemini y Modo IA + referencias de IA en GA4

---

## Fuentes
- Whitespark – Local Search Ranking Factors 2026 (publicado en nov-2025): https://whitespark.ca/local-search-ranking-factors/ (2025)
- Reputation.com – Whitespark 2026: three insights: https://reputation.com/resources/articles/whitespark-2026-three-insights-every-brand-should-know (2025)
- Uberall – Local search ranking factors: https://uberall.com/en-gb/resources/blog/the-most-important-local-search-ranking-factors-you-need-to-know-now (2025-2026)
- BrightLocal – Local Consumer Review Survey 2026: https://www.brightlocal.com/research/local-consumer-review-survey/ (2026)
- PinMeTo – resumen de la LCRS 2026: https://www.pinmeto.com/news/brightlocal-local-consumer-review-survey-2026/ (2026)
- BrightLocal – Uncovering ChatGPT search sources: https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/ (2025)
- Search Engine Land – How ChatGPT conducts local searches: https://searchengineland.com/how-does-chatgpt-conduct-local-searches-454894 (2025)
- Google Search Central – AI features and your website: https://developers.google.com/search/docs/appearance/ai-features (2025-2026)
- Google Search Central – Top ways to succeed in AI search: https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search (2025)
- Google – New controls for website owners (AI features): https://blog.google/products-and-platforms/products/search/new-controls-website-owners/ (2026)
- Google España – El Modo IA llega a España: https://blog.google/intl/es-es/productos/la-busqueda-de-google-el-modo-ia-llega-a-espana/ (2025)
- Ahrefs – AI Overviews reduce clicks by 58%: https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026)
- Ahrefs – AI Overview brand visibility factors (75K brands): https://ahrefs.com/blog/ai-overview-brand-correlation/ (2025)
- Ahrefs – Brand visibility factors in ChatGPT, AI Mode y AIO: https://ahrefs.com/blog/ai-brand-visibility-correlations/ (2025)
- Search Engine Journal – Mueller: llms.txt no ayuda a diferenciar sitios: https://www.searchenginejournal.com/googles-mueller-says-llms-txt-cant-help-llms-differentiate-sites/545041/ (2025-2026)
- Search Engine Roundtable – No AI system uses llms.txt: https://www.seroundtable.com/google-llms-txt-39607.html (2025)
- Search Engine Land – Google ya no da soporte a FAQ rich results: https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957 (2026)
- Search Engine Roundtable – Google drops FAQ rich results: https://www.seroundtable.com/google-drops-faq-rich-results-41298.html (2026)
- Search Engine Land – May 2026 core update: https://searchengineland.com/google-may-2026-core-update-rolling-out-now-478430 (2026)
- GSQI – Análisis del core update de mayo de 2026: https://www.gsqi.com/marketing-blog/core-roars-back-google-may-2026-core-update-analysis/ (2026)
- Search Engine Roundtable – Q&A de Maps sustituido por "Ask": https://www.seroundtable.com/google-maps-qa-feature-ask-40594.html (2025)
- PinMeTo – Google Business Profile updates 2026: https://www.pinmeto.com/blog/google-business-profile-updates-2026/ (2026)
- Apple Newsroom – Introducing Apple Business: https://www.apple.com/uk/newsroom/2026/03/introducing-apple-business/ (2026)
- Cuatrecasas – Reseñas falsas online, regulación: https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/resenas-falsas-online-regulacion-actual-vias-actuacion (2022-2025)
- Comunidad de Madrid – Reseñas online: https://www.comunidad.madrid/node/73353 (2022-2026)
- Google Search Central – Políticas de spam (scaled content, site reputation, expired domain abuse): https://developers.google.com/search/docs/essentials/spam-policies (2024)
- web.dev – Core Web Vitals (umbrales LCP/INP/CLS): https://web.dev/articles/vitals (2024)
