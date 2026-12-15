# 🤖 Agente de trading — Panel

**Modo activo:** 🧪 SIMULADO (local)  
**Última actividad:** 2026-12-15T12:28:01+00:00 UTC — estado `ok`  
**Conexión broker:** ✅ paper simulación local  
**Laboratorio (aprendizaje semanal):** [lab/LAB.md](lab/LAB.md) · **Grandes inversores:** [lab/SMART_MONEY.md](lab/SMART_MONEY.md)

## 🧪 SIMULADO (local)

| Capital inicial | Capital actual | Beneficio/Pérdida | Rentabilidad | Comisiones/costes | Operaciones cerradas | Caída máx. |
|---|---|---|---|---|---|---|
| 10.00 € | 9.9751 € | -0.0249 € | -0.25 % | 0.0199 € | 0 | -0.25 % |

## Posiciones abiertas

| Tipo | Activo | Cantidad | Entrada € | Stop € | Objetivo € | Estrategia |
|---|---|---|---|---|---|---|
| SIMULADA | IBE.MC | 0.424677 | 23.4417 | 22.6852 | 24.9196 | mantener_sobre_sma200 |

## Operaciones

| Fecha | Tipo | Lado | Activo | Cantidad | Precio | Estado | Costes € |
|---|---|---|---|---|---|---|---|
| 2026-12-15T12:28 | simulada | buy | IBE.MC | 0.424677 | 23.4417 | FILLED | 0.0199 |

## Activos analizados (2026-12-15T12:28 UTC)

| Activo | Clase | Precio € | Tendencia | RSI | Mejor estrategia | Señal | Coste i+v | ¿Ejecutable? |
|---|---|---|---|---|---|---|---|---|
| ALV.DE | stock | 450.80 | alcista | 43.2 | retroceso_rsi | ⚪ espera | 0.10 % | ✅ |
| IBE.MC | stock | 23.43 | alcista | 57.5 | mantener_sobre_sma200 | 🟢 compra | 0.30 % | ✅ |
| GOOGL | stock | 248.41 | bajista/indefinida | 36.0 | tendencia_sma_20_50 | ⚪ espera | 0.40 % | ✅ |
| BBVA.MC | stock | 20.71 | bajista/indefinida | 33.9 | momentum_roc | ⚪ espera | 0.30 % | ✅ |
| SAN.MC | stock | 10.16 | bajista/indefinida | 37.3 | mantener_sobre_sma200 | ⚪ espera | 0.30 % | ✅ |
| AAPL | stock | 309.98 | alcista | 36.3 | retroceso_rsi | ⚪ espera | 0.40 % | ✅ |
| 4GLD.DE | commodity | 110.83 | bajista/indefinida | 50.0 | tendencia_sma_50_200 | ⚪ espera | 0.15 % | ✅ |
| KO | stock | 87.06 | alcista | 41.4 | ruptura_donchian | ⚪ espera | 0.40 % | ✅ |
| SXR8.DE | etf | 708.60 | alcista | 42.6 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| VWCE.DE | etf | 163.54 | alcista | 42.7 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| EUNL.DE | etf | 125.64 | alcista | 42.6 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| SXRV.DE | etf | 1401.60 | bajista/indefinida | 46.2 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| ASML.AS | stock | 1197.60 | bajista/indefinida | 42.7 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| SAP.DE | stock | 184.48 | alcista | 39.2 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| ITX.MC | stock | 58.38 | alcista | 48.5 | ninguna válida | ⚪ espera | 0.30 % | ✅ |
| TEF.MC | stock | 3.59 | bajista/indefinida | 63.7 | ninguna válida | ⚪ espera | 0.30 % | ✅ |
| MC.PA | stock | 378.10 | bajista/indefinida | 36.3 | ninguna válida | ⚪ espera | 0.50 % | ✅ |
| SIE.DE | stock | 253.15 | bajista/indefinida | 40.7 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| MSFT | stock | 398.99 | bajista/indefinida | 29.1 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| NVDA | stock | 115.19 | bajista/indefinida | 31.1 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| AMZN | stock | 236.01 | alcista | 47.5 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| META | stock | 614.19 | alcista | 54.5 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| BRK-B | stock | 523.09 | alcista | 43.0 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| JPM | stock | 274.03 | bajista/indefinida | 25.4 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| V | stock | 399.45 | alcista | 54.9 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| BTC-EUR | crypto | 42427.90 | bajista/indefinida | 29.9 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.55 € > capital 1.00 € |
| ETH-EUR | crypto | 1297.35 | bajista/indefinida | 33.0 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.59 € > capital 1.00 € |
| SOL-EUR | crypto | 52.13 | bajista/indefinida | 31.5 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.61 € > capital 1.00 € |
| XRP-EUR | crypto | 0.70 | bajista/indefinida | 32.3 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.81 € > capital 1.00 € |
| EURUSD=X | forex | 1.00 | bajista/indefinida | 28.0 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| EURGBP=X | forex | 1.00 | bajista/indefinida | 52.9 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| CL=F | commodity | 71.78 | bajista/indefinida | 32.7 | ninguna válida | ⚪ espera | 0.45 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |

## Historial de decisiones

| Fecha | Tipo | Activo | Decisión | Motivo |
|---|---|---|---|---|
| 2026-12-15T12:28 | sim. | IBE.MC | comprar | 0.424677 uds, límite 23.5003, desembolso máx. 10.0000 € |

_Los resultados históricos no garantizan resultados futuros._
