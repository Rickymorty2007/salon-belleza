# 06 · Guía por sectores (parte 1) — España, dic. 2026

> Base para diseñar webs de negocio según su sector. Mismo esquema en cada bloque:
> **Objetivo · Secciones · Funcionalidades y herramientas · Contenido y fotos · Schema.org · Errores · Métricas · Ejemplos**.
> Ejemplos reales: son referencias a revisar (las webs cambian); úsalos para estudiar patrones, nunca para copiar marca ni textos.

## 0. Reglas comunes a los 4 sectores

- **Móvil primero de verdad**: en España ~88 % de compradores online usa el smartphone como herramienta principal (DHL 2025). Diseña a 375 px y luego amplía.
- **Una acción principal por sector** (Reservar / Pedir cita / Comprar) visible en cabecera fija y repetida tras cada bloque. Botón secundario: llamar o WhatsApp.
- **NAP coherente** (nombre, dirección, teléfono) idéntico en web, Perfil de Empresa de Google, redes y plataformas. El Perfil de Empresa suele traer más tráfico que la propia web en negocios locales: enlázalo y llévalo al día (horarios festivos, fotos, respuestas a reseñas).
- **Reservar con Google**: el botón «Reservar» en Búsqueda/Maps requiere Perfil verificado + proveedor de reservas integrado (CoverManager, TheFork, Booksy, Treatwell, etc.). Elige proveedor que lo soporte.
- **Bizum** es ya el 2.º medio de pago online en España (cuota del 20-30 % según comercios/bancos; >111.000 comercios online lo aceptan). Ofrecerlo en checkout, señales y bonos.
- **Legal mínimo**: aviso legal (LSSI 34/2002), privacidad (RGPD/LOPDGDD), cookies con rechazo igual de fácil que aceptar, condiciones de contratación si se cobra online. Accesibilidad (European Accessibility Act, aplicable al comercio electrónico B2C desde 28-06-2025): contraste, alt, teclado, formularios etiquetados.
- **Schema base**: `LocalBusiness` (o subtipo) con `name`, `address`, `geo`, `telephone`, `openingHoursSpecification`, `priceRange`, `image`, `url`, `sameAs` (redes). Reseñas propias: Google no muestra estrellas de reseñas auto-publicadas por el negocio sobre sí mismo; no inventes `aggregateRating`.
- **Rendimiento**: LCP < 2,5 s en 4G; fotos en AVIF/WebP con `srcset`; no incrustar widgets pesados en el hero (carga diferida del iframe de reservas).

---

## 1. Restaurantes, bares, cafeterías y catering

**Objetivo principal**
- Restaurante/bar: convertir búsqueda local («dónde comer cerca») en **reserva** o visita. Cafetería: visita + horario + ubicación. Catering: **solicitud de presupuesto** (lead).
- Responder en 5 s a: qué se come, cuánto cuesta, dónde está, está abierto, cómo reservo.

**Secciones imprescindibles**
- Hero con foto de plato/sala + botón «Reservar» + horario de hoy.
- **Carta en HTML** (no solo PDF): platos, precios, alérgenos; menú del día / degustación con precio cerrado.
- Ubicación: mapa, cómo llegar, parking, transporte; horario completo y cierres por vacaciones.
- Historia/chef/producto (proximidad, origen, temporada).
- Grupos y eventos / privados; tarjeta regalo.
- Catering: tipos de evento, menús por persona, mínimos, zona de servicio, formulario (fecha, nº invitados, presupuesto).
- Multi-local: página propia por local (URL, NAP, horario y carta de cada uno).
- Idiomas: ES + EN como mínimo en zonas turísticas (y CA/EU/GL según región).

**Funcionalidades y herramientas (España)**
- Reservas: **CoverManager** (cuota fija, sin comisión por comensal, distribuye a Google/Instagram/web; muy usado en alta cocina y grupos), **TheFork** (marketplace + ofertas y puntos Yums, cobra por comensal y capta clientes nuevos; los datos quedan en la plataforma), también Restoo, Tablein, Dish (Metro). Recomendar: widget en la web + mismo proveedor en Google e Instagram.
- Depósito/tarjeta en garantía para no-shows en grupos y fechas pico.
- Pedidos/take-away: sistema propio (Qamarero, Last.app, Revo Flow, Shopify/Woo para catering) además de Glovo/Uber Eats/Just Eat (comisiones altas → empujar pedido directo).
- Carta digital/QR enlazada a la misma carta de la web; TPV integrado.
- Pagos: tarjeta, Bizum, bonos regalo vendidos online.
- Newsletter/club (cumpleaños, eventos).

**Contenido y fotos que funcionan**
- Fotos **reales** de platos con luz natural, a 45° o cenital; sala con gente (ambiente), barra, equipo y chef en acción. Vídeo corto vertical en loop sin sonido.
- Precio visible: la duda de precio es la 1.ª causa de no reservar. Indicar ticket medio.
- Textos de producto concretos (origen, técnica) en vez de «cocina de autor con mimo».
- Reseñas destacadas y premios (Michelin, Repsol, Macarfi) con enlace a la fuente.

**Schema.org**
- `Restaurant` / `BarOrPub` / `CafeOrCoffeeShop` / `Bakery` (subtipos de `FoodEstablishment`).
- Propiedades: `servesCuisine`, `priceRange`, `acceptsReservations` (true o URL), `menu` / `hasMenu` (URL o `Menu` → `MenuSection` → `MenuItem` con `offers`, `suitableForDiet`), `openingHoursSpecification`, `address`, `geo`, `starRating`/`award` si procede.
- Catering: `FoodService` o `LocalBusiness` + `Service` con `areaServed`; eventos: `Event`.

**Errores típicos**
- Carta solo en PDF pesado o imagen (ilegible en móvil, no indexa, no accesible) o desactualizada.
- No mostrar precios; horario incoherente con Google.
- Música/vídeo autoplay pesado; hero sin botón de reserva.
- **Alérgenos**: información de los 14 alérgenos obligatoria por escrito (Reg. UE 1169/2011 y RD 126/2015); en web y en pedido online debe estar disponible antes de comprar.
- Depender 100 % de marketplace (TheFork/Glovo) sin canal propio ni datos de cliente.
- Formulario de contacto en lugar de reserva en tiempo real.

**Métricas de éxito**
- Reservas desde web y desde Google (por origen), % de no-shows, clics en «llamar» y «cómo llegar», pedidos directos vs. delivery, leads de catering y su conversión, valoración media y nº de reseñas, ocupación en días valle.

**Ejemplos destacados**
- El Celler de Can Roca — cellercanroca.com (alta cocina: oscuro, minimalista, narrativo).
- Grosso Napoletano — grossonapoletano.com (cadena informal: carta visual, multi-local, pedido directo).
- Honest Greens — honestgreens.com (fast-casual: pedido online propio, info nutricional/alérgenos clara).

---

## 2. Peluquerías, salones de belleza, estética, barberías, uñas y spa

**Objetivo principal**
- Conseguir **citas online 24/7** (alrededor de la mitad de reservas en el sector llega fuera del horario del salón) y llenar huecos; segundo objetivo: vender bonos/tarjetas regalo y producto.

**Secciones imprescindibles**
- Hero con resultado visual (trabajo real) + botón «Pedir cita».
- **Servicios con precio y duración** (desde X €, duración aprox.), agrupados: corte, color, mechas/balayage, tratamientos, uñas, cejas/pestañas, depilación, faciales, masajes, circuito spa.
- Equipo (foto, especialidad, reservar con cada profesional).
- Galería antes/después / portfolio por servicio.
- Reseñas, marcas con las que trabajan (Kérastase, L'Oréal Pro, OPI…), tienda/bonos.
- Ubicación, horario, accesibilidad, políticas (cancelación, retrasos, señal).
- Spa: circuitos, rituales en pareja, packs, normas (edad, bañador, reserva por franja).

**Funcionalidades y herramientas (España)**
- **Booksy** (líder en barberías y peluquerías; agenda, recordatorios, marketplace, Reservar con Google), **Treatwell** (marketplace europeo, comisión por cliente nuevo captado; perfil-escaparate), también Fresha, Bewe, Flowww, Koibox, Salonized. Insertar widget o botón con deep-link al perfil.
- Recordatorios SMS/WhatsApp, lista de espera, señal o tarjeta para servicios largos (color, extensiones, uñas) para reducir no-shows.
- Venta de **tarjetas regalo y bonos** online (Bizum/tarjeta) — pico en Navidad, San Valentín, Día de la Madre.
- Tienda de producto (Shopify/Woo) si vende retail.
- WhatsApp Business para dudas de diagnóstico de color con foto.
- Programa de fidelización / suscripción (barbería mensual).

**Contenido y fotos que funcionan**
- Fotos **reales** del trabajo con luz controlada y fondo neutro; antes/después en mismo encuadre; vídeos cortos de transformación (reels incrustados con moderación).
- Fotos del local (limpieza, ambiente) y del equipo: la confianza en la persona decide.
- Precios transparentes («desde») y duración: reducen consultas y miedo al precio.
- Textos de cuidados post-servicio, guías («qué es el balayage») para SEO local.
- Evitar bancos de imagen genéricos: en belleza se detectan al instante y restan credibilidad.

**Schema.org**
- `HairSalon`, `BeautySalon`, `NailSalon`, `DaySpa`, `HealthAndBeautyBusiness` (genérico).
- `hasOfferCatalog` → `OfferCatalog` con `Offer`/`Service` (nombre, precio, `priceCurrency: EUR`), `employee`/`Person`, `openingHoursSpecification`, `priceRange`, `potentialAction: ReserveAction` apuntando a la URL de reserva.

**Errores típicos**
- «Pide cita por teléfono» como única vía; o enlazar solo al marketplace sin web propia.
- Sin precios ni duraciones; carta de servicios en imagen.
- Galería de Instagram incrustada que carga lenta y no posiciona.
- Fotos de stock; no identificar al profesional.
- Ausencia de política de cancelación visible → no-shows.
- Estética avanzada/medicina estética (botox, láser médico) presentada como estética común: si hay actos médicos, se requiere centro sanitario autorizado y publicidad sanitaria (ver §3).

**Métricas de éxito**
- Citas online/semana y % sobre total, ocupación de agenda, tasa de no-show, clientes nuevos vs. recurrentes, ticket medio, venta de bonos/tarjetas regalo, valoración y nº de reseñas en Google/Booksy/Treatwell.

**Ejemplos destacados**
- Marco Aldany — marcoaldany.com (cadena: servicios + localizador + cita online).
- Hammam Al Ándalus — hammamalandalus.com (spa: experiencia, reserva por franja, tarjetas regalo).
- Barberías independientes en Booksy con web propia mínima (p. ej. patrón «landing + botón Booksy») como referencia de conversión.

---

## 3. Salud y bienestar (dental, fisio, psicología, nutrición, gimnasios, yoga/pilates)

**Objetivo principal**
- Clínicas (dental, fisio, psico, nutri): **generar confianza** y convertir en **primera cita/valoración**. Gimnasios y estudios: **alta/suscripción** o clase de prueba y reservas de clases.

**Secciones imprescindibles**
- Hero con propuesta clara + «Pedir cita» / «Clase de prueba» + teléfono/WhatsApp.
- **Tratamientos/especialidades**: página por tratamiento (qué es, para quién, proceso, duración, nº sesiones, precio o «desde», preguntas frecuentes).
- **Equipo**: foto, formación, **nº de colegiado** (odontólogos, fisios, psicólogos, dietistas-nutricionistas).
- Centro: fotos reales, tecnología, **nº de registro sanitario** del centro (autorización autonómica).
- Precios / financiación / aseguradoras y mutuas aceptadas.
- Opiniones, casos (con consentimiento y sin promesas de resultado).
- Gimnasio/estudio: **horario de clases**, tarifas y planes, instalaciones, modalidades, primera clase gratis, app.
- Psicología/nutrición: modalidad online y presencial, primera sesión, enfoque terapéutico.

**Funcionalidades y herramientas (España)**
- Citas clínicas: **Doctoralia** (marketplace líder; widget de reserva para la web y Booking Calendar en planes premium), Top Doctors, Clinic Cloud, Gesden (dental), Flowww, Nubimed, Pabau.
- Gimnasios/estudios: **Trainingym**, **TIMP**, **Virtuagym**, Resawod/Aimharder (box/crossfit), Eversports, bsport, Mindbody, Deporsite (municipal). Horario de clases embebido + reserva de plaza + cobro recurrente (SEPA/tarjeta, Bizum para bonos).
- Videoconsulta (psicología/nutrición) con plataforma conforme a RGPD.
- Formularios con consentimiento explícito: **datos de salud = categoría especial (art. 9 RGPD)**; minimizar campos, no pedir detalles clínicos en formularios abiertos.
- Calculadora de financiación (dental), test orientativo (nutrición/psico) como lead magnet sin diagnóstico.

**Contenido y fotos que funcionan**
- Fotos reales del equipo y de las instalaciones (luz natural, sonrisas auténticas, nada de «doctor de stock con estetoscopio»).
- Explicaciones claras y empáticas en lenguaje no técnico; vídeos breves del profesional presentándose.
- Blog/FAQ que responde búsquedas («cuánto cuesta un implante», «ansiedad: cuándo ir al psicólogo») firmado por el profesional colegiado (E-E-A-T: Google exige más rigor en temas YMYL de salud).
- Gimnasios: fotos de clases reales y diversidad de cuerpos/edades; precio visible.

**Normativa clave (afecta al diseño y al copy)**
- Publicidad sanitaria: Ley 34/1988 General de Publicidad, RD 1907/1996, Ley 14/1986 General de Sanidad + normativa autonómica; centros autorizados según RD 1277/2003 y registro autonómico.
- No prometer resultados ni usar «garantizado», «sin dolor», «el mejor»; no ofrecer tratamientos sanitarios como regalo o sorteo; precios con condiciones claras (campañas de inspección de clínicas dentales en Madrid).
- Odontología: no presentarse como «especialista» en un área (no hay especialidades reconocidas; Decálogo COEM).
- Psicología: solo psicólogos sanitarios/PIR en centro sanitario autorizado pueden anunciar «salud mental»/terapia sanitaria; colegiación obligatoria.
- Antes/después en salud: con consentimiento, sin retoque y sin inducir a error.

**Schema.org**
- `Dentist`, `Physiotherapy`, `MedicalClinic`; para psicología/nutrición no hay tipo propio: usar `MedicalBusiness`/`MedicalClinic` + `medicalSpecialty` (`Psychiatric`, `Dietetic`, `Physiotherapy`, `Dentistry`). `Physician` para médicos.
- `ExerciseGym`, `SportsActivityLocation`, `HealthClub`; clases como `Event`/`Course` con `eventSchedule`.
- `Person` con `jobTitle`, `hasCredential` (colegiación), `alumniOf`; `MedicalProcedure`/`MedicalTherapy` en páginas de tratamiento; `FAQPage` (ya no da resultado enriquecido salvo webs muy autorizadas, pero estructura bien).

**Errores típicos**
- Publicidad agresiva («2x1 en implantes», ofertas que caducan) → riesgo legal y de confianza (casos tipo Dentix/iDental dañaron al sector).
- No mostrar colegiados ni nº de registro sanitario.
- Formularios que recogen datos de salud sin base legal ni cifrado; chat sin aviso.
- Gimnasios que ocultan precio o permanencia; baja online inexistente (la baja debe ser tan fácil como el alta).
- Horario de clases como imagen o PDF; reservas solo en app sin acceso web.
- Contenido médico copiado/IA sin revisión profesional.

**Métricas de éxito**
- Primeras visitas solicitadas y % que acude, coste por paciente/socio, ratio presupuesto aceptado (dental), retención mensual y churn (gimnasio), ocupación de clases, clases de prueba → alta, valoración en Google/Doctoralia.

**Ejemplos destacados**
- Centro TAP (psicología, Madrid) — centro-tap.com (equipo con colegiados, contenido divulgativo fuerte, cita clara).
- Basic-Fit España — basic-fit.com/es-es (alta 100 % online, precio y planes muy visibles).
- Clínicas dentales de referencia con páginas por tratamiento y financiación (p. ej. Clínica Dental Sanitas / Vitaldent) para estudiar estructura, no tono comercial.

---

## 4. Comercio: tiendas online (moda, gourmet, artesanía) y comercio local con tienda física

**Objetivo principal**
- E-commerce: **ventas online** rentables y recurrencia. Comercio local: **visitas a tienda** (stock, horario, cómo llegar) + venta online o click & collect como canal complementario.

**Secciones imprescindibles**
- Home con propuesta de valor, categorías clave, novedades/más vendidos, prueba social y ventajas (envío, devoluciones, pago Bizum).
- **Ficha de producto**: fotos múltiples (zoom, contexto, detalle), precio con IVA, variantes, stock, plazos y coste de envío antes del carrito, guía de tallas (moda), origen/ingredientes/alérgenos/caducidad (gourmet), proceso y autoría (artesanía), reseñas.
- Carrito y checkout simple (invitado, autocompletado, pocos pasos).
- Envíos y devoluciones, FAQ, contacto (WhatsApp/chat).
- Sobre nosotros/historia (clave en artesanía y gourmet: quién hace el producto).
- Tienda física: horario, mapa, «comprar online y recoger», stock en tienda, eventos/talleres.
- Legales: aviso legal, condiciones de venta, privacidad, cookies, **desistimiento** (14 días naturales; si no se informa, se amplía a 12 meses) y, desde 19-06-2026, **botón/función de desistimiento online** fácil de encontrar (Directiva UE 2023/2673).

**Funcionalidades y herramientas (España)**
- Plataformas: **WooCommerce** (líder en nº de tiendas en España, ~26 % según BuiltWith vía Factorial), **PrestaShop** (muy arraigado en España), **Shopify** (líder en tiendas de más tráfico a nivel global; rápido de lanzar, POS para tienda física), Wix/Squarespace para catálogos pequeños.
- Pagos: tarjeta (Redsys/Stripe/Adyen), **Bizum**, Apple/Google Pay, PayPal, pago aplazado (Klarna, Aplazame, SeQura, Oney). Contra reembolso solo si el público lo exige.
- Envíos: Correos, SEUR, GLS, MRW, CTT, Packlink/Sendcloud/Outvio; puntos de recogida (Correos, InPost, Celeritas). Gourmet: frío/refrigerado y franjas de entrega.
- Facturación conforme a **Verifactu** (Ley Antifraude; calendario en vigor según tipo de contribuyente) e integración con ERP/TPV (Holded, Shopify POS, Revo, Square).
- Buscador y filtros (Doofinder), recuperación de carritos por email/WhatsApp, reseñas verificadas (Trustpilot, Judge.me, Opiniones Verificadas), newsletter (Klaviyo, Mailchimp, Brevo).
- Local: Perfil de Empresa con productos, Google Merchant Center (listados gratuitos y «disponible en tienda»), reservar producto y recoger.

**Contenido y fotos que funcionan**
- Moda: fondo neutro + foto en modelo + detalle de tejido + vídeo corto; medidas del modelo y talla que lleva.
- Gourmet: bodegón con luz natural, producto abierto/servido, maridajes y recetas; origen y productor (DO, IGP, ecológico).
- Artesanía: proceso y manos del artesano, taller, piezas únicas con su «historia»; escala (objeto en contexto).
- Tienda local: escaparate, interior, equipo; contenido de barrio y eventos.
- Textos propios (no descripción del fabricante), beneficios + especificaciones; envío y devolución repetidos junto al botón de compra.

**Schema.org**
- `Product` con `offers` (`Offer`: `price`, `priceCurrency`, `availability`, `shippingDetails`, `hasMerchantReturnPolicy`), `brand`, `gtin`/`sku`, `image`, `aggregateRating`/`review` (de clientes reales). `ProductGroup` para variantes (talla/color).
- `Organization` / `OnlineStore` (tienda solo online) con `hasMerchantReturnPolicy` a nivel organización; `Store`, `ClothingStore`, `GroceryStore`, `HomeGoodsStore` para tienda física.
- `BreadcrumbList`, `ItemList` en categorías; gourmet: `nutrition`, `countryOfOrigin` cuando aplique.

**Errores típicos**
- Gastos de envío que aparecen al final (1.ª causa de abandono; tasa global de abandono ~70 %, Baymard 2025).
- Registro obligatorio, checkout largo, sin Bizum ni pago móvil.
- Fotos insuficientes o de proveedor; sin guía de tallas → devoluciones.
- Tienda física sin horario/stock online; web y TPV con precios distintos.
- Precios sin IVA para consumidores; rebajas sin precio anterior (precio más bajo de los 30 días previos).
- Plantilla lenta llena de plugins/apps; popups que tapan en móvil.
- Ignorar legales (desistimiento, botón de desistimiento, accesibilidad EAA).

**Métricas de éxito**
- Tasa de conversión (referencia moda España ~0,8 %; general 1-3 %), abandono de carrito, ticket medio (AOV), tasa de recompra y CLV, % de devoluciones, CAC/ROAS, tráfico orgánico, % pago con Bizum; local: clics «cómo llegar», reservas/recogidas en tienda, ventas omnicanal.

**Ejemplos destacados**
- Ecoalf — ecoalf.com (moda sostenible: storytelling + producto, multi-idioma).
- Cinco Jotas — cincojotas.com (gourmet premium: origen, ritual, regalo).
- Sargadelos — sargadelos.com (artesanía con tiendas físicas: catálogo + historia + red de tiendas).

---

## 5. Cuadro rápido de decisión

| Sector | CTA principal | Herramienta típica España | Schema principal | Riesgo nº 1 |
|---|---|---|---|---|
| Restauración | Reservar mesa | CoverManager / TheFork | `Restaurant` + `Menu` | Carta PDF sin precios ni alérgenos |
| Belleza | Pedir cita | Booksy / Treatwell | `HairSalon`/`BeautySalon` + `OfferCatalog` | Sin precios y fotos de stock |
| Salud | Primera cita / clase prueba | Doctoralia / Trainingym / TIMP | `Dentist`/`MedicalClinic`/`ExerciseGym` | Publicidad sanitaria ilegal |
| Comercio | Comprar / visitar tienda | WooCommerce / PrestaShop / Shopify + Bizum | `Product` + `Offer` + `Store` | Costes ocultos en checkout |

---

## Fuentes

- CoverManager vs TheFork — https://www.covermanager.com/es/covermanager-vs-thefork (2025-26, fuente de parte)
- CoverManager blog, comparativa apps de reserva — https://app.covermanager.com/en/blog/selecting-and-using-restaurant-booking-apps-a-comparison (2025)
- SumUp, reserva online restaurante — https://www.sumup.com/es-es/business-guide/reserva-online-restaurante/ (2025)
- Qamarero, Google reservas para restaurantes — https://qamarero.com/blog/google-reservas/ (2025)
- Qamarero, carta de alérgenos — https://qamarero.com/blog/es-obligatorio-tener-una-carta-de-alergenos-guia/ (2024)
- Gobierno de Aragón, guía de alérgenos — https://www.aragon.es/documents/20127/674325/GUIA%20ALERGENOS%20CON%20LOGO.pdf (2015+)
- BOE, RD 126/2015 — https://www.boe.es/eli/es/rd/2015/02/27/126/con (2015)
- Google, LocalBusiness structured data — https://developers.google.com/search/docs/appearance/structured-data/local-business (2025)
- Google, Reservar con Google: elegibilidad y políticas — https://developers.google.com/actions-center/verticals/reservations/bl/overview?hl=es (2025)
- Google, FoodEstablishment reference — https://developers.google.cn/gmail/markup/reference/types/FoodEstablishment (consultado 2026)
- Booksy, reservas online — https://biz.booksy.com/es-es/funcionalidades/reservas-online (2026)
- Booksy blog, mejor app reservas peluquería — https://biz.booksy.com/es-es/blog/la-mejor-app-de-reservas-para-tu-peluqueria (2026)
- Treatwell partners — https://www.treatwell.es/partners/ (2026)
- Treatwell blog, por qué cita online — https://www.treatwell.es/partners/recursos/blog/reserva-online-5-razones-para-tenerla-en-tu-salon-de-belleza/ (2024-25)
- Doctoralia Pro, reserva online — https://pro.doctoralia.es/productos/funcionalidades-populares/reserva-online-de-cita-0 (2025-26)
- SoftwareDoIt, Doctoralia widget — https://www.softwaredoit.es/doctoralia/doctoralia.html (2025)
- Virtuagym, software estudios pilates 2026 — https://business.virtuagym.com/es/blog/mejor-software-estudio-de-pilates/ (2026)
- Capterra ES, software estudios yoga/pilates — https://www.capterra.es/directory/30966/pilates-studio/software (2026)
- COEM, Decálogo de publicidad — https://coem.org.es/decalogo_publicidad_coem/ (2023-25)
- Defensor del Pueblo, publicidad clínicas dentales — https://www.defensordelpueblo.es/resoluciones/control-especifico-de-la-publicidad-de-las-clinicas-dentales (2019+)
- Univ. Comillas, Marco regulatorio de la publicidad sanitaria — https://repositorio.comillas.edu/items/4d13c5ae-ea94-4a9a-8fbf-89c363b17124 (2023-24)
- Redacción Médica, Consejos piden ley publicidad sanitaria — https://www.redaccionmedica.com/profesionales/20220630/los-consejos-generales-reclaman-una-ley-de-publicidad-sanitaria-clara/193312_0.amp.html (2022)
- Ayto. Madrid, campaña inspección clínicas dentales — https://www.madrid.es/UnidadesDescentralizadas/Consumo/ (2018-19)
- Infocop, colegiación obligatoria psicólogos — https://www.infocop.es/?p=70127 (2024)
- COP Madrid, Guía de la Psicología — https://web.copmadrid.org/docs/publicaciones/guia-de-la-psicologia-mayo-2026-69cb755f39ba2.pdf (2026)
- Marketing4eCommerce, Bizum en eCommerce — https://marketing4ecommerce.net/bizum-pagos-recurrentes-ecommerce/ (2026)
- Marketing4eCommerce, pago móvil se duplica — https://marketing4ecommerce.net/el-pago-con-el-movil-se-dispara-en-espana-practicamente-duplica-su-uso-en-solo-un-ano/ (2026)
- BBVA, 25 % pagos ecommerce con Bizum — https://www.bbva.com/es/es/economia-y-finanzas/el-25-de-los-pagos-en-comercio-electronico-de-bbva-en-espana-ya-se-hacen-con-bizum/ (2025)
- Checkout.com, Bizum y comercio online — https://www.checkout.com/es-es/blog/por-que-bizum-es-importante-para-el-comercio-online (2024)
- Factorial, plataformas ecommerce (datos BuiltWith España) — https://factorial.es/blog/plataforma-ecommerce (2025)
- Holded, plataformas ecommerce — https://www.holded.com/es/blog/plataformas-ecommerce (2025)
- Cloudways, estadísticas WooCommerce — https://www.cloudways.com/es/blog/estadisticas-de-woocommerce/ (2026)
- Marketing4eCommerce, botón de desistimiento 2026 — https://marketing4ecommerce.net/boton-desistimiento-online-normativa-ecommerce-2026/ (2026)
- Lawwwing, botón de desistimiento — https://lawwwing.com/boton-de-desistimiento-nueva-obligacion-para-los-ecommerce-desde-junio-2026/ (2026)
- Shopify ES, requisitos legales tienda online — https://www.shopify.com/es/blog/requisitos-legales-abrir-tienda-online (2025)
- Legálitas, European Accessibility Act — https://www.legalitas.com/actualidad/european-accessibility-act (2025)
- DHL, eCommerce Trends Report 2025 España — https://www.dhl.com/es-es/m/ec/conectamos/informes/2025/2025-ecommerce-trends-report.html (2025)
- Emprendedores, conversión ecommerce moda — https://emprendedores.es/marketing-y-ventas/ecommerce-moda-conversion/ (2025)
- WPBeginner/Baymard, abandono de carrito — https://www.wpbeginner.com/es/research/shopping-cart-abandonment-statistics/ (2025)
- AyudaT Pymes, webs de restaurantes Michelin — https://ayudatpymes.com/gestron/paginas-web-de-restaurantes-estrella-michelin (2024)
- Awwwards, inspiración Food & Drink — https://www.awwwards.com/inspiration_search/food-drink/ (2026)
