# 16 · Guía por sectores (parte 3) — España, dic. 2026

Complementa a `06-sectores-1.md` (restauración/cafés, belleza, salud y gimnasios/yoga/pilates, comercio) y `07-sectores-2.md` (servicios profesionales y arquitectos, inmobiliarias/oficios, alojamientos, educación/autoescuelas, startups/SaaS/portfolios, eventos/bodas/fotografía). Aquí NO se repiten esos sectores.
Esquema fijo: **Objetivo · Secciones · CTA · Prueba social · Schema.org · Integraciones · Estilo · Errores · Ejemplos · Legal**.
Base legal común (no se repite): LSSI art. 10 (aviso legal), RGPD/LOPDGDD (privacidad, cookies con «Rechazar» al mismo nivel), TRLGDCU (precios finales con IVA, desistimiento 14 días en venta a distancia), Ley 11/2023 de accesibilidad de productos y servicios (comercio electrónico B2C desde 28-06-2025; microempresas de servicios exentas) y hojas de reclamaciones según CCAA. Detalle en `08-legal-confianza.md`.
Nota schema: Google ignora estrellas autoatribuidas en LocalBusiness/Organization y dejó de mostrar rich results de Vehicle Listing en 2025 (ver 07); el marcado sigue siendo útil para entender la entidad (buscadores e IA).

---

## 1. Talleres mecánicos y concesionarios (nuevo y ocasión)
**Objetivo:** taller → **cita/presupuesto** (ITV, revisión, neumáticos, chapa). Concesionario/compraventa → **lead por vehículo concreto** (prueba, tasación, financiación).
**Secciones imprescindibles**
- Taller: servicios con **precio orientativo** («revisión oficial desde X €», cambio de aceite, pastillas, pre-ITV), marcas atendidas, vehículo de sustitución, recogida a domicilio, horario y mapa.
- Concesionario: **stock filtrable** (marca, precio, km, año, combustible, etiqueta DGT, cambio), ficha con 20+ fotos reales, historial/garantía, calculadora de cuota, «tasamos tu coche».
- Página de garantía y forma de trabajo; flota/empresas (renting, mantenimiento de flotas).
**CTA:** principal «Pedir cita» (taller) / «Me interesa este coche» con WhatsApp precargado con referencia; secundario «Calcular cuota» o «Tasar mi coche».
**Prueba social:** reseñas Google con respuestas del dueño; red/sello (Bosch Car Service, Midas, oficial de marca); nº de vehículos vendidos; vídeos de entrega; certificación de km (verificar proveedor).
**Schema.org:** `AutoRepair` o `AutoDealer` (subtipos de `AutomotiveBusiness`), `Service` + `Offer` con precio; `Car`/`Vehicle` con `Offer` en fichas (sin rich result, útil igualmente); `openingHoursSpecification`.
**Integraciones:** agenda de citas (Bookitit, Calendly o el DMS del taller), feed de stock a portales (coches.net, Wallapop Motor, AutoScout24) vía DMS/Inventario, WhatsApp Business, simulador de financiera, Google Business Profile con productos.
**Estilo visual:** limpio y técnico, fondo claro, fotos reales del taller/mecánicos (no stock), fichas tipo catálogo con precio grande; en ocasión, consistencia fotográfica (mismo fondo y ángulos).
**Errores frecuentes:** precio «consultar»; stock desactualizado (coche vendido sigue publicado); fotos de catálogo de marca en usados; no mostrar etiqueta ambiental; formularios largos para un simple «¿sigue disponible?».
**Ejemplos:**
- https://www.midas.es (cita y precios cerrados por servicio)
- https://www.norauto.es (cita online por centro)
- https://www.flexicar.es y https://www.clicars.com (stock filtrable, financiación, garantía; verificar diseño actual).
**Legal:**
- RD 1457/1986 (mod. RD 455/2010): **presupuesto escrito** con nº de Registro Especial, validez y firma; derecho a resguardo de depósito, factura desglosada y **garantía de reparación mínima 3 meses o 2.000 km** (verificar redacción vigente); normativa autonómica de talleres (p. ej. Andalucía D. 9/2003).
- Venta: precio final incluyendo gastos (transferencia/preparación) o indicarlos claramente; ocasión de profesional a consumidor: garantía mínima 1 año pactable (TRLGDCU, verificar); publicidad de financiación con **TAE y ejemplo representativo** (Ley 16/2011); información de consumo y CO₂ en material promocional de coches nuevos (RD 837/2002).

## 2. Veterinarias, hospitales veterinarios y peluquerías caninas
**Objetivo:** **cita** (consulta, vacuna, peluquería) y captar **urgencias** con teléfono visible 24 h; fidelizar con planes de salud.
**Secciones imprescindibles**
- Servicios por especialidad (medicina general, cirugía, dermatología, exóticos, etología) y por especie.
- **Urgencias**: horario, teléfono clicable, qué hacer mientras llegas, centro de referencia nocturno.
- Equipo con nº de colegiado y especialidad; instalaciones (quirófano, rayos, hospitalización).
- Planes de salud/suscripción (vacunas + revisiones), tarifas orientativas; peluquería: tabla de precios por raza/tamaño, duración, fotos antes/después.
- Guías: calendario vacunal, esterilización, viaje con mascota (pasaporte europeo).
**CTA:** principal «Pedir cita» (online por motivo y especie); secundario «Llamar a urgencias» fijo en móvil.
**Prueba social:** reseñas con nombre de la mascota, casos clínicos (con permiso), acreditaciones (Cat Friendly Clinic de ISFM, Fear Free; verificar), años de experiencia, fotos del equipo con animales reales.
**Schema.org:** `VeterinaryCare` (subtipo de `MedicalOrganization`/`LocalBusiness`), `Service` con `Offer`; peluquería: `LocalBusiness` + `Service` («dog grooming»); `FAQPage` solo como estructura.
**Integraciones:** software de gestión con cita online (Qvet, Gesvet, Provet Cloud, ezyVet; verificar), recordatorios SMS/WhatsApp de vacunas, tienda de piensos (solo productos sin receta), planes con pago recurrente (Stripe/SEPA).
**Estilo visual:** cálido y luminoso, verdes/azules suaves, fotos reales de pacientes y equipo; tono empático (el dueño está preocupado). Peluquería: más lúdico, galería antes/después.
**Errores frecuentes:** urgencias escondidas; formularios sin elegir especie/motivo; fotos de stock de perros perfectos; tienda que vende medicamentos con receta; no indicar si atienden exóticos.
**Ejemplos:**
- https://www.anicura.es (red de hospitales, cita online, especialidades por centro)
- https://www.kivet.com (red de clínicas; verificar URL y cita online)
- https://www.tiendanimal.es (servicio de peluquería con reserva; verificar).
**Legal:**
- Ley 7/2023 de bienestar animal (sanciones hasta 200.000 €; desarrollo reglamentario de núcleos zoológicos en curso 2025-26, verificar): no promocionar mutilaciones estéticas (corte de orejas/cola prohibidos).
- RD 666/2023 (mod. RD 767/2025): **solo pueden venderse a distancia al público medicamentos veterinarios no sujetos a prescripción**; la publicidad de medicamentos veterinarios debe incluir la leyenda de consultar al veterinario (RD 1157/2021).
- Peluquerías/residencias: registro como núcleo zoológico según CCAA (verificar).
- Datos del propietario y del chip: RGPD.

## 3. Panaderías, pastelerías y obradores artesanos
**Objetivo:** atraer a tienda y **vender encargos** (tartas de celebración, roscón, panettone, catering dulce); secundario: venta online/recogida.
**Secciones imprescindibles**
- Producto estrella y temporada (roscón, monas, torrijas) con fecha límite de encargo.
- **Configurador de tartas**: tamaño/raciones, sabor, decoración, fecha y tienda de recogida; precio desde.
- Puntos de venta con horario por tienda, obrador/historia (proceso, harinas, masa madre), alérgenos.
- Envíos: zonas, días, productos aptos para envío (los frescos no).
**CTA:** principal «Encargar tarta»/«Reservar roscón» con pago o señal; secundario «Ver tiendas y horarios».
**Prueba social:** premios (mejor croissant/roscón de la provincia, Concurso Mejor Panettone; verificar convocatorias), prensa, reseñas, fotos de clientes en celebraciones, generaciones de oficio.
**Schema.org:** `Bakery` (subtipo de `FoodEstablishment`), `Product` + `Offer` con disponibilidad; `hasMenu` opcional; varias tiendas = una entidad `Organization` + `location` por tienda.
**Integraciones:** Shopify/WooCommerce con selector de fecha y franja de recogida (cupo diario por producto), Bizum/tarjeta, TPV que sincronice stock, Glovo/Uber Eats solo si compensa, newsletter de temporada.
**Estilo visual:** fotografía macro de textura (miga, laminado, brillo), luz natural, fondos neutros cálidos; tipografía con carácter artesanal pero legible; mostrar manos y obrador.
**Errores frecuentes:** sin fecha límite de encargo (avalanchas imposibles); precio solo «consultar»; fotos de Pinterest; no indicar alérgenos; tienda online que no bloquea días festivos o agotados.
**Ejemplos:**
- https://www.escriba.es (pastelería creativa, encargos de tartas, tono de marca fuerte)
- https://www.pasteleriamallorca.com (tienda online + tiendas físicas)
- https://www.hofmann-bcn.com (pastelería con venta online de producto icónico; verificar URL).
**Legal:**
- Reglamento (UE) 1169/2011: información obligatoria (incl. **14 alérgenos**) disponible **antes de comprar** online; RD 126/2015 para alimentos sin envasar.
- RD 308/2019 (norma de calidad del pan): «integral» solo con 100 % harina integral; «elaborado con masa madre» y «artesano» tienen requisitos propios — no usar como reclamo sin cumplirlos.
- Registro sanitario (RGSEAA o autonómico) si se vende a distancia/terceros (verificar).
- Desistimiento: excluido para bienes perecederos o personalizados (TRLGDCU art. 103).

## 4. ONG, fundaciones y asociaciones
**Objetivo:** **captar socios recurrentes** (cuota mensual) y donaciones; secundarios: voluntariado, legados, empresas, sensibilización.
**Secciones imprescindibles**
- Misión en una frase + impacto con cifras (personas atendidas, € a programas).
- Proyectos con ubicación, resultados y testimonios; **Transparencia**: cuentas auditadas, memoria anual, órganos de gobierno, % a misión.
- Hazte socio / Dona (página propia, sin distracciones), voluntariado, empresas/RSC, herencias y legados.
- **Desgravación** explicada con calculadora; área de socio (certificados, cambiar cuota, baja fácil).
**CTA:** principal «Hazte socio» (importe preseleccionado mensual); secundario «Dona una vez» / «Hazte voluntario».
**Prueba social:** sello **ONG Acreditada de Fundación Lealtad**, auditoría externa, nº de socios, historias con nombre (con consentimiento y dignidad), alianzas y financiadores.
**Schema.org:** `NGO` (subtipo de `Organization`) o `Organization` con `nonprofitStatus` (p. ej. `Nonprofit501c3` es solo EE. UU.; usar texto/`legalName`; verificar), `DonateAction` vía `potentialAction`, `Event` para campañas.
**Integraciones:** CRM de socios (Salesforce NPSP, Hubspot, Bonterra/Engaging; o soluciones locales tipo Fundraising Toolkit, verificar), pasarela con tarjeta, Bizum y domiciliación SEPA, generación del **modelo 182** (requiere NIF del donante), email marketing, peer-to-peer fundraising (Migranodearena).
**Estilo visual:** fotografía documental digna (no «pornografía de la pobreza»), un color de marca fuerte para CTA, mucho texto escaneable con datos; formularios de 1 paso en móvil.
**Errores frecuentes:** botón Donar que lleva a un PDF o transferencia manual; no pedir NIF (pierden desgravación); baja imposible online; cifras sin fuente; imágenes de menores sin consentimiento.
**Ejemplos:**
- https://www.msf.es (formulario de socio claro, transparencia)
- https://www.fundacionvicenteferrer.org (apadrinamiento, historias)
- https://www.cruzroja.es (múltiples vías de colaboración)
- https://www.fundacionlealtad.org (referencia de buenas prácticas).
**Legal:**
- Ley 49/2002 (reforma RDL 6/2023): desde 2024 deducción IRPF del **80 % en los primeros 250 €** y 40 % (45 % recurrente 3 años) el resto; la web debe explicarlo bien.
- Ley 19/2013 de transparencia: entidades privadas con **>100.000 €/año en ayudas públicas o ≥40 % de ingresos públicos (mín. 5.000 €)** deben publicar información (publicidad activa); leyes autonómicas pueden ser más estrictas.
- Ley 45/2015 de voluntariado (seguro, acuerdo de incorporación, certificado de delitos sexuales si hay menores).
- Imagen de menores: LO 1/1996 y LO 1/1982 + consentimiento de tutores.

## 5. Artistas, músicos, galerías y estudios creativos
**Objetivo:** músico → **conciertos y escucha** (entradas, streaming), contratación/booking; artista plástico → **venta de obra y encargos**; estudio creativo → **nuevos proyectos** con clientes de calidad.
**Secciones imprescindibles**
- Músico: próximas fechas (lista o calendario), música embebida, vídeos, **EPK/kit de prensa** (bio corta/larga, fotos HD descargables, rider técnico), contacto de booking y management, merch.
- Artista/galería: obra por series con ficha (técnica, medidas, año, precio o «disponible/vendida»), exposiciones, CV, statement, prensa.
- Estudio creativo: casos con reto→proceso→resultado y métricas, servicios, equipo/cultura, clientes, contacto de nuevo negocio, empleo.
**CTA:** músico «Comprar entradas» (secundario «Escuchar»/«Booking»); artista «Consultar obra»/«Comprar» (secundario «Newsletter de nuevas obras»); estudio «Cuéntanos tu proyecto» (secundario «Ver casos»).
**Prueba social:** prensa y festivales, cifras de oyentes, premios (Laus, ADG, Clio, D&AD), logos de clientes, citas de críticos/comisarios, colecciones que tienen la obra.
**Schema.org:** `MusicGroup`/`Person` con `MusicEvent` (fechas → rich results de eventos) y `sameAs` a Spotify/Instagram; `VisualArtwork` + `Offer`; galería `ArtGallery`; estudio `Organization`/`ProfessionalService` + `CreativeWork` por caso.
**Integraciones:** Bandsintown/Songkick para fechas, ticketeras (Dice, Entradium, Ticketmaster), Spotify/Bandcamp embebidos, Shopify para merch y obra, Artsy (galerías), newsletter (Substack/Mailchimp).
**Estilo visual:** donde más se permite el riesgo: tipografía expresiva, dirección de arte propia, animación; pero la obra/música manda y la información práctica (fechas, precio, contacto) debe ser inmediata. Ver `01-diseno-visual.md`.
**Errores frecuentes:** web «experimento» sin fechas ni contacto visible; fotos de obra mal iluminadas o sin medidas; EPK solo en Drive caducado; autoplay de audio; peso enorme de vídeo (ver `04-rendimiento-accesibilidad.md`).
**Ejemplos:**
- https://wearemucho.com (estudio con casos muy visuales, Barcelona)
- https://www.folch.studio (estudio editorial/identidad; verificar URL)
- https://www.vetustamorla.com (banda: fechas, música, tienda; verificar).
**Legal:**
- propiedad intelectual (TRLPI): licencias de fotos de terceros y música en vídeos; derecho de participación (droit de suite, Ley 3/2008) en reventas de obra con profesionales del mercado; derecho a la propia imagen (LO 1/1982) en fotos de público; venta online de obra = comercio electrónico con desistimiento salvo obra por encargo; IVA de obras de arte con régimen especial/tipo reducido según quien venda (verificar con asesor).

## 6. Estudios de interiorismo y decoración
(Arquitectos ya en 07 §1; aquí lo específico del interiorismo residencial y comercial.)
**Objetivo:** **primera reunión/visita** con clientes del perfil y presupuesto adecuados; filtrar curiosos.
**Secciones imprescindibles**
- Proyectos por tipología (vivienda, hostelería, retail, oficina) con antes/después, planta, materiales, m², ciudad y año.
- **Cómo trabajamos**: fases (briefing, anteproyecto, 3D, ejecución, llave en mano), plazos y **horquilla de honorarios** o «proyectos desde X €».
- Servicios: diseño, dirección de obra, home staging, asesoría online; estudio/equipo; prensa.
**CTA:** principal «Solicitar primera reunión» con formulario cualificador (tipo, m², ubicación, presupuesto, plazo); secundario «Ver proyectos» o descarga de dossier.
**Prueba social:** publicaciones (AD, Nuevo Estilo, ArchDaily, Dezeen), premios (FAD, Interiorismo del año de Casa Decor; verificar), testimonios con foto del espacio, partners (Cosentino, Porcelanosa).
**Schema.org:** `ProfessionalService` (o `HomeAndConstructionBusiness`), `CreativeWork`/`Project` por proyecto (verificar tipo), `areaServed`, `review` de plataformas externas solo como texto.
**Integraciones:** agenda de videollamada, formulario con lógica condicional, visor 3D/tour virtual (Matterport), Pinterest/Instagram (gran canal del sector), CRM sencillo.
**Estilo visual:** editorial, fotografía arquitectónica profesional a gran tamaño, mucho blanco, tipografía serif o grotesca fina; navegación mínima. Fotos verticales para móvil.
**Errores frecuentes:** renders confundidos con proyectos reales (indicarlo); galerías sin contexto; ocultar precios hasta que el lead se cansa; web lenta por imágenes sin optimizar.
**Ejemplos:**
- https://lazarorosaviolan.com (estudio de hostelería/residencial, Barcelona)
- https://masquespacio.com (interiorismo + branding, Valencia; verificar URL)
- https://www.casadecor.es (referencia del sector y concursos; verificar).
**Legal:**
- interiorismo no es profesión regulada en España, pero si hay obra con licencia, la firma corresponde al técnico competente (LOE); no anunciarse como «arquitecto» sin serlo (intrusismo).
- Derechos de autor de fotos (fotógrafo) y permiso de los propietarios para publicar su casa; presupuestos y contrato claros (TRLGDCU).

## 7. Bodegas, enoturismo, almazaras y productores locales
**Objetivo:** dos negocios en una web: **vender producto** (tienda/club) y **reservar experiencias** (visitas, catas, eventos); secundario: distribución/HoReCa y exportación.
**Secciones imprescindibles**
- Vinos/aceites/quesos con ficha técnica (variedad, añada, crianza, notas, maridaje, puntuaciones).
- **Enoturismo**: experiencias con duración, idioma, precio, calendario y reserva directa; cómo llegar, alojamiento/restaurante.
- Territorio y viñedo (DO, sostenibilidad, viticultura ecológica), familia/historia; club de vino/suscripción.
- Profesionales/distribuidores (fichas descargables, contacto export) y eventos privados/bodas.
**CTA:** principal «Reservar visita» o «Comprar» según la fuente del tráfico (turista vs. cliente); secundario «Únete al club» / newsletter.
**Prueba social:** puntuaciones (Peñín, Parker, Decanter), premios de enoturismo (Best Of Wine Tourism, Rutas del Vino de España), reseñas de visitas (Google, TripAdvisor), sello DO/IGP y ecológico.
**Schema.org:** `Winery` (subtipo de `FoodEstablishment`), `Product` + `Offer` (con `brand`, `countryOfOrigin`), `TouristAttraction`/`TouristTrip` y `Event` para catas; productor genérico `LocalBusiness` + `Product`.
**Integraciones:** reservas de experiencias (Winerim, Enolovers, Wine Tourism, Bokun, Tock; verificar), WooCommerce/Shopify con envíos por peso y zonas, **e-label/QR de etiqueta**, club con pagos recurrentes, idiomas EN/FR/DE.
**Estilo visual:** fotografía de paisaje y estaciones, texturas (barrica, tierra), paleta terrosa; tipografía clásica + moderna. Evitar el cliché «copa al atardecer»: personas reales trabajando.
**Errores frecuentes:** tienda separada en otra URL sin coherencia; visitas «contactar por email»; sin inglés; puerta de edad que bloquea el SEO (debe ser modal, no muro sin contenido); gastos de envío sorpresa en el checkout.
**Ejemplos:**
- https://www.marquesderiscal.com (bodega, hotel y visitas)
- https://www.torres.es (Familia Torres: enoturismo, tienda, sostenibilidad)
- https://www.bodegasprotos.com (arquitectura + visitas; verificar).
**Legal:**
- Reglamento (UE) 2021/2117: vinos etiquetados desde 8-12-2023 con **ingredientes e información nutricional** (posible vía QR sin fines comerciales); la web de e-label no puede incluir marketing ni rastreo.
- Venta online de alcohol: prohibida a menores (leyes autonómicas; proyecto de ley estatal de alcohol y menores en tramitación, verificar estado) → **declaración de mayoría de edad** y verificación en entrega.
- Publicidad de bebidas >20º con restricciones (Ley 34/1988, Ley 13/2022 audiovisual).
- Impuestos especiales en envíos a otros países UE (verificar).
- Uso de DO/IGP solo con certificación del consejo regulador.

## 8. Coworkings y centros de negocios
**Objetivo:** **visita o día de prueba** que acabe en membresía; secundarios: alquiler de salas por horas, domiciliación/oficina virtual, eventos.
**Secciones imprescindibles**
- **Tarifas claras**: hot desk, puesto fijo, despacho privado, oficina virtual, salas por hora (con/sin IVA indicado).
- Espacios con fotos reales y tour 360º, servicios (Internet, café, taquillas, 24/7, parking, duchas), ubicación y transporte.
- Comunidad y eventos, perfil de miembros, empresas (equipos de 5-50), FAQ (permanencia, preaviso, facturación).
**CTA:** principal «Reservar visita» o «Prueba un día gratis»; secundario «Reservar sala» con disponibilidad en vivo.
**Prueba social:** logos de empresas miembro, testimonios en vídeo, eventos realizados, ocupación, reseñas Google; certificaciones (WELL, LEED; verificar).
**Schema.org:** `LocalBusiness` (no existe tipo «Coworking» específico en schema.org; verificar) con `amenityFeature`, `Offer` por plan, `MeetingRoom`/`Place` para salas, `Event` para actividades.
**Integraciones:** software de gestión con reservas y pagos (Nexudus, Cobot, OfficeRnD, Spacebring), acceso con app, calendario de eventos, chat, alta en marketplaces (Coworker, OneCoWorking).
**Estilo visual:** fotos de espacios con gente trabajando real (no vacíos ni stock), luz natural, plantas; paleta de marca reconocible; sensación de comunidad.
**Errores frecuentes:** «solicita información» en vez de precios; fotos de render; no decir si hay permanencia; no mostrar disponibilidad de salas; olvidar la búsqueda local («coworking + barrio»).
**Ejemplos:**
- https://www.impacthub.net/madrid (red con foco en impacto; verificar URL exacta)
- https://www.talentgarden.org/es (campus de innovación + formación; verificar)
- https://utopicus.es (red de espacios en Madrid; verificar).
**Legal:**
- quien preste **domiciliación social o dirección comercial/postal** a terceros es sujeto obligado de la Ley 10/2010 de blanqueo (art. 2.1.o) y debe **inscribirse en el Registro Mercantil** (Orden JUS/1256/2019) y aplicar diligencia debida (identificar al cliente); contrato de uso (no arrendamiento de local, verificar con abogado); licencia de actividad y aforo; facturas con IVA 21 %.

## 9. Industria y startups B2B industriales (fabricantes, ingenierías, distribuidores técnicos)
**Objetivo:** generar **solicitudes de oferta/RFQ cualificadas** y apoyar al equipo comercial y a distribuidores internacionales.
**Secciones imprescindibles**
- Soluciones por **sector/aplicación** (automoción, alimentación, energía) y catálogo por familia con fichas técnicas filtrables.
- Descargas: fichas PDF, CAD/BIM (STEP, DWG), manuales, declaraciones CE; **casos de éxito** con datos (ahorro, OEE, plazos).
- Calidad y certificaciones (ISO 9001/14001/45001, IATF 16949, EN 9100), I+D, capacidad productiva (m², máquinas, tolerancias).
- Red comercial internacional (mapa de distribuidores), servicio técnico/recambios, empleo, sostenibilidad (ESG/CSRD).
**CTA:** principal «Solicitar presupuesto/RFQ» (con subida de planos); secundario «Hablar con un ingeniero» o «Descargar catálogo».
**Prueba social:** logos de clientes (con permiso), años y países, casos con cifras, certificaciones, proyectos financiados (CDTI, Horizon Europe), ferias.
**Schema.org:** `Organization` (con `iso6523Code`, `numberOfEmployees`, `sameAs`), `Product`/`ProductModel` con `additionalProperty` para especificaciones, `Article` para casos; `hreflang` por idioma/país.
**Integraciones:** PIM o catálogo conectado al ERP, CRM (HubSpot, Salesforce, Dynamics) con lead scoring, configurador de producto, área privada de distribuidores, chat técnico, multiidioma real (no automático sin revisión).
**Estilo visual:** sobrio y preciso, fotografía industrial de calidad (máquinas, detalle, personas cualificadas), diagramas y datos; evitar el genérico «engranaje azul».
**Errores frecuentes:** web de «quiénes somos» sin producto; catálogo solo en PDF de 80 MB; formularios sin campo de adjuntos; inglés deficiente; no mostrar a quién llamar por país.
**Ejemplos:**
- https://www.irizar.com (grupo industrial, sostenibilidad y producto)
- https://www.fagorautomation.com (catálogo técnico, descargas, red mundial)
- https://www.ulma.com (grupo multisector; verificar estructura).
**Legal:**
- información de marcado CE y declaración UE de conformidad (Reglamento de Máquinas (UE) 2023/1230 aplicable desde ene-2027); Reglamento General de Seguridad de Productos (UE) 2023/988 si se vende a consumidores; condiciones generales B2B (Ley 7/1998), protección de secretos empresariales en áreas privadas; control de exportación de doble uso si aplica (verificar).

## 10. Ayuntamientos, oficinas de turismo y destinos locales
**Objetivo:** ayuntamiento → **resolver trámites y dar información** (sede electrónica, noticias, servicios); turismo → **inspirar y convertir en visita/pernoctación**.
**Secciones imprescindibles**
- Ayuntamiento: buscador de trámites, sede electrónica, cita previa, agenda, perfil del contratante, **portal de transparencia**, pleno/órganos, contacto por área, avisos.
- Turismo: qué ver/hacer (por perfiles: familias, gastronomía, naturaleza), agenda de eventos, planifica tu viaje (cómo llegar, dónde dormir/comer), mapas descargables, oficina de turismo, prensa/profesionales (MICE).
**CTA:** ayuntamiento «Hacer un trámite»/«Pedir cita»; turismo «Planifica tu visita»/«Reservar experiencia» y secundario «Descargar guía» o newsletter.
**Prueba social:** sellos (Destino Turístico Inteligente de SEGITTUR, Q de Calidad, Bandera Azul, Pueblos más Bonitos), contenido de visitantes (UGC con permiso), premios.
**Schema.org:** `GovernmentOrganization`, `CityHall` (lugar), `GovernmentService`; turismo `TouristDestination`, `TouristAttraction`, `Event` (agenda → rich results), `TouristInformationCenter`.
**Integraciones:** sede electrónica (Cl@ve), gestor de cita previa, agenda con feed abierto (datos abiertos/DCAT), mapas interactivos, motores de reserva de terceros, multilingüe y lenguas cooficiales, analítica respetuosa.
**Estilo visual:** turismo: fotografía local auténtica de alta calidad, vídeo corto, identidad de destino; ayuntamiento: claridad, contraste, tareas primero (inspiración en GOV.UK y en el sistema de diseño de la AGE).
**Errores frecuentes:** home institucional con el alcalde en lugar de tareas; PDF escaneados no accesibles; agenda desactualizada; turismo sin inglés; webs duplicadas (ayuntamiento vs. turismo) que compiten en Google.
**Ejemplos:**
- https://www.sansebastianturismo.com (destino con agenda y reservas)
- https://www.visitvalencia.com (planificación, Valencia Tourist Card)
- https://www.spain.info (referencia estatal)
- https://www.bilbaoturismo.net (verificar).
**Legal:**
- **RD 1112/2018** de accesibilidad (EN 301 549 / WCAG 2.1 AA): **declaración de accesibilidad** enlazada desde todas las páginas y canal de quejas; Ley 39/2015 y 40/2015 (sede electrónica, registro), **ENS** (RD 311/2022), Ley 19/2013 y autonómicas de transparencia (publicidad activa), LOPDGDD con DPD obligatorio, Ley 37/2007 de reutilización/datos abiertos, cooficialidad lingüística, Ley 34/1988 y normativa electoral (neutralidad institucional en periodo electoral).

---

## 11. Cuadro rápido
| Sector | CTA principal | Integración crítica | Riesgo legal nº 1 |
|---|---|---|---|
| Taller/concesionario | Cita / «Me interesa» | DMS + feed a portales | Presupuesto escrito, TAE |
| Veterinaria | Cita + urgencias | Software clínico con cita | Medicamentos con receta |
| Panadería/pastelería | Encargar tarta | Tienda con fecha/cupo | Alérgenos, denominaciones del pan |
| ONG | Hazte socio | CRM + SEPA + modelo 182 | Desgravación, transparencia |
| Artistas/creativos | Entradas / proyecto | Ticketera / casos | Propiedad intelectual |
| Interiorismo | Primera reunión | Formulario cualificador | Intrusismo, derechos de fotos |
| Bodegas/productores | Reservar / comprar | Reservas + e-label | Alcohol y menores |
| Coworking | Visita / prueba | Nexudus/Cobot | Blanqueo (domiciliación) |
| Industria B2B | RFQ | PIM/CRM | Marcado CE |
| Ayuntamiento/turismo | Trámite / planificar | Sede electrónica / agenda | RD 1112/2018 |

## 12. Checklist final (aplicar al sector elegido)
- [ ] El objetivo principal se entiende en 5 s y el CTA principal está arriba y fijo en móvil.
- [ ] Precios o horquillas visibles (taller, peluquería canina, coworking, interiorismo, enoturismo).
- [ ] Prueba social propia del sector (sellos, premios, prensa, cifras) con fuente verificable.
- [ ] Schema.org del subtipo correcto (`AutoRepair`, `VeterinaryCare`, `Bakery`, `NGO`, `Winery`, `MusicEvent`, `GovernmentOrganization`…) validado en Rich Results Test / validator.schema.org.
- [ ] Integración clave funcionando (cita, reserva, stock, donación, RFQ) y probada en móvil.
- [ ] Fotos reales del negocio, optimizadas (AVIF/WebP, lazy-load), sin stock genérico.
- [ ] Google Business Profile coherente con la web (NAP, horario, categorías, servicios).
- [ ] Versión en inglés si hay turismo/exportación (bodegas, destinos, industria, coworking).
- [ ] Requisito legal sectorial cubierto (tabla §11) además de la base común.
- [ ] Baja/cancelación tan fácil como el alta (socios ONG, planes veterinarios, coworking, club de vino).
- [ ] Accesibilidad WCAG 2.2 AA como objetivo (obligatoria en sector público y comercio electrónico B2C).
- [ ] Todo lo marcado «(verificar)» comprobado antes de publicar.

## Fuentes
- schema.org LocalBusiness (jerarquía AutoRepair, AutoDealer, VeterinaryCare, Bakery, Winery) — https://schema.org/LocalBusiness
- schema.org Organization / NGO — https://schema.org/Organization · https://schema.org/NGO
- RD 1457/1986 talleres (consolidado) — https://www.boe.es/buscar/pdf/1986/BOE-A-1986-18896-consolidado.pdf
- Consumo, guía talleres de reparación — https://www.consumo.gob.es/sites/consumo.gob.es/files/consumo_masinfo/serTalleresReparacionVehiculos.pdf
- RD 455/2010 (modificación talleres) — https://www.boe.es/eli/es/rd/2010/04/16/455
- Ley 7/2023 bienestar animal — https://www.boe.es/boe/dias/2023/03/29/pdfs/BOE-A-2023-7936.pdf
- FAQ Ley 7/2023 (Ministerio) — https://www.dsca.gob.es/sites/default/files/derechos-sociales/preguntas-respuestas-frecuentes-ley-proteccion-derechos-y-bienestar-animales.pdf
- RD 666/2023 medicamentos veterinarios — https://www.boe.es/eli/es/rd/2023/07/18/666
- AEMPS, venta a distancia de medicamentos veterinarios — https://www.aemps.gob.es/medicamentos-veterinarios/venta-a-distancia-de-medicamentos-veterinarios/faqs-venta-distancia-mvet/
- RD 767/2025 (modifica RD 666/2023 y 1157/2021) — https://www.boe.es/eli/es/rd/2025/09/02/767
- RD 308/2019 norma de calidad del pan — https://www.boe.es/buscar/pdf/2019/BOE-A-2019-6994-consolidado.pdf
- AESAN, nota norma del pan — https://www.aesan.gob.es/AECOSAN/web/noticias_y_actualizaciones/noticias/2019/norma_pan.htm
- AEAT, régimen fiscal ESFL y mecenazgo (reforma 2024) — https://sede.agenciatributaria.gob.es/Sede/todas-noticias/2023/diciembre/20/regimen-fiscal-entidades-sin-fines-mecenazgo.html
- Guía AEF donativos reforma 2024 — https://abc.fundaciones.org/wp-content/uploads/2025/03/GUIA_AEF_Reg.-Fiscal-Donativos_reforma-2024-vDEFINITIVA.pdf
- Ley 19/2013 transparencia — https://www.boe.es/boe/dias/2013/12/10/pdfs/BOE-A-2013-12887.pdf
- Comisión Europea C/2023/1190, etiquetado del vino — https://eur-lex.europa.eu/eli/C/2023/1190/oj
- Consumer.es, información nutricional de bebidas alcohólicas — https://www.consumer.es/seguridad-alimentaria/informacion-nutricional-bebidas-alcoholicas-etiquetado
- Proyecto de ley alcohol y menores (Sanidad, mar-2025) — https://pnsd.sanidad.gob.es/noticiasEventos/notas/2025/PDF/20250311_NP_Sanidad_Proyecto_Ley_Alcohol.pdf
- SEPBLAC, sujetos obligados Ley 10/2010 — https://www.sepblac.es/wp-content/uploads/2024/10/sujetos_obligados_ley_10_2010.pdf
- Wolters Kluwer, inscripción en Registro Mercantil art. 2.1.o — https://www.wolterskluwer.com/es-es/expert-insights/inscripcion-obligatoria-de-los-asesores-en-el-registro-mercantil
- Cobot, oficinas virtuales en coworking — https://www.cobot.me/es/coworking-first-steps/virtual-offices
- RD 1112/2018 accesibilidad sector público — https://www.boe.es/buscar/pdf/2018/BOE-A-2018-12699-consolidado.pdf
- PAe, resumen RD 1112/2018 entidades obligadas — https://administracionelectronica.gob.es/pae_Home/va/dam/jcr:21516ff3-7f1e-4db1-b46a-889014a9ddea/RESUMEN_RD-1112-2018_ENTIDADES-OBLIGADAS-acc.pdf
- Emprendedores, caso Impact Hub Madrid — https://emprendedores.es/casos-de-exito/impact-hub-madrid-espacios-coworking
- Michelin, enoturismo y diseño en España — https://guide.michelin.com/es/es/articulo/travel/enoturismo-en-espana-cuando-el-diseno-se-pone-al-servicio-del-vino
- Vinetur, Enolovers reservas de bodegas — https://www.vinetur.com/es/pdf/111216/enolovers-relanza-su-aplicacion-para-reservar-visitas-a-bodegas-sin-conocimientos-previos.pdf
- AniCura España (cita online) — https://www.anicura.es
- Mucho (estudio) — https://wearemucho.com/about/barcelona
- Lázaro Rosa-Violán — https://lazarorosaviolan.com/bio/
- Metalocus, Masquespacio — https://www.metalocus.es/es/autor/masquespacio

