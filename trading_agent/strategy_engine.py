"""Motor de estrategias.

* Varias estrategias con parámetros FIJOS definidos a priori (no se optimizan
  sobre los datos, para reducir el sobreajuste).
* Backtest sin mirar al futuro: la señal de un cierre se ejecuta en el
  siguiente periodo, descontando costes reales estimados en cada cambio.
* Validación por tramos fuera de muestra (walk-forward): una estrategia solo
  se considera válida si gana en la mayoría de tramos, tras costes, con un
  Sharpe "penalizado" por el número de estrategias comparadas.

Los resultados históricos NO garantizan resultados futuros: solo filtran.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable

import numpy as np
import pandas as pd

from . import technical_analysis as ta


def _stateful(entry: pd.Series, exit_: pd.Series) -> pd.Series:
    pos, out = 0, []
    for e, x in zip(entry.fillna(False).to_numpy(), exit_.fillna(False).to_numpy()):
        if pos == 0 and e:
            pos = 1
        elif pos == 1 and x:
            pos = 0
        out.append(pos)
    return pd.Series(out, index=entry.index, dtype=float)


def s_sma_trend(fast: int, slow: int) -> Callable[[pd.DataFrame], pd.Series]:
    def f(df: pd.DataFrame) -> pd.Series:
        c = df["close"]
        return ((ta.sma(c, fast) > ta.sma(c, slow)) & (c > ta.sma(c, fast))).astype(float)
    return f


def s_macd_momentum(df: pd.DataFrame) -> pd.Series:
    m = ta.macd(df["close"])
    return ((m["macd"] > m["signal"]) & (m["macd"] > 0)).astype(float)


def s_rsi_pullback(df: pd.DataFrame) -> pd.Series:
    c = df["close"]
    r, trend = ta.rsi(c), ta.sma(c, 200)
    return _stateful((r < 35) & (c > trend), (r > 60) | (c < trend * 0.97))


def s_donchian(df: pd.DataFrame) -> pd.Series:
    c = df["close"]
    up = df["high"].rolling(20).max().shift(1)
    lo = df["low"].rolling(10).min().shift(1)
    return _stateful(c > up, c < lo)


def s_momentum(df: pd.DataFrame) -> pd.Series:
    c = df["close"]
    vol = ta.volatility(c)
    calm = vol < vol.rolling(252, min_periods=60).quantile(0.8)
    return ((ta.roc(c, 63) > 0) & (ta.roc(c, 21) > 0) & (c > ta.sma(c, 50)) & calm).astype(float)


def s_volume_breakout(df: pd.DataFrame) -> pd.Series:
    c, v = df["close"], df["volume"]
    _, res = ta.sma(c, 20), df["high"].rolling(55).max().shift(1)
    strong_vol = v > 1.5 * v.rolling(20).mean()
    return _stateful((c > res) & strong_vol, c < ta.sma(c, 20))


def s_trend_hold(df: pd.DataFrame) -> pd.Series:
    """Mantener mientras el precio esté por encima de su media de 200 sesiones (filtro de régimen)."""
    c = df["close"]
    trend = ta.sma(c, 200)
    return _stateful(c > trend * 1.01, c < trend * 0.99)


STRATEGIES: dict[str, Callable[[pd.DataFrame], pd.Series]] = {
    "tendencia_sma_20_50": s_sma_trend(20, 50),
    "tendencia_sma_50_200": s_sma_trend(50, 200),
    "momentum_macd": s_macd_momentum,
    "retroceso_rsi": s_rsi_pullback,
    "ruptura_donchian": s_donchian,
    "momentum_roc": s_momentum,
    "ruptura_volumen": s_volume_breakout,
    "mantener_sobre_sma200": s_trend_hold,
}


@dataclass
class BacktestResult:
    strategy: str
    total_return: float
    sharpe: float
    max_drawdown: float
    trades: int
    win_rate: float
    avg_trade: float
    exposure: float
    positive_folds: int
    folds: int
    fold_returns: list = field(default_factory=list)
    current_signal: int = 0
    qualified: bool = False
    score: float = -math.inf
    notes: str = ""

    def as_dict(self) -> dict:
        d = self.__dict__.copy()
        return {k: (round(v, 4) if isinstance(v, float) and math.isfinite(v) else v) for k, v in d.items()}


def _trades(pos: pd.Series, net: pd.Series) -> list[float]:
    trades, cur, inside = [], 1.0, False
    for p, r in zip(pos.to_numpy(), net.to_numpy()):
        if p > 0:
            cur *= 1 + r
            inside = True
        elif inside:
            cur *= 1 + r  # incluye coste de salida
            trades.append(cur - 1)
            cur, inside = 1.0, False
    if inside:
        trades.append(cur - 1)
    return trades


def backtest(df: pd.DataFrame, name: str, cost_per_side: float, test_days: int = 500,
             folds: int = 4, n_candidates: int = len(STRATEGIES),
             aggressive: bool = False) -> BacktestResult:
    signal = STRATEGIES[name](df).fillna(0.0).clip(0, 1)
    pos = signal.shift(1).fillna(0.0)               # se opera al periodo siguiente
    ret = df["close"].pct_change().fillna(0.0)
    turnover = pos.diff().abs().fillna(pos.iloc[0])
    net = pos * ret - turnover * cost_per_side
    test_days = min(test_days, len(df) - 200) if len(df) > 260 else len(df) // 2
    pos_t, net_t = pos.tail(test_days), net.tail(test_days)
    equity = (1 + net_t).cumprod()
    total = float(equity.iloc[-1] - 1)
    std = float(net_t.std())
    sharpe = float(net_t.mean() / std * np.sqrt(252)) if std > 0 else 0.0
    mdd = float((equity / equity.cummax() - 1).min())
    trades = _trades(pos_t, net_t)
    fold_rets = [float((1 + chunk).prod() - 1) for chunk in np.array_split(net_t.to_numpy(), folds)]
    pos_folds = sum(r > 0 for r in fold_rets)
    years = test_days / 252
    # Penalización por comparar varias estrategias (aprox. Sharpe deflactado)
    haircut = math.sqrt(2 * math.log(max(n_candidates, 2))) / math.sqrt(max(years, 0.5)) * 0.5
    res = BacktestResult(
        strategy=name, total_return=total, sharpe=sharpe, max_drawdown=mdd,
        trades=len(trades), win_rate=float(np.mean([t > 0 for t in trades])) if trades else 0.0,
        avg_trade=float(np.mean(trades)) if trades else 0.0, exposure=float(pos_t.mean()),
        positive_folds=int(pos_folds), folds=folds, fold_returns=[round(x, 4) for x in fold_rets],
        current_signal=int(signal.iloc[-1]),
    )
    adj_sharpe = sharpe - haircut
    reasons = []
    if res.trades < (1 if name == "mantener_sobre_sma200" else 4):
        reasons.append("pocas operaciones")
    # Perfil agresivo (solo simulado): umbrales más laxos, más operaciones y caídas mayores
    min_folds, min_sharpe, max_dd = (0.5, 0.0, -0.45) if aggressive else (0.75, 0.2, -0.30)
    if pos_folds < math.ceil(folds * min_folds):
        reasons.append(f"solo {pos_folds}/{folds} tramos positivos")
    if adj_sharpe <= min_sharpe:
        reasons.append(f"Sharpe penalizado {adj_sharpe:.2f} insuficiente")
    if res.avg_trade <= 2 * cost_per_side * 2:
        reasons.append("ventaja por operación no cubre costes con margen")
    if mdd < max_dd:
        reasons.append(f"caída máxima > {abs(max_dd):.0%}")
    res.qualified = not reasons
    res.score = adj_sharpe * (1 + mdd) if res.qualified else -math.inf
    res.notes = "; ".join(reasons) if reasons else f"válida (Sharpe penalizado {adj_sharpe:.2f})"
    return res


def evaluate_all(df: pd.DataFrame, cost_per_side: float,
                 blocked: set[str] | frozenset = frozenset(),
                 aggressive: bool = False) -> list[BacktestResult]:
    out = []
    for name in STRATEGIES:
        try:
            r = backtest(df, name, cost_per_side, aggressive=aggressive)
            if name in blocked and r.qualified:
                r.qualified, r.score = False, -math.inf
                r.notes = "el laboratorio no encuentra ventaja real (20 años, prueba de azar)"
            out.append(r)
        except Exception as exc:  # noqa: BLE001
            out.append(BacktestResult(name, 0, 0, 0, 0, 0, 0, 0, 0, 0, notes=f"error: {exc}"))
    return sorted(out, key=lambda r: r.score, reverse=True)


def best_strategy(results: list[BacktestResult]) -> BacktestResult | None:
    q = [r for r in results if r.qualified]
    return q[0] if q else None
