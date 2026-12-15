# Fase 5: Desarrollo de la tienda

Todo lo de esta fase está hecho en el repositorio y no ha costado nada. **No está subido a Shopify**: para eso hay que iniciar sesión en tu cuenta, y eso solo puedes hacerlo tú (pasos abajo).

## Qué hay

| Carpeta | Qué es |
|---|---|
| `theme/` | Tema de Shopify propio (Online Store 2.0, Liquid), con los colores, las fuentes y el logo de la marca |
| `dist/huella-urbana-tema.zip` | El mismo tema empaquetado, listo para subirlo a Shopify |
| `shopify/productos.csv` | Los 5 productos en formato de importación de Shopify, como **borrador** y con **precio 0** |
| `shopify/paginas/` | Textos de "Sobre nosotros" y "Contacto" |
| `shopify/politicas/` | Aviso legal, privacidad, condiciones de venta, envíos, devoluciones (con el formulario de desistimiento) y cookies |

### Páginas del tema

- **Inicio**: barra de anuncio, portada con el lema, colecciones (Descanso, Casa limpia, Juego, Paseo), productos destacados, ventajas, texto de marca, preguntas frecuentes y boletín con consentimiento.
- **Producto**: galería deslizable en móvil, precio con "IVA incluido", variantes, cantidad, añadir a la cesta sin recargar la página, descripción, bloque **"Seguridad y fabricante" (GPSR)** que se llena con metacampos, y "Envío y devoluciones".
- **Colección** (con orden y paginación), **todas las colecciones**, **cesta** (con aviso de condiciones y del derecho de desistimiento), **contacto** (con casilla de privacidad), **preguntas frecuentes**, **búsqueda**, **blog**, **artículo**, **404** y **página de contraseña**.
- Todo se edita desde el editor visual de Shopify sin tocar código.

### Cómo lo he comprobado

1. **Theme Check**, el comprobador oficial de Shopify (`@shopify/theme-check-node` 4.2.0): **0 errores y 0 avisos** en los 45 archivos. Antes comprobé que sí detecta errores metiendo tres a propósito en una copia.
2. **Vista previa local**: renderizado de las plantillas reales con datos simulados y capturas a 390 px (móvil) y 1280 px (escritorio) de inicio, producto, cesta y contacto. No hay desbordes horizontales ni errores de JavaScript.
3. **Contraste de colores**: ya comprobado en la fase 4 (todo cumple WCAG AA).

**Lo que no he podido comprobar:** cómo se ve dentro de Shopify, con sus fuentes, su checkout y sus imágenes de muestra. La vista local es aproximada. Se comprueba al subirlo a la tienda de desarrollo (fase 8).

## Lo que tienes que hacer tú (gratis, sin tarjeta)

### 1. Crear la tienda de desarrollo
1. Entra en **dev.shopify.com** (Dev Dashboard) y crea una cuenta gratuita, o usa una cuenta de Partner.
2. Crea una **tienda de desarrollo**. Idioma: español. País: España. Moneda: EUR.
3. **No** elijas ningún plan ni metas ninguna tarjeta. Si en algún paso te pide pago, para y avísame.

### 2. Subir el tema
1. Descarga `dist/huella-urbana-tema.zip` desde GitHub (rama `claude/inspiring-pasteur-ewbmtw`).
2. En la tienda: **Tienda online › Temas › Añadir tema › Subir archivo zip**.
3. Cuando aparezca, pulsa **Publicar**. En una tienda de desarrollo sigue protegida con contraseña.

### 3. Productos y colecciones
1. **Productos › Importar** y sube `shopify/productos.csv`. Se crean 5 borradores con precio 0. Sirven para probar el tema. Los productos reales se importarán desde CJdropshipping en la fase 6, para que queden vinculados al proveedor.
2. **Productos › Colecciones › Crear colección**. Crea 4 colecciones **automáticas**, cada una con la condición "Etiqueta del producto es igual a…":

| Colección | Identificador (handle) | Etiqueta |
|---|---|---|
| Descanso | `descanso` | `descanso` |
| Casa limpia | `casa-limpia` | `casa-limpia` |
| Juego | `juego` | `juego` |
| Paseo | `paseo` | `paseo` |

### 4. Páginas
En **Tienda online › Páginas**, crea las siguientes páginas. El contenido de cada archivo se pega en el editor en modo HTML (botón `<>`).

| Página | Archivo | Plantilla |
|---|---|---|
| Sobre nosotros (`sobre-nosotros`) | `shopify/paginas/sobre-nosotros.html` | page |
| Contacto (`contacto`) | `shopify/paginas/contacto.html` | page.contact |
| Preguntas frecuentes (`preguntas-frecuentes`) | (vacía: las preguntas están en el tema) | page.faq |
| Aviso legal (`aviso-legal`) | `shopify/politicas/aviso-legal.html` | page |
| Política de cookies (`cookies`) | `shopify/politicas/cookies.html` | page |

### 5. Políticas
En **Configuración › Políticas**, pega `privacidad.html`, `devoluciones.html` (política de reembolso), `envios.html` y `condiciones.html` (términos del servicio).
**Antes de vender de verdad** hay que sustituir todos los `[[...]]` por tus datos reales. Yo no los invento.

### 6. Menús
En **Tienda online › Navegación**:
- **Menú principal** (`main-menu`): Inicio, Gatos (colección), Perros (colección), Sobre nosotros, Contacto.
- **Menú del pie** (`footer`): Envíos, Devoluciones, Preguntas frecuentes, Contacto, Aviso legal, Cookies.

### 7. Metacampos de seguridad (GPSR)
En **Configuración › Datos personalizados › Productos › Añadir definición**:

| Nombre | Espacio y clave | Tipo |
|---|---|---|
| Materiales | `custom.materials` | Texto de una línea |
| Fabricante | `custom.manufacturer` | Texto de una línea |
| Responsable en la UE | `custom.eu_responsible` | Texto de una línea |
| Información de seguridad | `custom.safety_info` | Texto de varias líneas |

Se rellenan en cada producto con los datos que dé el proveedor. Si están vacíos, el bloque no aparece.

### 8. Impuestos y cookies
- **Configuración › Impuestos y aranceles**: activa "Incluir impuestos en los precios".
- **Configuración › Privacidad del cliente**: activa el aviso de cookies para la UE. Es gratuito y de Shopify.

Cuando lo tengas, dime la dirección `xxxx.myshopify.com` y la contraseña de la tienda (la de la vitrina, no la de tu cuenta). Así reviso en la fase 8 cómo se ve.

## Costes de esta fase

**0 €.** Nada contratado y ninguna tarjeta introducida. Las fuentes (Fraunces 400 y DM Sans 400 (identificadores `fraunces_n4` y `dm_sans_n4`, los mismos que usan otros temas publicados en GitHub)) son de la biblioteca gratuita de Shopify.
