#!/usr/bin/env python3
"""Genera la versión multipágina de Higueral a partir de index.html (una sola página).

Uso (desde higueral-v4/):  python3 multipagina.py
Salida: ../higueral-v4-paginas/  (una página HTML por sección + recursos copiados)
La web de una página no se modifica: si cambias index.html, vuelve a ejecutar este script.
"""
import re, shutil, pathlib

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / 'higueral-v4-paginas'
DOM = 'https://www.higueralrestaurante.es/'
html = (SRC / 'index.html').read_text(encoding='utf-8')

# ---------- páginas: id de sección -> fichero, título, descripción ----------
PAGINAS = [
    ('cocina',    'cocina.html',     'Nuestra cocina',        'Cocina española tradicional con mirada actual en Las Rozas de Madrid, de la mano del chef Jesús Padilla.'),
    ('carta',     'carta.html',      'La carta',              'Platos para compartir y especialidades de Higueral, restaurante en Las Rozas de Madrid. Opciones veganas e información de alérgenos.'),
    ('cocteles',  'cocteleria.html', 'Coctelería',            'Cócteles de autor para alargar la sobremesa en Higueral, Las Rozas de Madrid.'),
    ('lugar',     'el-lugar.html',   'El lugar',              'Fachada azul, comedor de manteles blancos y lámparas de latón: así es Higueral, en la Calle Chiapas 4 de Las Rozas.'),
    ('reservas',  'reservas.html',   'Reservas',              'Reserva mesa en Higueral, Las Rozas de Madrid: llama al 917 19 47 21 o prepara tu reserva en un minuto.'),
    ('donde',     'donde.html',      'Dónde estamos y horario', 'Higueral está en la Calle Chiapas, 4, Local 1, 28231 Las Rozas de Madrid. Horario, cómo llegar y aparcamiento.'),
    ('preguntas', 'preguntas.html',  'Preguntas frecuentes',  'Respuestas sobre Higueral: tipo de cocina, reservas, alérgenos, horarios y ubicación en Las Rozas de Madrid.'),
]
ARCHIVO = {sid: f for sid, f, *_ in PAGINAS}
ARCHIVO['inicio'] = 'index.html'
ARCHIVO['navidad'] = 'index.html#navidad'

def corta(patron):
    m = re.search(patron, html, re.S)
    assert m, patron
    return m

# ---------- piezas de la página original ----------
cabeza   = corta(r'^(.*?)<body class="cargando">').group(1)
intro    = corta(r'(<div class="intro" id="intro".*?</div>\n</div>\n)').group(1)
cabecera = corta(r'(<header class="top".*?</header>\n\n<div class="menu" id="menu" hidden>.*?\n</div>\n)').group(1)
hero     = corta(r'(<section class="hero".*?</section>\n\n<div class="toldo".*?</div></div>\n\n<div class="cinta".*?</div></div>\n)').group(1)
raices   = corta(r'(<svg class="raices" id="raices" aria-hidden="true"></svg>)').group(1)
pie      = corta(r'(<footer>.*?</footer>\n\n<nav class="barra".*?</nav>\n)').group(1)
guion    = corta(r'(<script src="consent.js"></script>\n<script>.*?</script>.*?)\n</body>').group(1)
secciones = {m.group(2): m.group(1) for m in re.finditer(r'(  <!-- [^\n]*-->\n  <section class="[^"]*" id="([a-z]+)".*?</section>)', html, re.S)}
for sid in [p[0] for p in PAGINAS] + ['navidad']:
    assert sid in secciones, sid

# ---------- enlaces internos #seccion -> página ----------
def enlaza(t):
    return re.sub(r'href="#(inicio|cocina|carta|cocteles|lugar|navidad|reservas|donde|preguntas)"',
                  lambda m: f'href="{ARCHIVO[m.group(1)]}"', t)

def marca_activa(t, fichero):
    # enlace de la página actual: aria-current + clase activo (cabecera, menú y pie)
    return t.replace(f'href="{fichero}"', f'href="{fichero}" aria-current="page" class="activo"') if fichero != 'index.html' else t

# ---------- JS: tolerar elementos que no están en todas las páginas ----------
CAMBIOS_JS = [
    ("if (reduce || vista) { intro.remove();", "if (!intro || reduce || vista) { intro && intro.remove();"),
    ("const lema = $('#lema');\nlema.innerHTML", "const lema = $('#lema');\nif (lema) lema.innerHTML"),
    ("if (!reduce){ const d = $('#destellos');", "if (!reduce && $('#destellos')){ const d = $('#destellos');"),
    ("const cinta = $('#cinta');\ncinta.innerHTML", "const cinta = $('#cinta');\nif (cinta) cinta.innerHTML"),
    ("if (!reduce) animaCinta();", "if (!reduce && cinta) animaCinta();"),
    ("top_.classList.toggle('solida', y > 60);", "top_.classList.toggle('solida', SUB || y > 60);"),
    ("barra.classList.toggle('ve', y > innerHeight*.6 && $('#reservas').getBoundingClientRect().top > innerHeight*.4);",
     "const res = $('#reservas'); barra.classList.toggle('ve', (SUB || y > innerHeight*.6) && (!res || res.getBoundingClientRect().top > innerHeight*.4));"),
    ("if (y < innerHeight*1.2){", "if (estrias && fotoHero && y < innerHeight*1.2){"),
    # en multipágina el enlace activo se marca en el HTML, no por scroll
    ("$$('main > section[id]').forEach(s=>ioN.observe(s));", "/* multipágina: enlace activo marcado en el HTML */"),
    ("$('#interruptor').addEventListener(", "$('#interruptor') && $('#interruptor').addEventListener("),
    ("if (fino && !reduce){\n  coc.addEventListener", "if (coc && fino && !reduce){\n  coc.addEventListener"),
    ("$('#horario').innerHTML =", "if ($('#horario')) $('#horario').innerHTML ="),
    ("if (s <= 0){ $('#cuenta').style.display='none'; return; }", "if (!$('#cuenta')) return; if (s <= 0){ $('#cuenta').style.display='none'; return; }"),
    ("const fDias = $('#dias'), fHoras = $('#horas'), fPax = $('#pax');", "const fDias = $('#dias'), fHoras = $('#horas'), fPax = $('#pax');\nif (fDias) {"),
]
for a, b in CAMBIOS_JS:
    assert guion.count(a) == 1, a
    guion = guion.replace(a, b)
guion = guion.replace("const $ = (s,c=document)", "const SUB = document.body.classList.contains('sub');\nconst $ = (s,c=document)", 1)
# cerrar el bloque "if (fDias) {" justo antes del cierre final del script
cab_g, resto = guion.split('<script>', 1)
partes = resto.split('</script>', 1)
guion = cab_g + '<script>' + partes[0].rstrip() + '\n}\n</script>' + partes[1]
assert guion.count('if (fDias) {') == 1

# ---------- CSS extra: subpáginas y transiciones entre páginas ----------
CSS_EXTRA = """<style>
/* ===== multipágina ===== */
@view-transition{navigation:auto}
::view-transition-old(root){animation:vt-fuera .35s cubic-bezier(.4,0,1,1) both}
::view-transition-new(root){animation:vt-dentro .55s cubic-bezier(.19,1,.22,1) both}
@keyframes vt-fuera{to{opacity:0;transform:translateY(-12px)}}
@keyframes vt-dentro{from{opacity:0;transform:translateY(18px)}}
@media (prefers-reduced-motion:reduce){::view-transition-old(root),::view-transition-new(root){animation:none}}
.top{view-transition-name:cabecera}
body.sub main{position:relative}
body.sub main>section{padding-top:calc(4.6rem + clamp(4rem,7vw,6rem))}
.top nav a[aria-current="page"],.menu a[aria-current="page"],.pie-nav a[aria-current="page"]{color:var(--laton)}
.menu a[aria-current="page"]{font-style:italic}
.solo-lector{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.migas{position:absolute;z-index:3;top:5.8rem;left:0;padding:0 var(--pad);font-size:.82rem;letter-spacing:.08em;text-transform:uppercase}
@media (min-width:761px){.solo-lector{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.migas{padding-left:calc(var(--pad) + 2.6rem)}}
.migas a{color:inherit}
.migas span[aria-current]{color:var(--laton-tx)}
.migas.oscura{color:var(--crema)}.migas.oscura span[aria-current]{color:var(--laton)}
.siguiente{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;padding:clamp(3rem,6vw,5rem) var(--pad);border-top:1px solid rgba(201,169,106,.35)}
@media (min-width:761px){.siguiente{padding-left:calc(var(--pad) + 2.6rem)}}
.siguiente a{display:flex;flex-direction:column;gap:.3rem;text-decoration:none;color:inherit}
.siguiente small{font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;opacity:.7}
.siguiente b{font-family:var(--serif, Georgia, serif);font-weight:400;font-size:clamp(1.6rem,3.4vw,2.6rem);transition:color .4s}
.siguiente a:hover b,.siguiente a:focus-visible b{color:var(--laton-tit)}
.siguiente .sig{margin-left:auto;text-align:right}
.portal{padding:clamp(5rem,10vw,8rem) var(--pad)}
@media (min-width:761px){.portal{padding-left:calc(var(--pad) + 2.6rem)}}
.portal ul{list-style:none;margin:0;padding:0;display:grid}
.portal a{color:inherit;text-decoration:none}
.p-fotos{grid-template-columns:1.35fr 1fr 1fr;gap:1.4rem;margin-top:clamp(2rem,4vw,3.4rem)!important}
.p-fotos a{position:relative;display:block;height:clamp(380px,42vw,620px);overflow:hidden;color:var(--crema);background:var(--azul)}
.p-fotos img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.p-fotos a:hover img,.p-fotos a:focus-visible img{transform:scale(1.04)}
.p-fotos span{position:absolute;inset:auto 0 0;padding:5rem 1.6rem 1.5rem;background:linear-gradient(transparent,rgba(11,27,49,.92));display:flex;flex-direction:column;gap:.2rem}
.p-fotos b{font:400 clamp(1.9rem,2.8vw,2.7rem)/1.05 var(--serif)}
.p-fotos small{font-size:1rem}
.p-datos{grid-template-columns:repeat(3,1fr);gap:0 clamp(1.6rem,4vw,4rem);margin-top:2.6rem!important}
.p-datos a{display:block;height:100%;padding:1.5rem 0;border-top:1px solid rgba(20,32,47,.25);transition:border-color .4s}
.p-datos b{display:block;font:500 1.7rem/1.1 var(--serif);color:var(--azul);transition:color .4s}
.p-datos span{display:block;margin-top:.5rem;max-width:34ch;color:#3a4352}
.p-datos a:hover,.p-datos a:focus-visible{border-color:var(--laton-tit)}
.p-datos a:hover b,.p-datos a:focus-visible b{color:var(--laton-tx)}
@media (max-width:900px){.p-fotos,.p-datos{grid-template-columns:1fr}.p-fotos a{height:min(88vw,420px)}}
/* la página de El lugar abre ya con la galería: sitio para las migas */
body.sub main>section.lugar.fija{padding-top:0}
</style>
"""

PORTAL = [
    ('carta.html',      'tabla-quesos-higueral.webp', 'Tabla de quesos de Higueral', 'La carta', 'Platos para el centro de la mesa', 1000, 1169),
    ('cocteleria.html', 'coctel-sour-higueral.webp', 'Sour de la casa de Higueral', 'Coctelería', 'Para alargar la sobremesa', 1000, 1056),
    ('el-lugar.html',   'fachada-higueral-calle-chiapas-las-rozas.webp', 'Fachada de Higueral en la Calle Chiapas', 'El lugar', 'Comedor, salón y terraza', 1000, 972),
]
PRACTICO = [
    ('cocina.html',   'Nuestra cocina', 'Tradición española con mirada actual, del chef Jesús Padilla.'),
    ('reservas.html', 'Reservar mesa',  'Elige día, hora y personas en un minuto.'),
    ('donde.html',    'Cómo llegar',    'Calle Chiapas 4, Local 1, Las Rozas. Abierto todos los días.'),
]
def portal():
    fotos = ''.join(f'<li class="sube"><a href="{h}"><img src="img/{img}" alt="{alt}" loading="lazy" width="{w}" height="{al}"><span><b>{t}</b><small>{s}</small></span></a></li>'
                    for h, img, alt, t, s, w, al in PORTAL)
    pr = ''.join(f'<li class="sube"><a href="{h}"><b>{t}</b><span>{s}</span></a></li>' for h, t, s in PRACTICO)
    return ('  <!-- PORTADA · ACCESOS -->\n  <section class="portal" id="descubre" aria-labelledby="descubre-t">\n'
            '    <h2 class="titulo" id="descubre-t"><span class="linea"><span>Pasa,</span></span> <span class="linea"><span><em>estás en tu casa</em></span></span></h2>\n'
            f'    <ul class="p-fotos">{fotos}</ul>\n    <ul class="p-datos">{pr}</ul>\n  </section>')

def h2_a_h1(css):
    # cada regla que afecta a h2 se aplica también al h1 de las subpáginas
    def f(m):
        sel = m.group(1)
        if not re.search(r'\bh2\b', sel) or sel.lstrip().startswith('@'):
            return m.group(0)
        extra = [re.sub(r'\bh2\b', 'h1', x) for x in sel.split(',') if re.search(r'\bh2\b', x)]
        return sel + ',' + ','.join(extra) + '{'
    return re.sub(r'([^{}]+)\{', f, css)

def cabeza_para(titulo, desc, fichero):
    c = cabeza
    url = DOM if fichero == 'index.html' else DOM + fichero
    if fichero != 'index.html':
        c = re.sub(r'<title>.*?</title>', f'<title>{titulo} | Higueral · Restaurante en Las Rozas de Madrid</title>', c)
        c = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', c)
        c = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{titulo} · Higueral, Las Rozas de Madrid">', c)
        c = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', c)
        c = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{titulo} · Higueral">', c)
        c = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{desc}">', c)
        c = re.sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="website">', c)
        c = c.replace('<link rel="preload" as="image" href="img/entrada-higueral-restaurante-las-rozas.webp" fetchpriority="high">\n', '')
        # los datos estructurados del restaurante quedan solo en la portada
        c = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', c, flags=re.S)
        c = re.sub(r'<meta name="claude:search" content="[^"]*">\n', '', c)
    c = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', c)
    c = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', c)
    return c.replace('</head>', CSS_EXTRA + '</head>')

def pagina(fichero, cuerpo_main, sub, titulo='', desc=''):
    cab = marca_activa(enlaza(cabecera), fichero)
    pi = marca_activa(enlaza(pie), fichero)
    partes = [cabeza_para(titulo, desc, fichero),
              f'<body class="{"sub listo" if sub else "cargando"}">\n<a class="skip" href="#contenido">Saltar al contenido</a>\n\n']
    if not sub:
        partes.append(intro + '\n')
    partes += [cab, '\n']
    if not sub:
        partes.append(enlaza(hero) + '\n')
    partes += ['<main id="contenido">\n  ', raices, '\n\n', cuerpo_main, '\n</main>\n\n', pi, '\n', guion, '\n</body>\n</html>\n']
    (OUT / fichero).write_text(''.join(partes), encoding='utf-8')

# ---------- generar ----------
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for d in ('img', 'fonts'):
    shutil.copytree(SRC / d, OUT / d)
for f in ('consent.js', 'consent.css', 'fonts.css', 'legal.css', 'aviso-legal.html', 'privacidad.html', 'cookies.html', '404.html', 'robots.txt', 'llms.txt'):
    if (SRC / f).exists():
        shutil.copy2(SRC / f, OUT / f)
# páginas legales: sus enlaces a index.html#seccion pasan a la página propia
for f in ('aviso-legal.html', 'privacidad.html', 'cookies.html', '404.html'):
    p = OUT / f
    if p.exists():
        t = p.read_text(encoding='utf-8')
        t = re.sub(r'href="(?:index\.html|\./|/)?#(cocina|carta|cocteles|lugar|reservas|donde|preguntas)"', lambda m: f'href="{ARCHIVO[m.group(1)]}"', t)
        p.write_text(t, encoding='utf-8')

# portada: hero + accesos + navidad (temporada)
pagina('index.html', portal() + '\n\n' + enlaza(secciones['navidad']), sub=False)

orden = [p for p in PAGINAS]
for i, (sid, fichero, titulo, desc) in enumerate(orden):
    migas = (f'  <nav class="migas{" oscura" if sid in ("cocteles", "lugar") else ""}" aria-label="Estás en"><a href="index.html">Inicio</a> · '
             f'<span aria-current="page">{titulo}</span></nav>\n')
    ant = orden[i-1] if i > 0 else None
    sig = orden[i+1] if i < len(orden)-1 else None
    nav = '  <nav class="siguiente" aria-label="Más páginas">'
    nav += f'<a class="ant" href="{ant[1]}"><small>← Anterior</small><b>{ant[2]}</b></a>' if ant else '<a class="ant" href="index.html"><small>← Volver</small><b>Inicio</b></a>'
    nav += f'<a class="sig" href="{sig[1]}"><small>Siguiente →</small><b>{sig[2]}</b></a>' if sig else '<a class="sig" href="index.html"><small>Volver →</small><b>Inicio</b></a>'
    nav += '</nav>'
    sec = enlaza(secciones[sid])
    # el título de la sección pasa a ser el h1 de su página
    # h1 de la página (solo para lectores de pantalla y buscadores; el título visible sigue siendo el h2)
    sec = f'  <h1 class="solo-lector">{titulo} · Higueral Restaurante, Las Rozas de Madrid</h1>\n' + sec
    pagina(fichero, migas + sec + '\n' + nav, sub=True, titulo=titulo, desc=desc)

# sitemap con todas las páginas
urls = [DOM] + [DOM + f for _, f, *_ in PAGINAS]
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>2026-12-16</lastmod></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
print('OK ->', OUT, sorted(p.name for p in OUT.glob('*.html')))
