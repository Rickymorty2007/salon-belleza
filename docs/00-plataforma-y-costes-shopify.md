# Plataforma: Shopify, costes y plan para trabajar a 0 €

Fecha de la investigación: 14-12-2026. Este entorno de trabajo **no puede abrir shopify.com, shopify.dev ni help.shopify.com** (la red lo bloquea), así que las cifras vienen de resultados de búsqueda y de webs de terceros. **Compruébalas tú en https://www.shopify.com/es/precios antes de decidir nada.**

## 1. Decisión de plataforma

Se usa **Shopify**, tal como pediste en tu primer mensaje. El documento original priorizaba WooCommerce, pero tu instrucción posterior lo sustituye. No se usa WooCommerce, WordPress ni otras plataformas.

## 2. Conflicto con la regla de 0 €

**Shopify no tiene un plan gratuito que permita vender.** Para cobrar pedidos reales hace falta un plan de pago. No he contratado nada ni lo haré sin tu autorización.

| Opción | Precio orientativo (sin verificar en la web oficial) | ¿Sirve para vender? |
|---|---|---|
| Prueba gratuita | 3 días gratis. En EE. UU. se anuncia después 1 $/mes durante 3 meses; **no he podido confirmar esa oferta para España** | Sí, pero al acabar se cobra el plan |
| Starter | ~5 $/mes, 5 % de comisión en ventas online | Solo enlaces y redes sociales: **sin tienda online completa ni colecciones** |
| Basic | ~32 €/mes, o ~24 €/mes pagando un año (tarifa española leída por terceros en septiembre de 2026) | Sí, tienda completa |
| Tienda de desarrollo (Dev Dashboard o cuenta Partner) | **Gratis, sin tarjeta** | **No.** Solo pedidos de prueba (pasarela "Bogus"). Las docs actuales dicen que una dev store **no se puede convertir en tienda de producción** |

Además del plan hay costes que no pagas a Shopify pero sí existen al vender: comisión del procesador de pagos por cada venta, el coste del producto al proveedor y el envío. Esto se detallará en la fase 3.

## 3. Plan para avanzar sin gastar

1. **Todo el tema de la tienda (diseño, secciones, páginas, textos) se programa en este repositorio** como tema Shopify en Liquid. Es portable: se puede subir a cualquier tienda Shopify, gratis o de pago.
2. **Los productos se preparan como CSV de importación de Shopify**, también en el repositorio.
3. Para ver y probar la tienda sin pagar, tú creas una **tienda de desarrollo gratuita** (no pide tarjeta). Ahí se conecta el tema y se hacen pedidos de prueba.
4. Cuando quieras vender de verdad, creas la tienda real (aquí empieza el coste) e importas el tema y el CSV en minutos. **Ese paso necesita tu autorización explícita.**

### Lo que te tocará hacer a ti (más adelante, te aviso en su momento)

- Crear la cuenta gratuita de desarrollador de Shopify y la tienda de desarrollo.
- Conectar el tema desde GitHub (integración gratuita de Shopify con GitHub) o dar acceso de red a `*.myshopify.com` para que yo lo suba con Shopify CLI.
- Decidir si y cuándo pagas un plan para vender.

## Fuentes

- [Precios de Shopify en España (m8d, sept. 2026)](https://m8d.io/shopify-precios/)
- [Precios de Shopify (Finom)](https://finom.co/es-es/blog/shopify-precios/)
- [Shopify pricing 2026 (NerdWallet)](https://www.nerdwallet.com/article/small-business/shopify-pricing)
- [Shopify Starter plan (ayuda oficial, no accesible desde aquí)](https://help.shopify.com/en/manual/intro-to-shopify/pricing-plans/plans-features/shopify-starter-plan?locale=en)
- [Dev stores (docs oficiales, no accesibles desde aquí)](https://shopify.dev/docs/apps/build/dev-dashboard/development-stores)
- [Dev stores para temas](https://shopify.dev/docs/storefronts/themes/tools/development-stores)
- [Transferir tiendas de desarrollo](https://help.shopify.com/en/partners/dashboard/managing-stores/hand-off-development-stores)
