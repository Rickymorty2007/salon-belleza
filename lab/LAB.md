# 🔬 Laboratorio de trading (datos reales, simulación)

Actualizado: 2026-12-15T22:32:59+00:00 · Activos estudiados: 50 · hasta 20 años de historia · prueba de azar con 200 versiones aleatorias.

Referencia «comprar y mantener»: Sharpe mediano 0.486.

| Estrategia | Veredicto | Sharpe | vs mantener | Supera al azar | Años mejor que mantener | Caída máx. |
|---|---|---|---|---|---|---|
| tendencia_sma_20_50 | 🔴 sin_evidencia | -0.049 | -0.5 | 10% | 24% | -53% |
| tendencia_sma_50_200 | 🔴 sin_evidencia | 0.152 | -0.34 | 8% | 24% | -49% |
| momentum_macd | 🟡 dudosa | 0.08 | -0.353 | 18% | 29% | -46% |
| retroceso_rsi | 🟡 dudosa | 0.19 | -0.264 | 16% | 33% | -21% |
| ruptura_donchian | 🔴 sin_evidencia | 0.175 | -0.301 | 8% | 29% | -41% |
| momentum_roc | 🟡 dudosa | 0.033 | -0.453 | 16% | 29% | -49% |
| ruptura_volumen | 🔴 sin_evidencia | -0.048 | -0.475 | 12% | 31% | -29% |
| mantener_sobre_sma200 | 🟡 dudosa | 0.342 | -0.075 | 18% | 24% | -40% |

🔴 = el agente deja de usarla. «Supera al azar» = activos en los que la estrategia lo hace mejor que el 90 % de sus versiones aleatorias (por pura suerte saldría ≈10 %).

Lo que se aprende aquí son probabilidades, no certezas: el pasado no garantiza el futuro.
