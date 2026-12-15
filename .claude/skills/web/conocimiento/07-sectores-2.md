# 07 · Guía por sectores (parte 2) — España, dic. 2026

Esquema fijo por sector: **Objetivo · Secciones · Funcionalidades/herramientas · Confianza · Schema.org · Legal · Errores · Métricas · Ejemplos**.
Base legal común a TODOS (no se repite): LSSI art. 10 (aviso legal: titular, NIF, domicilio, email, registro mercantil), RGPD/LOPDGDD (política de privacidad, consentimiento cookies con botón «Rechazar» al mismo nivel), TRLGDCU (precio final con IVA y gastos obligatorios, desistimiento 14 días en contratación a distancia, hoja/formulario de reclamaciones según CCAA), reseñas (Directiva Ómnibus/RDL 24/2021: informar de si y cómo se verifican), accesibilidad (Ley 11/2023 desde 28-6-2025 para e-commerce y servicios a consumidores; exentas las microempresas de servicios <10 empleados y ≤2 M€, pero WCAG 2.2 AA sigue siendo buena práctica).
Nota schema: Google ignora estrellas de reseñas «autoatribuidas» en LocalBusiness/Organization; desde jun-2025 dejó de mostrar rich results de Course Info, Claim Review, Vehicle Listing y otros (el marcado no penaliza y sigue ayudando a buscadores IA/LLMs). FAQPage solo da rich result a webs gubernamentales/sanitarias.

---

## 1. Servicios profesionales (abogados, asesorías/gestorías, arquitectos, consultores)
#### Objetivo principal
- Generar **consultas cualificadas** (llamada, formulario, cita) y transmitir autoridad; la web es el «despacho» antes del despacho.
- Secundario: captar por especialidad + ciudad («abogado divorcios Valencia», «gestoría autónomos Málaga»).
#### Secciones imprescindibles
- Inicio con propuesta clara: especialidad + zona + a quién ayuda («Abogados laboralistas para trabajadores en Sevilla»).
- Una página por **área de práctica/servicio** (no una lista): problema, cómo se trabaja, plazos, qué documentos traer, FAQ.
- Equipo con fichas individuales: foto real, formación, nº de colegiado, idiomas, LinkedIn.
- Honorarios/forma de trabajo: tarifas orientativas, primera consulta (gratis o de pago), planes mensuales (asesorías).
- Casos/sentencias o proyectos (anonimizados), blog/recursos, contacto con mapa y horario.
- Arquitectos: **portfolio por proyecto** (fotos profesionales, ficha técnica, m², ubicación, año, premios, proceso).
- Gestorías/asesorías: calendario fiscal, área de cliente, «cambiarte de gestoría es fácil» (proceso de traspaso).
#### Funcionalidades clave y herramientas
- Reserva de primera consulta: Calendly, Cal.com, Google Calendar Appointment, TuCalendi; videoconsulta (Meet/Zoom/Teams).
- Formulario de triaje (tipo de asunto, urgencia, provincia) → CRM (HubSpot, Pipedrive, Clientify).
- Portal cliente y firma: Signaturit, Docusign, Validated ID; gestión de despacho: Aranzadi Fusión/Infolex, Kleos, Sudespacho.net; asesorías: A3 (Wolters Kluwer), Sage Despachos, Holded/Quipu (lado cliente), Contasimple.
- Pago de provisión de fondos o consulta online (Stripe/Redsys/Bizum).
- WhatsApp Business con horario y aviso de que no es canal para urgencias procesales.
- Calculadoras sencillas (indemnización por despido, IRPF, cuota autónomos) → imán de leads muy eficaz.
#### Contenido que genera confianza
- Nº de colegiado y colegio visibles; años de experiencia; perfil Google con reseñas reales (enlazado, no copiado como estrellas propias).
- Explicaciones en lenguaje llano de procesos («Qué pasa en un concurso de acreedores, paso a paso»), con autor y fecha (E-E-A-T, YMYL).
- Logos de colegio, asociaciones (p. ej. ASNALA, AEDAF), menciones en prensa, rankings (Chambers, Legal 500, Best Lawyers) solo si son reales.
- Transparencia de honorarios y del proceso; fotos reales del despacho y equipo.
#### Schema.org
- `LegalService` (abogados; `Attorney` está obsoleto), `AccountingService` (asesorías), `ProfessionalService` (gestorías, consultoras, estudios de arquitectura), todos con `address`, `geo`, `openingHoursSpecification`, `areaServed`, `priceRange`.
- `Person` para cada profesional (`jobTitle`, `alumniOf`, `memberOf` → colegio, `knowsAbout`), `Service` por área, `Article` con `author` en el blog, `BreadcrumbList`.
#### Obligaciones legales específicas
- **LSSI art. 10.1.e (profesiones reguladas)**: indicar colegio profesional, nº de colegiado, título académico oficial, Estado UE de expedición y normas profesionales aplicables (con enlace).
- **Abogacía**: Estatuto General (RD 135/2021) y Código Deontológico: publicidad permitida si es veraz y digna; prohibido revelar hechos bajo secreto profesional, prometer resultados, ofrecer servicios a víctimas de accidentes/catástrofes en momentos de aflicción, usar logos o símbolos que confundan con instituciones, mencionar clientes sin su consentimiento.
- Ley Ómnibus 25/2009: los colegios no pueden prohibir la publicidad ni fijar baremos de honorarios (no publicar «tarifas del colegio»).
- Arquitectos: colegiación y código deontológico CSCAE; derechos de autor de las fotos (fotógrafo) y del proyecto; permiso del cliente para mostrar viviendas privadas.
- «Gestor administrativo» es título colegiado: no usarlo sin estarlo; «asesor fiscal» es libre (no regulado).
- Prevención de blanqueo (Ley 10/2010): asesorías/abogados son sujetos obligados; si hay alta online, prever identificación del cliente.
#### Errores típicos
- Webs de «tarjeta de visita» con la lista de 20 áreas y ningún contenido por área (no posicionan).
- Fotos de stock de mazos y balanzas; texto en jerga; ausencia de precios o de siguiente paso claro.
- Formularios sin aviso de privacidad o que piden datos sensibles (salud, penales) sin base legal.
- Blog abandonado con artículos de 2019 sobre normativa derogada (peligroso en YMYL).
#### Métricas de éxito
- Nº de consultas cualificadas/mes y coste por lead; % de consultas → encargo; reservas de primera cita.
- Posición en Google Maps (local pack) por «especialidad + ciudad»; llamadas desde el perfil de Google.
- Tráfico orgánico a páginas de área y descargas de recursos.
#### Ejemplos destacados
- garrigues.com y cuatrecasas.com: áreas, sectores y fichas de profesionales muy estructuradas.
- legalitas.com: producto jurídico para consumidor con precios, suscripción y consulta inmediata.
- declarando.es / taxdown.es: asesoría fiscal productizada (precios claros, alta online, calculadoras).

---

## 2. Inmobiliarias, reformas/construcción y oficios (fontaneros, electricistas, cerrajeros)
#### Objetivo principal
- Inmobiliaria: **captar propietarios** (la web compite con idealista/Fotocasa en compradores, no en captación) + leads de compradores/inquilinos sobre su cartera.
- Reformas/construcción: solicitudes de presupuesto y visita técnica.
- Oficios: **llamada inmediata** (urgencias) y presupuesto; el 70-80 % llega desde móvil y Google Maps.
#### Secciones imprescindibles
- Inmobiliaria: buscador de inmuebles con filtros y mapa, fichas completas, **«Vende tu casa» / valoración online**, zonas/barrios (guías locales), equipo, servicios (home staging, gestión de alquiler), testimonios de vendedores.
- Reformas: tipos de reforma (cocina, baño, integral, local), **galería antes/después** por proyecto con m², plazo y rango de precio, proceso por fases, garantías, financiación.
- Oficios: servicios + zona de cobertura (página por municipio/barrio sin contenido duplicado), tarifas orientativas (desplazamiento, hora, urgencia nocturna/festivo), horario 24 h si aplica, botón llamar fijo.
#### Funcionalidades clave y herramientas
- CRM inmobiliario con feed XML a portales y web: Inmovilla, Witei, Mobilia, Inmoweb, eGO Real Estate, Sooprema.
- Valorador automático (lead magnet): integraciones tipo Tasalia/Bigdata, o formulario con informe manual en 24 h.
- Tours virtuales (Matterport, Kuula, Floorfy), planos, vídeo; reserva de visita.
- Reformas: configurador/estimador de presupuesto por pasos, carga de fotos del espacio, WhatsApp; marketplaces de leads: Habitissimo, Cronoshare, Reformas.com (complementan, no sustituyen la web).
- Oficios: click-to-call, WhatsApp, formulario corto con foto de la avería; perfil de Google Business impecable (categoría correcta, fotos de furgoneta/equipo, horario real).
#### Contenido que genera confianza
- Fotos reales de obras y equipo (no stock), con ubicación y fecha; vídeos de obra.
- Reseñas de Google enlazadas, nº de operaciones/obras, años en la zona.
- Inmobiliaria: membresía API/colegio, AICAT (Cataluña), seguro RC y caución, sello de calidad; precios de honorarios transparentes.
- Reformas/oficios: CIF, empresa instaladora habilitada (nº de registro industrial CCAA), seguro RC, garantía por escrito, presupuesto cerrado.
#### Schema.org
- `RealEstateAgent`; fichas con `RealEstateListing` + `Offer` (precio) + `Accommodation`/`SingleFamilyResidence`/`Apartment` (`floorSize`, `numberOfRooms`).
- `HomeAndConstructionBusiness` y subtipos: `GeneralContractor`, `Plumber`, `Electrician`, `Locksmith`, `HousePainter`, `RoofingContractor`, `HVACBusiness`; `areaServed` con municipios, `openingHours` (24/7 = `00:00-23:59`).
- `Service` + `Offer` con rangos de precio; `ImageGallery` para antes/después.
#### Obligaciones legales específicas
- **Certificado energético (RD 390/2021)**: la etiqueta (letra de consumo y emisiones) debe figurar en **toda** publicidad de venta o alquiler, incluida la web de la agencia; CECU 2026 detectó que 1 de cada 3 anuncios la omite (sancionable).
- **Ley 12/2023 de Vivienda, art. 31**: información mínima a facilitar al comprador/inquilino (superficie útil y construida, certificado energético, cédula de habitabilidad, accesibilidad, estado de ocupación, referencia catastral, año de construcción, y en zonas tensionadas datos de precio del contrato anterior). Los **honorarios de gestión del alquiler de vivienda los paga el arrendador**: no anunciarlos al inquilino.
- RD 515/1989 y normas autonómicas de consumo: precio total, forma de pago, gastos a cargo del comprador.
- **Cataluña**: inscripción en el Registro de Agentes Inmobiliarios (AICAT) y su nº en la publicidad; otras CCAA (p. ej. País Vasco, Comunidad Valenciana) tienen registros propios.
- Reformas/oficios: presupuesto previo por escrito cuando lo pida el consumidor (normativas autonómicas de reparaciones a domicilio), precio con IVA, hoja de reclamaciones; garantías legales de la reparación (normativa de consumo: 3 meses en reparaciones de bienes duraderos en muchas CCAA).
- Construcción: Ley de Ordenación de la Edificación (garantías decenal/trienal/anual) si se promociona obra nueva.
#### Errores típicos
- Inmobiliaria con web que solo replica la cartera de idealista, sin captación ni contenido local.
- Fichas sin etiqueta energética, sin m² útiles o con fotos de baja calidad/verticales.
- Oficios: decenas de páginas «cerrajero + barrio» clonadas (spam, penaliza) o precios engañosos «desde 19 €» (sector con mala fama por fraudes; la transparencia diferencia).
- Galerías de reformas con fotos de catálogo o renders presentados como obra real.
#### Métricas de éxito
- Inmobiliaria: nº de valoraciones solicitadas → exclusivas captadas; leads por inmueble; tiempo medio de venta.
- Reformas: solicitudes de presupuesto, ratio visita→contrato, ticket medio.
- Oficios: llamadas (call tracking), clics en WhatsApp, posición en Maps, tiempo de respuesta.
#### Ejemplos destacados
- engelvoelkers.com/es: captación de propietarios y valoración destacada, guías por zona.
- housfy.com: venta/alquiler productizado con precios y valoración online.
- habitissimo.es: referencia de UX de solicitud de presupuesto por pasos (útil como patrón para webs de reformas).

---

## 3. Hoteles, casas rurales, apartamentos turísticos y experiencias
#### Objetivo principal
- **Maximizar la reserva directa** (sin comisión OTA del 15-25 %) y captar el dato del cliente. España está entre los países europeos con menor venta directa: ~36 % de noches de hotel en 2025 (HOTREC 2026); OTA ≈35 %; los independientes venden más directo (42 %) que las cadenas (28 %). Las reservas OTA se cancelan el doble que las directas (21,8 % vs 10,6 %, Cloudbeds 2025).
- Estrategia realista: OTAs (Booking, Airbnb, Expedia) como escaparate + web para convertir al que te busca por nombre (billboard effect) y para la repetición.
#### Secciones imprescindibles
- Inicio con **motor de reservas visible** (fechas + huéspedes) en el primer pantallazo y en móvil fijo.
- Habitaciones/alojamientos con fotos grandes, m², camas, vistas, equipamiento, precio «desde».
- Ventajas de reservar directo («mejor precio garantizado», desayuno/upgrade/late check-out, cancelación flexible).
- Ubicación y cómo llegar, entorno/qué hacer (contenido local para SEO), restaurante/spa/eventos, ofertas y paquetes.
- Políticas claras (cancelación, mascotas, check-in, tasas), FAQ, galería, reseñas, contacto.
- Experiencias/turismo activo: ficha por actividad (duración, nivel, incluye/no incluye, punto de encuentro, idioma, calendario).
#### Funcionalidades clave y herramientas
- Motor de reservas: Mirai, Roiback, SiteMinder, Cloudbeds, Avirato, Beds24, Hotetec; apartamentos: Lodgify, Smoobu, Hostaway, Avantio (motor + channel manager para evitar overbooking).
- Metabuscadores: Google Hotels **free booking links** (conexión vía motor), Trivago, Tripadvisor.
- Comparador de precios en la web (widget que muestra que es más barato que Booking), multi-idioma (ES/EN/FR/DE mínimo en costa) y multi-divisa.
- Pago: Redsys/TPV virtual, Stripe, Bizum; preautorización/fianza; precheck-in online que recoja los datos de **SES.Hospedajes**.
- Experiencias: Bokun, FareHarbor, TuriTop, Rezdy; marketplaces Civitatis, GetYourGuide, Viator.
- Email marketing post-estancia y programa de fidelización; chat/WhatsApp.
#### Contenido que genera confianza
- Fotos profesionales reales (luz natural, personas), vídeo/tour 360; reseñas de Google/Tripadvisor/Booking (con origen).
- Precio total transparente desde el primer paso (tasa turística incluida o claramente indicada), política de cancelación visible.
- Nº de registro turístico, categoría oficial, sellos (Q de Calidad, Biosphere, Ecoetiqueta), seguridad de pago.
- Datos de contacto directo, nombre del anfitrión/propietario (casas rurales: historia y trato personal venden).
#### Schema.org
- `Hotel`, `BedAndBreakfast`, `Hostel`, `Resort`, `Campground`, `LodgingBusiness` (casas rurales); `HotelRoom`/`Suite` + `Offer`; `amenityFeature` (`LocationFeatureSpecification`), `checkinTime`, `petsAllowed`, `starRating`.
- `VacationRental` (apartamentos): rich result de Google, pero en la práctica requiere conexión vía Hotel Center/partner.
- Experiencias: `TouristTrip`, `TouristAttraction`, `Product`/`Event` + `Offer`.
#### Obligaciones legales específicas
- **Nº de inscripción en el registro turístico autonómico** en toda publicidad (p. ej. HUTB- Cataluña, VFT/ Andalucía, ETV Baleares, VT Canarias, VUT Madrid); multas autonómicas elevadas.
- **Registro Único de Arrendamientos (RD 1312/2024)**: en vigor desde 1-7-2025, pero el **Tribunal Supremo lo anuló (STS 620/2026, 19-5-2026, BOE 8-6-2026)** por invadir competencias autonómicas; se mantiene la Ventanilla Única Digital. Hoy rige el número autonómico (verificar novedades).
- **RD 933/2021 (registro de viajeros)**: comunicar datos de huéspedes a SES.Hospedajes (Interior) en ≤24 h; obligatorio desde 2-12-2024 para hoteles y particulares. La AEPD (2025) advierte que pedir copia del DNI excede lo exigido.
- Precio final con impuestos y tasa turística donde exista (Cataluña, Baleares, algunos municipios de Galicia, etc.).
- Desistimiento: no aplica a alojamiento con fecha determinada (art. 103.l TRLGDCU) → la política de cancelación propia debe estar clara antes de pagar.
- Paridad de precios: CNMC sancionó a Booking (413 M€, 2024) y la DMA de la UE (Booking «gatekeeper» desde 2024) prohíbe sus cláusulas de paridad → **el hotel puede ofrecer precio más bajo en su web**.
- Categoría/estrellas: solo las oficiales otorgadas por la CCAA.
#### Errores típicos
- Motor de reservas en un subdominio lento con diseño distinto y 6+ pasos; el precio directo igual o mayor que en Booking.
- Botón «Reservar» que lleva a Booking; ausencia de precio en la web («consultar disponibilidad por email»).
- Fotos pequeñas/antiguas, web solo en español en destinos internacionales, tasas sorpresa al final.
- No captar email ni ofrecer ventaja tangible por reservar directo.
#### Métricas de éxito
- % de reserva directa sobre total, ingresos por canal y coste de adquisición por canal (comisión OTA vs. CPA web/metabuscador).
- Tasa de conversión del motor (≈1-3 % sesiones→reserva), abandono por paso, ADR y RevPAR, tasa de cancelación.
- Repetición de clientes, valoración media en Google/Booking.
#### Ejemplos destacados
- barcelo.com y melia.com: motor integrado, ventajas de miembro y precio exclusivo web.
- civitatis.com: fichas de experiencia modélicas (qué incluye, punto de encuentro, reseñas verificadas, cancelación gratuita).
- escapadarural.com (como referencia de qué buscan los clientes rurales; la casa rural debe superarla con trato y precio directo).

---

## 4. Educación y formación (academias, autoescuelas, idiomas, cursos online)
#### Objetivo principal
- **Matrículas** y solicitudes de información/prueba de nivel; captar al alumno (o a sus padres) en el momento de decisión (septiembre, enero, verano, convocatorias de oposiciones).
- Cursos online: venta directa del curso o suscripción y construir comunidad/lista de email.
#### Secciones imprescindibles
- Catálogo de cursos con ficha por curso: a quién va dirigido, temario, duración, horarios/modalidad (presencial, online, híbrida), profesores, precio total y forma de pago, titulación que se obtiene, próxima fecha de inicio y plazas.
- Metodología, resultados (% aprobados, notas medias, aprobados en oposición, nivel conseguido), testimonios en vídeo.
- Profesorado con foto y experiencia; instalaciones (fotos reales); calendario; becas, bonificación FUNDAE (empresas).
- Autoescuelas: permisos (B, A2, C, CAP…), precio desglosado (matrícula, prácticas, tasas DGT aparte), % aprobados, zonas de prácticas, test online, reserva de clase práctica.
- Idiomas: prueba de nivel online, exámenes oficiales (Cambridge, IELTS, DELE, Goethe), clases para niños/adultos/empresas.
- Cursos online: página de venta (problema → transformación → temario → instructor → testimonios → precio → garantía → FAQ), clase gratuita/preview.
#### Funcionalidades clave y herramientas
- Matrícula y pago online (Stripe, Redsys, Bizum, financiación: Sequra, Pagantis/Klarna, Aplázame); cuotas recurrentes.
- LMS/plataforma: Moodle, LearnDash/Tutor LMS (WordPress), Teachable, Thinkific, Kajabi, Hotmart, Podia, Circle/Skool (comunidad); Domestika/Udemy como marketplaces.
- Gestión de academias: Academia Online/Gestión academias tipo Educamos, Ludus, Qualla, Academy; autoescuelas: Autoescuela Online, Practicavial, Todotest (test DGT).
- Prueba de nivel, chatbot de dudas de matrícula, reserva de clase de prueba (Calendly), área de alumno y app.
#### Contenido que genera confianza
- Datos verificables de resultados (con año y base), centro examinador oficial/acreditaciones (Instituto Cervantes, Cambridge Preparation Centre, centro autorizado DGT, centro acreditado SEPE), años de trayectoria.
- Muestra de clase, temario descargable, opiniones de Google/Trustpilot, perfiles reales de profesores.
- Política de devoluciones y garantía de satisfacción visibles.
#### Schema.org
- `EducationalOrganization`, `School`, `CollegeOrUniversity`, `DrivingSchool` (subtipo existente), `LocalBusiness` para sedes.
- `Course` + `CourseInstance` (`courseMode`, `startDate`, `instructor`) + `Offer`; ya **sin rich result de Course Info desde 2025**, pero útil para buscadores IA. `Person` para profesores, `VideoObject` para clases muestra, `Event` para jornadas de puertas abiertas.
#### Obligaciones legales específicas
- **Enseñanza no reglada**: la publicidad debe advertir que **no conduce a título oficial** (normas autonómicas, p. ej. Madrid, Euskadi); prohibido «título oficial propio», «homologado» o similares que induzcan a error (OCU denunció 7 academias online de FP en 2026; Andalucía inspecciona 70 centros en 2026).
- Información precontractual: precio total, calendario, nº de horas, condiciones de baja y devolución; contrato escrito.
- **Menores**: consentimiento de padres/tutores para datos de <14 años (LOPDGDD art. 7) y autorización expresa para publicar imágenes de alumnos.
- Cursos online (contenido digital): desistimiento de 14 días; solo se pierde si el alumno consiente expresamente el acceso inmediato y reconoce perder el derecho (casilla específica en el checkout).
- Autoescuelas: autorización de la Jefatura de Tráfico; diferenciar tasas DGT del precio de la autoescuela.
- FP/Formación para el empleo: solo centros acreditados pueden anunciar certificados de profesionalidad o FP oficial.
#### Errores típicos
- Catálogo sin precios ni fechas («pide información») → el alumno se va al competidor con precio.
- Promesas exageradas («aprueba seguro», «trabajo garantizado»), resultados sin fuente.
- Página de venta de curso online sin muestra de contenido ni datos del instructor.
- No optimizar para móvil el formulario de matrícula; no hacer seguimiento del lead en <24 h.
#### Métricas de éxito
- Leads y matrículas por curso, coste por matrícula, conversión lead→matrícula, tasa de abandono/retención mensual.
- Cursos online: conversión de la página de venta (1-5 %), tasa de finalización, NPS, reembolsos.
- Autoescuelas: % aprobados (dato también publicado por DGT por autoescuela) como argumento y KPI.
#### Ejemplos destacados
- domestika.org: fichas de curso con tráiler, temario, reseñas y precio claro.
- britishcouncil.es: prueba de nivel, cursos por edad y exámenes oficiales bien separados.
- grupovaughan.com / cef.es: catálogo amplio con modalidades y captación por formación.

---

## 5. Startups/SaaS/tecnología y marcas personales (freelancers, creadores, portfolios)
#### Objetivo principal
- SaaS: **registros de prueba/freemium o demos** (product-led vs sales-led) y activación; captar talento e inversores en segundo plano.
- Marca personal/freelance: demostrar criterio y resultados → contactos de clientes, newsletter, ventas de productos digitales; el dominio propio es el único canal que no depende de algoritmos.
#### Secciones imprescindibles
- SaaS: home con propuesta de valor en una frase + captura/vídeo real del producto, CTA único («Prueba gratis 14 días» / «Pide una demo»), logos de clientes, funcionalidades, soluciones por sector/rol, **precios** (planes, comparativa, FAQ de facturación), integraciones, casos de éxito con cifras, seguridad/RGPD, changelog, docs/help center, blog, empleo, estado del servicio.
- Marca personal: sobre mí (historia + especialidad), servicios con precio o «desde», portfolio/casos (problema→proceso→resultado), testimonios, newsletter, contenidos (blog/podcast/vídeos), contacto/agenda, medios/charlas.
- Portfolio creativo: selección corta (6-12 proyectos) con caso detallado, no galería infinita; CV/LinkedIn.
#### Funcionalidades clave y herramientas
- Webs: Webflow, Framer, Next.js/Astro + CMS headless (Sanity, Contentful, Storyblok), WordPress; portfolios: Framer, Cargo, Readymag, Behance como complemento.
- Producto: Stripe Billing/Paddle (merchant of record, gestiona IVA UE), Chargebee; analítica de producto (PostHog, Amplitude, Mixpanel), A/B testing.
- Demos: Calendly/Chili Piper, demos interactivas (Arcade, Storylane, Navattic), chat (Intercom, Crisp), CRM HubSpot.
- Docs: Mintlify, GitBook, Docusaurus; status: Better Stack, Instatus.
- Creadores: newsletter (Substack, Beehiiv, Kit, MailerLite), venta de infoproductos (Gumroad, Lemon Squeezy, Hotmart), link-in-bio propio en vez de Linktree.
- Multi-idioma (ES + EN) y hreflang si se apunta a mercado internacional.
#### Contenido que genera confianza
- Logos de clientes reales, casos con métricas, reseñas en G2/Capterra, nº de usuarios, rondas de inversión/inversores conocidos (ENISA, aceleradoras como Lanzadera, Wayra).
- Página de seguridad: alojamiento de datos en UE, ISO 27001/ENS/SOC 2, DPA descargable, lista de subencargados.
- Precio público (reduce fricción), fundadores con cara y nombre.
- Marca personal: trabajo publicado, menciones, cifras concretas, fotos auténticas (no avatar IA), consistencia con LinkedIn.
#### Schema.org
- `Organization` (logo, `sameAs`, `founder`), `SoftwareApplication`/`WebApplication` con `offers`, `applicationCategory`, `operatingSystem` y `aggregateRating` (solo si procede de reseñas de terceros reales), `Product` para planes.
- Marca personal: `Person` (`jobTitle`, `knowsAbout`, `sameAs` a redes), `ProfilePage` (rich result soportado), `CreativeWork`/`VisualArtwork` para proyectos, `Article`, `PodcastSeries`, `VideoObject`.
#### Obligaciones legales específicas
- Condiciones del servicio/T&C, política de privacidad y **DPA (art. 28 RGPD)** para clientes B2B; transferencias internacionales (subencargados en EE. UU.: Data Privacy Framework/cláusulas tipo).
- B2C con suscripción: desistimiento 14 días, cancelación tan fácil como el alta, avisos de renovación (normativa de consumo y cambios de Ley de Consumo Sostenible/servicios de atención a la clientela en tramitación-aplicación; revisar).
- **AI Act (Reglamento UE 2024/1689)**: obligaciones de transparencia del art. 50 (informar de que se interactúa con una IA, marcar contenido sintético) aplicables desde 2-8-2026 (comprobar posibles aplazamientos del paquete «Digital Omnibus»).
- Ley 11/2023 de accesibilidad si se vende a consumidores y no se es microempresa.
- Freelancers: aviso legal con nombre, NIF y domicilio (puede ser profesional); creadores con gran audiencia: **RD 444/2024 de influencers** (registro si >1 M seguidores en una plataforma o >2 M en total y otros umbrales) e identificación clara de la publicidad (#publi) para todos (Código de conducta de influencers AUTOCONTROL).
- Testimonios y reseñas: reales y con permiso; no comprar reseñas (práctica desleal).
#### Errores típicos
- Mensaje genérico («La plataforma todo en uno impulsada por IA») sin decir qué hace ni para quién; ninguna captura real del producto.
- Ocultar precios en B2B pequeño; varios CTAs compitiendo; formularios de demo con 12 campos.
- Portfolio como galería sin contexto ni resultado; web de marca personal que solo enlaza a Instagram.
- Lanzar sin analítica de conversión ni seguimiento de activación.
#### Métricas de éxito
- SaaS: visitante→registro (2-5 % típico PLG), registro→activación, trial→pago, demos agendadas y show-rate, CAC, MRR atribuido, churn.
- Marca personal: suscriptores de newsletter, consultas entrantes cualificadas, ventas de productos, posicionamiento por nombre propio.
#### Ejemplos destacados
- factorialhr.es: páginas por solución/rol, precios por plan, prueba gratis y casos locales.
- holded.com: propuesta clara para pymes/autónomos, precios públicos y producto visible.
- typeform.com: la home funciona como demo del producto (marca y UX muy cuidadas).

---

## 6. Eventos, bodas, fotografía y ocio
#### Objetivo principal
- Bodas/fotografía/proveedores: **solicitudes de disponibilidad para una fecha** y cerrar reunión; el cliente compara estilo y precio.
- Eventos/ocio (conciertos, festivales, escape rooms, parques, actividades): **venta de entradas/reservas** directas y comunicación del programa.
- Espacios/fincas para eventos: visitas y presupuesto.
#### Secciones imprescindibles
- Portfolio por evento/boda completa (historia, lugar, fecha, proveedores), no solo fotos sueltas; vídeo highlight.
- Servicios y **paquetes con precio «desde»** (horas de cobertura, entregables, álbum, segundo fotógrafo, desplazamiento).
- Proceso (reserva de fecha, señal, entrega en X semanas), FAQ, testimonios, sobre mí/nosotros (en bodas se contrata a la persona).
- Formulario «comprobar disponibilidad» con fecha, lugar y nº de invitados.
- Eventos/ocio: agenda/calendario, ficha por evento (fecha, hora, lugar, cartel, precios por zona, edad mínima, accesibilidad, política de devoluciones), cómo llegar, FAQ, normas de acceso.
- Espacios/fincas: capacidades por formato (banquete, cóctel), plano, catering, alojamiento, tour virtual, dossier descargable.
#### Funcionalidades clave y herramientas
- Ticketing: Entradium, Eventbrite, Fever, Ticketmaster, DICE, Entradas.com, Tiketin; para actividades/escape rooms: Bookeo, TuriTop, FareHarbor, Escape Room Manager.
- Fotografía: galerías privadas para clientes (Pic-Time, Pixieset, ShootProof, SmugMug), firma de contrato y pago de señal (Dubsado, HoneyBook, Stripe, Bizum).
- Directorios clave en bodas: bodas.net (The Knot/WeddingWire), Zankyou, Instagram/Pinterest como escaparate → derivar a la web.
- Calendario de disponibilidad, chat/WhatsApp, newsletter para eventos recurrentes, códigos promocionales, pixel/Conversions API para remarketing.
#### Contenido que genera confianza
- Bodas completas publicadas (demuestran consistencia), reseñas en Google y bodas.net, premios (p. ej. «Wedding Awards» de bodas.net), publicaciones en revistas.
- Precio orientativo visible (filtra y ahorra tiempo), contrato claro, seguro RC.
- Eventos: venta oficial (evitar reventa), aforo y medidas de seguridad, política de devolución explícita, contacto de atención al cliente.
#### Schema.org
- `Event` (rich result soportado: `startDate`, `location`, `offers` con `availability`, `eventStatus`, `eventAttendanceMode`, `performer`, `organizer`), `MusicEvent`, `Festival`, `EventSeries`.
- Proveedores: `LocalBusiness`/`ProfessionalService` (no existe `Photographer`), `ImageGallery`, `ImageObject` (con `creator`, `license`, `copyrightNotice`), `Service` + `Offer`.
- Espacios: `EventVenue`, `LocalBusiness`; ocio: `AmusementPark`, `EntertainmentBusiness`, `TouristAttraction`.
#### Obligaciones legales específicas
- **Derecho a la propia imagen (LO 1/1982) + RGPD**: consentimiento por escrito de los novios/clientes para usar sus fotos en portfolio y redes; cuidado con invitados y **menores** (no publicar sin autorización de los padres).
- Propiedad intelectual: el fotógrafo es autor; definir en contrato licencia de uso para el cliente; no usar música con copyright en vídeos sin licencia.
- Entradas: precio final incluyendo **gastos de gestión obligatorios** desde el primer momento (TRLGDCU art. 20/60); el desistimiento **no** aplica a ocio con fecha determinada (art. 103.l), por lo que la política de cambios/devoluciones y la de cancelación del evento deben estar claras; derechos ante cancelación/aplazamiento.
- Espectáculos: normativa autonómica de espectáculos públicos (aforo, edad, hoja de reclamaciones, información obligatoria en la venta).
- Promociones/sorteos en redes: bases legales.
#### Errores típicos
- Web lenta por imágenes sin optimizar (servir AVIF/WebP, lazy-load, CDN) — el error n.º 1 en fotografía.
- Sin precios ni proceso; formulario genérico sin pedir fecha (no se puede filtrar disponibilidad).
- Portfolio con demasiadas fotos parecidas; solo enlazar a Instagram.
- Eventos: datos de la ficha desactualizados (fecha/agotado), gastos sorpresa en el checkout, botón de compra que lleva a varias plataformas confusas.
#### Métricas de éxito
- Proveedores de bodas: solicitudes de disponibilidad, % que llegan a reunión, % reservas, coste por boda cerrada; fuente del lead (web vs bodas.net vs Instagram).
- Eventos/ocio: entradas vendidas por canal, conversión de la ficha (vista→compra), abandono del checkout, ingresos por visitante, ocupación/aforo.
#### Ejemplos destacados
- feverup.com: fichas de experiencia con fechas, precio, valoraciones y compra en pocos pasos.
- madcoolfestival.es: agenda, line-up, venta oficial de abonos e info práctica bien jerarquizada.
- bodas.net: patrón de ficha de proveedor (precio desde, reseñas, solicitud de presupuesto) que la web propia del proveedor debe igualar o superar.

---

## Ideas transversales para el agente

- Cada sector tiene **una conversión principal** (consulta, llamada, reserva, matrícula, prueba, disponibilidad): diseñar toda la página alrededor de ella y medirla desde el día 1 (GA4 + Search Console + call tracking).
- Las plataformas (idealista, Booking, bodas.net, Habitissimo, Udemy) son captación de terceros con comisión: la web propia debe **dar un motivo para ir directo** (precio, ventaja, trato, información completa).
- En España, **la información legal obligatoria en publicidad es diferencial por sector**: nº colegiado (profesiones), etiqueta energética (inmobiliaria), nº registro turístico (alojamientos), «no conduce a título oficial» (academias), precio final con gastos (eventos).
- Contenido local y fotos reales > stock; perfil de Google Business coherente con la web (NAP idéntico).

## Fuentes
- Consejo General de la Abogacía, novedades publicidad Estatuto (2021): https://www.abogacia.es/publicaciones/estatuto-general-de-la-abogacia/novedades-en-la-regulacion-de-la-actividad-publicitaria-de-la-abogacia-introducidas-por-el-nuevo-estatuto-general-de-la-abogacia/
- Estatuto General de la Abogacía, RD 135/2021 (2021): https://www.mjusticia.gob.es/es/ElMinisterio/GabineteComunicacion/Documents/210302%20Estatuto%20General%20de%20la%20Abogac%C3%ADa%20Espa%C3%B1ola.pdf
- Univ. Granada, adecuación deontológica webs de despachos (2022): https://revistaseug.ugr.es/index.php/eticanet/article/view/24584
- Ley 12/2023 por el derecho a la vivienda, BOE (2023): https://www.boe.es/eli/es/l/2023/05/24/12
- Sepin, información obligatoria compraventa/arrendamiento (2023): https://blog.sepin.es/blog/2023/06/28/requisitos-informacion-compraventa-arrendamiento-ley-derecho-vivienda/
- MITECO, RD 390/2021 certificación energética: https://www.miteco.gob.es/es/energia/eficiencia/certificacion-energetica/real-decreto-390-2021.html
- CECU, informe certificado energético en anuncios (2026): https://cecu.es/wp-content/uploads/2026/04/CECU_InformeCertificadoEnergetico_2026.pdf
- CGPJ, TS anula el Registro Único de arrendamientos de corta duración (2026): https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Tribunal-Supremo/Noticias-Judiciales/El-Tribunal-Supremo-anula-el-Registro-Unico-de-arrendamientos-de-corta-duracion-por-considerar-que-el-Estado-carece-de-competencia-para-su-creacion
- Hosteltur, TS anula Registro Único (2026): https://www.hosteltur.com/176386_tribunal-supremo-anula-el-registro-unico-de-arrendamientos-por-invadir-competencias-autonomicas.html
- Hosteltur/HOTREC, tasa de reserva directa en España (2026): https://www.hosteltur.com/179403_espana-se-situa-entre-los-paises-de-europa-con-la-tasa-de-reservas-directas-de-hotel-mas-baja.html
- Hosteltur, independientes vs cadenas en venta directa (2026): https://www.hosteltur.com/179075_los-hoteles-independientes-en-espana-superan-a-las-cadenas-en-venta-directa-gracias-al-trato-personal.html
- Cloudbeds, reservas directas hotel (2026): https://cloudbeds.com/es/articulos/reservas-directas-hotel/
- CNMC, resolución sancionadora Booking.com (2024): https://www.cnmc.es/sites/default/files/5453760.pdf
- Ministerio del Interior, hospedajes RD 933/2021 y FAQ (2026): https://www.interior.gob.es/opencms/es/servicios-al-ciudadano/hospedajes-y-alquiler-de-vehiculos/
- CMS, AEPD y registro de viajeros (2025): https://cms.law/en/esp/publication/la-aepd-se-posiciona-para-evitar-riesgos-frente-al-registro-de-viajeros-obligatorio
- Comunidad de Madrid, enseñanza no reglada: https://www.comunidad.madrid/consumo/informacion-completa-ensenanza-no-reglada
- OCU, denuncia academias online de FP (2026): https://www.ocu.org/organizacion/prensa/notas-de-prensa/2026/academias090726
- Consumo Responde, inspección de academias en Andalucía (2026): https://www.consumoresponde.es/actualidad/noticias/andalucia_vigila_practicas_publicitarias_contratos_y_diplomas_de_academias_y
- Google Search Central, simplificación de resultados/datos estructurados retirados (2025): https://developers.google.com/search/blog/2025/06/simplifying-search-results
- Google Search Central, VacationRental (2023-2026): https://developers.google.com/search/docs/appearance/structured-data/vacation-rental
- Ley 11/2023 de accesibilidad, BOE (2023): https://boe.es/boe/dias/2023/05/09/pdfs/BOE-A-2023-11022.pdf
- Fieldfisher, transposición Accessibility Act (2025): https://www.fieldfisher.com/es-es/locations/espana/actualidad/accesibilidad-obligatoria-claves-de-la-transposicion-accesibility-act
