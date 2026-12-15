# 🤖 Agente de trading — Panel

**Modo activo:** 🧪 SIMULADO (local)  
**Última actividad:** 2026-12-15T19:41:29+00:00 UTC — estado `ok`  
**Conexión broker:** ✅ paper simulación local  
**Laboratorio (aprendizaje semanal):** [lab/LAB.md](lab/LAB.md) · **Grandes inversores:** [lab/SMART_MONEY.md](lab/SMART_MONEY.md) · **Rotación:** [lab/ROTATION.md](lab/ROTATION.md) · **Liga fantasma:** [lab/LEAGUE.md](lab/LEAGUE.md)

## 🧪 SIMULADO (local)

| Capital inicial | Capital actual | Beneficio/Pérdida | Rentabilidad | Comisiones/costes | Operaciones cerradas | Caída máx. |
|---|---|---|---|---|---|---|
| 10.00 € | 9.9751 € | -0.0249 € | -0.25 % | 0.0199 € | 0 | -0.25 % |

## Posiciones abiertas

| Tipo | Activo | Cantidad | Entrada € | Stop € | Objetivo € | Estrategia |
|---|---|---|---|---|---|---|
| SIMULADA | IBE.MC | 0.425949 | 23.3717 | 22.6124 | 24.8553 | mantener_sobre_sma200 |

## Operaciones

| Fecha | Tipo | Lado | Activo | Cantidad | Precio | Estado | Costes € |
|---|---|---|---|---|---|---|---|
| 2026-12-15T19:41 | simulada | buy | IBE.MC | 0.425949 | 23.3717 | FILLED | 0.0199 |

## Activos analizados (2026-12-15T19:41 UTC)

| Activo | Clase | Precio € | Tendencia | RSI | Mejor estrategia | Señal | Coste i+v | ¿Ejecutable? |
|---|---|---|---|---|---|---|---|---|
| ALV.DE | stock | 450.20 | alcista | 42.8 | retroceso_rsi | ⚪ espera | 0.10 % | ✅ |
| IBE.MC | stock | 23.36 | alcista | 56.3 | mantener_sobre_sma200 | 🟢 compra | 0.30 % | ✅ |
| GOOGL | stock | 245.68 | bajista/indefinida | 35.1 | tendencia_sma_20_50 | ⚪ espera | 0.40 % | ✅ |
| BBVA.MC | stock | 20.67 | bajista/indefinida | 33.6 | momentum_roc | ⚪ espera | 0.30 % | ✅ |
| SAN.MC | stock | 10.14 | bajista/indefinida | 36.9 | mantener_sobre_sma200 | ⚪ espera | 0.30 % | ✅ |
| AAPL | stock | 306.33 | alcista | 34.5 | retroceso_rsi | 🟢 compra | 0.40 % | ✅ |
| 4GLD.DE | commodity | 110.54 | bajista/indefinida | 49.3 | tendencia_sma_50_200 | ⚪ espera | 0.15 % | ✅ |
| KO | stock | 86.93 | alcista | 42.6 | ruptura_donchian | ⚪ espera | 0.40 % | ✅ |
| ASML.AS | stock | 1197.40 | bajista/indefinida | 42.7 | mantener_sobre_sma200 | ⚪ espera | 0.10 % | ✅ |
| SXRV.DE | etf | 1391.80 | bajista/indefinida | 44.8 | ruptura_donchian | ⚪ espera | 0.10 % | ✅ |
| SXR8.DE | etf | 699.46 | alcista | 38.8 | ruptura_donchian | ⚪ espera | 0.10 % | ✅ |
| VWCE.DE | etf | 161.92 | bajista/indefinida | 39.8 | momentum_macd | ⚪ espera | 0.10 % | ✅ |
| JPM | stock | 271.01 | bajista/indefinida | 24.4 | ruptura_donchian | ⚪ espera | 0.40 % | ✅ |
| V | stock | 389.47 | alcista | 47.1 | momentum_roc | ⚪ espera | 0.40 % | ✅ |
| EUNL.DE | etf | 124.33 | alcista | 39.4 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| SAP.DE | stock | 183.58 | alcista | 38.0 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| ITX.MC | stock | 58.34 | alcista | 48.2 | ninguna válida | ⚪ espera | 0.30 % | ✅ |
| TEF.MC | stock | 3.57 | bajista/indefinida | 62.6 | ninguna válida | ⚪ espera | 0.30 % | ✅ |
| MC.PA | stock | 370.40 | bajista/indefinida | 32.1 | ninguna válida | ⚪ espera | 0.50 % | ✅ |
| SIE.DE | stock | 252.00 | bajista/indefinida | 39.9 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| MSFT | stock | 394.72 | bajista/indefinida | 28.4 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| NVDA | stock | 111.98 | bajista/indefinida | 29.9 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| AMZN | stock | 236.15 | alcista | 48.5 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| META | stock | 621.34 | alcista | 56.7 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| BRK-B | stock | 514.52 | alcista | 37.9 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| BTC-EUR | crypto | 42290.00 | bajista/indefinida | 29.7 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.54 € > capital 1.00 € |
| ETH-EUR | crypto | 1308.33 | bajista/indefinida | 34.4 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.62 € > capital 1.00 € |
| SOL-EUR | crypto | 52.25 | bajista/indefinida | 31.8 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.61 € > capital 1.00 € |
| XRP-EUR | crypto | 0.70 | bajista/indefinida | 31.7 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.80 € > capital 1.00 € |
| EURUSD=X | forex | 1.00 | bajista/indefinida | 30.7 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| EURGBP=X | forex | 1.00 | bajista/indefinida | 56.7 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| CL=F | commodity | 70.67 | bajista/indefinida | 31.5 | ninguna válida | ⚪ espera | 0.45 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |

## Historial de decisiones

| Fecha | Tipo | Activo | Decisión | Motivo |
|---|---|---|---|---|
| 2026-12-15T19:41 | sim. | IBE.MC | comprar | 0.425949 uds, límite 23.4301, desembolso máx. 10.0000 € |

_Los resultados históricos no garantizan resultados futuros._
