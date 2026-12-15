# 🤖 Agente de trading — Panel

**Modo activo:** 🧪 SIMULADO (local)  
**Última actividad:** 2026-12-15T12:25:33+00:00 UTC — estado `ok`  
**Conexión broker:** ✅ paper simulación local  
**Laboratorio (aprendizaje semanal):** [lab/LAB.md](lab/LAB.md)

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
| 2026-12-15T12:25 | simulada | buy | IBE.MC | 0.424677 | 23.4417 | FILLED | 0.0199 |

## Activos analizados (2026-12-15T12:25 UTC)

| Activo | Clase | Precio € | Tendencia | RSI | Mejor estrategia | Señal | Coste i+v | ¿Ejecutable? |
|---|---|---|---|---|---|---|---|---|
| IBE.MC | stock | 23.43 | alcista | 57.5 | mantener_sobre_sma200 | 🟢 compra | 0.30 % | ✅ |
| SAN.MC | stock | 10.16 | bajista/indefinida | 37.3 | mantener_sobre_sma200 | ⚪ espera | 0.30 % | ✅ |
| AAPL | stock | 310.02 | alcista | 36.3 | retroceso_rsi | ⚪ espera | 0.40 % | ✅ |
| 4GLD.DE | commodity | 110.83 | bajista/indefinida | 50.0 | tendencia_sma_50_200 | ⚪ espera | 0.15 % | ✅ |
| SXR8.DE | etf | 708.42 | alcista | 42.5 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| VWCE.DE | etf | 163.54 | alcista | 42.7 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| EUNL.DE | etf | 125.65 | alcista | 42.6 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| SXRV.DE | etf | 1402.00 | bajista/indefinida | 46.3 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| ASML.AS | stock | 1197.40 | bajista/indefinida | 42.7 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| SAP.DE | stock | 184.46 | alcista | 39.2 | ninguna válida | ⚪ espera | 0.10 % | ✅ |
| ITX.MC | stock | 58.40 | alcista | 48.7 | ninguna válida | ⚪ espera | 0.30 % | ✅ |
| MSFT | stock | 399.03 | bajista/indefinida | 29.1 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| NVDA | stock | 115.20 | bajista/indefinida | 31.1 | ninguna válida | ⚪ espera | 0.40 % | ✅ |
| BTC-EUR | crypto | 42360.00 | bajista/indefinida | 29.8 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.54 € > capital 1.00 € |
| ETH-EUR | crypto | 1295.38 | bajista/indefinida | 32.8 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.59 € > capital 1.00 € |
| SOL-EUR | crypto | 52.07 | bajista/indefinida | 31.3 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.60 € > capital 1.00 € |
| XRP-EUR | crypto | 0.70 | bajista/indefinida | 31.9 | ninguna válida | ⚪ espera | 1.00 % | ❌ orden mínima real en Kraken ≈ 2.80 € > capital 1.00 € |
| EURUSD=X | forex | 1.00 | bajista/indefinida | 27.9 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| EURGBP=X | forex | 1.00 | bajista/indefinida | 53.1 | ninguna válida | ⚪ espera | 0.32 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |
| CL=F | commodity | 71.78 | bajista/indefinida | 32.7 | ninguna válida | ⚪ espera | 0.45 % | ❌ solo disponible como derivado/CFD para minoristas (prohibido por las reglas) |

## Historial de decisiones

| Fecha | Tipo | Activo | Decisión | Motivo |
|---|---|---|---|---|
| 2026-12-15T12:25 | sim. | IBE.MC | comprar | 0.424677 uds, límite 23.5003, desembolso máx. 10.0000 € |

_Los resultados históricos no garantizan resultados futuros._
