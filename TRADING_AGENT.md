# 🤖 Agente autónomo de trading (capital: 1 €)

El agente vigila los mercados cada hora en GitHub Actions (gratis, sin
ordenador encendido), elige estrategias validadas fuera de muestra, calcula
costes antes de cada orden y **nunca usa más de 1 €** (más lo que haya ganado).

> 🧪 El libro **simulado local** usa **10 € ficticios** (no es dinero real) para que se vean operaciones. La demo y el dinero real siguen limitados a **1 €**.

## Qué puede y qué no puede operar con 1 € (verificado)

| Mercado | Broker | ¿Viable con 1 €? | Motivo |
|---|---|---|---|
| Acciones y ETF (fraccionados) | Trading 212 Invest | ✅ Sí | Comisión 0 €, fracciones desde ~1 €, API oficial con órdenes reales |
| Materias primas (oro físico ETC) | Trading 212 Invest | ✅ Sí | Xetra-Gold cotiza como valor, no es derivado |
| Criptomonedas | Kraken / Bitvavo / Binance | ❌ No | Orden mínima ≈ 5 € (el agente lo comprueba con la API pública de Kraken en cada ciclo) |
| Divisas | — | ❌ No | Para minoristas solo existe vía CFD (derivado: prohibido por tus reglas) |
| Petróleo / futuros | — | ❌ No | Solo vía futuros o CFD (derivados) |

El agente **analiza los cinco mercados** (para detectar tendencias), pero solo
ejecuta en los que son viables.

Costes que calcula antes de cada orden: comisión (0 € en Trading 212),
diferencial estimado, cambio de divisa 0,15 % (activos en USD), impuesto a las
transacciones financieras (España 0,2 %, Francia 0,4 %, Italia 0,1 % al comprar).
Si los costes de ida y vuelta superan el 1 % o la mitad de la ventaja esperada,
no opera.

## Módulos (`trading_agent/`)

`market_scanner` · `market_data` · `strategy_engine` · `technical_analysis` ·
`risk_manager` · `portfolio_manager` · `broker_connector` · `trade_executor` ·
`performance_monitor` · `database` (SQLite) · `dashboard` · `alerts` · `agent` (orquestador).

## Reglas de riesgo (en el código, no configurables)

- Sin apalancamiento, sin cortos, sin derivados, sin préstamos, sin saldo negativo.
- Desembolso máximo por orden ≤ capital del agente (orden **límite**: el precio
  nunca puede superar lo calculado).
- 1 posición como máximo; stop-loss (2×ATR, máx. 8 %), objetivo 2:1, stop dinámico.
- Interruptor de seguridad: si el capital cae por debajo de 0,85 €, deja de abrir posiciones.
- Máx. 3 órdenes por semana; 3 días de pausa tras una pérdida.
- Si ninguna oportunidad supera los filtros, **espera**.

## Modos

| `TRADING_MODE` | Qué hace | Marcado en el panel |
|---|---|---|
| `paper` (por defecto) | Simulación local | 🧪 SIMULADO |
| `demo` | Cuenta de práctica de Trading 212 (dinero ficticio) | 🧪 SIMULADO |
| `live` | Dinero real. Además exige `LIVE_TRADING_AUTHORIZED = si` | 💶 REAL |

Siempre se ejecuta en paralelo un libro simulado para comparar.

## Panel en el móvil

App de GitHub → repositorio → cambia a la rama **`trading-agent-state`** → se ve
el `README.md` con: capital inicial y actual, P/G, rentabilidad, operaciones
(REAL / simulada), posiciones, comisiones, activos analizados, decisiones,
estado de conexión y última actividad. Los avisos llegan como notificaciones de
la incidencia "🤖 Agente de trading: avisos".

> ⚠️ El repositorio es público: el panel también lo sería. Si prefieres
> privacidad, hazlo privado (Settings → General → Danger Zone → Change
> visibility). Con ejecución horaria se consumen ~700–1.500 de los 2.000
> minutos gratuitos mensuales de Actions para repositorios privados.

## Ejecutar en local

```bash
pip install -r requirements-trading.txt
python -m pytest -q tests
python -m trading_agent.agent check            # fuentes de datos y broker
python -m trading_agent.agent propose          # propuesta de orden (no ejecuta)
python -m trading_agent.agent run --mode paper # ciclo completo simulado
```

Los resultados pasados de las estrategias no garantizan resultados futuros.
Con 1 € el objetivo realista es aprender y proteger el capital: incluso un
año excelente del +20 % serían 20 céntimos.

## Laboratorio (aprendizaje semanal)

`trading_agent/research_lab.py` se ejecuta los domingos con `.github/workflows/trading-lab.yml`.
Estudia hasta 20 años de datos de unos 50 activos. Cada estrategia se compara con comprar y mantener, año a año, y con 200 versiones aleatorias de sí misma (prueba de azar).
Las estrategias que no demuestran ventaja (🔴 `sin_evidencia`) dejan de usarse.
El informe está en `lab/LAB.md`, en la rama `trading-agent-state`. Es solo análisis: nunca opera.

## Perfil de riesgo agresivo (solo simulado)
En modo `paper` el agente usa por defecto `RISK_PROFILE=agresivo`. Con este perfil:
- El stop-loss puede llegar al 12 %.
- Se permiten hasta 6 operaciones por semana.
- El enfriamiento tras una pérdida baja a 1 día.
- Para validar una estrategia bastan 2 de 4 tramos positivos, con un Sharpe penalizado mayor que 0 y una caída máxima de hasta el 45 %.

Las estrategias bloqueadas por el laboratorio siguen bloqueadas. Demo y real usan siempre el perfil prudente. Para volver al perfil prudente también en `paper`, pon `RISK_PROFILE=prudente`.

## Bots de investigación nuevos (todo simulado)
- **`rotation_lab`** (domingos, en el laboratorio): prueba la rotación por momentum entre activos (Jegadeesh-Titman, «dual momentum»).
  - Regla principal, fijada de antemano: cada mes compra los 3 activos con mejor rendimiento en 12-1 meses, siempre que sea positivo.
  - La compara con el S&P 500, con una cartera equiponderada y con 200 carteras al azar (prueba de suerte).
  - Las demás variantes solo se muestran como robustez. Escribe `lab/ROTATION.md`.
- **`shadow_league`** (una vez al día): liga de carteras fantasma con 10 € ficticios cada una, que compiten hacia delante con datos reales.
  - Compiten: S&P 500, mundo (cuatro activos), rotación y consenso de los grandes inversores.
  - Es la prueba más honesta, sin riesgo de sobreajuste. Escribe `lab/LEAGUE.md`.
