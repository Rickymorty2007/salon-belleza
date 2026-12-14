# Cumplimiento legal, privacidad y cookies · Higueral

Revisión del 14/12/2026. Es una **implementación técnica preparada para revisión**, no una garantía de cumplimiento al 100 %. Antes de publicar, el titular debe completar los datos que faltan y conviene que un profesional de protección de datos revise los textos.

## 1. Qué usa realmente la web (análisis previo)

| Herramienta | ¿La usa? | Tratamiento |
|---|---|---|
| Google Fonts | **Antes sí**: cargaba las fuentes desde Google y le enviaba la IP de cada visita | **Eliminado.** Las fuentes están ahora en `fonts/`, en la propia web |
| Almacenamiento `sessionStorage` «higueral-intro» | Sí: recuerda que ya se vio la animación de entrada | Preferencias: **solo con consentimiento** |
| Almacenamiento `localStorage` «higueral-consentimiento» | Sí (nuevo) | Técnico y exento: guarda la elección |
| Google Analytics, Meta Pixel u otra analítica o publicidad | No | — |
| Google Maps incrustado, vídeos, botones sociales | No; solo hay enlaces | — |
| Formularios que envíen datos | No. El selector de reserva solo prepara un texto en el navegador; se reserva por teléfono o por Instagram | Información añadida bajo el selector |
| Copiar al portapapeles | Sí, el mensaje para Instagram | Ocurre solo en el dispositivo; no se envía nada |

Comprobado con navegador: al cargar la web **no se guarda nada y no se hace ninguna petición a terceros** antes de consentir.

## 2. Qué se ha implementado

**Páginas legales:** `aviso-legal.html`, `privacidad.html` y `cookies.html`. Son independientes, siguen el diseño de la web y tienen índice. Los datos que faltan están marcados en amarillo.

**Banner de cookies** (`consent.js` y `consent.css`):
- Tres botones: Aceptar, Rechazar y Configurar. Aceptar y Rechazar son idénticos en tamaño y estilo.
- Panel por categorías: técnicas (siempre activas), preferencias, analíticas y publicidad, con interruptores desmarcados por defecto.
- Seguir navegando no cuenta como aceptar.
- La elección se guarda 12 meses. El banner no vuelve a salir mientras siga vigente, y se pide de nuevo si se cambia `VERSION` en `consent.js`.
- Acceso permanente desde «Configurar cookies» en el pie de todas las páginas. Retirar el consentimiento borra al momento lo que ya no esté permitido.
- Herramientas futuras (por ejemplo Google Analytics): se añaden como `<script type="text/plain" data-consent="analiticas" ...>` y solo se ejecutan si se acepta esa categoría. **Al añadir una, hay que actualizar la tabla de `cookies.html` y subir `VERSION`.**

**Reservas:**
- Bajo el selector se explica que la web no guarda ni envía datos, qué datos se tratan al reservar, que Meta trata los mensajes de Instagram y que no hace falta contar alergias por mensaje. Enlaza a la privacidad.
- No hay casillas, porque la web no recoge datos. Tampoco hay casilla comercial, porque no se envían comunicaciones comerciales.

**Pie de página:**
- En la web: Aviso legal, Política de privacidad, Política de cookies y Configurar cookies.
- En la página 404: los tres enlaces legales.

## 3. Verificación realizada (ordenador 1440 px y móvil 390 px)

48 de 48 comprobaciones superadas:
- El banner aparece en la web y en las tres páginas legales.
- Antes de consentir no se guarda nada en el navegador y no se hace ninguna petición a terceros.
- Aceptar y Rechazar miden lo mismo.
- Rechazar guarda «todo no», el banner no vuelve y la intro no se recuerda.
- «Configurar cookies» del pie abre el panel; guardar una selección y retirarla después funciona.
- Todos los enlaces legales e internos responden. Ninguna página se sale de la pantalla y no hay errores JavaScript.

## 4. Datos que debe aportar el propietario (no se han inventado)

1. **Titular:** nombre y apellidos (autónomo) o razón social (sociedad).
2. **NIF / CIF.**
3. **Domicilio social o fiscal**, si es distinto del local.
4. **Dirección del establecimiento:** puesta como Calle Chiapas, 4, Local 1, 28231 Las Rozas de Madrid. Confirmar.
5. **Correo electrónico de contacto.** Lo exige la LSSI y es el canal para ejercer derechos.
6. **Teléfono:** puesto el 917 19 47 21. Confirmar.
7. **Datos registrales**, solo si es una sociedad: Registro Mercantil de Madrid, tomo, folio, hoja.
8. **Dominio definitivo** de la web.
9. **Proveedor de alojamiento**, con su país, y comprobar si instala cookies propias.
10. **Gestoría o asesoría** que trate datos de clientes, si la hay.
11. **Sistema de reservas:** ninguno ahora. Si se contrata CoverManager, TheFork u otro, hay que:
    - firmar con él el contrato de encargo del tratamiento;
    - revisar sus cookies si se incrusta su formulario, que entonces pasarían por el banner;
    - actualizar las tres páginas.
12. **Analítica o publicidad:** ninguna ahora. Si se añade, actualizar la política de cookies y activarla solo con consentimiento.
13. **Plazos de conservación** de reservas (se propone 30 días) y de consultas (se propone 1 año).
14. **Otros tratamientos:**
    - **videovigilancia en el local:** requiere cartel y registro aparte;
    - **datos de empleados:** van fuera de la web;
    - **listas de clientes:** solo con consentimiento;
    - **WhatsApp Business:** si se usa, añadirlo a la privacidad.
15. **Delegado de protección de datos:** normalmente no es obligatorio para un restaurante. Confirmar.
16. **Registro de actividades de tratamiento** y **contratos de encargado** con los proveedores: son documentos internos que también conviene tener.

## 5. Puntos que debe revisar un profesional

- Las bases jurídicas y los plazos propuestos en la tabla de `privacidad.html`.
- El tratamiento de alergias (datos de salud, art. 9 RGPD): se recomienda no pedirlas por mensaje y anotarlas solo para el servicio.
- La corresponsabilidad con Meta por el perfil de Instagram.
- La vigencia del consentimiento: 12 meses, dentro de lo que admite la guía de cookies de la AEPD.

## 6. Notas técnicas

- **Enlaces externos sin comprobar:** los de las páginas legales (AEPD, ayuda de navegadores, privacidad de Instagram) no se han podido abrir desde aquí porque la red está restringida. Revisarlos una vez.
- **Archivo único `higueral-completa.html`:** lleva dentro las fuentes y el banner. Sus enlaces a las páginas legales solo funcionan si esas páginas están en la misma carpeta.
- **Enlace de vista previa de Claude:** no es la web definitiva. La web publicada en el dominio del restaurante es la que debe cumplir todo lo anterior.
