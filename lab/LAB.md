# 🔬 Laboratorio de trading (datos reales, simulación)

Actualizado: 2026-12-27T06:19:54+00:00 · Activos estudiados: 50 · hasta 20 años de historia · prueba de azar con 200 versiones aleatorias.

Referencia «comprar y mantener»: Sharpe mediano 0.491.

| Estrategia | Veredicto | Sharpe | vs mantener | Supera al azar | Años mejor que mantener | Caída máx. |
|---|---|---|---|---|---|---|
| tendencia_sma_20_50 | 🔴 sin_evidencia | -0.047 | -0.511 | 8% | 24% | -54% |
| tendencia_sma_50_200 | 🔴 sin_evidencia | 0.154 | -0.345 | 10% | 24% | -49% |
| momentum_macd | 🟡 dudosa | 0.081 | -0.37 | 16% | 29% | -46% |
| retroceso_rsi | 🟡 dudosa | 0.19 | -0.26 | 18% | 33% | -21% |
| ruptura_donchian | 🔴 sin_evidencia | 0.174 | -0.3 | 8% | 29% | -41% |
| momentum_roc | 🔴 sin_evidencia | 0.029 | -0.47 | 14% | 24% | -49% |
| ruptura_volumen | 🔴 sin_evidencia | -0.048 | -0.491 | 12% | 31% | -29% |
| mantener_sobre_sma200 | 🟡 dudosa | 0.354 | -0.086 | 18% | 24% | -40% |

🔴 = el agente deja de usarla. «Supera al azar» = activos en los que la estrategia lo hace mejor que el 90 % de sus versiones aleatorias (por pura suerte saldría ≈10 %).

Lo que se aprende aquí son probabilidades, no certezas: el pasado no garantiza el futuro.
