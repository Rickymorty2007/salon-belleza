/* ==========================================================
   HIGUERAL — gestor de consentimiento de cookies
   · No se activa nada que requiera consentimiento hasta que la
     persona lo acepta. Seguir navegando NO es aceptar.
   · La elección se guarda 12 meses en localStorage
     («higueral-consentimiento»), que es técnico y exento.
   · Cualquier elemento con [data-cookies] abre el panel.
   · Para añadir en el futuro una herramienta (p. ej. analítica):
       <script type="text/plain" data-consent="analiticas" src="..."></script>
     Solo se ejecuta cuando esa categoría está aceptada.
   · Si se cambian las categorías o herramientas, sube VERSION:
     se volverá a pedir el consentimiento.
   ========================================================== */
(function () {
  'use strict';
  var CLAVE = 'higueral-consentimiento';
  var VERSION = 1;
  var VIGENCIA_MS = 365 * 24 * 60 * 60 * 1000; // 12 meses
  var CATEGORIAS = [
    { id: 'necesarias', titulo: 'Técnicas o necesarias', fija: true,
      texto: 'Guardan tu elección sobre las cookies. Son imprescindibles y no necesitan consentimiento.' },
    { id: 'preferencias', titulo: 'Preferencias', texto:
      'Recuerdan durante la visita que ya has visto la animación de entrada, para no repetirla al volver al inicio.' },
    { id: 'analiticas', titulo: 'Analíticas', texto:
      'Medirían cuántas personas visitan la web. Ahora mismo esta web no usa ninguna herramienta de analítica.' },
    { id: 'marketing', titulo: 'Publicidad y marketing', texto:
      'Permitirían mostrar publicidad personalizada. Ahora mismo esta web no usa ninguna herramienta publicitaria.' }
  ];
  var OPCIONALES = ['preferencias', 'analiticas', 'marketing'];
  var oyentes = [];
  var estado = leer();

  function leer() {
    try {
      var e = JSON.parse(localStorage.getItem(CLAVE));
      if (!e || e.v !== VERSION || Date.now() - e.fecha > VIGENCIA_MS) return null;
      return e;
    } catch (err) { return null; }
  }
  function guardar(sel) {
    var anterior = estado;
    estado = { v: VERSION, fecha: Date.now() };
    OPCIONALES.forEach(function (c) { estado[c] = !!sel[c]; });
    try { localStorage.setItem(CLAVE, JSON.stringify(estado)); } catch (err) {}
    limpiar();
    activar();
    oyentes.forEach(function (f) { try { f(estado); } catch (err) {} });
    // Si se retira una categoría ya activada, se recarga para descargar sus scripts.
    if (anterior && (['analiticas', 'marketing'].some(function (c) { return anterior[c] && !estado[c]; }))) location.reload();
  }
  function permitido(cat) { return cat === 'necesarias' || !!(estado && estado[cat]); }

  // Borra lo que ya no está permitido.
  function limpiar() {
    if (!permitido('preferencias')) { try { sessionStorage.removeItem('higueral-intro'); } catch (err) {} }
  }
  // Ejecuta los scripts bloqueados de las categorías aceptadas.
  function activar() {
    var bloqueados = document.querySelectorAll('script[type="text/plain"][data-consent]');
    Array.prototype.forEach.call(bloqueados, function (s) {
      if (!permitido(s.getAttribute('data-consent'))) return;
      var n = document.createElement('script');
      Array.prototype.forEach.call(s.attributes, function (a) { if (a.name !== 'type') n.setAttribute(a.name, a.value); });
      n.text = s.text;
      s.parentNode.replaceChild(n, s);
    });
  }

  /* ---------- Interfaz ---------- */
  var banner, panel, fondo, focoPrevio;
  function el(html) { var d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstChild; }

  function mostrarBanner() {
    if (banner) return;
    banner = el(
      '<section class="cc-banner" role="region" aria-label="Aviso de cookies">' +
        '<h2>Cookies</h2>' +
        '<p>Usamos almacenamiento técnico para que la web funcione y, solo si lo aceptas, uno de preferencias para recordar que ya has visto la animación de entrada. No usamos analítica ni publicidad. Más información en la <a href="cookies.html">Política de cookies</a>.</p>' +
        '<div class="cc-acciones">' +
          '<button type="button" class="cc-btn" data-cc="aceptar">Aceptar cookies</button>' +
          '<button type="button" class="cc-btn" data-cc="rechazar">Rechazar cookies</button>' +
          '<button type="button" class="cc-btn cc-linea cc-config" data-cc="configurar">Configurar cookies</button>' +
        '</div>' +
      '</section>');
    document.body.appendChild(banner);
    banner.addEventListener('click', accion);
    var b = banner; requestAnimationFrame(function () { requestAnimationFrame(function () { b.classList.add('cc-ve'); }); });
  }
  function ocultarBanner() { if (banner) { banner.remove(); banner = null; } }

  function abrirPanel() {
    if (panel) return;
    focoPrevio = document.activeElement;
    var filas = CATEGORIAS.map(function (c) {
      var control = c.fija
        ? '<span class="cc-fijo">Siempre activas</span>'
        : '<label class="cc-interruptor"><input type="checkbox" name="' + c.id + '" ' + (permitido(c.id) ? 'checked' : '') +
          ' aria-labelledby="cc-t-' + c.id + '" aria-describedby="cc-d-' + c.id + '"><span></span></label>';
      return '<div class="cc-cat"><div class="cc-cat-cab"><h3 id="cc-t-' + c.id + '">' + c.titulo + '</h3>' + control + '</div><p id="cc-d-' + c.id + '">' + c.texto + '</p></div>';
    }).join('');
    fondo = el('<div class="cc-fondo"></div>');
    panel = el(
      '<div class="cc-panel" role="dialog" aria-modal="true" aria-labelledby="cc-titulo">' +
        '<button type="button" class="cc-cerrar" data-cc="cerrar" aria-label="Cerrar sin cambiar nada">×</button>' +
        '<h2 id="cc-titulo">Configurar cookies</h2>' +
        '<p>Elige qué permites. Puedes cambiarlo cuando quieras desde «Configurar cookies», al pie de cada página. Detalle en la <a href="cookies.html">Política de cookies</a>.</p>' +
        '<form>' + filas +
          '<div class="cc-acciones">' +
            '<button type="button" class="cc-btn" data-cc="aceptar">Aceptar todas</button>' +
            '<button type="button" class="cc-btn" data-cc="rechazar">Rechazar todas</button>' +
            '<button type="button" class="cc-btn cc-linea cc-config" data-cc="guardar">Guardar mi selección</button>' +
          '</div>' +
        '</form>' +
      '</div>');
    document.body.appendChild(fondo);
    document.body.appendChild(panel);
    panel.addEventListener('click', accion);
    fondo.addEventListener('click', cerrarPanel);
    document.addEventListener('keydown', teclado);
    var f = fondo, p = panel; requestAnimationFrame(function () { requestAnimationFrame(function () { f.classList.add('cc-ve'); p.classList.add('cc-ve'); }); });
    var primero = panel.querySelector('input,button.cc-btn');
    if (primero) primero.focus();
  }
  function cerrarPanel() {
    if (!panel) return;
    panel.remove(); fondo.remove(); panel = fondo = null;
    document.removeEventListener('keydown', teclado);
    if (focoPrevio && focoPrevio.focus) focoPrevio.focus();
  }
  function teclado(e) {
    if (e.key === 'Escape') { cerrarPanel(); return; }
    if (e.key !== 'Tab' || !panel) return;
    var f = panel.querySelectorAll('a,button,input');
    var a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  }
  function accion(e) {
    var b = e.target.closest('[data-cc]');
    if (!b) return;
    var q = b.getAttribute('data-cc'), sel = {};
    if (q === 'configurar') { abrirPanel(); return; }
    if (q === 'cerrar') { cerrarPanel(); return; }
    if (q === 'aceptar') OPCIONALES.forEach(function (c) { sel[c] = true; });
    if (q === 'guardar') OPCIONALES.forEach(function (c) { var i = panel.querySelector('input[name="' + c + '"]'); sel[c] = !!(i && i.checked); });
    guardar(sel); // «rechazar» = todo a false
    cerrarPanel(); ocultarBanner();
  }

  // Acceso permanente: cualquier [data-cookies] abre el panel.
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-cookies]');
    if (t) { e.preventDefault(); abrirPanel(); }
  });

  window.HigueralConsent = {
    permitido: permitido,
    estado: function () { return estado; },
    abrir: abrirPanel,
    alCambiar: function (f) { oyentes.push(f); }
  };

  function iniciar() { limpiar(); activar(); if (!estado) mostrarBanner(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();
})();
