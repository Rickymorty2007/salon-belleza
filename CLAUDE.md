# Instrucciones para Claude (ahorro de créditos)

- Responde en español y de forma breve: lo esencial en pocas líneas, sin repetir lo ya dicho.
- No vuelques ficheros, JSON ni logs completos al chat: usa head/tail/grep y resume.
- Delega la lectura de informes, diagnósticos, pruebas y búsquedas en el código al subagente `trading-ops` (modelo ligero); trae solo su resumen.
- No releas ficheros que ya están en contexto.
- Proyecto de trading: ver TRADING_AGENT.md. Nunca ejecutar órdenes reales sin autorización expresa del usuario.
