#!/usr/bin/env python3
"""Prepara las carpetas listas para subir a Netlify o Cloudflare Pages.

Uso (desde esta carpeta, después de multipagina.py):
    python3 publicar.py          # modo demo: noindex (para enseñar al cliente)
    python3 publicar.py --final  # web definitiva: indexable

Salida: ../publicar/opcion-a (una página) y ../publicar/opcion-b (varias páginas).
Cada carpeta lleva un fichero _headers (Netlify y Cloudflare Pages lo leen) con
cabeceras de seguridad y caché. La CSP se calcula con el hash de cada <script>
en línea: si cambias un script en línea, vuelve a ejecutar este fichero.
"""
import base64, hashlib, re, shutil, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
SALIDA = RAIZ / 'publicar'
FINAL = '--final' in sys.argv
EXCLUIR = {'.py', '.md'}
EXCLUIR_NOMBRES = {'dbg.png', 'higueral-completa.html'}

ORIGENES = {'opcion-a': AQUI, 'opcion-b': RAIZ / 'higueral-multipagina'}


def copiar(origen: Path, destino: Path):
    if destino.exists():
        shutil.rmtree(destino)
    for f in origen.rglob('*'):
        if f.is_dir() or f.suffix in EXCLUIR or f.name in EXCLUIR_NOMBRES or '__pycache__' in f.parts:
            continue
        d = destino / f.relative_to(origen)
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, d)


def hashes(destino: Path):
    hs = set()
    for f in destino.glob('*.html'):
        for m in re.finditer(r'<script(?![^>]*\bsrc=)([^>]*)>(.*?)</script>', f.read_text(encoding='utf-8'), re.S):
            attrs, cuerpo = m.groups()
            if 'application/ld+json' in attrs or 'text/plain' in attrs:
                continue  # bloques de datos: la CSP no los ejecuta
            hs.add("'sha256-" + base64.b64encode(hashlib.sha256(cuerpo.encode()).digest()).decode() + "'")
    return sorted(hs)


def cabeceras(destino: Path):
    csp = '; '.join([
        "default-src 'self'",
        "script-src 'self' " + ' '.join(hashes(destino)),
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data:",
        "font-src 'self'",
        "connect-src 'self'",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'none'",
        'upgrade-insecure-requests',
    ])
    lineas = ['/*',
              f'  Content-Security-Policy: {csp}',
              '  X-Content-Type-Options: nosniff',
              '  X-Frame-Options: DENY',
              '  Referrer-Policy: strict-origin-when-cross-origin',
              '  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()',
              '  Strict-Transport-Security: max-age=31536000']
    if not FINAL:
        lineas.append('  X-Robots-Tag: noindex, nofollow')
    lineas += ['', '/fonts/*', '  Cache-Control: public, max-age=31536000, immutable',
               '', '/img/*', '  Cache-Control: public, max-age=2592000', '']
    (destino / '_headers').write_text('\n'.join(lineas), encoding='utf-8')


for nombre, origen in ORIGENES.items():
    destino = SALIDA / nombre
    copiar(origen, destino)
    cabeceras(destino)
    n = sum(1 for f in destino.rglob('*') if f.is_file())
    print(f'{nombre}: {n} ficheros -> {destino.relative_to(RAIZ)} ({"FINAL" if FINAL else "DEMO noindex"})')
