"""Laboratorio de rotación por momentum entre activos (investigación, no opera).

Idea con respaldo académico (Jegadeesh-Titman 1993; Antonacci, "dual momentum"):
cada fin de mes se compran los K activos que más han subido en el último año
(saltando el último mes), solo si su subida es positiva; si no, se queda en efectivo.

Contra el sobreajuste:
- La variante principal se fija ANTES de mirar los datos (12-1 meses, K=3). Las demás
  variantes se muestran como robustez, nunca se elige "la mejor".
- Se compara con comprar y mantener el S&P 500 y con una cartera equiponderada.
- Prueba de azar: 200 carteras que cada mes eligen K activos al azar entre los mismos
  candidatos. Si la rotación no supera a casi todas, puede ser suerte.
- Se cuentan los años en los que gana a la cartera equiponderada.
"""
from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import market_data as md
from .research_lab import _cost, research_symbols

YEARS = 20
RANDOM_RUNS = 200
PRIMARY = (252, 3)                      # (días de lookback, nº de activos)
VARIANTS = [(63, 1), (63, 3), (126, 1), (126, 3), (252, 1), (252, 3), (252, 5)]
SKIP = 21                               # se salta el último mes (efecto reversión)
MIN_ASSETS = 6


def _sharpe(x: pd.Series | np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    sd = x.std()
    return float(x.mean() / sd * math.sqrt(252)) if sd > 0 else 0.0


def _stats(r: pd.Series) -> dict:
    eq = (1 + r).cumprod()
    years = max(len(r) / 252, 1e-9)
    return {
        "cagr": round(float(eq.iloc[-1] ** (1 / years) - 1), 4),
        "sharpe": round(_sharpe(r), 3),
        "max_dd": round(float((eq / eq.cummax() - 1).min()), 4),
        "total": round(float(eq.iloc[-1] - 1), 4),
    }


def build_panel(closes: dict[str, pd.Series]) -> pd.DataFrame:
    px = pd.DataFrame(closes).sort_index()
    px = px[~px.index.duplicated()].ffill(limit=5)
    return px


def scores(px: pd.DataFrame, lookback: int) -> pd.DataFrame:
    return px.shift(SKIP) / px.shift(lookback) - 1


def month_ends(idx: pd.DatetimeIndex) -> list[pd.Timestamp]:
    s = pd.Series(idx, index=idx)
    return list(s.groupby([idx.year, idx.month]).max())


def simulate(px: pd.DataFrame, costs: pd.Series, lookback: int, k: int,
             rng: np.random.Generator | None = None) -> tuple[pd.Series, list[str]]:
    """Devuelve rendimientos diarios netos y la selección final.
    Si `rng` se da, elige al azar (mismo nº de posiciones que la estrategia real)."""
    rets = px.pct_change().fillna(0.0)
    sc = scores(px, lookback)
    rows: dict = {}
    current = pd.Series(0.0, index=px.columns)
    cost_series = pd.Series(0.0, index=px.index)
    picks: list[str] = []
    for d in month_ends(px.index):
        s = sc.loc[d].dropna()
        if len(s) < MIN_ASSETS:
            continue
        pos = s[s > 0].sort_values(ascending=False)
        n = min(k, len(pos))
        if rng is not None:
            picks = list(rng.choice(s.index.to_numpy(), size=n, replace=False)) if n else []
        else:
            picks = list(pos.index[:n])
        new = pd.Series(0.0, index=px.columns)
        if picks:
            new[picks] = 1.0 / k          # huecos no usados = efectivo
        cost_series[d] = float(((new - current).abs() * costs).sum())
        current = rows[d] = new
    w = pd.DataFrame(rows).T.reindex(px.index).ffill().fillna(0.0) if rows else \
        pd.DataFrame(0.0, index=px.index, columns=px.columns)
    net = (w.shift(1).fillna(0.0) * rets).sum(axis=1) - cost_series
    start = sc.dropna(thresh=MIN_ASSETS).index.min()
    return net.loc[start:], picks


def equal_weight(px: pd.DataFrame, start) -> pd.Series:
    rets = px.pct_change()
    return rets.loc[start:].mean(axis=1, skipna=True).fillna(0.0)


def run(out_dir: Path, seed: int = 11, symbols: list[tuple[str, str]] | None = None,
        loader=None) -> dict:
    loader = loader or (lambda s: md.yahoo_daily(s, f"{YEARS}y"))
    syms = symbols or research_symbols()
    closes, costs, errors = {}, {}, []
    for sym, cls in syms:
        try:
            df = loader(sym)
            if len(df) >= 300:
                closes[sym] = df["close"]
                costs[sym] = _cost(cls)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{sym}: {exc}")
    px = build_panel(closes)
    cost = pd.Series(costs)
    rng = np.random.default_rng(seed)

    variants = []
    primary_net, primary_picks = None, []
    for lb, k in VARIANTS:
        net, picks = simulate(px, cost, lb, k)
        variants.append({"lookback": lb, "k": k, **_stats(net)})
        if (lb, k) == PRIMARY:
            primary_net, primary_picks = net, picks

    start = primary_net.index[0]
    ew = equal_weight(px, start)
    spy = px["SPY"].pct_change().loc[start:].fillna(0.0) if "SPY" in px else ew

    lb, k = PRIMARY
    rnd = [_sharpe(simulate(px, cost, lb, k, rng)[0]) for _ in range(RANDOM_RUNS)]
    s_main = _sharpe(primary_net)
    p_value = (1 + sum(x >= s_main for x in rnd)) / (1 + len(rnd))

    yearly = pd.DataFrame({"rot": primary_net, "ew": ew}).groupby(primary_net.index.year) \
        .apply(lambda g: pd.Series({"rot": (1 + g["rot"]).prod() - 1, "ew": (1 + g["ew"]).prod() - 1}))
    years_won = int((yearly["rot"] > yearly["ew"]).sum())

    st, st_ew = _stats(primary_net), _stats(ew)
    if p_value < 0.05 and st["sharpe"] > st_ew["sharpe"] and years_won >= 0.6 * len(yearly):
        verdict = "con_evidencia"
    elif p_value < 0.2 and st["sharpe"] > st_ew["sharpe"]:
        verdict = "dudosa"
    else:
        verdict = "sin_evidencia"

    result = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "assets": len(px.columns), "start": str(start.date()),
        "primary": {"lookback": lb, "k": k, **st},
        "equal_weight": st_ew, "spy": _stats(spy),
        "p_value": round(p_value, 3), "random_sharpe_median": round(float(np.median(rnd)), 3),
        "years_won": years_won, "years": int(len(yearly)),
        "verdict": verdict, "current_picks": primary_picks,
        "variants": variants, "errors": errors[:20],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "rotation.json").write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    (out_dir / "ROTATION.md").write_text(render(result), encoding="utf-8")
    return result


def render(r: dict) -> str:
    p, ew, spy = r["primary"], r["equal_weight"], r["spy"]
    pct = lambda x: f"{x * 100:+.1f} %"  # noqa: E731
    L = [
        "# Rotación por momentum (investigación, simulado)", "",
        f"Actualizado: {r['generated_at']} · {r['assets']} activos desde {r['start']}", "",
        f"**Veredicto: {r['verdict']}** · prueba de azar p = {r['p_value']} · "
        f"gana a la cartera equiponderada {r['years_won']}/{r['years']} años", "",
        "| Cartera | Rent. anual | Sharpe | Caída máx. |", "|---|---|---|---|",
        f"| Rotación {p['lookback']}d, top {p['k']} | {pct(p['cagr'])} | {p['sharpe']} | {pct(p['max_dd'])} |",
        f"| Equiponderada | {pct(ew['cagr'])} | {ew['sharpe']} | {pct(ew['max_dd'])} |",
        f"| S&P 500 (SPY) | {pct(spy['cagr'])} | {spy['sharpe']} | {pct(spy['max_dd'])} |",
        f"| Azar (mediana Sharpe) | | {r['random_sharpe_median']} | |", "",
        f"Selección actual: {', '.join(r['current_picks']) or 'efectivo'}", "",
        "## Robustez (no se elige la mejor)", "", "| Lookback | K | Rent. anual | Sharpe | Caída máx. |",
        "|---|---|---|---|---|",
    ]
    L += [f"| {v['lookback']} | {v['k']} | {pct(v['cagr'])} | {v['sharpe']} | {pct(v['max_dd'])} |"
          for v in r["variants"]]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    res = run(Path(sys.argv[1] if len(sys.argv) > 1 else "state/lab"))
    print(json.dumps({"veredicto": res["verdict"], "p": res["p_value"], "seleccion": res["current_picks"]}))
