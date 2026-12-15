# 08 · Marco legal España/UE para webs de negocio (actualizado dic-2026)

> **AVISO:** guía técnica para construir webs. **No sustituye asesoramiento jurídico.** Los textos legales finales de cada cliente deben revisarlos un abogado o un servicio especializado. Lo marcado como *(por verificar)* no se ha podido confirmar en fuente oficial.

Leyenda: **[OBL]** obligatorio · **[REC]** recomendable · **[NUEVO]** cambio 2024-2026.

---

## 10 reglas clave

1. **Toda web de negocio necesita Aviso legal + Política de privacidad + Política de cookies**, enlazados en el pie de todas las páginas (LSSI art. 10, RGPD art. 13). [OBL]
2. **No cargar ninguna cookie o script no técnico (GA4, Meta Pixel, Hotjar, YouTube, Google Maps embebido) antes del consentimiento.** Es la infracción que más sanciona la AEPD. [OBL]
3. **Banner de cookies: "Aceptar" y "Rechazar" en la primera capa, mismo nivel, mismo tamaño y mismo color**; cerrar con la X o seguir navegando ≠ consentimiento (Guía AEPD 2023, exigible desde 11-01-2024). [OBL]
4. **Cada formulario lleva información básica de privacidad (1.ª capa) y casilla NO premarcada** para comunicaciones comerciales separada de la aceptación del tratamiento necesario. [OBL]
5. **Precios siempre finales con IVA incluido** y costes extra (envío, reserva) visibles antes de pagar; en rebajas, indicar el precio anterior = el más bajo de los 30 días previos. [OBL]
6. **Ya no hay que enlazar la plataforma ODR**: desapareció el 20-07-2025 (Reglamento UE 2024/3228). Quitar el enlace. [NUEVO]
7. **Tiendas online: derecho de desistimiento de 14 días con formulario modelo** y, desde 19-06-2026, "botón/función de desistimiento" en línea (Directiva 2023/2673, España aún sin transponer → aplicar igualmente como buena práctica). [NUEVO]
8. **Accesibilidad (Ley 11/2023 / EAA) obligatoria desde 28-06-2025 para e-commerce y servicios con contratación online**, salvo microempresas de servicios (<10 empleados y ≤2 M€). Diseñar siempre en WCAG 2.1 AA igualmente. [NUEVO]
9. **Reseñas: nunca inventar, comprar ni filtrar solo las positivas**; si se muestran, explicar cómo se verifican (RDL 24/2021, Ómnibus). [OBL]
10. **Chatbot de IA → avisar claramente al usuario de que habla con una IA** (AI Act art. 50.1, aplicable desde 02-08-2026, no aplazado por el Ómnibus Digital). [NUEVO]

---

## 1. LSSI-CE · Aviso legal (Ley 34/2002, art. 10)

- **[OBL]** Información accesible "de forma permanente, fácil, directa y gratuita" (enlace en footer). Datos mínimos:
  - Nombre o denominación social; **NIF/CIF**; domicilio (o establecimiento permanente en España).
  - Email y otros datos de contacto directo (teléfono recomendable).
  - Datos de inscripción registral (Registro Mercantil: tomo, folio, hoja) si es sociedad.
  - Si la actividad exige autorización administrativa: datos de la autorización y órgano supervisor (p. ej. registro sanitario de un centro de medicina estética).
  - Profesión regulada: colegio profesional, nº de colegiado, título y Estado que lo expidió, normas profesionales.
  - Códigos de conducta a los que esté adherido (si los hay).
- **[OBL]** Comunicaciones comerciales por email/SMS (LSSI art. 21): solo con consentimiento previo o relación contractual previa con productos similares; baja sencilla y gratuita en cada envío.
- **[REC]** Incluir condiciones de uso, propiedad intelectual de la web, exclusión de responsabilidad por enlaces y legislación aplicable.
- Sanción LSSI por no tener aviso legal: infracción leve, hasta 30.000 € (art. 39-40) *(cuantía por verificar en texto consolidado)*.

## 2. RGPD + LOPDGDD · Privacidad

### Política de privacidad (RGPD arts. 13-14; LOPDGDD art. 11 — información por capas)
- **[OBL]** Identidad y contacto del responsable; contacto del DPD si lo hay (obligatorio solo en casos del art. 37 RGPD / art. 34 LOPDGDD — clínicas sí en ciertos supuestos, salón pequeño normalmente no).
- **[OBL]** Por cada tratamiento: finalidad, **base legal**, plazo de conservación (o criterio), destinatarios/encargados, transferencias internacionales (p. ej. herramientas de EE. UU. → mencionar EU-US Data Privacy Framework o cláusulas tipo).
- **[OBL]** Derechos: acceso, rectificación, supresión, oposición, limitación, portabilidad, no ser objeto de decisiones automatizadas, retirar consentimiento; **derecho a reclamar ante la AEPD** (www.aepd.es).
- Bases legales típicas de una web de negocio:
  - Formulario de contacto/presupuesto → medidas precontractuales a petición del interesado (6.1.b) o consentimiento (6.1.a).
  - Reserva de cita / compra → ejecución de contrato (6.1.b).
  - Facturación → obligación legal (6.1.c); conservar 4-6 años (normativa fiscal y mercantil).
  - Newsletter → consentimiento (6.1.a), casilla aparte no premarcada.
  - Seguridad de la web, prevención de fraude → interés legítimo (6.1.f).
  - **Datos de salud** (alergias, tratamientos estéticos, ficha clínica) = categoría especial (art. 9) → consentimiento explícito o base sanitaria; minimizar y no pedirlos en formularios web genéricos.
- **[OBL]** Menores: consentimiento propio desde **14 años** en España (LOPDGDD art. 7).

### Formularios
- **[OBL]** Primera capa junto al botón de envío: responsable, finalidad, base, derechos + enlace a la política completa.
- **[OBL]** Casillas no premarcadas; consentimiento separado por finalidad (no "acepto la política y recibir publicidad" en una sola casilla).
- **[OBL]** Pedir solo los datos necesarios (minimización, art. 5.1.c). Campos opcionales marcados.
- **[OBL]** HTTPS en toda la web; formularios sin enviar datos a terceros sin contrato de encargado (art. 28).
- **[REC]** Doble opt-in en newsletter (sirve como prueba del consentimiento).
- **[REC]** Registro de actividades de tratamiento (obligatorio en la práctica si se tratan datos de clientes de forma no ocasional o datos de salud).
- **[REC]** WhatsApp/Calendly/reservas externas: mencionarlos como encargados o terceros en la política.

## 3. Cookies (LSSI art. 22.2 + Guía AEPD julio 2023)

- **[OBL]** Cookies técnicas/necesarias (sesión, carrito, seguridad, guardar la elección de cookies) → exentas de consentimiento, pero hay que informar.
- **[OBL]** Analítica, publicidad, personalización, vídeos/mapas embebidos de terceros → **consentimiento previo**.
- **Banner (Guía AEPD actualizada jul-2023, exigible desde 11-01-2024, alineada con Directrices CEPD 03/2022 sobre patrones engañosos):**
  - Botones **Aceptar / Rechazar / Configurar** en la **primera capa, mismo nivel, mismo tiempo, misma visibilidad** (no rechazar como enlace gris o escondido en la 2.ª capa).
  - Prohibido: casillas premarcadas, "seguir navegando = aceptar", muros de cookies sin alternativa real, colores que confundan.
  - 2.ª capa: lista de cookies por finalidad, proveedor, duración, opción granular.
  - Retirar el consentimiento debe ser tan fácil como darlo → **enlace/icono permanente** "Configurar cookies" (footer o botón flotante).
  - [REC] Renovar el consentimiento como máximo cada **24 meses** (criterio AEPD).
- **Analítica exenta:** la AEPD admite eximir del consentimiento ciertas cookies de medición de audiencia si son de **primera parte**, con finalidad estrictamente estadística, datos agregados/anónimos, sin cruzarlos con otros tratamientos ni cederlos a terceros para fines propios. **Google Analytics 4 estándar NO entra** (tercero que usa datos para sus fines) → requiere consentimiento. Alternativas que pueden encajar: Matomo autoalojado o similares configurados sin cookies/IP anonimizada *(validar configuración concreta con la guía AEPD de analítica)*.
- **Google Consent Mode v2** [NUEVO, desde 06-03-2024]:
  - Es un **requisito de Google** (no de la ley) para usar Google Ads/remarketing/medición de conversiones con usuarios del EEE; añade señales `ad_user_data` y `ad_personalization` (por la DMA).
  - **Básico**: no se carga ninguna etiqueta de Google hasta consentir → opción más segura en España.
  - **Avanzado**: envía pings sin cookies cuando el usuario rechaza → riesgo legal discutible (hay transmisión de datos sin consentimiento). [REC] usar básico salvo análisis jurídico.
  - Implementar con una CMP certificada por Google (Cookiebot, Usercentrics, iubenda, CookieYes…), estado por defecto `denied`.
- **Embeds:** YouTube → usar `youtube-nocookie.com` y/o carga tras clic ("click-to-load"); Google Maps → imagen estática con enlace o carga tras consentimiento; fuentes de Google → **autoalojarlas** (evita transferir IP).

## 4. Comercio electrónico y contratación online

- **Normas:** TRLGDCU (RDLeg 1/2007), LSSI arts. 23-28, Ley 7/1998 de condiciones generales.
- **[OBL] Información precontractual** (TRLGDCU arts. 60 y 97): características esenciales, identidad y dirección, **precio total con impuestos**, gastos de envío, formas de pago y entrega, plazo, garantía legal (3 años en bienes desde 2022), existencia o no de derecho de desistimiento, duración del contrato.
- **[OBL] Condiciones generales de contratación**: aceptadas antes de comprar (casilla o texto junto al botón), descargables/archivables; idioma; pasos para contratar; si se archiva el documento.
- **[OBL] Botón de pago** con texto inequívoco: "Pedido con obligación de pago" o "Comprar y pagar" (art. 98.2 TRLGDCU).
- **[OBL] Confirmación** del pedido en soporte duradero (email) en plazo razonable (LSSI art. 28: 24 h).
- **[OBL] Desistimiento:** 14 días naturales sin justificación (TRLGDCU arts. 102-108); facilitar **formulario modelo** (Anexo B); si no se informa, el plazo se amplía a 12 meses. Excepciones típicas: servicios ya prestados completamente con consentimiento expreso, bienes personalizados, productos precintados de higiene/cosmética desprecintados, servicios de ocio con fecha.
  - Servicios con cita (p. ej. bono de tratamientos comprado online): si el cliente pide empezar antes de 14 días → pedir solicitud expresa; si desiste, paga la parte proporcional.
- **[NUEVO] Función de desistimiento online** (art. 11 bis Directiva 2011/83 introducido por Directiva 2023/2673): aplicable en la UE desde **19-06-2026**; España **no lo había transpuesto** a esa fecha (procedimiento de infracción). [REC fuerte] Implantar ya un botón visible "Desistir del contrato aquí" → paso de confirmación → acuse de recibo por email.
- **[NUEVO] Plataforma ODR eliminada:** reclamaciones cerradas el 20-03-2025 y plataforma suprimida el **20-07-2025** (Reg. UE 2024/3228, deroga Reg. 524/2013). Retirar enlace y menciones. Sigue siendo [OBL] informar de si la empresa está adherida a un sistema de resolución alternativa (Ley 7/2017) y, si es obligatorio por sector/CCAA, de las **hojas de reclamaciones** *(régimen autonómico, por verificar según CCAA)*.
- **[OBL] Precios** (Ómnibus, RDL 24/2021): precio final con IVA; anuncios de rebaja → mostrar precio anterior = el más bajo de los **30 días** previos; **personalización de precios por algoritmo** → informar.
- **[OBL]** Prohibido cobrar recargos por medio de pago superiores al coste real (y en general recargo por tarjeta a consumidores).
- **[REC]** No usar patrones oscuros (temporizadores falsos, "solo quedan 2" falso, preselección de extras): son prácticas desleales y la DSA (art. 25) los prohíbe a plataformas.

## 5. Accesibilidad — Ley 11/2023 (transpone la EAA, Directiva 2019/882)

- **[OBL desde 28-06-2025]** Servicios de comercio electrónico, banca, transporte, telecom, libros electrónicos… → web y app accesibles. Estándar de referencia: **EN 301 549 ≈ WCAG 2.1 AA** (POUR).
- **Exención:** **microempresas que presten servicios** (<10 trabajadores y volumen de negocio o balance ≤2 M€) *(número de artículo por verificar en BOE)*. Un salón pequeño con reservas online normalmente queda exento, **pero**: [REC] cumplir AA igualmente (SEO, conversión, clientes mayores).
- Transitorio: servicios con contratos/productos anteriores a 28-06-2025 hasta 28-06-2030.
- **[OBL si aplica]** Declaración de accesibilidad / información sobre cómo el servicio cumple los requisitos (en condiciones generales o página propia).
- Mínimos técnicos: contraste 4.5:1, navegación por teclado y foco visible, `alt` en imágenes, etiquetas en formularios, idioma `lang="es"`, estructura de encabezados, sin depender solo del color, vídeos con subtítulos, zoom 200 %, banner de cookies accesible.
- Régimen sancionador en la propia ley (cap. sancionador) *(cuantías por verificar)*.

## 6. Ley 10/2025 de Servicios de Atención a la Clientela [NUEVO]

- Publicada BOE 27-12-2025, en vigor 28-12-2025; **plazo de adaptación 12 meses (≈ 27/28-12-2026)**.
- **Aplica sobre todo** a empresas de servicios básicos de interés general (agua, gas, electricidad, postal, transporte de viajeros, telecom, financieros) y a **grandes empresas** (umbral citado: >250 trabajadores o >50 M€ *(por verificar en BOE)*).
- Puntos clave: información clara de canales de atención, atención personalizada por humano si se solicita (no solo bots), plazos máximos de respuesta a reclamaciones, accesibilidad, gratuidad del teléfono.
- **Salón de belleza / pyme típica: normalmente NO aplica.** [REC] Aun así, mostrar canales de contacto claros, horario y plazo de respuesta genera confianza.

## 7. Reseñas, testimonios y prácticas comerciales (Directiva Ómnibus 2019/2161 → RDL 24/2021, en vigor 28-05-2022)

- **[OBL]** Si la web muestra reseñas: informar si se verifican y **cómo** (p. ej. "solo clientes con cita confirmada pueden opinar").
- **Lista negra (siempre desleal):** publicar/encargar reseñas falsas, comprar "me gusta", suprimir solo las negativas, presentar reseñas como verificadas sin serlo, publicidad encubierta en resultados de búsqueda.
- Sanciones de consumo tras el RDL 24/2021: hasta **1 M€ o 8 veces el beneficio ilícito**, más cierre temporal y publicación.
- **[REC]** Testimonios: con consentimiento escrito del cliente para nombre/foto (es dato personal y derecho a la propia imagen, LO 1/1982). Fotos de antes/después → consentimiento explícito; si son tratamientos con finalidad sanitaria, ver § 9.
- **[REC]** Integrar reseñas de Google mediante widget oficial (no copiar y editar); no seleccionar solo 5 estrellas sin decirlo.
- **[NUEVO] Alegaciones ecológicas** (Directiva 2024/825 "empoderamiento de consumidores"): transposición debida 27-03-2026, aplicación prevista 27-09-2026 *(fecha de aplicación por verificar en EUR-Lex)*; España con retraso (infracción 28-05-2026). Prohíbe alegaciones genéricas ("eco", "respetuoso con el medio ambiente", "natural" en sentido ambiental) sin excelencia acreditada, sellos propios no certificados y "neutro en carbono" por compensación. [REC] No usar claims verdes sin prueba.
- Influencers / colaboraciones: identificar la publicidad (#publi) — Ley 13/2022 General de Comunicación Audiovisual y RD 444/2024 de influencers *(alcance para pymes por verificar)*.

## 8. Imágenes, textos y derechos de autor (TRLPI, RDLeg 1/1996)

- **[OBL]** No usar imágenes de Google/Instagram/webs ajenas sin licencia. Toda foto tiene autor (derechos de explotación).
- Bancos gratuitos (Unsplash, Pexels): licencia permite uso comercial, pero **no** cubre marcas, obras de arte ni personas reconocibles en usos que sugieran respaldo; guardar captura de la licencia y fecha.
- Fotos propias del negocio con clientes o empleados → **consentimiento por escrito** (imagen = dato personal); para menores, de sus padres.
- Imágenes generadas con IA: revisar licencia de la herramienta; [REC] no presentarlas como fotos reales del local/resultados (sería engañoso); ver § 10 para deepfakes.
- Tipografías: comprobar licencia web (Google Fonts → OFL, autoalojar). Iconos: atribución si la licencia lo pide.
- Logotipos de marcas (p. ej. productos cosméticos que se usan): uso descriptivo admitido, no sugerir patrocinio.
- **[OBL]** Textos: no copiar descripciones de otros negocios (también penaliza SEO).

## 9. Publicidad de sectores regulados

- **Sanitario / estética:**
  - **RD 1907/1996** (publicidad con pretendida finalidad sanitaria): prohíbe prometer curación segura, testimonios de famosos o profesionales sanitarios, sugerir efectos adelgazantes o milagrosos sin prueba, "sin efectos secundarios", etc. Según doctrina, su art. 6 exige **autorización** para publicidad de centros de belleza, adelgazamiento o estética *(alcance real y competencia autonómica por verificar)*.
  - Medicina estética (botox, ácido hialurónico, láser médico) = **centro sanitario**: debe mostrar nº de registro sanitario autonómico; tratamientos realizados por médico; publicidad sujeta a normativa autonómica.
  - **Medicamentos de prescripción** (toxina botulínica): prohibida su publicidad al público (RDLeg 1/2015) → no nombrar "Botox" como reclamo comercial.
  - Cosméticos: claims según Reglamento (CE) 1223/2009 y Reglamento (UE) 655/2013 (veracidad, soporte probatorio, honestidad); no atribuir propiedades terapéuticas.
- **Alimentación:** declaraciones nutricionales y de propiedades saludables solo las autorizadas (Reg. CE 1924/2006); venta online de alimentos → información del Reg. UE 1169/2011 antes de comprar (alérgenos).
- **Alcohol:** Ley 34/1988 General de Publicidad (prohibida publicidad de bebidas >20º en ciertos medios) + normativa autonómica + Código de autorregulación (Autocontrol); [REC] verificación de edad +18 en tiendas.
- **Otros:** juego (RD 958/2020), servicios financieros, productos de tabaco/vapeo (prohibida la publicidad).
- **[REC]** Autocontrol ofrece *copy advice* previo para campañas sensibles.

## 10. AI Act (Reglamento UE 2024/1689) — chatbots y contenido IA

- Calendario: prohibiciones desde 02-02-2025; alfabetización en IA (art. 4) desde 02-02-2025; **transparencia art. 50 desde 02-08-2026**.
- **Ómnibus Digital de IA** (aprobado PE 16-06-2026, Consejo 29-06-2026): aplaza obligaciones de **alto riesgo** (Anexo III → 02-12-2027) pero **NO** el art. 50.1; solo da transitorio hasta 02-12-2026 al marcado técnico del art. 50.2 para sistemas generativos ya comercializados antes de 02-08-2026.
- **[OBL] Chatbot en la web (art. 50.1):** el usuario debe saber que interactúa con una IA, salvo que sea evidente → mensaje inicial tipo "Soy un asistente virtual con IA". (Formalmente la obligación recae en el proveedor del sistema; [REC] el negocio que lo despliega lo muestra siempre.)
- **[OBL] Deepfakes / imágenes o vídeos realistas generados con IA (art. 50.4, responsable del despliegue):** indicar que es contenido generado/manipulado artificialmente.
- **[OBL] RGPD también aplica al chatbot:** informar en la política de privacidad, no recoger datos de salud por el bot, contrato de encargado con el proveedor (OpenAI, Anthropic…), transferencias internacionales.
- **[REC]** Ofrecer siempre vía de contacto humano; no dejar que el bot prometa precios/condiciones vinculantes sin revisión; registrar conversaciones solo con plazo de conservación definido.
- Supervisión en España: **AESIA** (Agencia Española de Supervisión de la IA).

## 11. Sanciones típicas de la AEPD (orientativo)

- RGPD art. 83: hasta 20 M€ o 4 % de facturación global; LSSI (cookies/comerciales): hasta 150.000 € (graves) / 600.000 € (muy graves) *(cuantías por verificar)*.
- **Ejemplos citados por fuentes del sector** *(verificar en resoluciones de aepd.es)*:
  - Cookies de terceros instaladas antes del consentimiento → Openbank (2023) ~100.000 €.
  - Patrones oscuros en el banner → Glovo (2024) ~30.000 €.
  - Iberia: 30.000 € por cookies, confirmada por la Audiencia Nacional.
  - Rangos habituales en pymes: 5.000-30.000 € por banner sin rechazo equivalente; reducciones de hasta 40 % por pago voluntario y reconocimiento.
- AEPD 2025: ~33,9 M€ en sanciones totales (fuente secundaria). Causas frecuentes en webs: banner sin "Rechazar", cookies cargadas antes de consentir, política de privacidad incompleta o genérica, formularios sin información básica, envío de comerciales sin consentimiento, cámaras/fotos de clientes publicadas sin consentimiento.
- Los procedimientos suelen nacer de **una denuncia de un usuario**; la AEPD publica la resolución con el nombre de la empresa (daño reputacional).

## 12. Confianza (no legal, pero refuerza el cumplimiento)

- Datos reales visibles: razón social, dirección física con mapa, teléfono, horario, NIF en footer.
- Página "Sobre nosotros" con fotos reales del equipo y titulaciones (con consentimiento).
- Precios claros ("desde X € IVA incl."), política de cancelación de citas visible antes de reservar.
- Sellos solo si son reales (Confianza Online, certificaciones); no inventar premios.
- HTTPS, dominio propio, email con dominio propio, web rápida y accesible.
- Textos legales escritos para el negocio concreto, sin plantillas con "[NOMBRE EMPRESA]" ni referencias a leyes derogadas (LOPD 1999, Privacy Shield, plataforma ODR).

---

## Checklist legal final

**Todas las webs**
- [ ] Aviso legal con NIF, razón social, domicilio, email, registro mercantil/autorización/colegio si aplica.
- [ ] Política de privacidad RGPD completa (responsable, finalidades, bases, plazos, destinatarios, transferencias, derechos, AEPD).
- [ ] Política de cookies con tabla (nombre, proveedor, finalidad, duración).
- [ ] Banner: Aceptar/Rechazar/Configurar en 1.ª capa, mismo nivel; nada no técnico antes del consentimiento (comprobar en DevTools → Application/Network).
- [ ] Enlace permanente para cambiar preferencias de cookies.
- [ ] Consent Mode v2 en modo básico si hay etiquetas de Google; estado por defecto `denied`.
- [ ] Fuentes autoalojadas; YouTube/Maps con carga tras consentimiento.
- [ ] Formularios: 1.ª capa de privacidad, casillas no premarcadas, consentimientos separados, solo datos necesarios.
- [ ] HTTPS en todo el sitio.
- [ ] Imágenes con licencia o propias + consentimientos de personas que aparecen.
- [ ] Reseñas reales, con explicación de verificación; sin reseñas compradas.
- [ ] Sin claims sanitarios/milagro/ecológicos sin prueba; cumplir § 9 si sector regulado.
- [ ] Chatbot IA identificado como IA + cubierto en privacidad + vía humana.
- [ ] Contraste, teclado, alt, labels, `lang="es"` (WCAG 2.1 AA).
- [ ] Sin enlace a la plataforma ODR ni menciones a LOPD 1999 / Privacy Shield.

**Si vende o reserva con pago online**
- [ ] Condiciones generales de contratación aceptadas antes del pago.
- [ ] Precio final con IVA y gastos antes de pagar; rebajas con precio más bajo de 30 días.
- [ ] Botón "Comprar y pagar" / "Pedido con obligación de pago".
- [ ] Info de desistimiento 14 días + formulario modelo + excepciones aplicables.
- [ ] Función/botón de desistimiento online (Directiva 2023/2673) [REC fuerte].
- [ ] Email de confirmación en ≤24 h.
- [ ] Política de cancelación de citas/señales clara.
- [ ] Info sobre resolución alternativa de litigios y hojas de reclamaciones (según CCAA).
- [ ] Evaluar si es microempresa (exención Ley 11/2023); si no, declaración de accesibilidad.

---

## Fuentes (consultadas dic-2026)

- LSSI-CE, Ley 34/2002 — https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758 (consolidada)
- RGPD, Reglamento (UE) 2016/679 — https://eur-lex.europa.eu/eli/reg/2016/679/oj (2016)
- LOPDGDD, Ley Orgánica 3/2018 — https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673 (2018)
- AEPD, nota "actualiza guía de cookies para adaptarla a directrices CEPD" — https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-actualiza-guia-cookies-para-adaptarla-a-nuevas-directrices-cepd (2023)
- AEPD, Guía cookies analíticas externas — https://www.aepd.es/guias/guia-cookies-analiticas-externas.pdf
- AEPD, orientaciones analítica web — https://www.aepd.es/guias/orientaciones-analitica-web-aapp.pdf
- Cuatrecasas, "Entra en vigor el nuevo criterio de la AEPD sobre cookies" — https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/entra-vigor-nuevo-criterio-aepd-uso-de-cookies (2024)
- Reglamento (UE) 2024/3228 (fin plataforma ODR) — https://eur-lex.europa.eu/eli/reg/2024/3228 ; BOE/DOUE https://www.boe.es/doue/2024/3228/L00001-00003.pdf (2024)
- Portal del Consumidor, fin plataforma ODR — https://portal-cec.consumo.gob.es/es/comunicacion/noticias/2025/la-plataforma-europea-para-la-resolucion-de-litigios-en-linea-dejara-de (2025)
- TRLGDCU, RDLeg 1/2007 — https://www.boe.es/buscar/act.php?id=BOE-A-2007-20555 (consolidada)
- Directiva (UE) 2023/2673 (desistimiento online) — https://eur-lex.europa.eu/eli/dir/2023/2673/oj (2023); OCU https://www.ocu.org/consumo-familia/compras-online/noticias/boton-desistimiento-directiva (2026); ECIJA https://www.ecija.com/actualidad-insights/nuevas-reglas-de-la-ue-relativas-al-desistimiento-en-los-contratos-celebrados-a-traves-de-interfaces-en-linea/
- RDL 24/2021 (Ómnibus) — https://www.boe.es/buscar/act.php?id=BOE-A-2021-17910 (2021); Portal Consumidor reseñas falsas https://portal-cec.consumo.gob.es/es/comunicacion/noticias/2022/en-vigor-el-decreto-que-persigue-las-resenas-falsas-en-internet (2022); Cuatrecasas reseñas https://www.cuatrecasas.com/es/spain/propiedad-intelectual/art/resenas-falsas-online-regulacion-actual-vias-actuacion
- Ley 11/2023 de accesibilidad — https://www.boe.es/buscar/pdf/2023/BOE-A-2023-11022-consolidado.pdf (2023); Fieldfisher https://www.fieldfisher.com/es-es/locations/espana/actualidad/accesibilidad-obligatoria-claves-de-la-transposicion-accesibility-act
- Ley 10/2025 de atención a la clientela — https://www.boe.es/eli/es/l/2025/12/26/10/con (2025); KPMG https://assets.kpmg.com/content/dam/kpmgsites/es/pdf/2026/01/legal-alert-regulacion-servicios-atencion-clientela-ley-10-2025.pdf.coredownload.inline.pdf (2026); Clifford Chance https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/04/Ley-servicio-de-atencion-a-la-clientela.pdf (2026)
- Directiva (UE) 2024/825 (transición ecológica) — https://eur-lex.europa.eu/eli/dir/2024/825/oj (2024); Portal Consumidor https://portal-cec.consumo.gob.es/comunicacion/noticias/2024/la-nueva-directiva-para-empoderar-los-consumidores-para-la-transicion
- RD 1907/1996 publicidad sanitaria — https://www.boe.es/eli/es/rd/1996/08/02/1907/con
- AI Act, Reglamento (UE) 2024/1689 — https://eur-lex.europa.eu/eli/reg/2024/1689/oj (2024); Economist & Jurist sobre Ómnibus IA https://www.economistjurist.es/articulos-juridicos-destacados/europa-reescribe-el-ai-act-el-omnibus-de-ia-ya-es-ley-y-la-transparencia-no-espera/ (2026); Goodwin https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force (2026)
- Google Consent Mode v2 (resumen) — https://www.iubenda.com/en/help/27137/-google-consent-mode ; https://usercentrics.com/knowledge-hub/google-consent-mode/ (2024)
- Sanciones (fuentes secundarias) — https://www.legiscope.com/blog/aepd-sanciones-2025-tracker.html ; https://lawwwing.com/aepd-sanciones-2025/ ; Iberia/AN https://www.economistjurist.es/actualidad-juridica/jurisprudencia/iberia-pierde-en-los-tribunales-la-audiencia-nacional-ratifica-la-sancion-de-30-000-euros-a-la-aerolinea/ (2025-2026)
- Resoluciones oficiales AEPD — https://www.aepd.es/informes-y-resoluciones/resoluciones
