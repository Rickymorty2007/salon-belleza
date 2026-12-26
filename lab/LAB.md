# 🔬 Laboratorio de trading (datos reales, simulación)

Actualizado: 2026-12-20T06:14:27+00:00 · Activos estudiados: 50 · hasta 20 años de historia · prueba de azar con 200 versiones aleatorias.

Referencia «comprar y mantener»: Sharpe mediano 0.487.

| Estrategia | Veredicto | Sharpe | vs mantener | Supera al azar | Años mejor que mantener | Caída máx. |
|---|---|---|---|---|---|---|
| tendencia_sma_20_50 | 🔴 sin_evidencia | -0.049 | -0.509 | 10% | 29% | -54% |
| tendencia_sma_50_200 | 🔴 sin_evidencia | 0.152 | -0.343 | 8% | 24% | -49% |
| momentum_macd | 🟡 dudosa | 0.081 | -0.368 | 18% | 29% | -46% |
| retroceso_rsi | 🟡 dudosa | 0.19 | -0.263 | 16% | 33% | -21% |
| ruptura_donchian | 🔴 sin_evidencia | 0.175 | -0.294 | 8% | 29% | -41% |
| momentum_roc | 🔴 sin_evidencia | 0.031 | -0.46 | 14% | 29% | -49% |
| ruptura_volumen | 🔴 sin_evidencia | -0.048 | -0.48 | 12% | 33% | -29% |
| mantener_sobre_sma200 | 🟡 dudosa | 0.343 | -0.08 | 16% | 24% | -40% |

🔴 = el agente deja de usarla. «Supera al azar» = activos en los que la estrategia lo hace mejor que el 90 % de sus versiones aleatorias (por pura suerte saldría ≈10 %).

Lo que se aprende aquí son probabilidades, no certezas: el pasado no garantiza el futuro.
