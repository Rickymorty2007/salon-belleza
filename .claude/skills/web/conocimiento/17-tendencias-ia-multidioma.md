# 17 · Tendencias de diseño, IA en la búsqueda y en la creación de webs, multidioma y lectura fácil (dic-2026)

> Complementa a **01** (principios visuales, lista base de "señales de IA") y a **03** (SEO, GEO/AEO, hreflang básico).
> Aquí: lo que **no** está allí o lo amplía: patrones de premiados y fatiga, control de crawlers de IA,
> llms.txt con datos, herramientas IA de creación, multidioma a fondo y lectura fácil.

## 10 reglas clave

1. Copia de los premiados la **disciplina** (tipografía, paleta corta, foto propia), no los efectos (WebGL, scroll secuestrado).
2. Si un patrón aparece en todas las galerías a la vez, ya es plantilla: úsalo solo si resuelve un problema del negocio.
3. En la búsqueda con IA se gana por **ser citable**: datos concretos, respuesta arriba, entidad clara y menciones de terceros.
4. En robots.txt separa **entrenamiento** (se puede bloquear) de **búsqueda/citas** (no bloquear si quieres salir en ChatGPT, Claude o Perplexity).
5. llms.txt: opcional y de impacto casi nulo en 2026; no lo vendas como palanca de visibilidad.
6. Las herramientas IA (v0, Lovable, Bolt, Framer AI, Wix AI) aceleran el borrador; el criterio de diseño y el contenido real los pone una persona.
7. Una web "parece IA" cuando nadie tomó decisiones: fija antes paleta, tipos, radio, imagen y voz, y dáselas a la herramienta como especificación.
8. Traduce solo a idiomas en los que **puedes atender** (reservar, responder un WhatsApp, cobrar). Mejor 2 idiomas bien hechos que 5 a medias.
9. Cada idioma con su URL, hreflang recíproco + `x-default`, selector visible con el nombre del idioma en su propio idioma, **sin** redirección automática forzada.
10. Lectura fácil y lenguaje claro benefician a todos (turistas, mayores, prisa en móvil): frases cortas, una idea por frase, pasos numerados.

---

## 1. Tendencias de diseño 2025-2026 según premios y galerías

### 1.1 Dónde mirar y qué premia cada una
| Fuente | Qué premia / muestra | Utilidad para un negocio local |
|---|---|---|
| Awwwards (SOTD, SOTM, SOTY) | Creatividad + ejecución técnica; jurado de diseñadores. SOTY 2025: Lando Norris, por OFF+BRAND (verificar) | Ideas de tipografía y movimiento; casi nunca de conversión |
| CSS Design Awards (CSSDA) | UI, UX e innovación, con puntuación separada | Detalles de interfaz y microinteracción |
| FWA | Experiencias interactivas y experimentales | Poco aplicable; inspiración de "momentos" |
| Webby Awards | Categorías por sector y función (Best Visual Design, Best UX, Best Home Page…). 2026: FOLLOW.ART en Visual Design–Function (verificar) | La más útil: hay categorías de webs que funcionan |
| Godly | Curaduría muy estética (estudios, SaaS, portfolios) | Tendencias visuales "de vanguardia" |
| Land-book, Siteinspire, Lapa | Galerías filtrables por tipo, estilo y sector | Buscar referentes **por sector** (restaurante, spa, hotel) |
| Readymag Websites of the Year | Divide "mejor web" en varios premios, uno de voto público | Webs editoriales y portfolios |

### 1.2 Patrones que se repiten en lo premiado (2025-2026)
- **Tipografía como imagen**: titulares gigantes, display con carácter (serif expresiva o grotesca estrecha), a veces en movimiento (texto que se recompone al hacer scroll).
- **Retícula editorial**: asimetría, numeración, pies de foto, mucho blanco. Parece revista, no plantilla.
- **Movimiento con propósito**: transiciones de página suaves (View Transitions), cursor personalizado, revelados por máscara. Menos parallax gratuito.
- **3D/WebGL** sigue en webs de marca y agencias (Awwwards), pero el jurado premia cada vez más el rendimiento y la versión móvil.
- **Lo hecho a mano** como reacción a la IA: grano, collage, ilustración propia, foto con imperfección, tipografía "con defecto".
- **Color saturado o inesperado** frente al gris SaaS; paletas de 2-3 colores aplicadas con rigor.
- **Interactividad lúdica**: pequeños juegos, objetos que se arrastran, sonido opcional. Más memorable que útil.
- **Webs más cortas**: pocas secciones, muy editadas.

### 1.3 Lo que ya cansa (fatiga visible en galerías)
- **Bento grid** en todas partes: ya es la "fila de 3 tarjetas" de 2026.
- **Glassmorphism** + tarjetas con sombra dura neobrutalista en la misma página: mezcla de moda sin idea.
- **Fondos y vídeos hero generados con IA** bonitos pero sin relación con el negocio.
- **Scrolljacking** y animaciones largas de carga (preloaders de 3-5 s).
- **Cursor que sigue con un círculo** y texto con efecto "marquee" infinito como relleno.
- **El nuevo tópico "anti-IA"**: crema + serif + terracota/verde oliva. Se ha vuelto la respuesta por defecto cuando se pide "que no parezca IA" (verificar: fuente única de blog, pero se observa en galerías).
- Dark mode con neón y degradado de malla morado-azul (ver 01).

### 1.4 Cómo trasladarlo a una pyme (regla práctica)
- Toma **un** gesto firma (un titular enorme, una retícula editorial, una transición de página) y el resto sobrio.
- Todo efecto debe: funcionar en móvil, respetar `prefers-reduced-motion` y no empeorar el LCP/INP (ver 04).
- Comprueba el patrón en 3 galerías: si sale en las 3 este mes, ya no diferencia.

```css
/* Transición entre páginas (MPA) sin JS, con respeto al movimiento reducido */
@view-transition { navigation: auto; }
@media (prefers-reduced-motion: reduce) {
  @view-transition { navigation: none; }
}
```

---

## 2. Cómo la IA cambia la búsqueda y qué hacer en la web

> Fundamentos GEO/AEO, datos de CTR de Ahrefs/Seer y qué dice Google: ver **03 §7**. Aquí solo lo nuevo.

### 2.1 Datos de impacto
- **Pew Research (jul-2025, EE. UU., 900 adultos)**: con resumen de IA, los usuarios hacen clic en un resultado en el **8 %** de las visitas frente al **15 %** sin resumen; solo el **1 %** pincha un enlace dentro del resumen. El 18 % de las búsquedas mostraba resumen; el **53 %** si la consulta tenía 10 palabras o más.
- **Modo IA de Google**: en español en todo el mundo desde 23-09-2025; en España desde 08-10-2025.
- Consecuencia: el tráfico informacional cae; las consultas **transaccionales y locales** ("reservar", "precio", "cerca") siguen llevando clics. La web debe convertir al que llega, y ser la fuente que la IA cita.

### 2.2 Contenido citable: plantilla de bloque
Cada página de servicio debe tener un bloque que una IA pueda copiar tal cual:

```html
<section id="precio-mechas">
  <h2>¿Cuánto cuestan las mechas balayage en [Barrio]?</h2>
  <p><strong>Desde 85 € (pelo corto) hasta 140 € (pelo largo), unas 2,5 h.</strong>
     Incluye diagnóstico, matiz y peinado. Precios actualizados en diciembre de 2026.</p>
  <table>…tabla de precios por largo…</table>
</section>
```
- Pregunta en el H2 tal como la escribe el cliente → respuesta en la 1.ª frase → detalle.
- Cifras, fechas de actualización, nombre de profesionales, barrio. Nada de "precios competitivos".
- Una URL por tema (no todo en la home): la IA cita páginas concretas.
- Datos estructurados (LocalBusiness, Service, Offer, Person) coherentes con el texto visible: ayudan a entender la entidad, no garantizan citas.

### 2.3 Crawlers de IA y robots.txt (estado dic-2026)
| Empresa | Entrenamiento | Búsqueda / citas | Acción del usuario |
|---|---|---|---|
| OpenAI | `GPTBot` | `OAI-SearchBot` (ChatGPT search) | `ChatGPT-User` (puede no respetar robots.txt) |
| Anthropic | `ClaudeBot` | `Claude-SearchBot` | `Claude-User` |
| Perplexity | — | `PerplexityBot` | `Perplexity-User` (suele ignorar robots.txt) (verificar) |
| Google | `Google-Extended` (token, no bot: Gemini/entrenamiento) | `Googlebot` (también AI Overviews y Modo IA) | — |
| Common Crawl | `CCBot` (lo usan muchos modelos) | — | — |
| Apple | `Applebot-Extended` (token) | `Applebot` | — |

- **Bloquear `Google-Extended` no te saca de AI Overviews**: estos usan Googlebot. Para limitarlos solo existen `nosnippet`/`max-snippet` (ver 03), que también recortan tu snippet normal.
- `anthropic-ai` y `Claude-Web` están obsoletos.
- robots.txt es una petición, no un candado: para bloquear de verdad, WAF/Cloudflare (que además ofrece bloqueo de bots de IA con un clic: revisa que no bloquee los de búsqueda).

Plantilla recomendada para un negocio local (quiere salir en IAs, no le importa o no quiere entrenamiento):
```txt
# Búsqueda e IA conversacional: permitido (aparecer y ser citado)
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
Allow: /

# Entrenamiento: decisión del cliente (por defecto, permitir en una pyme;
# bloquear solo si tiene contenido propio valioso: recetas, guías, fotos)
# User-agent: GPTBot
# User-agent: ClaudeBot
# User-agent: Google-Extended
# User-agent: CCBot
# Disallow: /

User-agent: *
Disallow: /admin/
Sitemap: https://www.ejemplo.es/sitemap.xml
```
- Para una pyme, **permitir el entrenamiento** suele favorecer que el modelo "conozca" la marca; el coste es bajo. Para medios, fotógrafos o creadores de contenido, bloquear entrenamiento tiene más sentido.

### 2.4 llms.txt: ¿sirve?
- Propuesta (2024) de un Markdown en `/llms.txt` con resumen y enlaces clave para LLMs.
- **Ahrefs (may-2026, 137.000 dominios)**: ~28 % de sus sitios lo tenían, pero el **97 % no recibió ninguna petición** en un mes; el 77 % de quien lo pide no son IAs; los que más lo leen son agentes de código (Claude Code) y GPTBot; los bots de búsqueda/recuperación, ~1 %.
- Otros estudios recopilados por Optimizely: 408 peticiones en >500 M visitas de bots de IA (Limy); SE Ranking (~300.000 dominios) no ve efecto claro en citas.
- Google (Mueller) ha dicho que ningún sistema de IA lo usa para elegir fuentes.
- **Regla**: no es prioritario. Útil solo para documentación técnica/APIs (agentes de código). Si se pone, 10 minutos y que no contradiga la web. Nunca venderlo al cliente como SEO para IA.

### 2.5 Medir
- GA4: segmento de referencias de `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com`, `claude.ai`.
- Logs/servidor: visitas de `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot` (si no entran, revisar robots/WAF).
- Prueba manual mensual con 5 consultas clave (ver 03 §7).

---

## 3. Herramientas de IA para crear webs y cómo evitar el "aspecto IA"

### 3.1 Panorama (dic-2026; precios orientativos, verificar)
| Herramienta | Qué genera | Fuerte en | Ojo con |
|---|---|---|---|
| **v0** (Vercel) | Componentes/apps React-Next.js + Tailwind + shadcn/ui | Código limpio exportable, prototipos de UI | Tú despliegas; estética shadcn por defecto muy reconocible |
| **Lovable** | Apps React (Vite) con Supabase, despliegue incluido | De idea a app funcional rápido, sincroniza con GitHub | Suele salir **SPA**: contenido renderizado en cliente → riesgo SEO; añadir prerender/SSR |
| **Bolt.new** (StackBlitz) | Apps full-stack en el navegador | Iterar rápido, varios frameworks | Mismo riesgo SPA; consumo de tokens alto en proyectos grandes |
| **Framer AI** | Web visual en Framer (sin código) | Webs de marketing bonitas, CMS, animación, SEO correcto | Sin exportar código (bloqueo de plataforma); coste por sitio |
| **Wix AI / Wix Harmony** (verificar nombre) | Web Wix completa desde un chat | Negocio que se lo gestiona solo, reservas integradas | Control técnico limitado, plantillas reconocibles, rendimiento medio |
| Otros: Webflow AI, Durable, Hostinger AI, 10Web | Webs de plantilla generadas | Rapidez y precio | Resultado genérico; textos de relleno |

Reglas:
- **Web de negocio local con SEO** → HTML estático/SSR (Astro, Next con SSG, Framer, Webflow). Si se usa Lovable/Bolt, comprobar con "ver código fuente" que el texto está en el HTML inicial.
- La herramienta de IA es buena para **explorar 3-4 direcciones** en una hora; luego se elige una y se diseña con criterio.
- Revisar siempre: textos inventados (reseñas, cifras, premios), `alt` vacíos, contraste, `lang`, enlaces rotos, formularios que no envían a ningún sitio.

### 3.2 Por qué todo "parece IA"
- El modelo produce la **media** de lo que ha visto cuando nadie decide nada: Tailwind `indigo-500`/`violet`, Inter, shadcn, hero centrado con pastilla, 3 tarjetas con icono (lista completa en **01 §9**).
- Pedir "que no parezca IA" sin más lleva al **siguiente tópico** (crema + serif + terracota, grano, bento).
- Señales adicionales a las de 01, frecuentes en 2026:
  - Iconos Lucide en todo, misma línea y tamaño.
  - Secciones "Cómo funciona: 1-2-3" y "FAQ" en acordeón en webs que no las necesitan.
  - Emojis en titulares o viñetas; guiones largos (—) y tripletes retóricos en cada párrafo del copy.
  - Fotos IA: piel plastificada, manos raras, luz de estudio perfecta, interiores que no existen. En belleza/hostelería **destruye la confianza** (y el AI Act exige marcar ciertos contenidos sintéticos, ver 08).
  - Mismo espaciado vertical en todas las secciones (ritmo plano), todo centrado.
  - Textos sin nombres propios: ni barrio, ni personas, ni marcas, ni precios.

### 3.3 Cómo evitarlo (proceso)
1. **Brief de diseño escrito antes de generar** (`design.md`): 2 fuentes con nombre, paleta en hex derivada de fotos reales del negocio, radio de esquina, escala de espaciado, 1 gesto firma, 3 referentes del sector y 3 cosas prohibidas.
2. Pasar ese fichero a la herramienta en cada iteración ("sigue design.md, no uses colores ni fuentes fuera de él").
3. **Contenido real primero**: fotos propias, precios, nombres, reseñas reales. Sin contenido real, cualquier diseño parece plantilla.
4. Romper la simetría a propósito: una sección a sangre, otra con texto alineado a la izquierda y columna estrecha, ritmo de espaciado variable.
5. Revisión final con la lista de 01 §9 + 3.2 de este fichero; cambiar al menos tipografía, color, radio e iconos por defecto.

---

## 4. Webs multidioma

### 4.1 ¿Cuándo traducir? (España)
- Datos INE/Frontur 2025: **96,8 M** de turistas internacionales (récord, +3,2 %); gasto 134.700 M €. Principales: **Reino Unido 19,1 M**, **Francia 12,8 M**, **Alemania 12,0 M**; les siguen (orden aproximado, verificar) Italia, Países Bajos, EE. UU., países nórdicos, Bélgica, Irlanda, Portugal.
- Decisión por negocio:
  - **Inglés**: casi siempre en hostelería, alojamiento, experiencias, belleza en zonas turísticas o con residentes extranjeros. Es el idioma puente de nórdicos y neerlandeses.
  - **Francés / alemán**: costa mediterránea, Baleares, Canarias, Pirineo (francés), Costa del Sol y Canarias (alemán y nórdicos). Mira de dónde vienen tus reservas/reseñas.
  - **Lenguas cooficiales** (ca, eu, gl, va): en Cataluña, C. Valenciana, Baleares, País Vasco, Galicia; mejoran cercanía y, en algunos casos, son obligatorias para el sector público o ciertas comunicaciones (verificar normativa autonómica).
  - **Datos que mandan**: GA4 → idioma del navegador y país; idioma de las reseñas de Google; preguntas que llegan por WhatsApp.
- No traduzcas si no puedes **atender** en ese idioma: al menos reservas, confirmaciones y respuestas básicas.
- Mínimo viable: traducir home, servicios/carta con precios, reservar/contacto, cómo llegar, políticas (cancelación, privacidad). El blog puede quedarse en español.

### 4.2 Estructura de URLs
| Opción | Ejemplo | Pros | Contras |
|---|---|---|---|
| **Subcarpeta** (recomendada) | `ejemplo.es/en/` | Un dominio, autoridad compartida, barato | Ninguno relevante para pyme |
| Subdominio | `en.ejemplo.es` | Separar infraestructura | Más mantenimiento |
| ccTLD | `ejemplo.fr` | Señal fuerte de país | Caro, autoridad dividida; solo si hay negocio real en ese país |
| Parámetro / cookie | `?lang=en` | — | **Evitar** |

- Slugs traducidos (`/en/services/balayage/`, `/fr/prestations/balayage/`): más claros para usuario y búsqueda.
- `lang` en `<html>` por versión (`es`, `en`, `fr`, `de`); `lang` en fragmentos de otro idioma (ver 04).
- Google detecta el idioma por el **texto visible**, no por `lang` ni hreflang: no mezclar idiomas en la misma página (menús en español con contenido en inglés).

### 4.3 hreflang (ampliación de 03)
```html
<!-- En TODAS las versiones, el mismo bloque completo -->
<link rel="alternate" hreflang="es" href="https://ejemplo.es/servicios/balayage/">
<link rel="alternate" hreflang="en" href="https://ejemplo.es/en/services/balayage/">
<link rel="alternate" hreflang="fr" href="https://ejemplo.es/fr/prestations/balayage/">
<link rel="alternate" hreflang="de" href="https://ejemplo.es/de/leistungen/balayage/">
<link rel="alternate" hreflang="x-default" href="https://ejemplo.es/en/services/balayage/">
```
- Usa solo **idioma** (`en`) salvo que tengas versiones distintas por país (`en-GB` con £). `en-UK` es un código erróneo (es `en-GB`).
- `x-default`: la versión para quien no encaja (normalmente inglés en turismo, o un selector).
- Recíproco, URL absolutas, canónica autorreferente, todas indexables (200). Alternativa: hreflang en el sitemap XML si hay muchas páginas.
- Si una página no existe en un idioma, no la anuncies en hreflang (no enlaces a la home del idioma).

### 4.4 Redirecciones y detección
- **No redirigir automáticamente** por IP o `Accept-Language`: Googlebot rastrea sobre todo desde EE. UU. y sin `Accept-Language`, y puede no ver las demás versiones. Además molesta a viajeros, expats y VPN.
- Sí: **sugerir** con un aviso descartable ("This page is available in English → Switch"), recordar la elección (cookie/localStorage) solo para la sugerencia, nunca para sobrescribir una URL explícita `/de/`.

### 4.5 Selector de idioma accesible
- Visible en cabecera (y repetido en el pie), sin depender de hover ni de JS para existir.
- Nombre de cada idioma **en su propio idioma** (English, Français, Deutsch, Català), no "Inglés". Banderas no: una bandera es un país, no un idioma (el español no es solo España; el inglés no es solo UK). Como mucho, bandera + texto.
- Cambiar de idioma lleva a la **misma página** traducida, no a la home.
- Enlaces reales `<a href>` (rastreables), con `lang` y `hreflang` en cada opción; marcar el actual con `aria-current`.

```html
<nav aria-label="Idioma / Language">
  <button aria-expanded="false" aria-controls="idiomas">
    <svg aria-hidden="true">…globo…</svg> ES <span class="sr-only">– cambiar idioma</span>
  </button>
  <ul id="idiomas" hidden>
    <li><a href="/servicios/balayage/" lang="es" hreflang="es" aria-current="true">Español</a></li>
    <li><a href="/en/services/balayage/" lang="en" hreflang="en">English</a></li>
    <li><a href="/fr/prestations/balayage/" lang="fr" hreflang="fr">Français</a></li>
    <li><a href="/de/leistungen/balayage/" lang="de" hreflang="de">Deutsch</a></li>
  </ul>
</nav>
```
- Con 2-3 idiomas, mejor enlaces directos visibles ("ES · EN · FR") que un desplegable. Teclado: Tab abre/cierra, Esc cierra y devuelve el foco al botón.

### 4.6 Traducción automática vs. humana
- Google **ya no pide bloquear** las páginas traducidas automáticamente (retiró esa guía en 2025); lo que penaliza es el contenido escalado **sin valor** (política de *scaled content abuse*, que menciona las traducciones automáticas). La calidad manda, no el método.
- Flujo recomendado para pyme: **DeepL/LLM + revisión humana nativa** de las páginas que venden (home, servicios, precios, reservar, políticas). Glosario fijo (nombres de servicios, tratamientos, platos) y tono definido por idioma.
- Localizar, no solo traducir: formato de fecha y hora (24 h vs. AM/PM para EE. UU.), moneda y si incluye IVA, teléfono con `+34`, cómo llegar desde aeropuerto/hotel, métodos de pago habituales, horarios de comidas (el turista cena antes).
- Nunca traducir con widget de JavaScript (tipo Google Translate en cliente) como única versión: no se indexa, rompe el diseño y no hay URLs por idioma. Sí puede ser un extra para idiomas no cubiertos.
- Revisar en cada idioma: longitud de textos (el alemán ocupa ~30 % más: botones y menús), guiones/`hyphens: auto` con `lang` correcto, formularios y emails de confirmación traducidos, `title` y meta description traducidos, `alt` traducidos.
- Ficha de Google Business Profile: la descripción es una; las reseñas en otros idiomas se traducen solas. Responder reseñas en el idioma del cliente.

---

## 5. Accesibilidad cognitiva y lectura fácil

### 5.1 Marco
- **Lenguaje claro** (para todos) ≠ **lectura fácil** (formato específico para personas con dificultades de comprensión, validado por usuarios).
- España: Ley 6/2022 incorpora la **accesibilidad cognitiva** a la Ley General de Discapacidad; la lectura fácil es uno de sus instrumentos. Norma **UNE 153101 EX** (lectura fácil) y **ISO 24495-1:2023** (lenguaje claro). WCAG 2.2 cubre parte (3.1 Legible, 3.3 Ayuda en la entrada, 2.2 Tiempo suficiente); el grupo **COGA** del W3C publica "Making Content Usable for People with Cognitive and Learning Disabilities" con patrones más allá de WCAG.
- Obligatoriedad para sector privado: indirecta vía EAA/Ley 11/2023 en servicios cubiertos (ver 08); el carácter obligatorio de la UNE en desarrollos reglamentarios está en revisión (verificar).

### 5.2 Reglas de lenguaje claro (aplicar a toda web)
- Frases de **15-20 palabras** de media; una idea por frase; voz activa; "usted/tú" constante.
- Palabras comunes ("pedir cita", no "solicitar servicio"); explica tecnicismos la primera vez (balayage: "mechas pintadas a mano").
- Lo importante primero (pirámide invertida); títulos que dicen lo que hay debajo.
- Números en cifra ("3 días", no "tres días"); fechas completas ("martes 3 de marzo"); evitar porcentajes y números romanos si no hacen falta.
- Listas y pasos numerados para procesos (reservar, llegar, cancelar).
- Evitar: abreviaturas sin explicar, dobles negaciones, metáforas, ironía, textos en mayúsculas, cursivas largas, justificado.

### 5.3 Diseño para la cognición
- Navegación **igual en todas las páginas**, pocas opciones (5-7), página actual marcada.
- Un objetivo por pantalla; botón principal claro, con verbo ("Reservar cita").
- Formularios: pocos campos, etiquetas visibles fuera del campo, ejemplos de formato, errores que dicen cómo arreglarlo, sin límites de tiempo, sin CAPTCHA cognitivo (WCAG 2.2: 3.3.8 Autenticación accesible; 3.3.7 Entrada redundante).
- Nada se mueve solo más de 5 s sin control de pausa (2.2.2); nada de carruseles automáticos para información clave.
- Iconos siempre con texto; imágenes que apoyan el texto (pictogramas ARASAAC para lectura fácil).
- Interlineado ≥ 1,5, líneas de 50-75 caracteres, alineado a la izquierda, buen contraste (ver 04).
- Ayuda visible: teléfono/WhatsApp en cada paso del proceso de reserva.

### 5.4 Página en lectura fácil (cuándo y cómo)
- Recomendable en: salud, servicios públicos, educación, asociaciones, y como extra de valor en cualquier negocio (información de cita y llegada).
- Formato UNE 153101 EX (resumen): frases cortas en líneas separadas, una idea por línea, letra grande sin serifa, imágenes junto al texto, sin divisiones de palabra, glosario al margen.
- **Validación con personas con discapacidad intelectual** (entidades como Plena Inclusión): sin validación no debe llevar el logo europeo de lectura fácil.
- Enlace visible "Lectura fácil" en la cabecera o pie; URL propia (`/lectura-facil/`).
- La IA puede hacer un primer borrador (existen pilotos como ATECA, que contrasta con la UNE), pero no sustituye la validación.

```html
<a href="/lectura-facil/" class="lf">
  <img src="/img/logo-lectura-facil.svg" alt="" width="24" height="24">
  Lectura fácil
</a>
```

---

## Checklist final

**Diseño**
- [ ] Referentes buscados por sector en 2-3 galerías; tomado 1 gesto firma, no 5 efectos.
- [ ] Sin bento/glass/marquee/cursor-círculo "porque se lleva"; movimiento respeta `prefers-reduced-motion`.
- [ ] Revisión anti-IA (01 §9 + §3.2): fuentes, color, radio, iconos y copy no son los por defecto; fotos reales.

**IA y búsqueda**
- [ ] robots.txt permite `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, Googlebot y Bingbot; decisión explícita sobre bots de entrenamiento.
- [ ] El WAF/CDN no bloquea bots de búsqueda de IA.
- [ ] Cada servicio con bloque citable (pregunta → respuesta con cifra → detalle) y fecha de actualización.
- [ ] llms.txt: no prioritario; si existe, coherente con la web.
- [ ] Si la web se hizo con Lovable/Bolt/v0: el texto aparece en el HTML inicial (ver código fuente).

**Multidioma**
- [ ] Idiomas elegidos con datos (GA4, reseñas, origen de clientes) y con capacidad de atender.
- [ ] Subcarpetas `/en/`, `/fr/`…, slugs traducidos, `lang` correcto por versión.
- [ ] hreflang recíproco + `x-default`, códigos válidos (`en-GB`, no `en-UK`).
- [ ] Sin redirección automática por IP/idioma; como mucho, aviso descartable.
- [ ] Selector visible, nombres nativos, sin banderas solas, lleva a la misma página, accesible por teclado.
- [ ] Páginas que venden revisadas por nativo; emails, formularios, `title`, meta y `alt` traducidos; localizados moneda, horas y teléfono.

**Accesibilidad cognitiva**
- [ ] Frases cortas, palabras comunes, pasos numerados, lo importante primero.
- [ ] Navegación consistente, formularios simples sin límite de tiempo ni CAPTCHA cognitivo.
- [ ] Valorar página de lectura fácil (validada) en sectores de salud, educación o público mayor.

---

## Fuentes
- Awwwards (galería y premios): https://www.awwwards.com/websites/
- Webby Awards 2026, Best Visual Design – Function: https://winners.webbyawards.com/winners/websites-and-mobile-sites/features-design/best-visual-design-function
- Codrops, "Why design awards matter and how Readymag rethinks them" (2025): https://tympanus.net/codrops/2025/11/25/why-design-awards-matter-and-how-readymag-rethinks-them/
- Readymag, Websites of the Year 2025: https://blog.readymag.com/websites-of-the-year-2025/
- DesignRush, Web Design Trends 2026: https://www.designrush.com/trends/web-design-trends
- Webflow, 8 web design trends 2026 (no accesible desde este entorno; verificar): https://webflow.com/blog/web-design-trends-2026
- Pew Research, AI summaries y clics (22-07-2025): https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/
- Google, Modo IA llega a España (08-10-2025): https://blog.google/intl/es-es/productos/la-busqueda-de-google-el-modo-ia-llega-a-espana/
- Guía de crawlers de IA y robots.txt 2026: https://searchlab.nl/en/guides/ai-crawlers-robots-txt
- Ahrefs, estudio llms.txt (137K sitios, 2026): https://ahrefs.com/blog/llmstxt-study/
- Optimizely, "Does llms.txt work?": https://www.optimizely.com/field-notes/articles/does-llms-txt-work/
- Till Freitag, comparativa SEO de constructores IA: https://till-freitag.com/en/blog/ai-website-builder-comparison
- Framer vs v0 (página del fabricante): https://www.framer.com/compare/framer-vs-v0
- DEV, por qué las webs IA se parecen (indigo-500 de Tailwind): https://dev.to/alanwest/why-every-ai-built-website-looks-the-same-blame-tailwinds-indigo-500-3h2p
- Google Search Central, sitios multirregionales y multilingües: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites?hl=es
- Google Search Central, versiones localizadas (hreflang): https://developers.google.com/search/docs/specialty/international/localized-versions
- SEJ, Google retira la guía de bloquear páginas autotraducidas: https://www.searchenginejournal.com/google-removes-robots-txt-guidance-for-blocking-auto-translated-pages/548870/
- GSQI, auto-traducción y scaled content abuse: https://www.gsqi.com/marketing-blog/auto-translating-content-google-scaled-content-abuse/
- INE, Frontur diciembre 2025: https://www.ine.es/dyngs/Prensa/FRONTUR1225.htm
- La Moncloa, gasto turistas 2025: https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/industria-turismo/paginas/2026/030226-gasto-turistas-internacionales.aspx
- U.S. Web Design System, patrón "Select a language": https://designsystem.digital.gov/patterns/select-a-language/three-or-more-languages/
- W3C COGA, Making Content Usable: https://www.w3.org/TR/coga-usable/
- MDN, accesibilidad cognitiva: https://developer.mozilla.org/es/docs/Web/Accessibility/Guides/Cognitive_accessibility
- Fundación Pilares, ficha lectura fácil (2023): https://fundacionpilares.org/wp-content/uploads/2023/04/2023_acc_cog_03_lectura_facil.pdf
- Plena Inclusión, lectura fácil: https://www.plenainclusion.org/lectura-facil/ (verificar URL)
